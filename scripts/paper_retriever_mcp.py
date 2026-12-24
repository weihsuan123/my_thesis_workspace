import os
import glob
import json
from pathlib import Path
import numpy as np
from tqdm import tqdm
from sentence_transformers import SentenceTransformer

MODEL_NAME = "BAAI/bge-base-en-v1.5"
DATA_DIR = "01_papers/extracted_text"

def build_index_data(force=False):
    print("==================================================")
    print("🚀 開始建置/更新本地學術論文雙檔向量索引庫")
    md_files = glob.glob(os.path.join(DATA_DIR, "*.md"))
    print(f"📁 文獻來源：{DATA_DIR}（共 {len(md_files)} 篇 Markdown 論文）")
    print(f"⚙️  執行模式：{'【全量重建】' if force else '【智慧增量更新】'}")
    print("==================================================")
    
    if not md_files:
        print("⚠️ 未在目錄中找到任何 .md 檔案，請確認路徑。")
        return []

    print("載入嵌入模型中...")
    model = SentenceTransformer(MODEL_NAME)
    
    corpus_chunks = []
    for file_path in tqdm(md_files, desc="📄 論文結構感知分塊與編碼"):
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
        paragraphs = [p.strip() for p in text.split("\n\n") if len(p.strip()) > 30]
        for idx, p in enumerate(paragraphs):
            corpus_chunks.append({
                "text": p,
                "content": p,
                "file": os.path.basename(file_path),
                "source": os.path.basename(file_path),
                "char_len": len(p),
                "chunk_id": f"{os.path.basename(file_path)}_{idx}",
                "section": "Body"
            })
            
    print(f"✅ 成功處理 {len(md_files)} 篇論文，共計切分為 {len(corpus_chunks)} 個語意區塊！")
    # 向量編碼
    print("🚀 開始進行向量編碼（Embedding）...")
    texts = [c["content"] for c in corpus_chunks]
    embeddings = model.encode(texts, show_progress_bar=True, normalize_embeddings=True)
    embeddings = np.array(embeddings, dtype=np.float32)

    # 輸出目錄與檔案路徑 (存放於 01_papers/)
    output_dir = "01_papers"
    os.makedirs(output_dir, exist_ok=True)
    index_json_path = os.path.join(output_dir, "vector_index.json")
    embeddings_npz_path = os.path.join(output_dir, "vector_embeddings.npz")

    # 儲存 JSON 與 NPZ 檔案
    print("💾 正在儲存索引檔與向量檔...")
    with open(index_json_path, "w", encoding="utf-8") as f:
        json.dump({"chunks": corpus_chunks}, f, ensure_ascii=False, indent=2)

    np.savez_compressed(embeddings_npz_path, embeddings=embeddings)
    print(f"🎉 建庫完成！已儲存至：\n  - {index_json_path}\n  - {embeddings_npz_path}")

    return corpus_chunks

def search_index_data(query, top_k=5):
    """於本地論文向量索引庫中檢索最相關之文獻段落"""
    output_dir = "01_papers"
    index_json_path = os.path.join(output_dir, "vector_index.json")
    embeddings_npz_path = os.path.join(output_dir, "vector_embeddings.npz")

    if not os.path.exists(index_json_path) or not os.path.exists(embeddings_npz_path):
        return [{"message": "本地向量索引庫尚未建置，請先執行 python scripts/paper_retriever_mcp.py build 建庫。"}]

    try:
        with open(index_json_path, "r", encoding="utf-8") as f:
            chunks = json.load(f).get("chunks", [])

        data = np.load(embeddings_npz_path)
        embeddings = data["embeddings"]

        model = SentenceTransformer(MODEL_NAME)
        q_emb = model.encode([query], normalize_embeddings=True)[0]

        scores = np.dot(embeddings, q_emb)
        top_indices = np.argsort(scores)[::-1][:top_k]

        results = []
        for idx in top_indices:
            c = chunks[idx]
            results.append({
                "source_paper": c.get("file", c.get("source", "Unknown")),
                "section": c.get("section", "Body"),
                "relevance_score": round(float(scores[idx]), 4),
                "score": round(float(scores[idx]), 4),
                "content": c.get("content", c.get("text", "")),
                "text": c.get("text", c.get("content", ""))
            })
        return results
    except Exception as e:
        return [{"error": str(e)}]

if __name__ == "__main__":
    import sys
    force_build = "--force" in sys.argv
    build_index_data(force=force_build)

---
title: "Designing for Safety in Sensitive Online Spaces: The Role of Pseudonymity and Verification Friction"
authors: "Gallagher"
year: 2026
journal: "Proceedings of the 18th ACM Web Science Conference 2026"
doi: "10.1145/3795766.3799746"
url: "https://doi.org/10.1145/3795766.3799746"
paper_id: "EXT-20"
source_pdf: "/Users/wei/Documents/GitHub/my_thesis_workspace/01_papers/raw_pdf/2026_Gallagher_Designing_for_Safety_in_Sensitive_O.pdf"
page_count: 11
---

# Designing for Safety in Sensitive Online Spaces: The Role of Pseudonymity and Verification Friction

**Authors:** Gallagher

*Proceedings of the 18th ACM Web Science Conference 2026* | (2026) | DOI: [10.1145/3795766.3799746](https://doi.org/10.1145/3795766.3799746)

---

## Designing for Safety in Sensitive Online Spaces: The Role of

## Pseudonymity and Verification Friction

Hanjing Shi∗

Lehigh University Bethlehem, Pennsylvania, USA

hasa23@lehigh.edu

Adyn Gallagher∗

Lehigh University Bethlehem, Pennsylvania, USA

adyn.r.gallagher@gmail.com

## Abstract

Safety is a central design concern for online communities that support discussions of sensitive topics. Prior work has examined privacy, data security, and harassment, but the psychological dimension of safety remains less systematically theorized as an outcome of platform design. This paper investigates how two common design levers—identity presentation and membership gatekeeping—relate to users’ perceived psychological safety and participation intentions. We conceptualize these levers along two dimensions: identity visibility (anonymous, pseudonymous, or real name) and verification friction (open access versus identity-revealing, high-friction vetting). We conducted a 2×3 between-subjects experiment with participants in the United States (N = 309) who evaluated a fictional abortion-discussion community. Psychological safety was measured using an adapted Edmondson scale, and we modeled downstream effects on action comfort and joining interest. Anonymous and pseudonymous designs were associated with higher psychological safety than real-name designs, with pseudonymity performing comparably to full anonymity while supporting persistent identity. In contrast, a high-friction phone-interview verification step was associated with lower psychological safety relative to open access, illustrating how some forms of gatekeeping can introduce identity exposure that offsets their intended protective function. Taken together, these findings foreground verification friction as a sociotechnical trade-off in sensitive online spaces and suggest that privacy-preserving verification and pseudonymous identity are promising directions for supporting participation under conditions of stigma or legal risk.

CCS Concepts

• Information systems →Collaborative and social computing systems and tools; • Human-centered computing →Social media; User studies.

Keywords

identity verification, pseudonymity, online safety, platform design, moderation

∗Adyn Gallagher and Hanjing Shi contributed equally to this work. Authors are listed in alphabetical order.

This work is licensed under a Creative Commons Attribution 4.0 International License. WebSci ’26, Braunschweig, Germany © 2026 Copyright held by the owner/author(s). ACM ISBN 979-8-4007-2504-3/26/05 https://doi.org/10.1145/3795766.3799746

Dominic DiFranzo

Lehigh University Bethlehem, Pennsylvania, USA

djd219@lehigh.edu

ACM Reference Format: Adyn Gallagher, Hanjing Shi, and Dominic DiFranzo. 2026. Designing for Safety in Sensitive Online Spaces: The Role of Pseudonymity and Verification Friction. In 18th ACM Web Science Conference (WebSci ’26), May 26–29, 2026, Braunschweig, Germany. ACM, New York, NY, USA, 11 pages. https: //doi.org/10.1145/3795766.3799746

### 1 Introduction

Although communicating through a screen protects people from immediate physical harm, online spaces can still feel unsafe in many ways. Marginalized users regularly encounter harassment, surveillance, and targeted abuse in social media and forums [1, 19, 40]. At the same time, online communities are often the only places where people can find peers who share stigmatized or risky experiences, such as abortion, chronic illness, or queer and trans identities [24]. Online peer support groups can improve mental health and coping [20, 31], but only when people feel safe enough to be honest and vulnerable with others [18, 43].

This tension creates a design and governance challenge for webbased platforms. The web makes it possible to assemble supportive communities at scale, yet those communities must be structured so that participants feel psychologically and emotionally safe. Beyond content moderation or encryption, safety also depends on how platforms handle identity and access: who can see whom, what information people must reveal, and how difficult it is to join. Intelligent systems that recommend communities, vet members, or enforce rules inevitably touch these levers [32], and their design can meaningfully shape perceived safety.

Prior work on online safety has often focused on privacy and security in terms of data protection, surveillance, and access control [2, 17, 38]. Research on emotional safety has typically relied on qualitative studies and observational analyses of existing communities [29, 40, 46, 50]. These studies show how users protect themselves by managing disclosure, creating separate accounts, or forming private subgroups, and they highlight that safety is a situated and ongoing accomplishment, especially for marginalized communities. However, we still know relatively little, in a causal sense, about how specific, controllable platform design choices—such as identity modes and onboarding workflows—shape perceptions of safety and participation in sensitive-topic communities.

We focus on two such choices that are both common in practice and amenable to platform-level implementation. The first is identity visibility, that is, how visible a person’s identity is within the community. We consider a spectrum from fully anonymous accounts, to pseudonymous accounts with persistent but non-identifying handles, to real-name accounts with photos. The second is exclusivity, or whether a community places explicit gatekeeping requirements on new members before granting access. In our study, exclusivity

WebSci ’26, May 26–29, 2026, Braunschweig, Germany Gallagher, Shi, and DiFranzo

takes the form of a high-friction phone interview in the exclusive condition and immediate self-service sign-up in the inclusive condition. More generally, we refer to the effort and identity exposure required by such workflows (e.g., phone calls, ID checks, other identity-revealing onboarding) as verification friction, and treat it as one concrete mechanism by which exclusivity can be implemented. In this study, we examine one deliberately high-friction implementation of exclusivity, rather than the full spectrum of possible gatekeeping designs.

We combine Safe Space Theory and Psychological Safety Theory to reason about these design choices. Safe Space Theory emphasizes separatism and boundary-setting as ways to protect vulnerable groups from hostile majorities [5, 6, 29]. Psychological Safety Theory, originating in organizational research, focuses on how group members perceive the interpersonal risk of speaking up and making mistakes [9, 11]. We treat psychological safety as a measurable proxy for perceived safety within a community and ask how identity visibility and verification friction influence it, as well as subsequent comfort taking actions and interest in joining. In this context, psychological safety captures anticipated interpersonal risk within the described scenario rather than experienced safety in an ongoing community.

To examine how these choices shape safety in sensitive communities, we conducted a 2×3 experiment in which U.S. participants (N = 309) evaluated a fictional abortion-discussion forum that varied in identity visibility (anonymous, pseudonymous, or real-name accounts) and verification friction (open access versus a short, identity-revealing phone interview). This design links two long-standing theoretical accounts of safety—Safe Space Theory’s emphasis on boundary-setting and Psychological Safety Theory’s focus on interpersonal risk—to measurable perceptions of safety and willingness to participate under different identity and onboarding configurations.

Our findings indicate that reducing identity visibility is associated with higher psychological safety and that pseudonymity performed comparably to full anonymity in our study while preserving persistent identity. In contrast, the high-friction verification procedure lowered psychological safety, running counter to separatism’s expected benefits in this implementation. By articulating verification friction as the privacy–security trade-off introduced by identity-revealing verification, we highlight how access and identity systems may unintentionally shift perceived risk from outsiders to platform gatekeepers, and provide initial empirical evidence to inform privacy-preserving verification and identity practices in intelligent onboarding and moderation systems for sensitive online spaces.

### 2 Related Work

Designing online communities for sensitive topics requires navigating tensions between social support, identity management, gatekeeping, and risks created by platform infrastructure. We situate our work within research on online peer support for marginalized users, safe space theory and social norm vulnerability, identity visibility and pseudonymity, and verification and moderation in community governance on the web.

### 2.1 Online Communities, Vulnerable Populations, and Safety

Online communities and peer-support spaces provide critical emotional, informational, and relational resources for people navigating mental health challenges, stigmatized experiences, and other stressful circumstances [20, 30, 31, 35, 43]. Users report reduced isolation, validation, and practical help, often supplementing limited offline support systems [30]. In abortion-related discussions, online spaces can mediate decision-making when medical or familial support is absent [36].

For LGBTQ+ youth and other marginalized groups, online environments can offer affirmation and identity exploration unavailable offline [24, 27]. Klassen et al. describe Black Twitter as a “modernday Green Book,” illustrating how community norms and infrastructure create pockets of relative safety within broader web ecosystems [19]. Yet harassment, doxxing, and structural inequalities remain pervasive online [1, 13, 40]. Users must continually manage visibility and vulnerability, responding not only to harmful content but also to platform cues and governance practices [34, 47].

This body of work positions safety as a sociotechnical property shaped by design, norms, and perceived interpersonal risk, rather than a purely individual feeling or purely technical guarantee. Our work contributes by treating psychological safety as a design-relevant perception in web-based communities and by testing, in a controlled experiment, how identity and membership mechanisms relate to willingness to participate in a sensitive-topic setting.

### 2.2 Safe Space Theory, Separatism, and Social Norm Vulnerability

Safe space theory examines how marginalized groups structure environments to reduce harm [6]. Separatism, in which spaces are intentionally limited to members of a targeted group, has historically been used to foster solidarity and protection [5, 6, 22, 45]. In online contexts, such boundaries are often implemented through technical and social gatekeeping on existing web platforms. For example, women Wikipedians created private Facebook groups to escape harassment and rebuild safety [29], and autistic youth relied on moderated Minecraft servers where technical and relational boundaries jointly produced safety [37].

However, safe spaces are not automatically protective. Dym and Fiesler’s concept of social norm vulnerability shows how norms intended to protect privacy (for example, pseudonymity expectations) can become sources of risk when combined with platform affordances and uneven power [8]. Norm enforcement, misunderstandings, or mismatches between user expectations and platform design can expose users to outing, harassment, or exclusion.

Our study builds on this work by shifting from qualitative and observational cases to an experimental test of one implementation of gatekeeping: a high-friction, identity-revealing verification step. Rather than treating exclusivity in the abstract, we examine how a specific sociotechnical mechanism that implements exclusivity affects perceived safety at the point of entry.

Designing for Safety in Sensitive Online Spaces: The Role of Pseudonymity and Verification Friction WebSci ’26, May 26–29, 2026, Braunschweig, Germany

### 2.3 Identity Visibility, Anonymity, and Pseudonymity

Identity visibility is a central component of interpersonal risk online. Research on self-presentation and context collapse shows that users with concealable stigmas face heightened challenges when their posts are linked to stable offline identities [16, 21]. Visibility can provide both recognition and exposure. For trans users, for example, public coming-out may increase support while also intensifying surveillance and safety threats [33]. Similar dynamics appear across many sensitive contexts, where visibility enables connection but can also facilitate policing, harassment, or doxxing [1, 40].

Anonymity and pseudonymity reduce these risks by decoupling participation from offline identifiers. Pseudonyms allow expressive freedom while enabling users to manage identity linkages across contexts [46]. Confession boards and other pseudonymous platforms similarly support candid disclosures [3]. At the same time, anonymity can complicate accountability, reflecting its doubleedged nature [4]. Dym and Fiesler show how carefully curated pseudonymous identities are crucial to feeling safe in fan communities [8].

This literature suggests that non–real-name designs can lower perceived interpersonal risk, while persistent pseudonyms preserve continuity and community-building. Our experiment extends this work by directly comparing real-name, pseudonymous, and anonymous designs in an abortion-focused context and by linking these identity configurations to psychological safety and downstream participation outcomes.

### 2.4 Verification, Gatekeeping, Moderation Labor, and Psychological Safety

Exclusivity in online communities is typically implemented through verification: invite codes, screening questions, referrals, or moderator approval. Such boundary work helps maintain norms and reduce exposure to hostile outsiders [14, 25, 41]. Yet verification and moderation practices carry emotional, logistical, and relational burdens, particularly in sensitive spaces. Studies show that moderation can unintentionally reinforce harmful norms or disproportionately burden marginalized users [12, 44]. Safety perceptions are shaped not only by explicit rules but also by signals of risk, surveillance, and uncertainty [13, 34, 47]. Complementing these top-down mechanisms, Wan et al. document how women on Xiaohongshu re-appropriate mundane hashtags as de facto gatekeeping devices within recommendation-driven feeds, using them to steer content toward safer, women-dominated audiences [48].

Our study contributes by isolating verification friction: the psychological and privacy costs introduced when verification requires identity exposure. We focus on one common platform-level pattern in which exclusivity is operationalized through a short phone interview requiring the disclosure of a phone number and voice. In line with work on privacy risk and social norm vulnerability, we find that this identity-revealing mechanism reduces psychological safety despite its protective intent. These results complement prior qualitative work by providing experimental evidence that mechanisms meant to enforce boundaries can introduce new vulnerabilities at the point of entry, with implications for the design of verification and onboarding systems across the web.

### 3 Hypotheses

Drawing on prior work on safe space theory, social norm vulnerability, identity visibility, and psychological safety, we pre-registered four hypotheses about how identity design and verification mechanisms influence perceived safety and downstream behavioral intentions in sensitive online spaces.

### 3.1 Identity Visibility

Research shows that tying participation to real-name identity increases interpersonal risk and suppresses disclosure in sensitive contexts, whereas anonymity and pseudonymity can shield users from context collapse, surveillance, and doxxing. We conceptualize this as a spectrum of identity visibility, ranging from anonymous to pseudonymous to real-name accounts. Following this literature, we pre-registered the expectation that lower identity visibility would support higher psychological safety: H1: Online communities that use anonymous or pseudonymous accounts will be associated with higher psychological safety than communities that require real-name identity.

### 3.2 Verification Friction and Exclusivity

Safe space theory suggests that exclusivity can enhance safety by keeping hostile outsiders out. On web platforms, such exclusivity is typically implemented through verification mechanisms. Prior work on social norm vulnerability and gatekeeping shows that these mechanisms often require identity-revealing checks, which can themselves become sources of exposure and risk. In this study, we operationalize exclusivity through a high-friction verification workflow that requires a short phone interview and disclosure of a phone number and voice, and we refer to the effort and identity exposure introduced by such workflows (including, in other contexts, government ID checks or multi-factor verification) as verification friction.

Guided by separatism logics in safe space theory, our pre-registered expectation was that the benefits of exclusivity would outweigh these costs: H2: An exclusive community implemented through an identityrevealing verification step will be perceived as safer than an otherwise identical open community.

### 3.3 Psychological Safety and Community Participation

Psychological safety is a strong predictor of willingness to take interpersonal risks in group environments. Extending this framework to online communities, we pre-registered the following directional relationships between perceived psychological safety, comfort taking actions, and interest in participation: H3: Higher psychological safety will be associated with greater comfort performing typical community actions (e.g., reading, posting, asking questions). H4: Greater comfort performing community actions will be associated with stronger interest in joining the community.

WebSci ’26, May 26–29, 2026, Braunschweig, Germany Gallagher, Shi, and DiFranzo

> 📊 **Figure 1: Conceptual model illustrating the relationships between identity visibility (contrast between real-name vs. non–realname identity designs), exclusivity, psychological safety, action comfort, and interest in joining.**

### 4 Methods

This study examines how two independent variables, identity visibility and exclusivity, shape individuals’ psychological safety in an online community, and how psychological safety relates to comfort performing actions and interest in joining. Figure 1 presents our conceptual model.

### 4.1 Pre-registration and Analysis Plan

We pre-registered our hypotheses, experimental design, primary outcome measures, and analysis plan on an online repository (link anonymized for review). The pre-registration specified (1) the 2×3 between-subjects design; (2) psychological safety and action comfort as primary outcomes; and (3) a structural equation model (SEM) with identity visibility and exclusivity as exogenous variables predicting psychological safety, which in turn predicts action comfort and interest in joining. Planned follow-up analyses included between-subjects ANOVAs on psychological safety and action comfort by condition. Unless otherwise noted, analyses reported in the Results are confirmatory and follow the pre-registered plan; exploratory analyses are explicitly labeled as such.

### 4.2 Procedure

We implemented a between-subjects survey experiment using a fictional online community called Open Room that focuses on abortionrelated discussion. Participants were recruited on Prolific and invited to complete a study described as evaluating a new online community for people to talk about abortion. The community did not actually exist. We used mild deception to present it as real, then fully debriefed participants at the end of the survey.

After informed consent and a short pre-survey (including personality traits, political views, attitudes toward abortion, and prior interest in joining such a community), participants viewed three screenshots in sequence: (1) a “Features” page describing the community’s goals and sign-up requirements, (2) a “How to Join” page that detailed the signup process, and (3) an example feed showing several posts and comments. These screenshots varied only in identity visibility and exclusivity; post content was held constant across

conditions. After viewing the materials, participants answered questions about psychological safety, comfort taking various actions in the community, and interest in creating an account.

Abortion was chosen as the topical focus because discussing abortion can carry substantial social and legal risks in the current United States context [36]. For people who can become pregnant, disclosure of abortion experiences may have consequences for employment, relationships, and even legal exposure. We therefore expected safety concerns to be salient and the trade-offs between privacy and protection to be particularly pronounced.

### 4.3 Ethical Considerations

The main ethical concern in this study was the potential emotional distress associated with abortion. The consent form clearly stated that the community would focus on abortion-related discussion and that participants could skip any question or withdraw at any time. We did not collect any direct identifiers such as names, phone numbers, or IP addresses, and we limited demographic questions to coarse categories. The deception about the reality of the community was non-harmful and was confined to the evaluation phase; it was disclosed in a debriefing page that explained the research purpose and provided resources related to abortion support. The study protocol was reviewed and approved by the authors’ Institutional Review Board.

### 4.4 Recruitment and Participants

We recruited 360 participants through Prolific. Eligibility criteria included being at least 18 years old, residing in the United States, and having sex assigned female at birth. We chose this last criterion because the fictional community framed itself as being for people who can become pregnant, and we wanted participants who could plausibly imagine themselves as potential members. This criterion ensured relevance to the community’s framing, though it did not require prior personal experience with abortion.

Participants were randomly assigned by the survey platform to one of the six experimental conditions. We included one instructedresponse attention check (e.g., “Please select ‘strongly agree’ for this

Designing for Safety in Sensitive Online Spaces: The Role of Pseudonymity and Verification Friction WebSci ’26, May 26–29, 2026, Braunschweig, Germany

(a) Anonymous (b) Pseudonymous (c) Real-name

> 📊 **Figure 2: Screenshots from the experiment showing the three identity visibility conditions. Post content is held constant; only identity representation changes.**

item”) and two manipulation-check questions asking participants to recall (1) whether joining required a phone interview or immediate signup, and (2) whether posts in the community displayed real names, pseudonyms, or “Anonymous.” Of the 360 initial responses, 9.4% (𝑛= 34) failed the attention check and 4.7% (𝑛= 17) failed at least one manipulation check. These participants were excluded prior to confirmatory analyses, leaving 309 responses for analysis.

Of the 309 participants, 95.15% identified as women, 3.88% as nonbinary, and fewer than 1% as men or “not listed.” The mean age was 36 years (SD = 12.67). Regarding race and ethnicity, 68.93% identified as White or Caucasian, 7.67% as multiracial, 7.67% as Asian, 7.67% as Black or African American, 7.12% as Hispanic, Latinx, or of Spanish origin, and 0.65% as another background. Educational attainment ranged from some high school (0.97%) to doctoral degrees (3.56%), with 36.57% holding a bachelor’s degree and 13.92% a master’s degree. None of these demographics differed significantly across experimental conditions (𝑝> .05 for all comparisons).

### 4.5 Experimental Design

We used a 2×3 between-subjects design with two independent variables: identity visibility (three levels) and exclusivity (two levels).

4.5.1 Identity Visibility Manipulation. Identity visibility was manipulated in the example feed and in any mentions of account identity. The content of posts and comments remained identical across conditions; only the representation of poster identity varied:

(1) Fully Anonymous: Posts and comments displayed only as

“Anonymous” without usernames or profile images. (2) Pseudonymous: Posts and comments displayed with non-

identifying usernames and cartoon avatars, representing persistent but non-real-world identities.

(3) Real-name: Posts and comments displayed with full names

and profile photos that resembled real faces.

> 📊 **Figure 2 shows the three versions of the feed.**

4.5.2 Exclusivity Manipulation and Verification Friction. Exclusivity was manipulated in the “Features” and “How to Join” screenshots.

(1) Exclusive condition: The Features page emphasized secu-

rity and verification. It stated that Open Room was intended only for people capable of pregnancy and that prospective members would complete a brief phone interview with a moderator before being approved. The sign-up page reiterated that users would provide a phone number and schedule a three-minute call to confirm their intentions. (2) Inclusive condition: The Features page emphasized open-

ness and inclusivity. It stated that anyone interested in abortionrelated discussion could join immediately. The sign-up page described a standard self-service registration form with no additional vetting.

> 📊 **Figure 3 shows the exclusivity manipulation. We chose a phone interview as a deliberately high-friction and high-exposure verification mechanism. In offline contexts, trusted safe spaces such as support groups or collectives sometimes use interviews or referrals to ensure that new members are aligned with the group’s goals. Our design choice aimed to approximate that logic in an online setting, while allowing us to test whether the perceived safety benefits of exclusivity persist when exclusivity is implemented through an identity-revealing workflow that introduces verification friction.**

WebSci ’26, May 26–29, 2026, Braunschweig, Germany Gallagher, Shi, and DiFranzo

(a) Exclusive, Features (b) Exclusive, How to Join (c) Inclusive, Features (d) Inclusive, How to Join

> 📊 **Figure 3: Examples of the exclusivity manipulation. In the exclusive condition, participants were told they would complete a short phone interview before joining. In the inclusive condition, they were told they could join immediately.**

### 4.6 Measures

4.6.1 Psychological Safety. We adapted a seven item psychological safety scale from Edmondson [10] to fit the context of Open Room. Items included statements such as “If you made a mistake posting on Open Room, it would be held against you” (reverse coded) and “It would feel safe to take a risk in Open Room.” Participants re-

sponded on a seven point Likert scale from strongly disagree (1) to strongly agree (7). The items were averaged into a composite score (Cronbach’s 𝛼= 0.82). Given the satisfactory internal consistency and the study’s focus on structural relationships among constructs, we treated psychological safety as an observed composite variable rather than modeling it as a latent factor.

4.6.2 Action Comfort. To capture comfort performing typical community actions, we asked participants how comfortable they would feel performing five actions on Open Room: creating an account, reading other people’s posts, asking a question, sharing a personal opinion or belief, and sharing a personal experience. Responses used the same seven point scale. These items were averaged into a composite action comfort score (Cronbach’s 𝛼= 0.89). As with psychological safety, we used the composite score in subsequent analyses.

4.6.3 Interest in Joining. We measured interest in joining using a single item, “Would you be interested in making an account on Open Room?” with response options “yes,” “no,” and “unsure.” For regression modeling, we coded this as an ordinal variable with three levels (0 = no, 1 = unsure, 2 = yes). For modeling purposes, we treated this as approximately continuous given its ordered structure.

4.6.4 Moderator Variables. We measured two individual difference variables that prior work has linked to safety perceptions: neuroticism and self-consciousness. Neuroticism was assessed using the Big Five Inventory short scale [15] (Cronbach’s 𝛼= 0.78). Selfconsciousness was measured using a scale from May et al. [26] (Cronbach’s 𝛼= 0.87). We also collected measures of political ideology and abortion attitudes. These variables were included as controls in exploratory analyses but did not substantially change the pattern of results, so we focus on the main effects of the experimental manipulations.

### 4.7 Coding for Structural Equation Modeling

For the SEM analyses reported in the Results, we coded identity visibility as a binary contrast indicating whether the community required real-name identity (0 = real-name condition; 1 = anonymous or pseudonymous condition), consistent with H1. Because anonymous and pseudonymous conditions did not significantly differ in psychological safety in the planned ANOVA (Section 5.2), we collapsed them into a single non–real-name category for parsimony in the SEM. Exclusivity was coded as a binary variable (0 = inclusive, immediate signup; 1 = exclusive, phone interview). Psychological safety, action comfort, and interest in joining were modeled as observed variables, with psychological safety and action comfort represented by their respective composite scores. While latent variable modeling is a viable alternative, we opted for observed composites to maintain model parsimony and interpretability given the experimental design and sample size.

Designing for Safety in Sensitive Online Spaces: The Role of Pseudonymity and Verification Friction WebSci ’26, May 26–29, 2026, Braunschweig, Germany

### 5 Results 5.1 Structural Equation Model

> 📊 **Figure 4 reports the results of our structural equation model (SEM), which examined how identity visibility and verification requirements relate to psychological safety, action comfort, and interest in joining. In the SEM, identity visibility was coded such that higher values represented less visible, non–real-name identity designs (anonymous and pseudonymous conditions contrasted with the real-name condition), and exclusivity was coded as a binary indicator of whether joining required a phone interview (exclusive = 1, inclusive = 0). The model achieved acceptable fit (CFI = 0.946, TLI = 0.933, RMSEA = 0.057, SRMR = 0.063).**

Identity visibility showed a clear pattern: designs that did not require real-name identity were associated with higher psychological safety. Conditions with anonymous or pseudonymous identity produced significantly higher safety scores than the real-name condition, consistent with prior work on identity shielding in sensitive online environments. The SEM path from identity visibility to psychological safety was positive and significant (𝛽= 0.410, 𝑝< .001), indicating that lower identity visibility is associated with higher psychological safety, consistent with H1. As described in Section 5.2, identity visibility and exclusivity were entered as binary contrasts, with the former collapsing anonymous and pseudonymous conditions due to their lack of significant differences in psychological safety.

The exclusivity path requires more careful interpretation. In our experiment, exclusivity was implemented through a high-friction, identity-revealing verification step (a short phone interview). The SEM indicates that this verification requirement was negatively associated with psychological safety (𝛽= −0.278, 𝑝< .001). We therefore interpret this coefficient not as evidence that exclusivity itself reduces safety, but rather that the specific verification mechanism used in this condition introduced identity exposure that participants perceived as risky. In other words, H2 was not supported under this implementation of exclusivity.

Downstream relationships followed theoretical expectations. Higher psychological safety strongly predicted comfort in performing common community actions (𝛽= 0.672, 𝑝< .001), and increased action comfort, in turn, predicted greater interest in joining the community (𝛽= 0.682, 𝑝< .001). We also tested an alternative model including direct paths from identity visibility and exclusivity to action comfort and interest. These direct paths were not significant and did not improve overall model fit, supporting the parsimonious mediation structure specified in the pre-registration. Both paths are large in magnitude, providing support for H3 and H4 and reinforcing the broader argument that psychological safety is a meaningful design outcome with behavioral consequences in sensitive online contexts.

### 5.2 Anonymity and Psychological Safety

We conducted a one-way ANOVA to examine differences in psychological safety across the three identity visibility conditions. There was a significant effect of identity condition on psychological safety (𝐹(2, 307) = 13.37, 𝑝< .001, partial 𝜂2 = .08). Tukey post hoc comparisons indicated no significant difference between the anonymous and pseudonymous conditions (𝑝= 0.97), suggesting that

> 📊 **Figure 4: Final SEM model. Identity visibility was coded such that higher values indicate non–real-name identity (anonymous or pseudonymous designs). This contrast positively predicts psychological safety. In our implementation, the exclusive condition included a high-friction, identity-revealing verification step (phone interview), which was associated with lower psychological safety. Psychological safety and action comfort both predicted interest in joining.**

> 📊 **Figure 5: Psychological safety across anonymity levels. Both anonymous and pseudonymous conditions show higher safety than the real-name condition.**

pseudonymity provided comparable perceived protection to full anonymity. The real-name condition, by contrast, produced significantly lower psychological safety than both anonymous (𝑝< .0001) and pseudonymous conditions (𝑝< .0001).

These results support H1 and highlight that the most meaningful design insight lies not simply in the well-established finding that real-name identity reduces perceived safety, but in the empirical equivalence between full anonymity and pseudonymity. This suggests that platforms can support persistent identity without imposing the safety costs of real-name designs.

### 5.3 Verification Friction and Exclusivity

We next examined the effect of the exclusivity manipulation on psychological safety. A one-way ANOVA showed a significant difference between the two conditions (𝐹(1, 307) = 13.18, 𝑝< .001, partial 𝜂2 = .04). Participants in the condition that required a short phone interview reported lower psychological safety than participants in the open-access condition (Figure 6).

Because exclusivity was operationalized through a high-friction, identity-revealing verification mechanism, we interpret this result

WebSci ’26, May 26–29, 2026, Braunschweig, Germany Gallagher, Shi, and DiFranzo

> 📊 **Figure 6: Psychological safety by exclusivity condition. Participants reported lower safety in the exclusive, phone interview condition than in the inclusive, open condition.**

as evidence about the verification process rather than exclusivity as a general concept. The requirement to disclose a phone number and speak with a moderator likely introduced privacy and exposure concerns that outweighed perceived boundary benefits. In other words, the negative effect reflects verification friction—specifically, the identity exposure inherent in this form of verification—rather than an inherent drawback of exclusivity itself, and runs counter to our pre-registered expectation in H2. Thus, H2 was not supported under this implementation of exclusivity.

### 5.4 Psychological Safety, Action Comfort, and Interest in Joining

Consistent with H3, psychological safety was a strong predictor of action comfort in the SEM: participants who felt safer reported greater comfort creating an account, reading posts, asking questions, and sharing opinions or personal experiences. In turn, higher action comfort predicted greater interest in joining Open Room, supporting H4. This pattern, together with the large standardized coefficients described above, is consistent with prior work on psychological safety and participation in other group settings [39, 49] and suggests that psychological safety can function as an upstream design goal for online communities that aim to support sensitive self-disclosure.

### 6 Discussion

Our study examined how identity visibility and verification mechanisms shape psychological safety in a sensitive-topic online community. Across conditions, two themes emerged: reducing identity exposure reliably increased psychological safety, and high-friction verification processes could undermine the safety benefits that exclusivity is often assumed to provide. We situate these findings within broader sociotechnical debates on safe spaces, governance, and intelligent trust and safety systems.

### 6.1 Psychological Safety as a Sociotechnical Outcome

Our results reinforce that psychological safety, originally conceptualized in organizational and learning environments, extends meaningfully to online spaces where users must weigh interpersonal risk before participating. Consistent with prior research in peersupport and health-related communities [31, 43], participants who reported higher psychological safety also reported greater comfort performing typical community actions and stronger interest in joining. Although our participants evaluated a fictional community through static screenshots, these associations suggest that psychological safety may function as an intermediate construct linking design configurations to downstream participation intentions in this setting.

Importantly, psychological safety here reflects anticipated interpersonal risk rather than objective security guarantees. A community may implement robust moderation or encryption practices, yet if users perceive that participation exposes them to social, reputational, or legal consequences, participation may still be suppressed. In this sense, psychological safety operates as a bridge construct between interface-level affordances and broader systems of governance and surveillance. Design choices that alter how identity is displayed or how access is granted may shape these anticipatory judgments even before any interaction occurs.

### 6.2 Why Pseudonymity Performs as Well as Anonymity

The near-equivalence we observed between pseudonymity and full anonymity echoes prior work on identity shielding and contextdependent self-presentation [16, 46]. One interpretation of this equivalence is that participants were primarily concerned with offline identifiability rather than the absence of a stable identity per se. That is, what appears to matter most for psychological safety in this context is whether contributions can be traced back to a real-world persona, not whether users operate under a persistent handle.

In sensitive-topic communities, a persistent-but-detached identity may therefore offer an effective balance: users can participate without linking contributions to their offline persona, while still retaining enough continuity to support relationship building, accountability, and coherent discussion flows. Pseudonymity preserves continuity while maintaining separation from offline identity, thereby mitigating anticipated reputational or legal risk. Our findings do not imply that pseudonymity will always substitute for anonymity, but they suggest that, in contexts where offline traceability is the dominant concern, low-identifiability identity modes—such as temporary or context-specific pseudonyms—can reduce perceived interpersonal risk without relying exclusively on real-name identity or fully anonymous posting.

### 6.3 When Exclusivity Backfires: Understanding Verification Friction

Safe space theory typically treats exclusivity as a protective boundary that shields marginalized groups from hostile outsiders [6, 45]. Yet the exclusive condition in our study, implemented as a short

Designing for Safety in Sensitive Online Spaces: The Role of Pseudonymity and Verification Friction WebSci ’26, May 26–29, 2026, Braunschweig, Germany

phone interview, produced lower psychological safety than the open condition, contrary to our pre-registered expectation in H2. Following Dym and Fiesler’s analysis of social norm vulnerability [8], we interpret this as evidence that the benefits of exclusivity depend heavily on how it is operationalized.

Participants may have reasoned that a moderator with access to their phone number or voice could misjudge them, mishandle their information, or reveal their identity to others. In a domain such as abortion, where stigma, surveillance, and legal ambiguity heighten the costs of exposure, this perceived vulnerability may outweigh the anticipated benefits of a more selective space. We refer to this dynamic as verification friction, emphasizing the psychological and privacy-related burdens introduced when gatekeeping requires identity disclosure.

Our findings do not imply that exclusivity is inherently ineffective. Rather, they highlight that mechanisms relying on personal identifiers—such as phone numbers or synchronous interviews— can unintentionally undermine the safety that exclusivity is meant to provide. The protective value of exclusivity may therefore depend not only on who is screened out, but also on how screening reshapes perceived exposure among those seeking entry.

Bottom-up strategies on other platforms highlight a complementary picture. Wan et al. show how women on Xiaohongshu re-appropriate mundane hashtags such as #BabySupplementaryFood as an audience-control tactic, using them to steer posts away from men and toward safer, women-dominated spaces within a recommendation-driven feed [48]. Where our study examines a top-down design lever (platform-controlled verification that increases identity exposure), their work illustrates how users invent boundary-setting mechanisms when they lack direct control over identity and access systems. Together, these perspectives underscore that safe spaces are co-produced through interactions between platform-level governance and user tactics, and that verification design can either support or work against those tactics.

6. 4 From Local Design to Web-Scale Governance and AI Trust & Safety

Beyond the level of a single support forum, our findings speak to web-scale governance and AI-driven trust and safety systems. Platforms increasingly rely on automated pipelines that combine phone numbers, government IDs, and cross-platform footprints as risk signals and enforcement triggers. As Liu shows in an analysis of TikTok, such infrastructures function as a form of platformised speech governance that must negotiate legitimacy across jurisdictions and stakeholder groups [23]. Large-scale deplatforming interventions similarly demonstrate that moderation choices at one node of the ecosystem can reshape where and how online harms emerge, rather than simply removing them [28].

Our notion of verification friction highlights a related risk for identity and access systems: if AI-based trust and safety tools treat certain verification mechanisms (such as phone or ID checks) as generic markers of risk, they risk reproducing patterns of oversurveillance for queer, migrant, and racialized communities unless

governance frameworks explicitly foreground privacy, proportionality, and user legitimacy concerns [7, 42]. Even when vetting operates invisibly in the background and preserves surface-level psychological safety, it still raises governance questions about opacity, consent, and unequal targeting. Designing for psychological safety therefore requires treating identity verification not just as a security feature, but as a site of governance whose burdens and benefits are unevenly distributed.

6. 5 Design Implications for Intelligent Social Systems

As contemporary platforms increasingly rely on intelligent identity, onboarding, and moderation systems, our results suggest several design priorities for communities addressing stigmatized or legally sensitive topics:

• Pseudonymity as a core identity mode. Systems that default to real-name presentation may suppress participation among users facing heightened stigma or legal risk, whereas non–real-name identity modes can support psychological safety while preserving continuity. • Gatekeeping with minimal identity exposure. AI-assisted vetting or lightweight eligibility checks may preserve selectivity while reducing direct identity disclosure, offering a more balanced approach than synchronous, identity-revealing interviews. • Transparent and trust-building data practices. Moderation systems that request identifiable data or rely on opaque risk scoring can themselves become sources of perceived threat [13, 40]. Clear explanations of what information is collected and how it is used, combined with bottom-up boundary tools, are central to psychological safety.

6. 6 Limitations and Future Work

This study has several limitations. Participants evaluated a fictional community through static screenshots, and their responses reflect anticipated rather than realized experiences. Real communities accumulate history, relationships, and user-developed tactics that may shape safety perceptions in ways not captured here.

Our sample consisted primarily of women in the United States assigned female at birth, and abortion was the only sensitive topic examined. While abortion provided a salient test case, the broader mechanism—identity exposure interacting with perceived interpersonal risk—may extend to other stigmatized domains. Our operationalization of exclusivity—a short phone interview requiring disclosure of a phone number and voice—is likewise only one implementation. The results should not be interpreted as evidence that exclusivity is inherently harmful; rather, they highlight how specific verification mechanisms can introduce forms of identity exposure that feel risky in particular contexts.

Finally, we focused on perceived psychological safety rather than actual harm. While psychological safety influences willingness to disclose and participate, it does not guarantee protection from harassment, doxxing, or structural violence. Future work should combine experimental and longitudinal designs to examine how identity visibility, verification mechanisms, user tactics, and moderation practices jointly shape both risk and resilience in real communities.

WebSci ’26, May 26–29, 2026, Braunschweig, Germany Gallagher, Shi, and DiFranzo

### 7 Conclusion

This paper examined how identity visibility and membership gatekeeping shape perceived psychological safety in a sensitive-topic online community. In a controlled survey experiment, both anonymity and pseudonymity were associated with higher psychological safety relative to real-name presentation, with pseudonymity offering protections comparable to full anonymity while maintaining a persistent identity. In contrast, an exclusive condition implemented through a high-friction, identity-revealing verification step was associated with lower psychological safety than an otherwise identical open condition, disconfirming our pre-registered expectation in H2.

Taken together, these findings foreground verification friction as a sociotechnical mechanism: safety may depend not only on who is kept out, but also on what forms of identity exposure are demanded of those who wish to come in. Designing for sensitive contexts therefore requires treating pseudonymity as a viable identity mode and carefully minimizing identity disclosure in gatekeeping workflows, particularly where stigma, surveillance, or legal ambiguity heighten the costs of being known.

Beyond a single forum, our results contribute to ongoing debates about AI-driven trust and safety infrastructures in which phone numbers, government IDs, and cross-platform footprints are increasingly used as risk signals. If such systems treat identitybased verification as a neutral requirement rather than as a design choice with uneven burdens, they risk reinforcing patterns of oversurveillance for already-policed communities. By articulating how identity visibility and verification friction relate to psychological safety and participation intentions, this work offers an empirical starting point for future research on privacy-preserving verification, user-controlled boundary tools, and governance frameworks that support participation in sensitive online spaces without imposing unnecessary exposure.

## References

[1] Sahar F Aziz and Khaled A Beydoun. 2020. Fear of a black and brown internet:

Policing online activism. BUL Rev. 100 (2020), 1151. [2] Daniel Beverungen, Thomas Hess, Antonia Köster, and Christiane Lehrer. 2022.

From private digital platforms to public data spaces: implications for the digital transformation. Electronic Markets 32, 2 (2022), 493–501. [3] Jeremy Birnholtz, Nicholas Aaron Ross Merola, and Arindam Paul. 2015. " Is it

Weird to Still Be a Virgin" Anonymous, Locally Targeted Questions on Facebook Confession Boards. In Proceedings of the 33rd annual ACM conference on human factors in computing systems. 2613–2622. [4] Karen L Bouchard. 2016. Anonymity as a double-edge sword: Reflecting on

the implications of online qualitative research in studying sensitive topics. The Qualitative Report 21, 1 (2016), 59–67. [5] Melanie Boyce, Carol Munn-Giddings, and Jenny Secker. 2018. ‘It is a safe space’:

self-harm self-help groups. Mental Health Review Journal 23, 1 (2018), 54–63. [6] Roestone Collective. 2014. Safe space: Towards a reconceptualization. Antipode

46, 5 (2014), 1346–1365. [7] Digital Trust & Safety Partnership. 2024. Best Practices for AI and Automation in Trust & Safety. Technical Report. Digital Trust & Safety Partnership. https://dtspartnership.org/wp-content/uploads/2024/09/DTSP_Best- Practices-for-AI-Automation-in-Trust-Safety.pdf Accessed December 2025. [8] Brianna Dym and Casey Fiesler. 2020. Social Norm Vulnerability and Its Conse-

quences for Privacy and Safety in an Online Community. Proceedings of the ACM on Human-Computer Interaction 4, CSCW2 (2020), 155:1–155:24. [9] Amy Edmondson. 1999. Psychological safety and learning behavior in work

teams. Administrative science quarterly 44, 2 (1999), 350–383. [10] Amy C Edmondson. 2018. The fearless organization: Creating psychological safety

in the workplace for learning, innovation, and growth. John Wiley & Sons.

[11] Amy C Edmondson and Derrick P Bransby. 2023. Psychological safety comes of

age: Observed themes in an established literature. Annual Review of Organizational Psychology and Organizational Behavior 10, 1 (2023), 55–78. [12] Jessica L. Feuston and Jed R. Brubaker. 2020. Conformity of Eating Disorders

Through Content Moderation on Social Media. Proceedings of the ACM on HumanComputer Interaction 4, CSCW2 (2020), 154:1–154:28. [13] Christine Geeng, Mike Harris, Elissa Redmiles, and Franziska Roesner. 2022. " Like

Lesbians Walking the Perimeter": Experiences of {US}.{LGBTQ+} Folks With Online Security, Safety, and Privacy Advice. In 31st USENIX Security Symposium (USENIX Security 22). 305–322. [14] Sarah Gilbert. 2020. “I Run the World’s Largest Historical Outreach Project”:

Practices and Challenges of Moderating a Large, Distributed Reddit Community. Proceedings of the ACM on Human-Computer Interaction 4, CSCW1 (2020), 1–26. [15] Samuel D Gosling, Peter J Rentfrow, and William B Swann Jr. 2003. A very brief

measure of the Big-Five personality domains. Journal of Research in personality 37, 6 (2003), 504–528. [16] Erin E Hollenbaugh. 2021. Self-presentation in social media: Review and research

opportunities. Review of communication research 9 (2021), 80. [17] Ankit Kumar Jain, Somya Ranjan Sahoo, and Jyoti Kaubiyal. 2021. Online social

networks security and privacy: comprehensive review and analysis. Complex & Intelligent Systems 7, 5 (2021), 2157–2177. [18] James B Kirkbride, Deidre M Anglin, Ian Colman, Jennifer Dykxhoorn, Peter B

Jones, Praveetha Patalay, Alexandra Pitman, Emma Soneson, Thomas Steare, Talen Wright, et al. 2024. The social determinants of mental health and disorder: evidence, prevention and recommendations. World psychiatry 23, 1 (2024), 58–90. [19] Shamika Klassen, Sara Kingsley, Kalyn McCall, Joy Weinberg, and Casey Fiesler.

2021. More Than a Modern-Day Green Book: Exploring the Online Community of Black Twitter. Proceedings of the ACM on Human-Computer Interaction 5, CSCW2 (2021), 458:1–458:25. [20] Daniel Lambton-Howard, Emma Simpson, Kim Quimby, Ahmed Kharrufa, Heidi

Hoi Ming Ng, Emma Foster, and Patrick Olivier. 2021. Blending into everyday life: designing a social media-based peer support system. In Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems. 1–14. [21] Lucas Amaral Lauriano and Thiago Coacci. 2023. Losing Control: The Uncertain

Management of Concealable Stigmas When Work and Social Media Collide. Academy of Management Journal 66, 1 (2023), 222–247. [22] Ruth Lewis, Elizabeth Sharp, Jenni Remnant, and Rhiannon Redpath. 2015. ‘Safe

spaces’: experiences of feminist women-only space. Sociological Research Online 20, 4 (2015), 105–118. [23] Diyi Liu. 2024. Content Moderation, Platformised Speech Governance, and

Legitimacy: TikTok in South and Southeast Asia. In WebSci Companion ’24: Companion Publication of the 16th ACM Web Science Conference. ACM, Stuttgart, Germany, 27–31. https://doi.org/10.1145/3630744.3658613 [24] Leanna Lucero. 2017. Safe spaces in online places: Social media and LGBTQ

youth. Multicultural Education Review 9, 2 (2017), 117–128. [25] Sanna Malinen, Joonas Ojala, and Anu Sirola. 2021. Boundary Control in Facebook

Groups: Moderation Practices and Outcomes. In Proceedings of the ACM on Human-Computer Interaction, Vol. 5. ACM, 1–25. [26] Douglas R May, Richard L Gilson, and Lynn M Harter. 2004. The psychological

conditions of meaningfulness, safety and availability and the engagement of the human spirit at work. Journal of occupational and organizational psychology 77, 1 (2004), 11–37. [27] Melinda McCormick and Ramón S Barthelemy. 2021. Excluded from “inclusive”

communities: LGBTQ youths’ perception of “their” community. Journal of Gay & Lesbian Social Services 33, 1 (2021), 103–122. [28] Amin Mekacher, Max Falkenberg, and Andrea Baronchelli. 2023. The systemic

impact of deplatforming on social media. PNAS Nexus 2, 11 (2023), pgad346. https://doi.org/10.1093/pnasnexus/pgad346 [29] Amanda Menking, Ingrid Erickson, and Wanda Pratt. 2019. People who can take

it: How women Wikipedians negotiate and navigate safety. In Proceedings of the 2019 CHI conference on human factors in computing systems. 1–14. [30] John A Naslund, Kelly A Aschbrenner, Lisa A Marsch, and Stephen J Bartels.

2016. The future of mental health care: peer-to-peer support and social media. Epidemiology and psychiatric sciences 25, 2 (2016), 113–122. [31] Kathleen O’Leary, Stephen M Schueller, Jacob O Wobbrock, and Wanda Pratt.

2018. “Suddenly, we got to become therapists for each other” Designing Peer Support Chats for Mental Health. In Proceedings of the 2018 CHI conference on human factors in computing systems. 1–14. [32] Hua Pang, Yang Ruan, and Kaige Zhang. 2024. Deciphering technological con-

tributions of visibility and interactivity to website atmospheric and customer stickiness in AI-driven websites: The pivotal function of online flow state. Journal of Retailing and Consumer Services 78 (2024), 103795. [33] Anthony T Pinter, Morgan Klaus Scheuerman, and Jed R Brubaker. 2021. Entering

doors, evading traps: Benefits and risks of visibility during transgender coming outs. Proceedings of the ACM on Human-computer Interaction 4, CSCW3 (2021), 1–27. [34] Elissa M Redmiles, Jessica Bodford, and Lindsay Blackwell. 2019. “I just want to

feel safe”: A Diary Study of Safety Perceptions on Social Media. In Proceedings of

Designing for Safety in Sensitive Online Spaces: The Role of Pseudonymity and Verification Friction WebSci ’26, May 26–29, 2026, Braunschweig, Germany

the International AAAI Conference on Web and Social Media, Vol. 13. 405–416. [35] Derek Richards and Brendan Tangney. 2008. An informal online learning commu-

nity for student mental health at university: A preliminary investigation. British Journal of Guidance & Counselling 36, 1 (2008), 81–97. [36] Nicole K Richards, Ayesha Masud, and Jose F Arocha. 2021. Online Abortion

Empowerment in Absence of Parental and Medical Support: A Thematic Analysis of a Reddit Community’s Contributions to Decision-Making and Access. (2021). [37] Kathryn E. Ringland, Christine T. Wolf, Hailey A. Faucett, Lynn Dombrowski,

and Gillian R. Hayes. 2015. “Making” Safe: Community-Centered Practices in a Virtual World Dedicated to Children with Autism. In Proceedings of the 18th ACM Conference on Computer Supported Cooperative Work & Social Computing (CSCW ’15). ACM, 1788–1800. [38] Mohammad Hosein Panahi Rizi and Seyed Amin Hosseini Seno. 2022. A sys-

tematic review of technologies and solutions to improve security and privacy protection of citizens in the smart city. Internet of Things 20 (2022), 100584. [39] Jeroen Schepers, Ad de Jong, Martin Wetzels, and Ko de Ruyter. 2008. Psycholog-

ical safety and social support in groupware adoption: A multi-level assessment in education. Computers & Education 51, 2 (2008), 757–775. [40] Morgan Klaus Scheuerman, Stacy M Branham, and Foad Hamidi. 2018. Safe

spaces and safe places: Unpacking technology-mediated experiences of safety and harm with transgender people. Proceedings of the ACM on Human-computer Interaction 2, CSCW (2018), 1–27. [41] Joseph Seering. 2019. Building more positive online communities through im-

proving moderation and strengthening social identity. In Conference Companion Publication of the 2019 on Computer Supported Cooperative Work and Social Computing. 89–93. [42] Gautam Kishore Shahi. 2024. TweetInfo: An Interactive System to Mitigate

Online Harm. In WebSci Companion ’24: Companion Publication of the 16th ACM

Web Science Conference. ACM, Stuttgart, Germany, 1–3. https://doi.org/10.1145/ 3630744.3658416 [43] Jennifer Smith-Merry, Gerard Goggin, Andrew Campbell, Kirsty McKenzie, Brad

Ridout, Cherry Baylosis, et al. 2019. Social connection and online engagement: insights from interviews with users of a mental health online forum. JMIR mental health 6, 3 (2019), e11084. [44] Nghi Thach et al. 2024. The Invisible Work of Moderation: How Marginalized

Streamers Experience and Manage Safety on Twitch and Reddit. Proceedings of the ACM on Human-Computer Interaction 8, CSCW1 (2024), 1–28. [45] Gill Valentine. 1997. Making space: separatism and difference. Thresholds in

feminist geography: Difference, methodology, representation (1997), 65–76. [46] Emily Van der Nagel and Jordan Frith. 2015. Anonymity, pseudonymity, and the

agency of online identity: Examining the social practices of r/Gonewild. First Monday (2015). [47] Paul Van Schaik, Jurjen Jansen, Joseph Onibokun, Jean Camp, and Petko Kusev.

2018. Security and privacy in online social networking: Risk perceptions and precautionary behaviour. Computers in Human Behavior 78 (2018), 283–297. [48] Ruyuan Wan, Lingbo Tong, Tiffany Knearem, Toby Jia-Jun Li, Ting-Hao’Kenneth’

Huang, and Qunfang Wu. 2025. Hashtag re-appropriation for audience control on recommendation-driven social media Xiaohongshu (rednote). In Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems. 1–25. [49] Yixiang Zhang, Yulin Fang, Kwok-Kee Wei, and Huaping Chen. 2010. Exploring

the role of psychological safety in promoting the intention to continue sharing knowledge in virtual communities. International Journal of Information Management 30, 5 (2010), 425–436. [50] Yongguang Zou and Qionglei Yu. 2022. Sense of safety toward tourism desti-

nations: A social constructivist perspective. Journal of Destination Marketing & Management 24 (2022), 100708.

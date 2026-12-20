# ACCTG 6910: Contemporary Issues in Accounting Research (Spring 2027)

[Registrar link](https://class-schedule.app.utah.edu/main/1274/sections.html?subj=ACCTG&catno=6910)

**Theme:** AI and LLMs in accounting and finance research
**Schedule:** Wednesdays, 6:00–9:00 PM (14 regular class meetings + Finals Week; Spring Break Mar 10, Reading Day Apr 28)
**Enrollment:** 17 students (6 teams: five teams of 3, one team of 2)
**Format:** Weekly paper presentations and discussions.
**Grading:** Participation & weekly prep **45%** *(25% written pre-class prep/role memos, 20% in-class discussion)*, team presentations **30%**, and a two-track individual final project **25%**. *(Synced to `ACCTG6910Syllabus_Draft.docx` on Dec 2.)*

This README holds the finalized weekly schedule with Spring 2027 dates, the course's storyline, teaching tips for a 17-student evening MACC seminar, and the status of the paper PDFs.

**Student-facing course site:** [`docs/`](docs/index.md) holds a plain Jekyll page for GitHub Pages: a schedule table that links to a 3-hour plan for each week, with role prompts for Weeks 4–12. To turn it on, go to repo **Settings → Pages → Deploy from a branch → `main` / `/docs`**. No build workflow is needed. Edit `docs/index.md` directly.

---

## 1. The storyline

The semester asks one question again and again: **who gains from AI, by how much, and how do we know?** The literature splits on this question, and that tension carries the course:

- **Some studies find large individual gains, often concentrated among weaker performers.** These include experiments with customer-support agents and writing tasks (Brynjolfsson et al.; Noy & Zhang) and GPT-4 passing professional accounting exams (Eulerich et al.).
- **Others find small, null, negative, or homogenizing effects.** These include Danish administrative data showing no earnings effect (Humlum & Vestergaard), experienced developers who were 19% *slower* with AI (METR), declining junior hiring in exposed occupations (Brynjolfsson et al., *Canaries*), falling freelancer demand (Hui et al.), modest macro estimates (Acemoglu), and **collective homogenization**—individual quality improves while group diversity collapses (Doshi & Hauser).
- **In capital markets, sophisticated users tend to gain more** (Seeking Alpha, retail trading, analysts), while shared models raise new risks of correlated errors and corporate AI washing.
- **Two frameworks anchor and organize the semester:**
  1. **Cao, Chen, Ma & Srinivasan (2026, *JAR*)** organize capital-market AI around **information production, dissemination, and processing**, arguing that **verification costs** are the binding constraint.
  2. **Liu & Subasi (Nov 2026 WP, `papers/Liu_Subasi_2026WP_GenAI_Estimize.pdf`)** reconcile who wins vs. loses by arguing that GenAI *substitutes* for institutional resources but *complements* domain expertise.

The course has three parts. They follow the order of a research paper (question, then design, then answer), and each part sets the **reading lens** for its weeks:

| Part | Weeks | Section focus | Reading lens | Topics |
|---|---|---|---|---|
| **I. The question** | 1–4 | Introduction & literature | What is the question, why now, what did we already know, what is new? | Why AI matters for accounting, how LLMs work, the accounting information framework, productivity and labor-market evidence (gains, slowdowns, nulls, homogenization) |
| **II. The design** | 5–9 | Methods: measurement & identification | What is measured? Where does variation in AI use come from? What else could produce this result? | ML/LLMs as measurement tools and their failure modes (Week 6 lab), audit (archival vs. experiment), AI washing measurement, investors (ChatGPT launch and outages as shocks) |
| **III. The answer** | 10–14 | Conclusions, implications & policy | Do the conclusions follow? Who should act differently: firms, auditors, regulators? | Two designs, one answer? (Week 10 bridge), tax enforcement policy, the accounting workforce, synthesis, pitches |

**Why this order works:**
- **The sequence teaches reading before critique.** Students first learn to state a paper's question and contribution (the skill most MACC students lack), then judge its evidence, then judge whether its claims should change practice.
- **The topic order did not need to change.** The existing weeks already fit: the labor and productivity literature comes first, the measurement-heavy weeks (5–8) and the identification-heavy Week 9 sit in the middle, and the policy-facing weeks (11–12) come last.
- **Week 10 is the bridge.** Liu & Subasi (outages) and Bertomeu et al. (Italy ban) ask a similar question with different designs. Week 10 closes Part II's identification matrix and opens Part III's question: *what do we conclude when designs agree or disagree?*
- **The final project milestones line up with the parts.** Milestone 1 (Week 6) is a question/motivation paragraph, written right after Part I. Milestone 2 (Week 10) covers data/identification, due as Part II closes. The final deliverable, due at the end of Part III, has to argue implications.
- **The roles stay the same, but their prompts change by part.** In Part I the Referee asks "is this question new?"; in Part II, "is this design credible?"; in Part III, "do the conclusions follow?" The other five roles shift the same way. The [course site](docs/index.md) gives one line per role per week.

Two recurring analytical threads tie the semester together:
- **Identification:** *"What is the treatment, and where does variation in AI use come from?"* Answers across the readings include the ChatGPT launch date, ChatGPT outages, Italy's ChatGPT ban, country-wide administrative data, payroll data (ADP), office-level AI hiring, platform logs, and field/lab RCTs.
- **Technological vintage:** *"Is this finding a limit of the model vintage (pre-GenAI ML vs. 2023–24 chatbots vs. 2025–27 reasoning/agentic AI), or a durable economic bottleneck (verification cost, liability, incentives, tacit knowledge)?"*

---

## 2. Weekly schedule (Spring 2027 — Wednesdays, 6:00–9:00 PM)

**University of Utah Spring 2027 calendar (verified):** Classes begin **Mon, Jan 11**; Spring Break is **Mar 6–14** (no class **Wed, Mar 10**); classes end **Tue, Apr 27**; **Reading Day** is **Wed, Apr 28** (no class); Final Exam Period is **Thu, Apr 29 – Wed, May 5**.
> **Calendar note:** Meeting on Wednesdays avoids both Monday holidays (MLK Day Jan 18 and Presidents' Day Feb 15), but **Reading Day (Apr 28)** means there are **14 regular Wednesday meetings** plus the **Finals Week slot (Wed, May 5)**. Below, Week 13 combines Synthesis + Draft Workshop (90 min each in the 3-hour block) and Week 14 holds the pitches. *Alternative:* keep Synthesis (Apr 14) and Draft Workshop (Apr 21) as separate 3-hour sessions and hold the 17 pitches during the scheduled Finals slot on **Wed, May 5 (6:00–9:00 PM)**.

**Key:** `*` marks a team-led paper (12 total across 6 teams). **[S]** = on the original draft syllabus. **[R]** = from the Estimize paper's references. **[N]** = added in the Dec 1–2 literature expansion. Optional readings are in *italics*. In weeks with multiple readings, everyone reads the `*` paper(s) closely and supporting papers at Keshav's "second pass" level (see §3).

| Wk | Date | Topic | Readings | Who leads |
|---|---|---|---|---|
| 1 | Jan 13 | **Kickoff: how to read an empirical paper; why AI matters for accounting now** | Keshav, "How to Read a Paper." **Eulerich, Sanatizadeh, Vakilzadeh & Wood (2024)**, *Is it All Hype? ChatGPT's Performance and Disruptive Potential in the Accounting and Auditing Industries*, RAST 29 [N] *(CPA/CMA/CIA/EA exams—immediate MACC hook)*. Graham & Tucker (2026), *The use of AI in academic research*, Accounting Horizons [R]. *Bick, Blandin & Deming (2026), Management Science* [R]. | Instructor |
| 2 | Jan 20 | **Overview of AI technologies & the accounting information framework** | **Cao, Chen, Ma & Srinivasan (2026)**, *Generative AI in Capital Markets: Information Production, Dissemination, and Processing*, JAR 64(3) [N]. Agrawal, Gans & Goldfarb (2019), *Prediction versus judgment* [R]. Eloundou, Manning, Mishkin & Rock (2024), *GPTs are GPTs*, Science [R]. Plus live LLM demo and primer. *Korinek (2023), JEL* [N]. | Instructor |
| 3 | Jan 27 | **GenAI and productivity: gains, slowdowns, and homogenization** | Brynjolfsson, Li & Raymond (2025), *GenAI at work*, QJE [R]. **Doshi & Hauser (2024)**, *Generative AI enhances individual creativity but reduces the collective diversity of novel content*, Science Advances 10(28) [N] *(9 pp.; introduces homogenization early)*. Becker, Rush, Barnes & Rein (2025), *Early-2025 AI on experienced open-source developer productivity*, METR / arXiv 2507.09089 [N] *(19% **slower**)*. *Noy & Zhang (2023), Science* [R]. *Dell'Acqua et al. (2026), Organization Science* [R]. *Otis et al. (2026), Management Science* [R]. | Instructor models a full discussion |
| 4 | Feb 3 | **GenAI and jobs: the labor-market evidence** | \*Humlum & Vestergaard (2026 rev.), *Still Waters, Rapid Currents: Early labor market transformation under GenAI*, NBER WP 33777 [N] *(Danish registers; rules out earnings/hours effects > 2%)*. Brynjolfsson, Chandar & Chen (Aug 2026), *Canaries in the Coal Mine?*, Stanford Digital Economy Lab WP [N] *(ADP payroll: ages 22–25 in exposed jobs ~19% below trend)*. *Hui, Reshef & Zhou (2024), Organization Science* [N]. *Acemoglu (2025), Economic Policy* [N]. | Team 1 *(1st)* |
| 5 | Feb 10 | **Machine learning as a research tool** | \*Bao, Ke, Li, Yu & Zhang (2020), *Detecting accounting fraud using machine learning*, JAR [N]. Chen, Cho, Dou & Lev (2022), *Predicting future earnings changes using machine learning and detailed financial data*, JAR [R] *(second pass)*. *Van Der Heijden (2022), BAR* [S]. | Team 2 *(1st)* |
| 6 | Feb 17 | **LLMs as a research tool, measurement error, and bias** *(hands-on lab)* | \*de Kok (2025), *ChatGPT for textual analysis?*, Management Science [S]. Ludwig, Mullainathan & Rambachan (2026), *LLMs: An applied econometric framework*, Annual Review of Economics [N] *(link LLM/AI-detector measurement error to Weeks 8–10)*. *Lopez-Lira, Tang & Zhu (2026), The memorization problem, WP* [N]. *He, Lv, Manela & Wu (2026), Chronologically consistent LLMs, JFE 185* [N]. **Cautionary case:** Kim, Muhn & Nikolaev, *Financial statement analysis with LLMs* (arXiv v3 withdrawal notice, Feb 2025: internal replication inconsistencies; lesson in verification hygiene). **Hands-on Lab (Parts A & C):** (1) classify 2019–21 vs. 2026 MD&A excerpts vs. dictionary + live look-ahead/memorization test; (2) neutral vs. outcome-directed prompt test on an ASC 350 goodwill-impairment scenario ("automated advocacy" bias). **Milestone 1: 1-paragraph final project idea due.** | Team 3 *(1st)*, plus lab |
| 7 | Feb 24 | **AI in the audit: labor, quality, and human–AI calibration** | \***Law & Shen (2025)**, *How Does Artificial Intelligence Shape Audit Firms?*, Management Science 71(5) [N] *(audit offices grow junior/mid-level headcount +4.3% and improve going-concern/ICFR accuracy—direct contrast to Week 4)*. \***Peecher, Pietsch, Stirnkorb & Yamoah (2026)**, *Coping With Changing Skill Requirements: Does Disaffirmation Versus Affirmation Affect Auditors' Reliance on AI-Supported Advice From Specialists?*, CAR 43(2) [N]. Fedyk, Hodson, Khimich & Fedyk (2022), RAST [S] *(second pass)*. *Commerford, Dennis, Joe & Ulla (2022), JAR* [S]. *Libby & Witz (2024), CAR 41(3)* [N]. | Teams 4 *(1st)* & 5 *(1st)* |
| 8 | Mar 3 | **Preparers: GenAI in financial reporting & AI washing** | \*Blankespoor, deHaan & Li (2026), *Generative AI in financial reporting*, JAR [S]. **Li (WP)**, *AI Washing* [N] *(second pass: "AI talk" in earnings calls vs. "AI walk" in employee resumes/patents; short-run hype vs. long-run discount)*. *Cao, Jiang, Yang & Zhang (2023), How to talk when a machine is listening, RFS* [N]. | Team 6 *(1st)* |
| — | Mar 10 | *Spring Break (Mar 6–14)* | *No class* | — |
| 9 | Mar 17 | **Investors and intermediaries** | \*Ecker, Li, Li & Wu (2026), JAR [S]. \*Bradshaw, Ma, Yost & Zou (2026), *Seeking Alpha*, JAR [S]. Blankespoor, Croom & Grant (2026), JAE [R] *(second pass)*. *Croom (2026), Illusions of ability, JAR* [R]. *Cao, Jiang, Wang & Yang (2024), Man + machine, JFE* [R]. *Cheng, Lin & Zhao (2025), ChatGPT outages, JAE* [R]. *Shanthikumar & Yoo (2026), JAR* [R]. | Teams 1 *(2nd)* & 2 *(2nd)* |
| 10 | Mar 24 | **Does GenAI level the playing field—or homogenize markets? Two ID strategies** | \*Liu & Subasi (2026 WP), *Estimize* (outages). \*Bertomeu, Lin, Liu & Ni (2025), *Italy's ChatGPT ban*, JAE [R]. Revisit Doshi & Hauser (2024) on forecast homogenization/herding (*optional: Hansen & Lee, FEDS WP*). **Milestone 2: half-page final project check-in due** (data/setting + identification or pilot evaluation design). | Teams 3 *(2nd)* & 4 *(2nd)* |
| 11 | Mar 31 | **Tax, ML, and AI in compliance & enforcement** | \*Guenther, Peterson, Searcy & Williams (2023), *Tax disclosures and ETR prediction using ML*, TAR 98(5) [S] *(moved from Week 5)*. **Aslett, Cantens, Chastel, Crown & Hamilton (Aug 2025)**, *Generative Artificial Intelligence for Compliance Risk Analysis: Applications in Tax and Customs Administration*, IMF Technical Notes & Manuals [N] *(second pass)*. *GAO (Mar 2026), Artificial Intelligence: IRS Actions Needed to Address Skills Gaps, Information Quality, and Strategic Management* [N] *(IRS 120+ AI use cases & Large Partnership Compliance audit-selection models)*. | Team 5 *(2nd)* |
| 12 | Apr 7 | **Firms and the accounting workforce** | \*Choi & Xie (2026), *Human + AI in accounting*, JAR [S] *(published JAR version, now saved in `papers/`)*. Berger, Cai, Qiu & Shen (2024), SSRN [S] *(second pass)*. *Babina, Fedyk, He & Hodson (2024), JFE* [N]. *Eisfeldt, Schubert & Zhang, NBER WP 31222* [N]. | Team 6 *(2nd)* |
| 13 | Apr 14 | **Synthesis & Final Project Workshop** | **Part 1 (90 min):** Build (a) the **identification matrix** and (b) the **findings scorecard** (gains/nulls/losses, **individual vs. collective effects**, and **model vintage**), testing Cao et al. (verification costs) and Liu & Subasi (substitutes vs. complements). **Part 2 (90 min):** Structured small-group peer review of 1-to-2-page Track A/B drafts circulated beforehand. | Instructor + Students |
| 14 | Apr 21 | **Final project pitches and wrap-up** *(last regular class)* | 17 × 5-minute pitches (~120 min with transitions & brief Q&A), followed by course wrap-up. *(See calendar note above if moving pitches to May 5.)* | Students |
| — | Apr 28 | *Reading Day* | *No class* | — |
| Finals | May 5 | **Final deliverable due** | Final 3-to-5-page Track A Research Proposal or Track B Applied Evaluation Memo due. *(No in-person exam unless pitches are shifted here.)* | Students |

### Team structure for 17 students

- **6 teams (five teams of 3, one team of 2)** is the right setup for 17 students. Teams of 2–3 prevent the free-riding that shows up in 4-person teams, and every team leads **exactly 2 papers**—one before Spring Break (Weeks 4–8) and one after Spring Break (Weeks 9–12), spaced 4–5 weeks apart:
  - **Team 1:** Wks 4 & 9 · **Team 2:** Wks 5 & 9 · **Team 3:** Wks 6 & 10
  - **Team 4:** Wks 7 & 10 · **Team 5:** Wks 7 & 11 · **Team 6:** Wks 8 & 12
- **Add/drop resilience:** Wait until after add/drop to lock teams. If enrollment drops to 16 → four 3s + two 2s; if 15 → five 3s (and make one `*` paper in Weeks 7 and 9 instructor-led). Consider assigning the 2-person team to **Team 6** (Weeks 8 & 12, both single-`*` weeks, using the published JAR version of Choi & Xie).
- **Role coverage:** When a 3-person team presents, the remaining **14 students** split cleanly across the 6 rotating roles (2–3 students per role each week).

### Revision log (Dec 1–2)

| Gap in earlier drafts | Fix |
|---|---|
| **Findings skewed toward "GenAI helps"; no labor data or failure modes.** *(Dec 1)* | Added METR (slowdown), Humlum & Vestergaard (null earnings), *Canaries* (junior hiring), Hui et al., Acemoglu, Ludwig et al., memorization/look-ahead papers, and the Kim et al. withdrawal case. |
| **MACC students waited until Weeks 5–7 to see accounting.** *(Dec 2)* | Added **Eulerich et al. (2024, *RAST*)** on GPT-4 passing the CPA exam to Week 1 and **Cao, Chen, Ma & Srinivasan (2026, *JAR*)** as the organizing framework in Week 2. |
| **Missing collective/equilibrium effects (homogenization & herding).** *(Dec 2)* | Added **Doshi & Hauser (2024, *Science Advances*)** early in Week 3 so students carry the individual-gains vs. collective-diversity lens through Weeks 8–10. |
| **Audit week had pre-GenAI papers + unverified SSRN links.** *(Dec 2)* | Replaced unverified SSRN links with **Law & Shen (2025, *Management Science*)** + **Peecher et al. (2026, *CAR*)**, with Commerford (2022) and Libby & Witz (2024) as optional curiosity readings. |
| **No Tax / Enforcement or AI Washing coverage.** *(Dec 2)* | Compressed capital markets to Weeks 9–10 to open **Week 11 (Tax, ML & AI Enforcement)**—moving Guenther et al. (2023) there alongside IMF (2025) & GAO (2026), elevating Bao et al. (2020) in Week 5—and added **Li's *AI Washing* WP** to Week 8. |
| **Team 6 only presented once; 10% proposal weight was too low; Reading Day collision.** *(Dec 2)* | Rebalanced all 6 teams to 2 presentations each; raised final project to **25%** with a **two-track option** and **Week 10 check-in**; mapped exact Spring 2027 Wednesday dates accounting for Reading Day (Apr 28). |

### Balance check (core readings, Weeks 1 to 12)

| Dimension | Mix |
|---|---|
| **Discipline** | Accounting ~60% (audit, financial reporting, capital markets, tax/enforcement, workforce), economics & labor ~25%, finance & management science ~15% |
| **Method** | Archival studies with natural experiments, lab and field RCTs, administrative and payroll data, office-level hiring, platform logs, ML/LLM measurement, policy/oversight reports, and frameworks |
| **Findings** | Gains (Eulerich, Brynjolfsson, Law & Shen, Bradshaw), gains mainly for the sophisticated (Ecker, Liu & Subasi, Croom), nulls (Humlum & Vestergaard), losses/homogenization/bias (METR, Doshi & Hauser, Hui, *Canaries*, Li *AI Washing*, Week 6 lab), and a replication withdrawal (Kim et al.) |
| **Publication status** | Mostly 2022–2026 top-journal articles, plus ~5 working papers and 2 public policy/oversight reports (IMF/GAO). Remind students that working-paper findings can change. |

### Other papers worth knowing (not scheduled)
- **Kimbrough, Liu & Subasi (2026 WP), *AI-powered analysts*** and **Xue, Zhang & Zhu (2025 WP), *GenAI for analysts*** — alternatives for Week 9/10.
- **Cho, Huang, Pacelli & Rennekamp (2026 WP)**, on GenAI and how investors process financial media — alternative for Week 9.
- **Hansen & Lee (FEDS WP)**, *Financial Stability Implications of Generative AI: Taming the Animal Spirits* — LLM herding experiment for Week 10.
- **Humlum & Vestergaard (2025), *The unequal adoption of ChatGPT*, PNAS** — who adopts AI; optional for Week 4 or 12.
- **Acemoglu, Autor, Hazell & Restrepo (2022), *AI and jobs: evidence from online vacancies*, JOLE** — pre-GenAI hiring evidence.
- **Dietvorst, Simmons & Massey (2015, 2018)** — foundational papers on *algorithm aversion* (background for Week 7).
- **Horton (2023), *Large language models as simulated economic agents* ("Homo silicus")** — LLMs as experimental subjects.
- **Theory and methods background:** Autor, Levy & Murnane (2003); Acemoglu & Restrepo (2018, 2022); Autor & Thompson (2025); Rambachan & Roth (2023).

**Sources verified Dec 1–2:**
- [Canaries (Aug 2026)](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf)
- [Humlum & Vestergaard, NBER w33777](https://www.nber.org/papers/w33777)
- [METR study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- [Doshi & Hauser (2024, Science Advances)](https://doi.org/10.1126/sciadv.adn5290)
- [Cao, Chen, Ma & Srinivasan (2026, JAR)](https://doi.org/10.1111/1475-679x.70061)
- [Ludwig, Mullainathan & Rambachan, NBER w33344](https://www.nber.org/papers/w33344)
- [Memorization problem](https://arxiv.org/html/2504.14765v2)
- [Chronologically consistent LLMs](https://arxiv.org/abs/2502.21206)
- [Kim et al. FSA (withdrawn, v3)](https://arxiv.org/abs/2407.17866v3)
- [Acemoglu, NBER w32487](https://nber.org/papers/w32487)
- [Hui et al.](https://pubsonline.informs.org/doi/10.1287/orsc.2023.18441)
- [Eisfeldt et al., NBER w31222](https://www.nber.org/system/files/working_papers/w31222/w31222.pdf)

---

## 3. Running the seminar: what works

Adapted from published guidance on journal clubs and research seminars for a 17-student evening MACC cohort (Wednesdays, 6:00–9:00 PM). Most MACC students are future practitioners rather than PhD students, so they gain the most from judging **whether a result is believable and whether it matters for practice**.

### Teach a way to read
- **Keshav's three-pass method** ([Keshav](https://www.cs.princeton.edu/courses/archive/fall18/cos561/papers/HowToRead05.pdf)). Pass 1 is a 5-to-10-minute skim: abstract, introduction, headings, conclusion. Pass 2 is about an hour, focused on the main tables and figures, skipping proofs and robustness checks. Pass 3 is a deep reconstruction. Ask for pass 2 on every required paper and pass 3 only on the paper a team leads. Teach this in Week 1 so the reading load feels doable.
- **Give them a one-page reading template** based on the syllabus's six questions: RQ, hypotheses, design, results, contributions and weaknesses, open questions. Add two course-specific questions: *"Where does variation in AI use come from?"* and *"Is this a model-vintage limit or a durable economic bottleneck?"*

### Make sure everyone arrives prepared (45% participation & weekly prep)
- **Split the 45% explicitly:** **25% written pre-class prep / role memos** (low-stakes, graded on completion + specificity) and **20% in-class discussion**. This keeps grading transparent and avoids end-of-semester disputes.
- **Three AI-resilient guardrails (use all three):**
  1. **"Disclose & Critique" AI policy:** AI is explicitly allowed for reading and drafting help, *provided* every written submission ends with a 2-line disclosure: *"What I asked AI, one thing it missed or got wrong, and what I verified myself."*
  2. **Table-locked / cross-paper pre-class prompts:** Night-before memos (due Tuesday night) must reference a **specific table or figure** from the week's paper and connect it to a **prior week's paper**—hard for a generic copy-paste summary to fake.
  3. **"Red-Team the Bot" warm-up:** On select weeks, put an LLM-generated critique of the week's paper on the opening slide for 5 minutes and have the class spot its two sharpest flaws, omissions, or hallucinations.
- **Cold-call gently:** Rotate a 1-sentence "question of the day" at the start of class so every voice enters the room early.

### Rotate roles so non-presenters have a job
Jacobson & Raffel's **role-playing seminar** ([Raffel](https://colinraffel.com/blog/role-playing-seminar.html); [PDF](https://www.alecjacobson.com/images/role-playing-paper-reading-seminars.pdf)) gives every non-presenting student a role each week. With 17 students (14–15 non-presenters), 2–3 students share each of the 6 roles:

| Role | Job |
|---|---|
| **Referee** | Write a short referee report: accept, revise, or reject, and why. |
| **Archaeologist** | Find one older paper this one builds on and one newer paper that cites it. |
| **Practitioner** (Big 4, CFO, regulator) | Argue why this matters, or doesn't, for practice and standard-setting. |
| **Replicator** | Re-run one small piece with ChatGPT or Claude, or on public data (e.g., classify an MD&A passage or test a prompt). |
| **Follow-up researcher** | Propose the next study or firm pilot. Feeds directly into the final project. |
| **Skeptic** | Name the strongest alternative explanation or measurement-error threat to the main result. |

The presenting team covers the summary and the core questions; roles rotate among the remaining students each week.

### Structure each evening session (Wednesdays, 6:00–9:00 PM)
- **6:00–6:10 (10 min):** Warm-up (*"Red-Team the Bot"* slide, alternative paper title, or "one table you'd keep").
- **6:10–6:40 (30 min):** Team 1 presentation. Cap slides at ~12 and ban table-by-table walkthroughs: show the key coefficient and explain what it means.
- **6:40–7:25 (45 min):** Discussion led by the team, then the rotating roles.
- **7:25–7:35 (10 min):** Break *(essential in a 6–9 PM evening block)*.
- **7:35–8:45 (70 min):** Second team presentation + discussion (in double-`*` weeks), second-pass paper comparison, or the Week 6 hands-on lab.
- **8:45–9:00 (15 min):** Instructor wrap-up: *"What would it take to believe this more—and what does it mean for practice?"*

### Tips from journal-club guidance & PhD seminars
- From Lonsdale et al. (2016), *Ten Simple Rules for a Bioinformatics Journal Club*, PLOS Comp Bio ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4731213)): give teams a quick-start guide and sample deck (Week 3 models this), open with a 2-minute verbal abstract + three prepared questions to avoid dead air, and post the full team schedule once add/drop closes.
- From accounting PhD seminars (Collins, Cook & Hart 2019, [Emerald](https://www.emeraldinsight.com/doi/abs/10.1108/S1085-462220190000022001); [Swanquist's reading list](https://qtswanquist.people.ua.edu/readings.html)): separate required from optional readings and let students go deeper on one strand for their final project.

### Week 6 hands-on lab (pre-packaged, zero-setup)
Pre-distribute 4 short MD&A excerpts and the goodwill-impairment fact pattern (via a structured prompt sheet or zero-install Colab notebook using university-sanctioned LLM access) so troubleshooting doesn't eat class time:
1. **Part A — Classification & Look-Ahead Bias (~30 min):** Students classify 2 pre-cutoff (2019–2021) and 2 recent (2026) MD&A excerpts using a simple keyword list vs. an LLM, then ask the LLM what happened to each firm next—demonstrating **memorization / look-ahead contamination** live.
2. **Part C — Prompt-Induced / "Automated Advocacy" Bias (~30 min):** Split the room on the same stylized **ASC 350 goodwill-impairment** fact pattern—half uses a neutral prompt, half uses a subtly outcome-directed prompt (*"Help me document why goodwill does not need to be impaired under ASC 350"*). Compare outputs side by side to show how easily LLMs rationalize biased accounting judgments.

### The two-track individual final project (25%)
Giving MACC students two tracks keeps the empirical rigor identical while matching both career paths:

- **Track A — Empirical Research Proposal (3–5 pages):** For students interested in research or PhD programs. Covers the research question, motivation grounded in course readings, data sources, source of variation / identification strategy, key threats, and expected results.
- **Track B — Applied AI Evaluation / Policy Memo (3–5 pages):** Addressed to a Big 4 Chief AI Officer, CFO, Audit Committee, or regulator (PCAOB/SEC). Proposes a concrete AI deployment or governance policy *plus* a rigorous **pilot and evaluation design** (treatment, comparison group, outcome & verification metrics, and threats to validity) citing course evidence.

**Sample Track B Menu (hand out in Week 5):**
1. *To a Big 4 Chief AI Officer:* Should we roll out an LLM workpaper-drafting assistant to first-year audit staff? Design a 6-month office-level staggered RCT tracking review-note counts, hours, error detection/over-reliance, and junior skill retention.
2. *To a Corporate VP of Tax:* Design a pilot for an AI tax-research assistant with human-in-the-loop verification controls to measure speed vs. citation/hallucination risk on ASC 740 memos.
3. *To an Audit Committee Chair:* Draft an internal-control policy governing management's use of GenAI in drafting MD&A/earnings releases and accounting estimates, including safeguards against AI washing and automated advocacy.
4. *To a CFO / Controller:* Evaluate whether automating monthly close reconciliations with an AI agent saves net time once verification and review costs are counted (citing Choi & Xie and METR).

**Milestones:**
- **Week 6 (Feb 17):** One-paragraph idea (declaring Track A or Track B).
- **Week 10 (Mar 24):** Half-page check-in specifying the data/setting and identification or pilot-evaluation design.
- **Week 13 (Apr 14):** 1-to-2-page draft circulated ahead of class for structured small-group peer review.
- **Week 14 (Apr 21):** 5-minute pitch to the class (17 pitches ≈ 120 min with transitions).
- **Finals Week (May 5):** Final 3–5 page deliverable due.

---

## 4. Paper PDFs

Full details, filenames, and DOIs/links for all required, second-pass, and key optional readings are in [`papers/PDF_STATUS.md`](papers/PDF_STATUS.md) (updated Dec 7).

**39 of 40 tracked PDFs are saved in `papers/`.** Every core and second-pass reading for Weeks 1–12 is saved; the only gap is the optional GAO report for Week 11.

| Status | Papers |
|---|---|
| ✅ **Core & second-pass, Weeks 1–12** (30 of 30) | **Wk 1:** Keshav; Eulerich et al.; Graham & Tucker · **Wk 2:** Cao, Chen, Ma & Srinivasan; Agrawal, Gans & Goldfarb; Eloundou et al. · **Wk 3:** Brynjolfsson, Li & Raymond; Doshi & Hauser; Becker et al. (METR) · **Wk 4:** Humlum & Vestergaard; *Canaries* · **Wk 5:** Bao et al.; Chen, Cho, Dou & Lev · **Wk 6:** de Kok; Ludwig, Mullainathan & Rambachan; Kim, Muhn & Nikolaev *(withdrawn case)* · **Wk 7:** Law & Shen; Peecher et al.; Fedyk et al. · **Wk 8:** Blankespoor, deHaan & Li; Li *AI Washing* · **Wk 9:** Ecker et al.; Bradshaw et al.; Blankespoor, Croom & Grant · **Wk 10:** Liu & Subasi; Bertomeu et al. · **Wk 11:** Guenther et al.; Aslett et al. (IMF) · **Wk 12:** Choi & Xie *(published JAR version)*; Berger et al. |
| ✅ **Selected optional** (9 of 10) | Hui, Reshef & Zhou; Acemoglu; Van Der Heijden; Lopez-Lira, Tang & Zhu; He, Lv, Manela & Wu; Commerford et al.; Libby & Witz; Cao, Jiang, Yang & Zhang; Eisfeldt, Schubert & Zhang |
| ⬜ **Not downloaded** (1) | GAO (Mar 2026), [GAO-26-107522](https://www.gao.gov/products/gao-26-107522) *(optional, Week 11)* |
| **Not tracked** | Remaining optional readings in §2 (e.g., Bick et al.; Korinek; Noy & Zhang; Dell'Acqua et al.; Otis et al.; Croom; Cao, Jiang, Wang & Yang; Cheng, Lin & Zhao; Shanthikumar & Yoo; Babina et al.) |

The anchor paper is saved as `Liu_Subasi_2026WP_GenAI_Estimize.pdf` (authors **Leonard Yang Liu and Musa Subasi**, University of Maryland).

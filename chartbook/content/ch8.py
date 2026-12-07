"""Ch. 8 — Audit Report chart pages."""

CHAPTER_NO = 8
CHAPTER_TITLE = "Audit Report"


def get_charts():
    from chartbook.engine.charts import ChartPage

    return [
        # ── Overview ──────────────────────────────────────────────
        ChartPage(
            kind="overview",
            title="Chapter Overview",
            data={
                "items": [
                    {
                        "num": "I",
                        "text": "Forming an Opinion — SA 700 (Revised)",
                        "subs": ["Reasonable assurance", "Evaluations", "Elements of report"],
                    },
                    {
                        "num": "II",
                        "text": "Modifications — SA 705",
                        "subs": ["Qualified / Adverse / Disclaimer", "Material vs pervasive"],
                    },
                    {
                        "num": "III",
                        "text": "EOM & Other Matter — SA 706",
                        "subs": ["Emphasis of Matter", "Other Matter"],
                    },
                    {
                        "num": "IV",
                        "text": "Key Audit Matters — SA 701",
                        "subs": ["Determine KAMs", "Communicate; not a substitute"],
                    },
                    {
                        "num": "V",
                        "text": "Comparative Information — SA 710",
                        "subs": ["Corresponding figures", "Comparative FS"],
                    },
                    {
                        "num": "VI",
                        "text": "Branch Audit, Joint Audit (SA 299)",
                        "subs": ["Sec 143(8)", "Division of work"],
                    },
                    {
                        "num": "VII",
                        "text": "Companies Act Reporting & CARO 2020",
                        "subs": ["Sec 143(1)/(2)/(3)", "CARO applicability & clauses"],
                    },
                ]
            },
        ),
        # ════════════ SA 700 ══════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="SA 700 (Revised) — Scope & Objectives",
            data={
                "main": "**SA 700 (Revised)** — Forming an Opinion and Reporting on Financial Statements",
                "subs": [
                    "Deals with auditor's responsibility to **form an opinion** on the FS",
                    "Also deals with **form and content** of the auditor's report",
                    "Promotes **consistency** in auditor reporting while allowing flexibility for jurisdictions",
                    "Objective (a): Form an opinion based on evaluation of conclusions drawn from audit evidence",
                    "Objective (b): Express clearly that opinion through a **written report**",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="Forming Opinion — Reasonable Assurance",
            data={
                "common": "Auditor shall form an opinion on whether FS are prepared, in all material respects, in accordance with the applicable **FRF**",
                "spokes": [
                    "Conclude whether **reasonable assurance** obtained that FS as a whole are free from material misstatement (fraud or error)",
                    "Take into account: whether **SAAE** obtained; whether **uncorrected misstatements** are material individually/in aggregate; the evaluations",
                    "Evaluate qualitative aspects of entity's accounting practices, including indicators of possible **bias** in management's judgements",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Specific Evaluations by the Auditor",
            data={
                "main": "In particular, the auditor shall evaluate whether",
                "subs": [
                    "FS adequately disclose significant **accounting policies** selected and applied",
                    "Policies are **consistent** with applicable FRF and are appropriate",
                    "Accounting **estimates** made by management are reasonable",
                    "Information presented is relevant, reliable, comparable, and understandable",
                    "Adequate disclosures enable users to understand effect of material transactions/events",
                    "Terminology used (incl. title of each FS) is appropriate",
                ],
                "note": "For a **fair presentation framework**, also evaluate whether FS achieve fair presentation",
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Indicators of Lack of Neutrality",
            data={
                "main": "Possible bias in management's judgements (SA 260 / SA 540)",
                "left_title": "Selective correction",
                "left": [
                    "Selective correction of misstatements brought to management's attention",
                    "E.g., correcting misstatements that **increase** earnings but not those that decrease earnings",
                ],
                "right_title": "Estimates bias",
                "right": [
                    "Possible management bias in making accounting estimates (**SA 540**)",
                    "Indicators of bias may affect evaluation of whether FS as a whole are free from material misstatement",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Form of Opinion (SA 700)",
            data={
                "main": "Unmodified vs need to modify",
                "left_title": "Unmodified opinion",
                "left": [
                    "Auditor concludes FS are prepared, in all material respects, in accordance with applicable FRF",
                    "Phrases regarded as equivalent: **'present fairly, in all material respects'** OR **'give a true and fair view'**",
                    "Do **not** use 'with the foregoing explanation' or 'subject to' — suggests conditional/weakened opinion",
                ],
                "right_title": "Modify when",
                "right": [
                    "(a) Concludes, based on evidence, FS as a whole are **not** free from material misstatement; **OR**",
                    "(b) Unable to obtain **SAAE** to conclude FS as a whole are free from material misstatement",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Basic Elements of Auditor's Report",
            data={
                "main": "Report shall be in writing — specific headings (SA 700)",
                "subs": [
                    "**Title** — clearly indicates report of an independent auditor (e.g., Independent Auditor's Report)",
                    "**Addressee** — as appropriate (often shareholders / TCWG; company → members)",
                    "**Auditor's Opinion** — first section, heading 'Opinion'",
                    "**Basis for Opinion**",
                    "Going Concern (when applicable); **Key Audit Matters** (when SA 701 applies); Other Information",
                    "Responsibilities for the FS; Auditor's Responsibilities for the Audit of the FS",
                    "Other Reporting Responsibilities; Signature; Place of Signature; **Date** of the Auditor's Report",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Opinion Section — What It Shall Identify",
            data={
                "intro": "The Opinion section shall also:",
                "points": [
                    {"label": "•", "text": "Identify the **entity** whose FS have been audited"},
                    {"label": "•", "text": "State that the FS have been **audited**"},
                    {"label": "•", "text": "Identify the **title of each statement** comprising the FS"},
                    {"label": "•", "text": "Refer to the **notes**, including summary of significant accounting policies"},
                    {"label": "•", "text": "Specify the **date of, or period covered by**, each FS comprising the FS"},
                ],
            },
        ),
        ChartPage(
            kind="chain",
            title="Date of the Auditor's Report",
            data={
                "boxes": [
                    "Auditor's report shall be dated **no earlier than** the date on which the auditor has obtained **SAAE** on which to base the opinion",
                    "Including evidence that all statements comprising the FS (incl. related notes) have been prepared",
                    "And that those with recognised authority have asserted they have taken responsibility for those FS",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Report Prescribed by Law or Regulation",
            data={
                "main": "When law/regulation prescribes layout/wording of report",
                "subs": [
                    "**SA 200** — auditor may be required to comply with legal or regulatory requirements in addition to SAs",
                    "If differences between law/regulation and SAs relate only to layout/wording, and report includes minimum elements → refer to SAs only if all SAs relevant have been complied with",
                    "If law/regulation precludes auditor from using certain report elements → do not refer to audit conducted in accordance with SAs unless additional explanations mitigate misunderstanding",
                ],
            },
        ),
        # ════════════ SA 705 ══════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="SA 705 — Modifications to the Opinion",
            data={
                "main": "Three types of modified opinions",
                "subs": [
                    "**Qualified opinion**",
                    "**Adverse opinion**",
                    "**Disclaimer of opinion**",
                ],
                "note": "Objective: express clearly an appropriately modified opinion when FS as a whole are not free from material misstatement, or SAAE cannot be obtained",
            },
        ),
        ChartPage(
            kind="hub",
            title="Meaning of 'Pervasive'",
            data={
                "common": "**Pervasive** effects on the FS are those that, in the auditor's judgement",
                "spokes": [
                    "(i) Are **not confined** to specific elements, accounts or items of the FS",
                    "(ii) If so confined, represent or could represent a **substantial proportion** of the FS",
                    "(iii) In relation to disclosures, are **fundamental** to users' understanding of the FS",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Which Modified Opinion? — Decision Matrix",
            data={
                "columns": [
                    {
                        "heading": "Nature of matter",
                        "items": [
                            "FS are materially misstated",
                            "Inability to obtain SAAE",
                        ],
                    },
                    {
                        "heading": "Material but NOT pervasive",
                        "items": [
                            "**Qualified** opinion",
                            "**Qualified** opinion",
                        ],
                    },
                    {
                        "heading": "Material AND pervasive",
                        "items": [
                            "**Adverse** opinion",
                            "**Disclaimer** of opinion",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="points",
            title="Qualified / Adverse / Disclaimer — Triggers",
            data={
                "points": [
                    {
                        "label": "Q",
                        "text": "**Qualified** — SAAE obtained: misstatements material but **not pervasive**; OR unable to obtain SAAE: possible effects material but **not pervasive**",
                    },
                    {
                        "label": "A",
                        "text": "**Adverse** — SAAE obtained: misstatements individually or in aggregate are both **material and pervasive**",
                    },
                    {
                        "label": "D",
                        "text": "**Disclaimer** — Unable to obtain SAAE: possible effects of undetected misstatements could be both **material and pervasive**",
                    },
                ],
            },
        ),
        ChartPage(
            kind="chain",
            title="Management-Imposed Limitation After Acceptance",
            data={
                "boxes": [
                    "If management imposes a limitation likely to result in qualified opinion or disclaimer → **request management to remove** the limitation",
                    "If management refuses → communicate to **TCWG**; determine whether alternative procedures possible",
                    "If unable to obtain SAAE: possible effects material but not pervasive → **qualify**; both material & pervasive → **withdraw** where practicable, or else **disclaim**",
                    "Before withdrawing → communicate to TCWG any misstatements that would have given rise to a modification",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Form & Content When Opinion is Modified",
            data={
                "main": "Key drafting rules (SA 705)",
                "subs": [
                    "Amend heading to '**Qualified Opinion**', '**Adverse Opinion**', or '**Disclaimer of Opinion**' as appropriate",
                    "Include a **Basis for Opinion** section with heading 'Basis for Qualified/Adverse/Disclaimer of Opinion'",
                    "Describe the matter giving rise to modification; quantify financial effects if practicable",
                    "When disclaiming — do **not** include Key Audit Matters section (SA 701); amend description of auditor's responsibilities",
                    "Communicate with **TCWG** the circumstances leading to expected modification and the proposed wording",
                ],
            },
        ),
        # ════════════ SA 706 ══════════════════════════════════════
        ChartPage(
            kind="bilateral",
            title="SA 706 — EOM vs Other Matter",
            data={
                "main": "Additional communication in the auditor's report",
                "left_title": "Emphasis of Matter",
                "left": [
                    "Draw attention to a matter **presented or disclosed in the FS** that is fundamental to users' understanding",
                    "Opinion would **not** need modification (SA 705) because of the matter",
                    "When SA 701 applies — matter has **not** been determined to be a KAM",
                    "Separate section headed 'Emphasis of Matter'; state opinion is **not modified**",
                ],
                "right_title": "Other Matter",
                "right": [
                    "Communicate a matter **other than** those presented/disclosed in the FS that is relevant to users' understanding of the audit, auditor's responsibilities, or auditor's report",
                    "Not prohibited by law/regulation",
                    "When SA 701 applies — matter not determined to be a KAM",
                    "Separate section headed 'Other Matter'",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Examples — Emphasis of Matter Paragraph",
            data={
                "main": "Circumstances where auditor may include EOM",
                "subs": [
                    "Uncertainty relating to future outcome of exceptional **litigation or regulatory action**",
                    "Significant **subsequent event** between FS date and report date",
                    "**Early application** (where permitted) of a new accounting standard with material effect",
                    "A major **catastrophe** with significant effect on the entity's financial position",
                ],
                "note": "EOM is **not a substitute** for a modified opinion (SA 705), required FS disclosures / fair presentation, or reporting under SA 570 when a material uncertainty exists",
            },
        ),
        # ════════════ SA 701 ══════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="SA 701 — Key Audit Matters",
            data={
                "main": "**SA 701** — Communicating Key Audit Matters in the Independent Auditor's Report",
                "subs": [
                    "Applies to audits of complete sets of general purpose FS of **listed entities**",
                    "Also when auditor otherwise decides to communicate KAMs, or when required by law/regulation",
                    "Objective: determine KAMs and, having formed an opinion on FS as a whole, **communicate** them by describing them in the auditor's report",
                ],
            },
        ),
        ChartPage(
            kind="chain",
            title="Determining Key Audit Matters",
            data={
                "boxes": [
                    "From matters communicated with **TCWG**, determine those that required **significant auditor attention**",
                    "Take into account: areas of higher assessed RoMM / **significant risks** (SA 315); significant auditor judgements on areas involving significant management judgement (high estimation uncertainty); effect of significant events/transactions during the period",
                    "From those, determine which were of **most significance** in the audit of the current period → these are the **Key Audit Matters**",
                ]
            },
        ),
        ChartPage(
            kind="points",
            title="Communicating KAMs — Rules",
            data={
                "intro": "Describe each KAM under heading 'Key Audit Matters' with appropriate subheading. Introductory language shall state:",
                "points": [
                    {
                        "label": "(a)",
                        "text": "KAMs are those matters that, in the auditor's professional judgement, were of **most significance** in the audit of the FS of the current period",
                    },
                    {
                        "label": "(b)",
                        "text": "These matters were addressed in the context of the audit of the FS as a whole, and in forming the opinion thereon — auditor does **not** provide a separate opinion on these matters",
                    },
                    {
                        "label": "•",
                        "text": "Communicating KAMs is **not a substitute** for: disclosures in FS; a modified opinion (SA 705); reporting on going concern (SA 570); a separate opinion on individual matters",
                    },
                    {
                        "label": "•",
                        "text": "Communicate with **TCWG** those matters the auditor has determined to be KAMs",
                    },
                ],
            },
        ),
        # ════════════ SA 710 ══════════════════════════════════════
        ChartPage(
            kind="bilateral",
            title="SA 710 — Comparative Information",
            data={
                "main": "Two broad approaches (often specified by law/regulation or engagement terms)",
                "left_title": "Corresponding figures",
                "left": [
                    "Auditor's opinion on the FS refers to the **current period only**",
                    "Comparative amounts & disclosures for prior period(s)",
                ],
                "right_title": "Comparative financial statements",
                "right": [
                    "Auditor's opinion refers to **each period** for which FS are presented",
                    "Prior period FS presented for comparison with equal prominence",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SA 710 — Objectives & Procedures",
            data={
                "main": "Objectives of the auditor",
                "subs": [
                    "(a) Obtain **SAAE** whether comparative information is presented, in all material respects, in accordance with requirements for comparative information in the applicable FRF",
                    "(b) Report in accordance with the auditor's reporting responsibilities",
                    "Evaluate: comparative information **agrees** with prior period amounts/disclosures; accounting policies **consistent** (or changes properly accounted for & adequately presented/disclosed)",
                    "If prior period audited by predecessor / unaudited → also apply **SA 510** on opening balances",
                ],
            },
        ),
        # ════════════ BRANCH & JOINT ══════════════════════════════
        ChartPage(
            kind="cascade",
            title="Audit of Branch Office Accounts",
            data={
                "main": "Companies Act — Sec 143(8) / branch audit",
                "subs": [
                    "Accounts of branch office audited by company's auditor **or** by another auditor appointed as branch auditor",
                    "Branch auditor prepares report → send to company's auditor",
                    "Company's auditor deals with branch auditor's report in preparing his report; right of access to branch accounts",
                    "Foreign branches — may be audited as per local laws by local auditor; company's auditor entitled to obtain information & explanations",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Joint Audit — SA 299 (Revised)",
            data={
                "main": "**SA 299** — special considerations in carrying out audit by joint auditors",
                "subs": [
                    "Engagement partner & key team members from **each** joint auditor involved in planning",
                    "Jointly establish overall audit strategy; discuss & develop a **joint audit plan** before commencement",
                    "Identify division of audit areas and **common** audit areas; each assesses RoMM and communicates to other joint auditors",
                    "Discuss & document NTE of procedures for common and specific allotted areas",
                    "Obtain **common engagement letter** and **common management representation letter**",
                    "Work allocation document signed by all joint auditors and communicated to **TCWG**",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Joint Auditors — Responsibility",
            data={
                "main": "Division of work & joint responsibility",
                "left_title": "Individual responsibility",
                "left": [
                    "In respect of audit work divided among joint auditors — each joint auditor is responsible only for the work allocated to him",
                    "Stand justified in trusting other joint auditors to carry out their part (unless specific reason for doubt)",
                ],
                "right_title": "Joint & several",
                "right": [
                    "For audit work **not** divided / common areas — joint and several responsibility",
                    "Joint responsibility for examining common areas; disclosure requirements; reporting on FS as a whole; compliance with statute",
                ],
            },
        ),
        # ════════════ SEC 143 ══════════════════════════════════════
        ChartPage(
            kind="points",
            title="Sec 143(1) — Matters for Inquiry",
            data={
                "intro": "Auditor shall inquire into (report only if special/adverse comments):",
                "points": [
                    {
                        "label": "(a)",
                        "text": "Loans & advances on security — properly secured? Terms prejudicial to company/members?",
                    },
                    {
                        "label": "(b)",
                        "text": "Transactions represented merely by book entries — prejudicial to company?",
                    },
                    {
                        "label": "(c)",
                        "text": "Non-investment/non-banking company — assets consisting of shares/debentures/securities sold at price less than purchase price?",
                    },
                    {
                        "label": "(d)",
                        "text": "Loans & advances shown as **deposits**?",
                    },
                    {
                        "label": "(e)",
                        "text": "**Personal expenses** charged to revenue account?",
                    },
                    {
                        "label": "(f)",
                        "text": "Shares allotted for cash — cash actually received? If not, is position stated in books/BS correct, regular and not misleading?",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Sec 143(2)/(3) — Auditor's Report Contents",
            data={
                "main": "Report to members on accounts & FS laid in GM — true & fair view + prescribed matters",
                "subs": [
                    "(a) Sought & obtained all information & explanations necessary? If not — details & effect",
                    "(b) Proper books of account kept? Adequate returns from branches not visited?",
                    "(c) Branch audit report under 143(8) received & manner dealt with?",
                    "(d) BS & P&L in **agreement** with books & returns?",
                    "(e) FS comply with **accounting standards**?",
                    "(f) Observations/comments on financial transactions with adverse effect on functioning",
                    "(g) Any director **disqualified** under Sec 164(2)?",
                    "(h) Qualification / reservation / adverse remark on maintenance of accounts",
                    "(i) Adequate **IFC** w.r.t. FS & operating effectiveness (exemption for certain private companies)",
                    "(j) Other matters under **Rule 11** (litigations, foreseeable losses, IEPF, fund diversion representations, etc.)",
                ],
            },
        ),
        # ════════════ CARO 2020 ════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="CARO 2020 — Applicability",
            data={
                "main": "Companies (Auditor's Report) Order, 2020 — every company incl. foreign company **except**",
                "subs": [
                    "Banking company (Banking Regulation Act)",
                    "Insurance company (Insurance Act)",
                    "Company licensed under **Sec 8**",
                    "**One Person Company** and **small company**",
                    "Private limited company (not subsidiary/holding of public co.) with: paid-up capital + reserves & surplus ≤ ₹1 crore; borrowings from bank/FI ≤ ₹1 crore at any time; total revenue ≤ ₹10 crore during the FY",
                ],
                "note": "Every auditor's report under Sec 143 on accounts to which Order applies shall contain matters in paras 3 & 4. Order does **not** apply to CFS auditor's report **except** clause (xxi) of para 3",
            },
        ),
        ChartPage(
            kind="split",
            title="CARO 2020 — Clause Themes (Para 3)",
            data={
                "columns": [
                    {
                        "heading": "(i)–(vi)",
                        "items": [
                            "(i) PPE & intangibles records; physical verification; title deeds; revaluation; proceedings for benami property",
                            "(ii) Inventory physical verification; working capital sanctioned on security of current assets",
                            "(iii) Investments, guarantees, loans/advances in nature of loans",
                            "(iv) Sec 185 & 186 compliance",
                            "(v) Deposits / deemed deposits — RBI & Companies Act",
                            "(vi) Cost records under Sec 148",
                        ],
                    },
                    {
                        "heading": "(vii)–(xii)",
                        "items": [
                            "(vii) Statutory dues — undisputed & disputed",
                            "(viii) Undisclosed income surrendered in tax assessments",
                            "(ix) Default in repayment of borrowings / interest; wilful defaulter; diversion of term loans; short-term used for long-term",
                            "(x) IPO/FPO utilisation; preferential allotment / private placement",
                            "(xi) Fraud noticed/reported; Form ADT-4; whistle-blower complaints",
                            "(xii) Nidhi — NOF:Deposits 1:20; depositors' dues",
                        ],
                    },
                    {
                        "heading": "(xiii)–(xxi)",
                        "items": [
                            "(xiii) Related party — Sec 177 & 188; disclosures",
                            "(xiv) Internal audit system commensurate; reports considered",
                            "(xv) Non-cash transactions with directors — Sec 192",
                            "(xvi) RBI registration 45-IA; CIC criteria",
                            "(xvii) Cash losses",
                            "(xviii) Resignation of statutory auditor — issues/objections/concerns",
                            "(xix) Material uncertainty on meeting liabilities (GC ratios)",
                            "(xx) CSR transfer to Fund / Unspent A/c",
                            "(xxi) Qualifications/adverse remarks in component CARO (CFS)",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="chain",
            title="Chapter Summary — From Opinion to Statute",
            data={
                "boxes": [
                    "**SA 700** — form opinion & report elements; unmodified when FS fairly presented / true & fair",
                    "**SA 705** — modify using Qualified / Adverse / Disclaimer based on materiality × pervasiveness matrix",
                    "**SA 706 / 701 / 710** — EOM & Other Matter; Key Audit Matters; comparative information",
                    "Companies Act **Sec 143** + **CARO 2020** layer additional reporting duties for company audits",
                ]
            },
        ),
    ]

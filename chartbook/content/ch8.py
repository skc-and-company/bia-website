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
                        "text": "SA 700 — Forming Opinion & Reporting",
                        "subs": ["Objectives", "Evaluations", "Unmodified opinion", "Elements of report"],
                    },
                    {
                        "num": "II",
                        "text": "SA 705 — Modifications",
                        "subs": ["Qualified", "Adverse", "Disclaimer", "Circumstances matrix"],
                    },
                    {
                        "num": "III",
                        "text": "SA 706 — EOM & Other Matter",
                        "subs": ["When to include", "Not a substitute for modification"],
                    },
                    {
                        "num": "IV",
                        "text": "SA 701 — Key Audit Matters",
                        "subs": ["Determination", "Communication", "Listed entities"],
                    },
                    {
                        "num": "V",
                        "text": "SA 600 & SA 299",
                        "subs": ["Another auditor", "Joint audit"],
                    },
                    {
                        "num": "VI",
                        "text": "Companies Act & CARO 2020",
                        "subs": ["Sec. 143 reporting", "Key CARO clauses"],
                    },
                ]
            },
        ),
        # ════════════ SA 700 ══════════════════════════════════════
        ChartPage(
            kind="hub",
            title="SA 700 (Revised) — Scope",
            data={
                "common": "**SA 700** deals with the auditor's responsibility to **form an opinion** on the FS and the **form and content** of the auditor's report",
                "spokes": [
                    "Balances consistency / comparability in auditor reporting globally with relevance to users",
                    "Promotes credibility by making SA audits readily identifiable",
                    "Helps users understand the report and identify unusual circumstances",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="SA 700 — Objectives of the Auditor",
            data={
                "main": "Objectives as per SA 700 (Revised)",
                "left_title": "(a) Form opinion",
                "left": [
                    "Form an opinion on the FS based on an evaluation of the conclusions drawn from the audit evidence obtained",
                ],
                "right_title": "(b) Express clearly",
                "right": [
                    "Express clearly that opinion through a **written report**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Forming Opinion — Reasonable Assurance",
            data={
                "main": "Opinion on whether FS prepared, in all material respects, in accordance with applicable **FRF**",
                "subs": [
                    "Conclude whether **reasonable assurance** obtained that FS as a whole are free from material misstatement (fraud or error)",
                    "(a) Whether **SAAE** has been obtained",
                    "(b) Whether **uncorrected misstatements** are material, individually or in aggregate",
                    "(c) The **evaluations** required by SA 700",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Qualitative Aspects & Possible Bias",
            data={
                "intro": "Evaluate whether FS prepared per applicable FRF — including qualitative aspects of accounting practices:",
                "points": [
                    {
                        "label": "1)",
                        "text": "Management makes judgements about amounts & disclosures in FS (**SA 260** discusses qualitative aspects)",
                    },
                    {
                        "label": "2)",
                        "text": "Auditor may become aware of possible **bias** in management's judgements",
                    },
                    {
                        "label": "3)",
                        "text": "Cumulative effect of lack of neutrality + uncorrected misstatements may make FS as a whole materially misstated",
                    },
                    {
                        "label": "4)",
                        "text": "Indicator — **selective correction** of misstatements (correct those increasing earnings, not those decreasing)",
                    },
                    {
                        "label": "5)",
                        "text": "Possible bias in accounting estimates (**SA 540**) — may affect evaluation of FS as a whole even if individual estimates reasonable",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Specific Evaluations by the Auditor",
            data={
                "main": "Auditor shall evaluate whether",
                "subs": [
                    "Significant accounting policies adequately **disclosed**",
                    "Policies selected are **consistent** with applicable FRF and appropriate",
                    "Accounting **estimates** by management are reasonable",
                    "Information is relevant, reliable, comparable and understandable",
                    "Disclosures adequate for users to understand effect of material transactions & events",
                    "Terminology used (incl. titles of each FS) is appropriate",
                ],
                "note": "Fair presentation framework → also evaluate overall presentation / structure / content and whether FS represent underlying transactions to achieve **fair presentation**; adequate reference to applicable FRF",
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Fair Presentation vs Compliance Framework",
            data={
                "main": "General purpose **FRF**",
                "left_title": "Fair presentation",
                "left": [
                    "Requires compliance with framework **and** acknowledges that additional disclosures (or, in extremely rare cases, departure) may be necessary to achieve fair presentation",
                ],
                "right_title": "Compliance",
                "right": [
                    "Requires compliance with the framework but does **not** contain the acknowledgements regarding additional disclosures / departure for fair presentation",
                ],
            },
        ),
        ChartPage(
            kind="report",
            title="Sample — Unmodified Auditor's Report (Continuous Block)",
            data={
                "lines": [
                    "**INDEPENDENT AUDITOR'S REPORT**",
                    "To the Members of ABC Company Limited",
                    "**Report on the Audit of the Financial Statements**",
                    "**Opinion**",
                    "We have audited the financial statements of ABC Company Limited (\"the Company\"), which comprise the Balance Sheet as at 31st March 20X1, and the Statement of Profit and Loss, and Statement of Cash Flows for the year then ended, and notes to the financial statements, including a summary of significant accounting policies.",
                    "In our opinion and to the best of our information and according to the explanations given to us, the aforesaid financial statements give the information required by the Companies Act, 2013 in the manner so required and give a **true and fair** view in conformity with the accounting principles generally accepted in India, of the state of affairs of the Company as at 31st March 20X1, and its profit/loss, and its cash flows for the year ended on that date.",
                    "**Basis for Opinion**",
                    "We conducted our audit in accordance with the Standards on Auditing (SAs) specified under section 143(10) of the Companies Act, 2013. Our responsibilities under those Standards are further described in the Auditor's Responsibilities for the Audit of the Financial Statements section of our report. We are independent of the Company in accordance with the Code of Ethics issued by ICAI together with the ethical requirements that are relevant to our audit of the financial statements under the provisions of the Companies Act, 2013 and the Rules thereunder, and we have fulfilled our other ethical responsibilities in accordance with these requirements and the Code of Ethics. We believe that the audit evidence we have obtained is **sufficient and appropriate** to provide a basis for our opinion.",
                    "**Responsibilities of Management and Those Charged with Governance for the Financial Statements**",
                    "Management is responsible for the preparation and fair presentation of these FS in accordance with the applicable **FRF**, and for such **IC** as management determines is necessary to enable the preparation of FS that are free from **material misstatement**, whether due to fraud or error.",
                    "**Auditor's Responsibilities for the Audit of the Financial Statements**",
                    "Our objectives are to obtain **reasonable assurance** about whether the FS as a whole are free from material misstatement, whether due to fraud or error, and to issue an auditor's report that includes our opinion. Reasonable assurance is a high level of assurance, but is not absolute assurance.",
                    "For Signature / Place / Date — as per **SA 700** requirements.",
                ],
                "note": "Kept as **one continuous block** for revision — illustrative structure only; adapt headings/sections as required by SAs / law.",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Unmodified Opinion (SA 700)",
            data={
                "main": "**Unmodified opinion** — FS prepared, in all material respects, in accordance with applicable FRF",
                "subs": [
                    "Express unmodified opinion when auditor so concludes",
                    "If FS as a whole **not** free from material misstatement (based on evidence) → modify per **SA 705**",
                    "If **unable to obtain SAAE** to conclude FS free from material misstatement → modify per **SA 705**",
                    "Auditor's report shall be **in writing** with specific headings",
                ],
            },
        ),
        ChartPage(
            kind="chain",
            title="Basic Elements of Auditor's Report (SA 700)",
            data={
                "boxes": [
                    "Title → Addressee → **Auditor's Opinion** → Basis for Opinion",
                    "Going Concern (where applicable) → Key Audit Matters (where applicable) → Other Information",
                    "Responsibilities for the FS → Auditor's Responsibilities for the Audit of the FS",
                    "Other Reporting Responsibilities → Signature → Place of Signature → **Date** of the Auditor's Report",
                ]
            },
        ),
        ChartPage(
            kind="points",
            title="Key Elements — Highlights",
            data={
                "points": [
                    {
                        "label": "•",
                        "text": "**Title** — clearly indicate it is the report of an independent auditor",
                    },
                    {
                        "label": "•",
                        "text": "**Opinion** — identify entity, FS audited, periods, opinion wording (true & fair / fairly presented as per FRF)",
                    },
                    {
                        "label": "•",
                        "text": "**Basis for Opinion** — audit conducted per SAs; independence & ethical requirements; statement that SAAE obtained",
                    },
                    {
                        "label": "•",
                        "text": "**KAMs** — for listed entities' complete sets of general purpose FS, communicate per **SA 701** (also if law requires / auditor decides)",
                    },
                    {
                        "label": "•",
                        "text": "**Date** — not earlier than date auditor has obtained SAAE on which to base opinion (incl. evidence that all statements & notes prepared and those with recognised authority have asserted responsibility)",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Report Prescribed by Law or Regulation",
            data={
                "main": "SA 200 — auditor may need to comply with legal / regulatory requirements differing from SAs",
                "subs": [
                    "If differences relate only to layout / wording and report includes **minimum elements**, may refer to SAs",
                    "Minimum elements include title, addressee, opinion identifying FS, description of management / auditor responsibilities, GC reporting (SA 570), Basis for Qualified/Adverse where applicable, KAMs where SA 701 applies, signature, name of engagement partner (listed), place, date",
                    "If prescribed report inconsistent with SA 700 in a way that wording would be misleading → do not refer to audit as conducted in accordance with SAs",
                ],
            },
        ),
        # ════════════ SA 705 ══════════════════════════════════════
        ChartPage(
            kind="hub",
            title="SA 705 — Modifications to the Opinion",
            data={
                "common": "**SA 705** — issue appropriate report when, in forming opinion per SA 700, a **modification** to the opinion is necessary; also deals with effect on form & content",
                "spokes": [
                    "Modify when FS as a whole are **not free** from material misstatement (based on evidence obtained)",
                    "OR unable to obtain **SAAE** to conclude FS free from material misstatement",
                    "Objective — express clearly an **appropriately modified** opinion",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Three Types of Modified Opinions",
            data={
                "main": "Types of modified opinions under SA 705",
                "subs": [
                    "**Qualified opinion** — misstatements material but **not pervasive**; OR inability to obtain SAAE with possible effects material but not pervasive",
                    "**Adverse opinion** — having obtained SAAE, misstatements individually or in aggregate are **both material and pervasive**",
                    "**Disclaimer of opinion** — unable to obtain SAAE and possible effects of undetected misstatements could be **both material and pervasive**",
                ],
            },
        ),
        ChartPage(
            kind="table",
            title="Decision Matrix — Situation → Opinion",
            data={
                "headers": ["Situation", "Material but NOT pervasive", "Material AND pervasive"],
                "col_weights": [1.6, 1.4, 1.4],
                "font_size": 8.3,
                "rows": [
                    [
                        "FS as a whole are **materially misstated** (SAAE obtained)",
                        "**Qualified** opinion",
                        "**Adverse** opinion",
                    ],
                    [
                        "Unable to obtain **SAAE** (possible effects of undetected misstatements)",
                        "**Qualified** opinion",
                        "**Disclaimer** of opinion",
                    ],
                ],
            },
        ),
        ChartPage(
            kind="table",
            title="Decision Matrix — Quick Situation Guide",
            data={
                "headers": ["Situation", "Auditor's decision / type of opinion"],
                "col_weights": [2.2, 2.0],
                "font_size": 8.2,
                "rows": [
                    [
                        "No material misstatement; **SAAE** obtained",
                        "**Unmodified** opinion",
                    ],
                    [
                        "Material misstatement; effects **not pervasive**",
                        "**Qualified** opinion",
                    ],
                    [
                        "Material misstatement; effects **pervasive**",
                        "**Adverse** opinion",
                    ],
                    [
                        "Inability to obtain **SAAE**; possible effects material but **not pervasive**",
                        "**Qualified** opinion",
                    ],
                    [
                        "Inability to obtain **SAAE**; possible effects material and **pervasive**",
                        "**Disclaimer** of opinion",
                    ],
                    [
                        "Matter appropriately disclosed; fundamental to users' understanding; opinion not modified",
                        "**EOM** paragraph (**SA 706**) — not a modified opinion",
                    ],
                    [
                        "Matter other than those in FS, relevant to users' understanding of audit / report",
                        "**Other Matter** paragraph (**SA 706**)",
                    ],
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="Pervasive Effects — Meaning",
            data={
                "common": "**Pervasive** effects on FS are those that, in auditor's judgement",
                "spokes": [
                    "Are not confined to specific elements, accounts or items of the FS; **OR**",
                    "If so confined, represent or could represent a **substantial proportion** of the FS; **OR**",
                    "In relation to disclosures — are **fundamental** to users' understanding of the FS",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Qualified Opinion — Wording Focus",
            data={
                "main": "When expressing a qualified opinion",
                "subs": [
                    "Due to material misstatement — state that except for effects of matter(s) in Basis for Qualified Opinion, FS give true & fair view / are prepared in all material respects per FRF",
                    "Due to inability to obtain SAAE — \"except for the **possible effects** of the matter(s)...\"",
                    "Amend heading to **Qualified Opinion** and Basis for Opinion → **Basis for Qualified Opinion**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Adverse Opinion — Wording Focus",
            data={
                "main": "When expressing an adverse opinion (material + pervasive misstatement)",
                "subs": [
                    "State that because of significance of matter(s) in Basis for Adverse Opinion, FS **do not** give a true and fair view / are **not** prepared in all material respects per FRF",
                    "Heading — **Adverse Opinion**; Basis — **Basis for Adverse Opinion**",
                    "Describe misstatements and quantify financial effects where practicable; if not practicable, so state",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Disclaimer of Opinion — Wording Focus",
            data={
                "main": "When disclaiming an opinion (inability + material & pervasive possible effects)",
                "subs": [
                    "State that auditor does **not** express an opinion on the FS",
                    "Because of significance of matter(s) in Basis for Disclaimer, auditor has **not been able to obtain SAAE** to provide a basis for an audit opinion",
                    "Amend SA 700 statement that audit was conducted in accordance with SAs — auditor was unable to obtain SAAE to provide a basis for an opinion",
                    "Do **not** include KAMs section when disclaiming (unless law/regulation requires) — **SA 705** prohibits",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Form & Content — Common Requirements (SA 705)",
            data={
                "intro": "In addition to SA 700 elements, modified reports shall:",
                "points": [
                    {
                        "label": "•",
                        "text": "Amend Opinion heading to Qualified / Adverse / Disclaimer of Opinion as appropriate",
                    },
                    {
                        "label": "•",
                        "text": "Amend Basis for Opinion heading correspondingly; include description of matter giving rise to modification",
                    },
                    {
                        "label": "•",
                        "text": "If material misstatement relates to amounts — describe and quantify financial effects; if impracticable, so state",
                    },
                    {
                        "label": "•",
                        "text": "If relates to narrative disclosures — explain how disclosures are misstated; if non-disclosure — describe nature of omitted information",
                    },
                    {
                        "label": "•",
                        "text": "Communicate with **TCWG** circumstances leading to expected modification and proposed wording",
                    },
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="After Acceptance — Scope Limitation",
            data={
                "main": "Management-imposed limitation after engagement accepted",
                "left_title": "Request removal",
                "left": [
                    "Request management to remove limitation",
                    "If management refuses → communicate with **TCWG** and determine whether possible to perform alternative procedures to obtain SAAE",
                ],
                "right_title": "If unable to obtain SAAE",
                "right": [
                    "Possible effects material but not pervasive → **qualified** opinion",
                    "Possible effects material and pervasive → resign if practicable / permitted; else **disclaim** opinion",
                    "Before resigning, communicate any misstatements identified during audit that would have caused modification",
                ],
            },
        ),
        # ════════════ SA 706 ══════════════════════════════════════
        ChartPage(
            kind="bilateral",
            title="SA 706 — EOM vs Other Matter",
            data={
                "main": "Additional communication in auditor's report",
                "left_title": "Emphasis of Matter",
                "left": [
                    "Refers to a matter **appropriately presented or disclosed** in the FS",
                    "In auditor's judgement, of such importance that it is **fundamental** to users' understanding of the FS",
                ],
                "right_title": "Other Matter",
                "right": [
                    "Refers to a matter **other than** those presented or disclosed in the FS",
                    "Relevant to users' understanding of the **audit**, auditor's responsibilities or the auditor's report",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Emphasis of Matter — Conditions & Placement",
            data={
                "main": "Include EOM paragraph provided",
                "subs": [
                    "Would **not** be required to modify opinion under SA 705 as a result of the matter",
                    "When SA 701 applies — matter has **not** been determined to be a **KAM**",
                    "Separate section with heading including **\"Emphasis of Matter\"**",
                    "Clear reference to matter & to where disclosures appear in FS; refer **only** to information in FS",
                    "Indicate that auditor's opinion is **not modified** in respect of the matter emphasized",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="EOM — Examples & What it is NOT",
            data={
                "main": "Circumstances where EOM may be necessary",
                "subs": [
                    "Uncertainty relating to future outcome of exceptional litigation / regulatory action",
                    "Significant subsequent event between FS date and report date",
                    "Early application of a new accounting standard with material effect",
                    "Major catastrophe with significant effect on financial position",
                ],
                "note": "EOM is **not** a substitute for: modified opinion (SA 705); required disclosures / fair presentation; or GC material uncertainty reporting (**SA 570**)",
            },
        ),
        ChartPage(
            kind="points",
            title="Other Matter Paragraph (SA 706)",
            data={
                "points": [
                    {
                        "label": "•",
                        "text": "Include OM when relevant to users' understanding of audit / responsibilities / report — if **not prohibited** by law/regulation",
                    },
                    {
                        "label": "•",
                        "text": "When SA 701 applies — matter not already a **KAM**",
                    },
                    {
                        "label": "•",
                        "text": "Separate section headed **\"Other Matter\"** (or other appropriate heading)",
                    },
                    {
                        "label": "•",
                        "text": "If expecting to include EOM or OM — communicate expectation & wording to **TCWG**",
                    },
                ],
            },
        ),
        # ════════════ SA 701 ══════════════════════════════════════
        ChartPage(
            kind="hub",
            title="Key Audit Matters — Definition (SA 701)",
            data={
                "common": "**KAMs** = those matters that, in the auditor's **professional judgement**, were of most significance in the audit of the FS of the **current period**",
                "spokes": [
                    "Selected from matters communicated with **TCWG**",
                    "Purpose — enhance communicative value; greater **transparency** about the audit performed",
                    "Helps users understand significant management judgement areas",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SA 701 — Applicability",
            data={
                "main": "SA 701 applies to audits of complete sets of general purpose FS of",
                "subs": [
                    "**Listed entities**; **OR**",
                    "Circumstances when auditor otherwise **decides** to communicate KAMs; **OR**",
                    "Required by **law or regulation** to communicate KAMs",
                ],
                "note": "SA 705 prohibits communicating KAMs when auditor **disclaims** an opinion — unless such reporting required by law/regulation",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Determining Key Audit Matters",
            data={
                "main": "From matters communicated with TCWG — those requiring **significant auditor attention**",
                "subs": [
                    "Areas of higher assessed RoMM, or **significant risks** (SA 315)",
                    "Significant auditor judgements on areas involving significant management judgement — incl. estimates with high estimation uncertainty",
                    "Effect on the audit of significant events or transactions during the period",
                    "Then determine which of those were of **most significance** → KAMs",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Communicating KAMs in the Report",
            data={
                "intro": "Describe each KAM under heading **\"Key Audit Matters\"** with appropriate subheading. Introductory language shall state:",
                "points": [
                    {
                        "label": "(a)",
                        "text": "KAMs are those matters that, in auditor's professional judgement, were of most significance in the audit of the FS of the current period",
                    },
                    {
                        "label": "(b)",
                        "text": "These matters were addressed in context of audit of FS as a whole and in forming the opinion — auditor does **not** provide a separate opinion on these matters",
                    },
                    {
                        "label": "•",
                        "text": "Communicate determined KAMs (or that there are **no** KAMs) to **TCWG**",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="KAMs — Not a Substitute For",
            data={
                "main": "Communicating KAMs is in context of having formed an opinion on FS as a whole — it is NOT",
                "subs": [
                    "A substitute for disclosures in FS required by FRF / for fair presentation",
                    "A substitute for expressing a **modified opinion** when required (SA 705)",
                    "A substitute for reporting under **SA 570** when material uncertainty related to going concern exists",
                    "A separate opinion on individual matters",
                ],
            },
        ),
        # ════════════ SA 600 ══════════════════════════════════════
        ChartPage(
            kind="hub",
            title="SA 600 — Using the Work of Another Auditor",
            data={
                "common": "When component / branch accounts audited by a person other than the **principal auditor** — clear understanding of roles and proper rapport needed (**SA 600**)",
                "spokes": [
                    "**Component** = division, branch, subsidiary, JV, associate or other entity whose financial information is included in that audited by principal auditor",
                    "Statute may confer right on principal auditor to visit component & examine books if necessary",
                    "Principal auditor normally entitled to **rely** on other auditor unless special circumstances make visit / examination essential",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SA 600 — Procedures by Principal Auditor",
            data={
                "main": "Obtain SAAE that work of other auditor is adequate for principal auditor's purposes",
                "subs": [
                    "(a) Advise other auditor of use to be made of work & report; coordinate at planning — special considerations, inter-component transactions, timetable",
                    "(b) Advise significant accounting, auditing & reporting requirements; obtain representation as to compliance",
                    "May discuss procedures applied / review written summary (questionnaire / checklist); may visit other auditor",
                    "NTE of procedures depend on engagement circumstances & knowledge of other auditor's professional competence",
                ],
            },
        ),
        # ════════════ SA 299 ══════════════════════════════════════
        ChartPage(
            kind="split",
            title="Joint Audit — Advantages & Disadvantages",
            data={
                "columns": [
                    {
                        "heading": "Advantages",
                        "items": [
                            "Sharing of expertise",
                            "Mutual consultation",
                            "Lower workload",
                            "Better quality of performance",
                            "Improved service to client",
                            "Local expertise for MNCs",
                            "Lower staff development / work costs",
                            "Healthy competition",
                        ],
                    },
                    {
                        "heading": "Disadvantages",
                        "items": [
                            "Fees being shared",
                            "Psychological issues — firms of different standing",
                            "Superiority complex",
                            "Co-ordination problems",
                            "Common concern areas neglected",
                            "Uncertainty about liability",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="SA 299 — Joint Audit Planning Requirements",
            data={
                "main": "**SA 299 (Revised)** — special considerations for joint auditors",
                "subs": [
                    "Engagement partner & key team members from **each** joint auditor involved in planning",
                    "Jointly establish overall audit strategy (scope, timing, direction) guiding the audit plan",
                    "Before commencement — discuss & develop **joint audit plan**: divide audit areas & common areas; reporting objectives; significant factors; preliminary activities; NTE of resources",
                    "Each assesses RoMM and communicates to other joint auditors",
                    "Document NTE of procedures for common & specific allotted areas; common engagement letter & common WR; work allocation signed & communicated to **TCWG**",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Joint Auditors — Responsibility",
            data={
                "main": "Division of responsibility (SA 299)",
                "left_title": "Individual",
                "left": [
                    "In respect of work divided — each joint auditor responsible **only** for work allocated, including proper execution of procedures",
                ],
                "right_title": "Joint & several",
                "right": [
                    "Work not divided / carried out by all",
                    "Common audit area decisions under planning",
                    "Matters brought by one with agreement of all",
                    "Compliance of FS with relevant statutes",
                    "Presentation & disclosure per applicable FRF",
                    "Audit report complies with statutes, SAs & ICAI pronouncements",
                ],
            },
        ),
        ChartPage(
            kind="chain",
            title="Joint Audit — Communication & Report",
            data={
                "boxes": [
                    "Matter relevant to another joint auditor's area → communicate **in writing** to all other joint auditors prior to completion",
                    "Joint auditors ordinarily issue a **common** audit report",
                    "Disagreement on opinion / matters → express opinion in a **separate** audit report; each report refers to the other",
                ]
            },
        ),
        # ════════════ COMPANIES ACT ═══════════════════════════════
        ChartPage(
            kind="cascade",
            title="Sec. 143(1) — Matters of Inquiry",
            data={
                "main": "Auditor shall inquire into (report only if special / adverse comments)",
                "subs": [
                    "Loans & advances on security — properly secured? terms prejudicial to company / members?",
                    "Transactions represented merely by book entries — prejudicial?",
                    "Assets being shares/debentures/securities sold below purchase price (non-investment / non-banking company)?",
                    "Loans & advances shown as deposits?",
                    "Personal expenses charged to revenue?",
                    "Shares allotted for cash — was cash actually received? if not, is position stated correct & not misleading?",
                ],
                "note": "If satisfied on inquiries — **no duty** to report that he is so satisfied; report to members when answer is adverse",
            },
        ),
        ChartPage(
            kind="points",
            title="Sec. 143(3) — Report Shall Also State",
            data={
                "intro": "Among other matters, auditor's report shall state:",
                "points": [
                    {
                        "label": "•",
                        "text": "Whether obtained all information & explanations necessary; whether proper books kept; whether branch accounts received & adequate",
                    },
                    {
                        "label": "•",
                        "text": "Whether FS comply with **accounting standards** (Sec. 133); whether FS give **true and fair** view",
                    },
                    {
                        "label": "•",
                        "text": "Observations / comments on financial transactions / matters with adverse effect on functioning; any qualification / reservation / adverse remark on maintenance of accounts",
                    },
                    {
                        "label": "•",
                        "text": "Whether company has adequate **IFC** with reference to FS and operating effectiveness (Sec. 143(3)(i) as applicable)",
                    },
                    {
                        "label": "•",
                        "text": "Other matters prescribed — incl. directors' disqualification, pending litigations impact, etc. as applicable under Rules",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Sec. 143(12) — Reporting on Fraud",
            data={
                "main": "Reporting to Central Government when auditor has reason to believe offence of **fraud** is being or has been committed",
                "subs": [
                    "Read with Rule 13 of Companies (Audit and Auditors) Rules",
                    "Threshold / manner of reporting as prescribed (to CG / to Board / Audit Committee depending on amount)",
                    "Also linked to CARO 2020 para 3(xi) reporting on fraud",
                    "Coordinate with other reporting responsibilities under Companies Act & CARO",
                ],
            },
        ),
        # ════════════ CARO 2020 ════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="CARO 2020 — Applicability",
            data={
                "main": "Companies (Auditor's Report) Order, 2020 — under Sec. **143(11)**",
                "subs": [
                    "Applies to every company incl. foreign company **except**: banking; insurance; Sec. 8 licensed; OPC; small company",
                    "Also except private company (not subsidiary/holding of public co.) with paid-up capital & reserves ≤ Rs. 1 crore, borrowings ≤ Rs. 1 crore at any time, and total revenue ≤ Rs. 10 crore during the FY",
                    "Report under Sec. 143 shall contain matters in paragraphs 3 & 4 as applicable",
                    "**Not** applicable to auditor's report on consolidated FS except clause (xxi) of para 3",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="CARO 2020 — Key Clauses (i)–(iv)",
            data={
                "columns": [
                    {
                        "heading": "(i) PPE / Intangibles",
                        "items": [
                            "Proper records — PPE & intangibles",
                            "Physical verification at reasonable intervals; discrepancies dealt with",
                            "Title deeds of immovable properties in company's name",
                            "Revaluation by Registered Valuer; ≥10% change disclosed",
                            "Benami property proceedings & disclosure",
                        ],
                    },
                    {
                        "heading": "(ii)–(iv)",
                        "items": [
                            "(ii) Inventory PV; ≥10% discrepancies; WC limits > Rs. 5 cr — quarterly returns vs books",
                            "(iii) Investments, guarantees, loans/advances — aggregates, terms, overdue, evergreening, demand loans",
                            "(iv) Compliance with Sec. **185 & 186**",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="split",
            title="CARO 2020 — Key Clauses (v)–(ix)",
            data={
                "columns": [
                    {
                        "heading": "(v)–(viii)",
                        "items": [
                            "(v) Deposits — RBI directives & Sec. 73–76 compliance; tribunal/RBI orders",
                            "(vi) Cost records u/s 148 — specified & maintained?",
                            "(vii) Statutory dues regularity; disputed dues & forum",
                            "(viii) Undisclosed income surrendered in tax assessments — properly recorded?",
                        ],
                    },
                    {
                        "heading": "(ix) Borrowings",
                        "items": [
                            "Default in repayment of loans / interest — period & amount",
                            "Wilful defaulter declaration?",
                            "Term loans used for purpose obtained",
                            "Short-term funds used for long-term purposes?",
                            "Funds taken to meet obligations of subsidiaries / JVs / associates",
                            "Loans on pledge of securities of subsidiaries / JVs / associates",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="CARO 2020 — Other Frequently Tested Clauses",
            data={
                "main": "Selected further matters in paragraph 3",
                "subs": [
                    "(x) Moneys raised by IPO/FPO/preferential allotment / private placement — application; compliance Sec. 42 & 62",
                    "(xi) Frauds noticed/reported; whistle-blower complaints considered",
                    "(xii) Nidhi company compliance",
                    "(xiii) Related party transactions — Sec. 177 & 188 compliance & disclosure",
                    "(xiv) Internal audit system — whether commensurate; reports considered by statutory auditor",
                    "(xv) Non-cash transactions with directors etc. — Sec. 192",
                    "(xvii) Cash losses; (xviii) resignation of statutory auditor; (xix) material uncertainty on meeting liabilities; (xx) CSR transfer; (xxi) qualifications in CFS component reports",
                ],
            },
        ),
        ChartPage(
            kind="chain",
            title="Audit Report — Bird's Eye Flow",
            data={
                "boxes": [
                    "**SA 700** — form opinion from evidence & evaluations → written report with prescribed elements",
                    "Material misstatement or inability to obtain SAAE → **SA 705** (Qualified / Adverse / Disclaimer)",
                    "Additional spotlight without modifying opinion → **SA 706** (EOM / OM); significant audit matters → **SA 701** (KAMs)",
                    "Components / shared work → **SA 600** / **SA 299**; company audits also → Sec. **143** + **CARO 2020** annexure",
                ]
            },
        ),
    ]

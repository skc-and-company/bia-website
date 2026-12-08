"""Ch. 7 — Completion and Review chart pages."""

CHAPTER_NO = 7
CHAPTER_TITLE = "Completion and Review"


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
                        "text": "Subsequent Events — SA 560",
                        "subs": ["Two types of events", "Procedures up to report date", "Facts after report / after issue"],
                    },
                    {
                        "num": "II",
                        "text": "Going Concern — SA 570",
                        "subs": ["Management assessment", "Material uncertainty", "Report implications"],
                    },
                    {
                        "num": "III",
                        "text": "Evaluation of Misstatements — SA 450",
                        "subs": ["Accumulate", "Communicate & correct", "Uncorrected → TCWG / WR"],
                    },
                    {
                        "num": "IV",
                        "text": "Written Representations — SA 580",
                        "subs": ["Necessary evidence", "Management responsibilities", "Disclaimer if not provided"],
                    },
                    {
                        "num": "V",
                        "text": "Communication with TCWG — SA 260",
                        "subs": ["Responsibilities & scope", "Significant findings", "Independence (listed)"],
                    },
                    {
                        "num": "VI",
                        "text": "Deficiencies in Internal Control — SA 265",
                        "subs": ["Deficiency vs significant deficiency", "Communicate in writing"],
                    },
                ]
            },
        ),
        # ════════════ SA 560 ══════════════════════════════════════
        ChartPage(
            kind="hub",
            title="Subsequent Events — Meaning",
            data={
                "common": "**Subsequent events** = events occurring between the date of the FS and the date of the auditor's report, **and** facts that become known to the auditor after the date of the auditor's report",
                "spokes": [
                    "FRF ordinarily identifies **two types** of events",
                    "(a) Evidence of conditions that **existed** at the date of the FS",
                    "(b) Evidence of conditions that **arose after** the date of the FS",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Two Types of Subsequent Events (FRF)",
            data={
                "main": "Events after date of FS",
                "left_title": "Conditions existed at FS date",
                "left": [
                    "Insolvency of major debtor declared after FS date → evidence on **recoverability**",
                    "Legal claim settled at reduced amount → evidence on **adjustment of provision**",
                ],
                "right_title": "Conditions arose after FS date",
                "right": [
                    "Issue of new share capital",
                    "Planned merger of the company",
                    "Destruction of substantial inventories due to fire after FS date",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SA 560 — Objectives of the Auditor",
            data={
                "main": "**SA 560** — auditor's responsibilities relating to subsequent events",
                "subs": [
                    "(a) Obtain **SAAE** that events between FS date and report date requiring adjustment / disclosure are **appropriately reflected**",
                    "(b) Respond appropriately to facts known after report date that, had they been known then, may have caused the auditor to **amend** the report",
                ],
            },
        ),
        ChartPage(
            kind="table",
            title="SA 560 — Three Time Windows & Auditor's Duty",
            data={
                "headers": ["Time window", "Auditor's duty"],
                "col_weights": [1.4, 2.8],
                "font_size": 8.2,
                "rows": [
                    [
                        "Events up to the **date of the auditor's report** (from date of FS)",
                        "Perform procedures to obtain **SAAE** that subsequent events requiring adjustment / disclosure are appropriately reflected in FS",
                    ],
                    [
                        "Facts known **after the report date** but **before FS are issued**",
                        "No obligation to perform further procedures; but if fact becomes known that may have caused amendment of report → discuss with management / **TCWG**; determine whether FS need amendment; respond to how management addresses it",
                    ],
                    [
                        "Facts known **after the FS have been issued**",
                        "No obligation to perform procedures after FS issued; but if fact becomes known that may have caused amendment of report → discuss with management / **TCWG**; determine whether FS need amendment; take further action as appropriate (incl. when management does / does not amend)",
                    ],
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Procedures — FS Date to Report Date",
            data={
                "intro": "Perform procedures covering the period from FS date to report date (or as near as practicable). Nature & extent based on risk assessment. Include:",
                "points": [
                    {
                        "label": "(a)",
                        "text": "Obtain understanding of any procedures **management** has established to ensure subsequent events are identified",
                    },
                    {
                        "label": "(b)",
                        "text": "**Inquire** of management and, where appropriate, **TCWG** whether any subsequent events have occurred which might affect the FS",
                    },
                    {
                        "label": "(c)",
                        "text": "Read **minutes** of meetings of owners / management / TCWG held after FS date; inquire about meetings without minutes",
                    },
                    {
                        "label": "(d)",
                        "text": "Read the entity's latest subsequent **interim FS**, if any (also budgets / post-date accounting records)",
                    },
                    {
                        "label": "•",
                        "text": "Request **written representation** (SA 580) that all subsequent events requiring adjustment / disclosure have been adjusted or disclosed",
                    },
                ],
            },
        ),
        ChartPage(
            kind="chain",
            title="Facts After Report Date but Before FS Issued",
            data={
                "boxes": [
                    "Auditor has **no obligation** to perform audit procedures after the date of the auditor's report",
                    "But if a fact becomes known that may have caused amendment of the report → **Discuss** with management / TCWG; determine whether FS need amendment; inquire how management intends to address",
                    "If management **amends** FS → carry out necessary procedures on amendment; extend subsequent-event procedures to date of **new** report; provide new report (not dated earlier than approval of amended FS)",
                    "Where amendment may be restricted → additional date on report, or EOM / Other Matter stating procedures restricted to that amendment",
                ]
            },
        ),
        ChartPage(
            kind="chain",
            title="Facts Known After the FS Have Been Issued",
            data={
                "boxes": [
                    "Auditor has **no obligation** to perform any audit procedures regarding FS after the FS have been issued",
                    "If a fact becomes known that, had it been known at report date, may have caused amendment of the report → **Discuss** with management and, where appropriate, **TCWG**",
                    "Determine whether FS need amendment; inquire how management intends to address the matter in the FS",
                    "If management **amends** FS → carry out necessary procedures; review management's actions to inform anyone in receipt of previously issued FS; provide new / amended report as appropriate",
                    "If management does **not** amend FS when auditor believes they should → notify management / **TCWG** that auditor will seek to prevent future reliance on the auditor's report; take further appropriate action",
                ]
            },
        ),
        ChartPage(
            kind="hub",
            title="'Date the FS are Issued'",
            data={
                "common": "Date the auditor's report and audited FS are **made available to third parties** (may be filing date with a regulatory authority)",
                "spokes": [
                    "Audited FS cannot be issued without an auditor's report",
                    "Issue date must be at or later than report date **and** at or later than date report is provided to the entity",
                ],
            },
        ),
        # ════════════ SA 570 ══════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="Going Concern — Meaning & Significance",
            data={
                "main": "Going concern is one of the **fundamental accounting assumptions**",
                "subs": [
                    "Enterprise viewed as continuing in operation for the **foreseeable future**",
                    "Neither intention nor necessity of liquidation or of **curtailing materially** the scale of operations",
                    "When GC basis appropriate → assets & liabilities recorded on basis entity will **realise assets and discharge liabilities** in normal course of business",
                    "When not viewed as GC → FS prepared on **liquidation basis** (e.g., inventories written down)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SA 570 — Objectives of the Auditor",
            data={
                "main": "**SA 570** — responsibilities relating to going concern and implications for the auditor's report",
                "subs": [
                    "(a) Obtain **SAAE** and conclude on appropriateness of management's use of **GC basis of accounting**",
                    "(b) Conclude whether a **material uncertainty** exists that may cast significant doubt on ability to continue as a going concern",
                    "(c) **Report** in accordance with this SA",
                ],
                "note": "Absence of reference to material uncertainty in the report is **not a guarantee** of ability to continue as a going concern (inherent limitations — SA 200)",
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Responsibility for GC Assessment",
            data={
                "main": "Who assesses going concern?",
                "left_title": "Management",
                "left": [
                    "Must assess entity's ability to continue as GC **even if FRF has no explicit requirement**",
                    "Judgement at a point in time about inherently uncertain future outcomes",
                ],
                "right_title": "Auditor",
                "right": [
                    "Obtain SAAE on appropriateness of management's use of GC basis",
                    "Conclude whether **material uncertainty** exists",
                    "Responsibilities exist even if FRF has no explicit management assessment requirement",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Events / Conditions Casting Significant Doubt",
            data={
                "columns": [
                    {
                        "heading": "Financial",
                        "items": [
                            "Net liability / net current liability",
                            "Fixed-term borrowings maturing without renewal prospects",
                            "Withdrawal of financial support",
                            "Negative operating cash flows",
                            "Adverse key financial ratios",
                            "Substantial operating losses",
                            "Inability to pay creditors / comply with loan terms",
                            "Change to COD with suppliers",
                        ],
                    },
                    {
                        "heading": "Operating",
                        "items": [
                            "Intention to liquidate / cease operations",
                            "Loss of key management without replacement",
                            "Loss of major market / customer / licence / supplier",
                            "Labour difficulties",
                            "Shortages of important supplies",
                            "Emergence of highly successful competitor",
                        ],
                    },
                    {
                        "heading": "Other",
                        "items": [
                            "Non-compliance with capital / regulatory requirements",
                            "Pending legal / regulatory proceedings",
                            "Adverse changes in law / policy",
                            "Uninsured / underinsured catastrophes",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Additional Procedures When Events / Conditions Identified",
            data={
                "main": "Obtain SAAE to determine whether a **material uncertainty** exists — including mitigating factors",
                "subs": [
                    "If management has not assessed → **request** management to make its assessment",
                    "Evaluate management's **plans for future actions** — likelihood of improving situation; feasibility",
                    "If cash-flow forecast is significant → evaluate reliability of data & support for assumptions",
                    "Consider additional facts since date of management's assessment",
                    "Request **written representations** on plans for future actions and feasibility",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Auditor's Conclusions on Going Concern",
            data={
                "intro": "Conclude whether, in the auditor's judgement, a **material uncertainty** exists:",
                "points": [
                    {
                        "label": "•",
                        "text": "A material uncertainty exists when magnitude of potential impact and likelihood of occurrence are such that **appropriate disclosure** of the nature and implications is necessary",
                    },
                    {
                        "label": "•",
                        "text": "If GC basis appropriate but material uncertainty exists → determine whether FS **adequately disclose** principal events/conditions, management's plans, and clearly that a material uncertainty exists",
                    },
                    {
                        "label": "•",
                        "text": "If events/conditions identified but **no** material uncertainty → evaluate adequacy of disclosures under applicable FRF",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="GC — Implications for Auditor's Report",
            data={
                "main": "Reporting outcomes under SA 570",
                "subs": [
                    "GC basis **inappropriate** → express an **adverse opinion**",
                    "GC appropriate + material uncertainty + **adequate disclosure** → unmodified opinion + separate section **'Material Uncertainty Related to Going Concern'**",
                    "GC appropriate + material uncertainty + **inadequate disclosure** → **qualified or adverse** opinion (SA 705); state MU not adequately disclosed in Basis for Opinion",
                    "Management **unwilling** to make/extend assessment → consider **qualified opinion or disclaimer** (inability to obtain SAAE)",
                ],
            },
        ),
        # ════════════ SA 450 ══════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="SA 450 — Evaluation of Misstatements",
            data={
                "main": "**SA 450** — evaluate effect of identified misstatements on the audit and of **uncorrected misstatements** on the FS",
                "subs": [
                    "Objective (a): effect of identified misstatements **on the audit**",
                    "Objective (b): effect of uncorrected misstatements, if any, **on the FS**",
                    "**Uncorrected misstatements** = accumulated during audit and not corrected",
                    "Accumulate misstatements other than those that are **clearly trivial**",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="When to Revise Strategy / Plan (SA 450)",
            data={
                "main": "Determine whether overall audit strategy and plan need revision if",
                "left_title": "(a) Nature & circumstances",
                "left": [
                    "Nature of identified misstatements / circumstances indicate **other misstatements** may exist that, aggregated, could be material",
                ],
                "right_title": "(b) Approaching materiality",
                "right": [
                    "Aggregate of misstatements accumulated during the audit **approaches materiality** (SA 320)",
                ],
            },
        ),
        ChartPage(
            kind="chain",
            title="Communication & Correction of Misstatements",
            data={
                "boxes": [
                    "Communicate on a **timely basis** all accumulated misstatements with appropriate level of management (unless prohibited) and **request correction**",
                    "If management refuses to correct some/all → obtain understanding of **reasons**; take into account when evaluating whether FS as a whole are free from material misstatement",
                    "Prior to evaluating uncorrected misstatements → **reassess materiality** (SA 320) for actual financial results",
                    "Determine whether uncorrected misstatements are material **individually or in aggregate** (size, nature, prior-period effects)",
                    "Communicate uncorrected misstatements to **TCWG**; identify material ones individually; request correction; obtain **WR** that effects are immaterial",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Documentation — Misstatements (SA 450)",
            data={
                "main": "Audit documentation shall include",
                "subs": [
                    "Amount below which misstatements regarded as **clearly trivial**",
                    "All misstatements accumulated and **whether corrected**",
                    "Auditor's conclusion whether uncorrected misstatements are material individually/in aggregate, and **basis** for that conclusion",
                ],
            },
        ),
        # ════════════ SA 580 ══════════════════════════════════════
        ChartPage(
            kind="hub",
            title="Written Representations — Meaning",
            data={
                "common": "A **written representation** is a written statement by management provided to the auditor to confirm certain matters or to support other audit evidence",
                "spokes": [
                    "Do **not** include FS, the assertions therein, or supporting books and records",
                    "WR are **audit evidence** — necessary information the auditor requires",
                    "Do **not** provide SAAE **on their own** about any matters with which they deal",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SA 580 — Objectives of the Auditor",
            data={
                "main": "**SA 580** — obtain written representations from management / TCWG",
                "subs": [
                    "(a) Obtain WR that management believes it has fulfilled responsibility for **preparation of FS** and **completeness of information** provided",
                    "(b) Support other audit evidence relevant to FS / specific assertions by WR, if necessary or required by other SAs",
                    "(c) **Respond appropriately** to WR provided — or if requested WR not provided",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="WR about Management's Responsibilities",
            data={
                "main": "Confirmation of fulfilment of management's responsibilities",
                "left_title": "(I) Preparation of FS",
                "left": [
                    "WR that management has fulfilled responsibility for preparation of FS in accordance with applicable **FRF** (incl. fair presentation, where relevant) as set out in engagement terms",
                ],
                "right_title": "(II) Information & completeness",
                "right": [
                    "Provided auditor with all relevant information and access as agreed in engagement terms",
                    "**All transactions** have been recorded and are reflected in the FS",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Date of & Period Covered by WR",
            data={
                "intro": "Key rules on dating and reliability:",
                "points": [
                    {
                        "label": "•",
                        "text": "Date of WR shall be as near as practicable to, but **not after**, the date of the auditor's report",
                    },
                    {
                        "label": "•",
                        "text": "WR shall be for **all FS and period(s)** referred to in the auditor's report",
                    },
                    {
                        "label": "•",
                        "text": "If concerns about competence / integrity / ethical values / diligence of management → determine effect on **reliability** of representations and evidence generally",
                    },
                    {
                        "label": "•",
                        "text": "If WR inconsistent with other evidence → attempt to resolve; if unresolved → reconsider assessment of management and effect on reliability",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="WR Not Provided / Not Reliable → Disclaimer",
            data={
                "main": "If management does not provide requested WR",
                "subs": [
                    "(a) Discuss the matter with management",
                    "(b) Re-evaluate integrity of management and effect on reliability of representations / evidence",
                    "(c) Take appropriate actions incl. possible effect on opinion (SA 705) — regard to **disclaimer**",
                ],
                "note": "Auditor shall **disclaim an opinion** if: sufficient doubt about integrity such that WR on management responsibilities are not reliable; **OR** management does not provide those WR on preparation of FS and completeness of information / transactions",
            },
        ),
        # ════════════ SA 260 ══════════════════════════════════════
        ChartPage(
            kind="hub",
            title="Those Charged with Governance (TCWG)",
            data={
                "common": "**TCWG** = the person(s) or organisation(s) with responsibility for overseeing the strategic direction of the entity and obligations related to the accountability of the entity",
                "spokes": [
                    "Includes overseeing the **financial reporting process**",
                    "For some entities — governance structures include board of directors / audit committee",
                    "Auditor shall determine the **appropriate person(s)** within the governance structure with whom to communicate",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SA 260 — Objectives of the Auditor",
            data={
                "main": "**SA 260** — communication with TCWG in an audit of FS",
                "subs": [
                    "(a) Communicate clearly the auditor's **responsibilities** and overview of planned **scope and timing**",
                    "(b) Obtain from TCWG information **relevant to the audit**",
                    "(c) Provide TCWG with **timely observations** significant to oversight of financial reporting process",
                    "(d) Promote effective **two-way communication**",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Matters to be Communicated (SA 260)",
            data={
                "intro": "Auditor shall communicate with TCWG:",
                "points": [
                    {
                        "label": "(a)",
                        "text": "Auditor's responsibilities — forming/expressing opinion on FS prepared by management with TCWG oversight; audit does **not relieve** management or TCWG of their responsibilities",
                    },
                    {
                        "label": "(b)",
                        "text": "Overview of planned **scope and timing**, including communicating about **significant risks** identified",
                    },
                    {
                        "label": "(c)",
                        "text": "**Significant findings**: qualitative aspects of accounting practices; significant difficulties; significant matters discussed with management; WR requested; circumstances affecting form/content of report; other significant matters relevant to oversight",
                    },
                    {
                        "label": "(d)",
                        "text": "**Listed entities** — statement on compliance with ethical requirements regarding **independence**; relationships/fees that may bear on independence; related **safeguards**",
                    },
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Communication Process (SA 260)",
            data={
                "main": "Form, timing and expected general content",
                "left_title": "In writing when",
                "left": [
                    "Communicate significant findings in writing if oral communication would **not be adequate**",
                    "Independence communications for listed entities shall be in writing",
                ],
                "right_title": "Timing",
                "right": [
                    "Communicate with TCWG on a **timely basis**",
                    "Evaluate whether two-way communication has been **adequate** for the purpose of the audit",
                ],
            },
        ),
        # ════════════ SA 265 ══════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="SA 265 — Why Communicate Significant Deficiencies?",
            data={
                "main": "Communicating significant deficiencies in internal control **in writing** to TCWG",
                "subs": [
                    "Reflects the **importance** of these matters",
                    "Assists TCWG in fulfilling their **oversight responsibilities**",
                    "Auditor obtains understanding of IC relevant to the audit (risk assessment) — **not** for opinion on effectiveness of IC",
                    "Deficiencies may be identified during risk assessment **or at any other stage**",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Deficiency vs Significant Deficiency",
            data={
                "main": "Definitions (SA 265)",
                "left_title": "Deficiency in IC",
                "left": [
                    "Control designed/implemented/operated so it is unable to prevent, or detect & correct, misstatements on a timely basis",
                    "**OR** a control necessary to prevent / detect & correct misstatements on a timely basis is **missing**",
                ],
                "right_title": "Significant deficiency",
                "right": [
                    "A deficiency or combination of deficiencies that, in the auditor's **professional judgement**, is of sufficient importance to merit the attention of **TCWG**",
                    "Depends on likelihood a misstatement could occur and potential magnitude — may exist even if **no misstatement** identified",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Indicators of Significant Deficiencies",
            data={
                "main": "Examples of indicators",
                "subs": [
                    "Evidence of **ineffective control environment** (e.g., management fraud not prevented; failure to remediate previously communicated significant deficiencies)",
                    "Absence / ineffective entity **risk assessment process**",
                    "Ineffective response to identified **significant risks**",
                    "Misstatements detected by auditor not prevented / detected & corrected by entity's IC",
                    "Material misstatement due to error/fraud disclosed as **prior period items**",
                    "Management's inability to oversee preparation of the FS",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Communication Requirements (SA 265)",
            data={
                "intro": "Auditor shall:",
                "points": [
                    {
                        "label": "•",
                        "text": "Communicate in writing significant deficiencies identified during the audit to **TCWG** on a timely basis",
                    },
                    {
                        "label": "•",
                        "text": "Communicate to **management** at an appropriate level of responsibility on a timely basis: in writing, significant deficiencies that the auditor has communicated or intends to communicate to TCWG (unless inappropriate); and other deficiencies that merit management's attention",
                    },
                    {
                        "label": "•",
                        "text": "Written communication of significant deficiencies shall include a description of the deficiencies and an explanation of their **potential effects**; sufficient information to enable understanding of the purpose of the communication",
                    },
                ],
            },
        ),
    ]

"""Ch. 6 — Audit Documentation (SA 230) chart pages."""

CHAPTER_NO = 6
CHAPTER_TITLE = "Audit Documentation"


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
                        "text": "Audit Documentation (SA 230)",
                        "subs": [
                            "Definition — working papers",
                            "Objective of the auditor",
                            "Nature of documentation",
                        ],
                    },
                    {
                        "num": "II",
                        "text": "Purpose of Audit Documentation",
                        "subs": [
                            "Plan & perform",
                            "Supervise & review",
                            "Accountability / QC / inspections",
                        ],
                    },
                    {
                        "num": "III",
                        "text": "Form, Content & Extent",
                        "subs": [
                            "Experienced auditor test",
                            "What to record",
                            "Factors affecting extent",
                        ],
                    },
                    {
                        "num": "IV",
                        "text": "Examples & Timely Preparation",
                        "subs": ["What to include / exclude", "Prepare on timely basis"],
                    },
                    {
                        "num": "V",
                        "text": "Audit File & Final Assembly",
                        "subs": ["≤ 60 days", "Administrative changes only", "Retention ≥ 7 years"],
                    },
                    {
                        "num": "VI",
                        "text": "Significant Matters & Completion Memo",
                        "subs": ["Professional judgements", "Completion memorandum"],
                    },
                    {
                        "num": "VII",
                        "text": "Ownership of Audit Documentation",
                        "subs": ["Property of the auditor (SQC 1)", "Discretionary sharing with client"],
                    },
                ]
            },
        ),
        # ── SA 230 scope ──────────────────────────────────────────
        ChartPage(
            kind="cascade",
            title="SA 230 — Audit Documentation",
            data={
                "main": "**SA 230** deals with the auditor's responsibility to prepare audit documentation for an audit of FS",
                "subs": [
                    "Adapted as necessary for audits of other historical financial information",
                    "Specific documentation requirements of **other SAs do not limit** application of SA 230",
                    "Laws or regulations may establish **additional** documentation requirements",
                ],
            },
        ),
        # ── Definition ────────────────────────────────────────────
        ChartPage(
            kind="hub",
            title="Definition of Audit Documentation",
            data={
                "common": "Audit Documentation = record of audit procedures performed, relevant audit evidence obtained, and conclusions the auditor reached",
                "spokes": [
                    "Also called **working papers** or **work papers**",
                    "May be on paper, electronic or other media",
                    "Not a substitute for the entity's accounting records",
                ],
            },
        ),
        # ── Objective (bilateral) ─────────────────────────────────
        ChartPage(
            kind="bilateral",
            title="Objective of the Auditor (SA 230)",
            data={
                "main": "Prepare documentation that provides",
                "left_title": "(a) Basis for report",
                "left": [
                    "A **sufficient and appropriate record** of the basis for the auditor's report",
                ],
                "right_title": "(b) Evidence of compliance",
                "right": [
                    "Evidence that the audit was **planned and performed** in accordance with SAs and applicable legal & regulatory requirements",
                ],
            },
        ),
        # ── Nature ────────────────────────────────────────────────
        ChartPage(
            kind="bilateral",
            title="Nature of Audit Documentation",
            data={
                "main": "Audit documentation provides",
                "left_title": "(a)",
                "left": [
                    "Evidence of the auditor's basis for a conclusion about achievement of the **overall objectives** of the auditor",
                ],
                "right_title": "(b)",
                "right": [
                    "Evidence that the audit was planned and performed in accordance with **SAs** and applicable legal & regulatory requirements",
                ],
            },
        ),
        # ── Purpose ───────────────────────────────────────────────
        ChartPage(
            kind="cascade",
            title="Purpose of Audit Documentation",
            data={
                "main": "Purposes of audit documentation",
                "subs": [
                    "Assisting the engagement team to **plan and perform** the audit",
                    "Assisting members to **direct, supervise** and discharge **review** responsibilities",
                    "Enabling the engagement team to be **accountable** for its work",
                    "Retaining a record of matters of **continuing significance** to future audits",
                    "Enabling **quality control reviews and inspections** as per **SQC 1**",
                    "Enabling **external inspections** under applicable legal / regulatory requirements",
                ],
            },
        ),
        # ── Experienced auditor test ──────────────────────────────
        ChartPage(
            kind="cascade",
            title="Form, Content & Extent — Experienced Auditor Test",
            data={
                "main": "Documentation shall be **sufficient** to enable an **experienced auditor**, having no previous connection with the audit, to understand",
                "subs": [
                    "(a) **Nature, timing and extent** of the audit procedures performed",
                    "(b) **Results** of procedures and the **audit evidence** obtained",
                    "(c) **Significant matters** arising, conclusions reached, and significant **professional judgements** made",
                ],
            },
        ),
        # ── What to record ────────────────────────────────────────
        ChartPage(
            kind="points",
            title="Documenting Nature, Timing & Extent",
            data={
                "intro": "In documenting NTE of procedures performed, the auditor shall record:",
                "points": [
                    {
                        "label": "(a)",
                        "text": "The **identifying characteristics** of the specific items or matters tested",
                    },
                    {
                        "label": "(b)",
                        "text": "**Who performed** the audit work and the **date** such work was completed",
                    },
                    {
                        "label": "(c)",
                        "text": "**Who reviewed** the audit work performed and the **date and extent** of such review",
                    },
                    {
                        "label": "•",
                        "text": "Document discussions of significant matters with management, **TCWG**, and others — nature, when, and with whom",
                    },
                    {
                        "label": "•",
                        "text": "If information is **inconsistent** with the auditor's final conclusion on a significant matter — document **how the inconsistency was addressed**",
                    },
                ],
            },
        ),
        # ── Factors ───────────────────────────────────────────────
        ChartPage(
            kind="cascade",
            title="Factors Affecting Form, Content & Extent",
            data={
                "main": "Form, content and extent of audit documentation depend on",
                "subs": [
                    "Size and **complexity** of the entity",
                    "Nature of the audit procedures to be performed",
                    "Identified **risks of material misstatement**",
                    "Significance of the audit evidence obtained",
                    "Nature and extent of **exceptions** identified",
                    "Need to document a conclusion not readily determinable from the work papers",
                    "The audit **methodology and tools** used",
                ],
            },
        ),
        # ── Examples include / exclude ────────────────────────────
        ChartPage(
            kind="split",
            title="Examples of Audit Documentation",
            data={
                "columns": [
                    {
                        "heading": "INCLUDE",
                        "items": [
                            "Audit programmes",
                            "Analyses",
                            "Issues memoranda",
                            "Summaries of significant matters",
                            "Letters of confirmation & representation",
                            "Checklists",
                            "Correspondence (incl. e-mail) on significant matters",
                            "Copies of entity's significant contracts / agreements",
                        ],
                    },
                    {
                        "heading": "NEED NOT INCLUDE",
                        "items": [
                            "Superseded drafts of working papers & FS",
                            "Notes reflecting incomplete / preliminary thinking",
                            "Previous copies corrected for typographical errors",
                            "Duplicates of documents",
                        ],
                    },
                ]
            },
        ),
        # ── Timely preparation ────────────────────────────────────
        ChartPage(
            kind="chain",
            title="Timely Preparation of Audit Documentation",
            data={
                "boxes": [
                    "Auditor shall prepare audit documentation on a **timely basis**",
                    "Timely documentation enhances **quality** of the audit and facilitates effective **review & evaluation** before the report is finalised",
                    "Documentation prepared **after** the audit work has been performed is likely to be **less accurate** than documentation prepared at the time such work is performed",
                ]
            },
        ),
        # ── Audit file ────────────────────────────────────────────
        ChartPage(
            kind="hub",
            title="Audit File",
            data={
                "common": "Audit file = one or more folders or other storage media, in physical or electronic form, containing the records that comprise the audit documentation for a specific engagement",
                "spokes": [
                    "Assemble documentation in an audit file",
                    "Complete administrative assembly of the **final audit file** on a timely basis after the date of the auditor's report",
                ],
            },
        ),
        # ── Assembly ──────────────────────────────────────────────
        ChartPage(
            kind="cascade",
            title="Assembly of the Final Audit File",
            data={
                "main": "**SQC 1** requires firms to establish policies for timely completion of assembly of audit files",
                "subs": [
                    "Appropriate time limit: ordinarily **not more than 60 days** after the date of the auditor's report",
                    "Assembly is an **administrative process** — no new audit procedures or new conclusions",
                    "After assembly completed — **shall not delete or discard** documentation before end of retention period",
                    "Retention period ordinarily **no shorter than seven years** from date of auditor's report (or later group auditor's report)",
                ],
                "note": "Administrative changes during assembly may include: deleting superseded docs; sorting / cross-referencing; signing off completion checklists; documenting evidence obtained & agreed before report date",
            },
        ),
        # ── Significant matters ───────────────────────────────────
        ChartPage(
            kind="cascade",
            title="Documentation of Significant Matters",
            data={
                "main": "Examples of **significant matters**",
                "subs": [
                    "Matters that give rise to **significant risks**",
                    "Results indicating FS could be **materially misstated**, or need to revise RoMM assessment / responses",
                    "Circumstances causing **significant difficulty** in applying necessary procedures",
                    "Findings that could result in a **modification** to the opinion or inclusion of an **Emphasis of Matter** paragraph",
                ],
                "note": "An important factor in determining form, content & extent is the extent of **professional judgement** exercised",
            },
        ),
        # ── Professional judgement examples ───────────────────────
        ChartPage(
            kind="points",
            title="Documenting Significant Professional Judgements",
            data={
                "intro": "Examples of circumstances where documentation relating to use of professional judgement is appropriate (where matters & judgements are significant):",
                "points": [
                    {
                        "label": "1.",
                        "text": "Rationale for conclusion when a requirement says auditor **'shall consider'** certain information / factors, and that consideration is significant",
                    },
                    {
                        "label": "2.",
                        "text": "Basis for conclusion on **reasonableness** of areas of subjective judgements (e.g., significant accounting estimates)",
                    },
                    {
                        "label": "3.",
                        "text": "Basis for conclusions about **authenticity of a document** when further investigation is undertaken (expert / confirmation procedures)",
                    },
                ],
            },
        ),
        # ── Completion memorandum ────────────────────────────────
        ChartPage(
            kind="cascade",
            title="Completion Memorandum / Audit Documentation Summary",
            data={
                "main": "Auditor may prepare & retain a summary (**completion memorandum**) describing",
                "subs": [
                    "The **significant matters** identified during the audit",
                    "**How they were addressed**",
                ],
                "note": "Facilitates effective & efficient **reviews and inspections**, especially for large & complex audits; assists consideration of whether any individual SA objective cannot be achieved",
            },
        ),
        # ── Ownership ─────────────────────────────────────────────
        ChartPage(
            kind="hub",
            title="Ownership of Audit Documentation",
            data={
                "main": "**SQC 1**",
                "common": "Unless otherwise specified by law or regulation, **audit documentation is the property of the auditor**",
                "spokes": [
                    "Auditor may, at his **discretion**, make portions / extracts available to clients",
                    "Provided disclosure does **not undermine validity** of work performed",
                    "In assurance engagements — must not undermine **independence** of auditor or personnel",
                ],
            },
        ),
    ]

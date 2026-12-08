"""Chapter 4 — Audit Evidence (ICAI wording → RJ chart style)."""

from chartbook.engine.charts import ChartPage

CHAPTER_NO = 4
CHAPTER_TITLE = "Audit Evidence"


def get_charts():
    return [
        # ========== OVERVIEW ==========
        ChartPage(
            kind="overview",
            title="Chapter Overview",
            data={
                "items": [
                    {
                        "num": "I",
                        "text": "Audit Evidence (SA 500)",
                        "subs": ["SAAE", "Relevance & Reliability", "Procedures", "Assertions"],
                    },
                    {
                        "num": "II",
                        "text": "Specific Considerations (SA 501)",
                        "subs": ["Inventory", "Litigation & claims", "Segment info"],
                    },
                    {
                        "num": "III",
                        "text": "External Confirmations (SA 505)",
                    },
                    {
                        "num": "IV",
                        "text": "Opening Balances — Initial Engagements (SA 510)",
                    },
                    {
                        "num": "V",
                        "text": "Analytical Procedures (SA 520)",
                    },
                    {
                        "num": "VI",
                        "text": "Audit Sampling (SA 530)",
                    },
                    {
                        "num": "VII",
                        "text": "Related Parties (SA 550) & Internal Auditors (SA 610)",
                    },
                ]
            },
        ),
        # ========== SA 500 ==========
        ChartPage(
            kind="chain",
            title="Meaning of Audit Evidence (SA 500)",
            data={
                "boxes": [
                    "**Audit evidence** = information used by the auditor in arriving at the conclusions on which the auditor’s opinion is based",
                    "Includes both information contained in the **accounting records** underlying the FS **and other information**",
                    "Auditor shall design & perform audit procedures to obtain **SAAE** to be able to draw reasonable conclusions",
                ]
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Types of Audit Evidence",
            data={
                "main": "Classification of audit evidence",
                "left_title": "By nature",
                "right_title": "By source",
                "left": [
                    "**Visual** — e.g. observing physical verification of inventory by client’s staff",
                    "**Oral** — e.g. discussion with management & officers",
                    "**Documentary** — e.g. FD certificate, loan agreement, sales bill",
                ],
                "right": [
                    "**Internal** — originates within the organisation (sales invoice, GRN, cash memo, debit/credit notes)",
                    "**External** — originates outside the entity (supplier invoice, bank statement, debtor confirmation)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Relevance of Audit Evidence",
            data={
                "main": "Quality of all audit evidence is affected by **relevance** and **reliability** of the information upon which it is based",
                "subs": [
                    "**Relevance** deals with the logical connection with, or bearing upon, the purpose of the audit procedure and, where appropriate, the **assertion** under consideration",
                    "A given set of audit procedures may provide evidence relevant to certain assertions but not others",
                    "Designing substantive procedures includes identifying conditions relevant to purpose of procedure that constitute a misstatement",
                    "Designing TOC includes identifying conditions indicating performance of a control / deviation",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Reliability of Audit Evidence",
            data={
                "main": "Reliability influenced by **source**, **nature**, and circumstances under which obtained (incl. controls over preparation/maintenance)",
                "subs": [
                    "Generalisations about reliability are subject to important **exceptions**",
                    "Even external sources — circumstances may affect reliability",
                    "Evidence from independent external sources more reliable than internal (subject to exceptions)",
                    "Evidence generated internally more reliable when related **controls** are effective",
                    "Evidence obtained **directly** by auditor more reliable than obtained indirectly/by inference",
                    "Evidence in **documentary** form more reliable than oral; originals more reliable than copies/faxes",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Sufficient Appropriate Audit Evidence (SAAE)",
            data={
                "main": "Sufficiency and Appropriateness are **interrelated**",
                "left_title": "Sufficiency",
                "right_title": "Appropriateness",
                "left": [
                    "Measure of the **quantity** of audit evidence",
                    "Quantity affected by assessed risks of misstatement (higher risks → more evidence likely required)",
                    "Also affected by **quality** of evidence (higher quality → less may be required)",
                ],
                "right": [
                    "Measure of the **quality** of audit evidence",
                    "Its **relevance** and its **reliability** in providing support for the conclusions on which the auditor’s opinion is based",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Obtaining SAAE — Auditor’s Responsibility",
            data={
                "main": "Auditor shall design and perform audit procedures that are appropriate in the circumstances for the purpose of obtaining **SAAE**",
                "subs": [
                    "**SA 330** requires auditor to conclude whether **SAAE** has been obtained",
                    "Whether SAAE obtained to reduce audit risk to acceptably low level → enable auditor to draw reasonable conclusions → opinion",
                    "**SA 200** discusses nature of audit procedures, timeliness of financial reporting, balance between benefit & cost",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Judgement as to Sufficiency — Affected By",
            data={
                "main": "Auditor’s judgement as to sufficiency may be affected by factors including:",
                "subs": [
                    "Assessment of nature & degree of risk of misstatement at assertion & overall FS levels",
                    "Nature of accounting & IC systems including experience of effectiveness of IC",
                    "Materiality of item being examined",
                    "Experience gained during previous audits; results of audit procedures",
                    "Source & reliability of information available; persuasiveness of evidence",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Source of Audit Evidence — Key Ideas",
            data={
                "main": "Some evidence obtained by testing accounting records; more assurance from consistent evidence from different sources/nature",
                "subs": [
                    "Procedures: analysis & review; reperforming procedures in FR process; reconciling related types/applications of same information",
                    "May determine accounting records are internally consistent and agree to FS",
                    "More assurance from consistent evidence from **different sources** or of a **different nature** than from items considered individually",
                    "Information from independent sources may increase assurance from internal evidence",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Audit Procedures for Obtaining Evidence",
            data={
                "main": "Evidence to draw reasonable conclusions obtained by performing:",
                "left_title": "(a) RAP",
                "right_title": "(b) Further procedures",
                "left": [
                    "**Risk assessment procedures**",
                ],
                "right": [
                    "(i) **Tests of controls** — when required by SAs or when auditor chooses",
                    "(ii) **Substantive procedures** — tests of details + substantive analytical procedures",
                ],
            },
        ),
        ChartPage(
            kind="overview",
            title="Types of Audit Procedures (Techniques)",
            data={
                "items": [
                    {"num": "i", "text": "**Inspection** — records/documents or physical examination of an asset"},
                    {"num": "ii", "text": "**Observation** — looking at a process/procedure performed by others"},
                    {"num": "iii", "text": "**External Confirmation** — direct written response from third party"},
                    {"num": "iv", "text": "**Recalculation** — checking mathematical accuracy"},
                    {"num": "v", "text": "**Reperformance** — independent execution of procedures/controls"},
                    {"num": "vi", "text": "**Analytical Procedures** — evaluation via analysis of relationships"},
                    {"num": "vii", "text": "**Inquiry** — seeking information from knowledgeable persons"},
                ]
            },
        ),
        ChartPage(
            kind="split",
            title="Procedures — Quick Points",
            data={
                "columns": [
                    {
                        "heading": "Inspection / Observation",
                        "items": [
                            "Inspection reliability varies with nature, source & effectiveness of controls over internal documents",
                            "Observation provides evidence about performance of a process/procedure — limited to **point in time**; affected by being observed",
                        ],
                    },
                    {
                        "heading": "Confirmation / Recalc / Reperf",
                        "items": [
                            "External confirmation — high reliability when from independent source responding directly to auditor",
                            "Recalculation — manual or electronic",
                            "Reperformance — auditor’s independent execution of entity procedures/controls",
                        ],
                    },
                    {
                        "heading": "Analytical / Inquiry",
                        "items": [
                            "Analytical — plausible relationships among financial & non-financial data; also investigation of identified fluctuations",
                            "Inquiry — used extensively; alone usually does not provide SAAE of absence of material misstatement / operating effectiveness",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Nature and Timing of Audit Procedures",
            data={
                "main": "NTE of procedures responds to assessed RoMM",
                "subs": [
                    "**Nature** refers to purpose (TOC vs substantive) and type (inspection, observation, etc.)",
                    "**Timing** refers to when procedures are performed / period or date to which evidence applies",
                    "Certain procedures may be performed only at/after period end (e.g. agreeing FS to records; examining adjustments)",
                    "Higher RoMM → more persuasive evidence; may perform closer to period end; unannounced / unpredictable elements",
                ],
            },
        ),
        ChartPage(
            kind="chain",
            title="Assertions — Meaning",
            data={
                "boxes": [
                    "**Assertions** = representations by management, explicit or otherwise, embodied in the FS",
                    "Used by the auditor to consider the different types of potential **misstatements** that may occur",
                    "In representing FS are in accordance with applicable **FRF**, management makes assertions regarding recognition, measurement, presentation & disclosure",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Assertions — Classes of Transactions & Events",
            data={
                "main": "Assertions about COT and events for the period under audit",
                "subs": [
                    "**Occurrence** — transactions & events that have been recorded have occurred and pertain to the entity",
                    "**Completeness** — all transactions & events that should have been recorded have been recorded",
                    "**Accuracy** — amounts & other data relating to recorded transactions & events have been recorded appropriately",
                    "**Cut-off** — transactions & events have been recorded in the correct accounting period",
                    "**Classification** — transactions & events have been recorded in the proper accounts",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Assertions — Account Balances at Period End",
            data={
                "main": "Assertions about account balances at the period end",
                "subs": [
                    "**Existence** — assets, liabilities and equity interests exist",
                    "**Rights and obligations** — entity holds or controls rights to assets; liabilities are obligations of the entity",
                    "**Completeness** — all assets, liabilities and equity interests that should have been recorded have been recorded",
                    "**Valuation and allocation** — assets, liabilities and equity interests included in FS at appropriate amounts; any resulting valuation/allocation adjustments appropriately recorded",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Assertions — Presentation & Disclosure",
            data={
                "main": "Assertions about presentation and disclosure",
                "subs": [
                    "**Occurrence and rights & obligations** — disclosed events/transactions/matters have occurred and pertain to the entity",
                    "**Completeness** — all disclosures that should have been included have been included",
                    "**Classification and understandability** — financial information appropriately presented & described; disclosures clearly expressed",
                    "**Accuracy and valuation** — financial & other information disclosed fairly and at appropriate amounts",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit Trail",
            data={
                "main": "**Audit trail** = documented flow of a transaction",
                "subs": [
                    "Investigates how a source document was translated into an account entry and inserted into FS",
                    "Used as audit evidence to establish **authentication and integrity** of a transaction",
                    "Helps maintain record of system and user activity (e.g. bank log-on attempts & devices)",
                    "Step-by-step record by which accounting/trade/financial data can be traced to their source",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Information to Be Used as Audit Evidence",
            data={
                "main": "When designing & performing procedures, auditor shall consider relevance & reliability of information to be used as evidence",
                "subs": [
                    "If information prepared using work of a **management’s expert** — evaluate competence/capabilities/objectivity; obtain understanding of work; evaluate appropriateness as evidence for relevant assertion",
                    "When using information **produced by the entity** — evaluate whether sufficiently reliable: obtain evidence about accuracy & completeness; evaluate whether sufficiently precise & detailed for auditor’s purposes",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Selecting Items for Testing",
            data={
                "main": "Means available for selecting items for testing (SA 500)",
                "subs": [
                    "(a) Selecting **all items** (100% examination) — small population; high risk; CAAT-based examination efficient",
                    "(b) Selecting **specific items** — high value/key items; items over certain amount; items to obtain information",
                    "(c) **Audit sampling**",
                ],
                "note": "Any one or combination may be appropriate depending on auditor’s judgement to obtain audit evidence. Selecting specific items does **not** constitute audit sampling — results cannot be projected to entire population",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Inconsistency / Doubts over Reliability",
            data={
                "main": "If audit evidence from one source is inconsistent with that from another, or auditor has doubts over reliability",
                "subs": [
                    "Auditor shall determine what modifications or additions to audit procedures are necessary to resolve the matter",
                    "Shall consider the effect of the matter, if any, on other aspects of the audit",
                    "**SA 230** includes specific documentation requirement if auditor identified information inconsistent with final conclusion regarding a significant matter",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Management’s Expert & Evaluation of Evidence",
            data={
                "points": [
                    {
                        "label": "→",
                        "text": "Relying on management’s expert: evaluate competence, capabilities & objectivity; understand work; evaluate appropriateness of work as audit evidence",
                    },
                    {
                        "label": "→",
                        "text": "SA 500 applicable to all audit evidence obtained during audit — auditor evaluates whether SAAE obtained",
                    },
                    {
                        "label": "→",
                        "text": "If unable to obtain SAAE → qualify opinion or disclaim opinion as appropriate (SA 705)",
                    },
                ]
            },
        ),
        # ========== SA 501 ==========
        ChartPage(
            kind="cascade",
            title="SA 501 — Specific Considerations for Selected Items",
            data={
                "main": "**SA 501** deals with specific considerations by auditor in obtaining SAAE regarding:",
                "subs": [
                    "(A) **Existence and condition of inventory**",
                    "(B) **Completeness of litigation and claims** involving the entity",
                    "(C) **Presentation and disclosure of segment information** in accordance with applicable **FRF**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Inventory — When Material to FS",
            data={
                "main": "Obtain SAAE regarding existence & condition of inventory by:",
                "subs": [
                    "(1) Attendance at physical inventory counting, unless impracticable, to: evaluate management’s instructions/procedures; **observe** performance of count procedures; **inspect** inventory; perform **test counts**",
                    "(2) Performing audit procedures over entity’s final inventory records to determine whether they accurately reflect actual count results",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Planning Attendance at Physical Inventory Count",
            data={
                "main": "Matters relevant in planning attendance",
                "subs": [
                    "Risks of material misstatement related to inventory",
                    "Nature of IC related to inventory; whether adequate procedures expected",
                    "Timing of physical inventory counting; locations; whether need for expert",
                    "If counting at date other than FS date → audit procedures to obtain evidence whether changes between count date & FS date are properly recorded",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Inventory — Special Situations",
            data={
                "columns": [
                    {
                        "heading": "Unable to attend",
                        "items": [
                            "If attendance impracticable → perform alternative procedures to obtain SAAE on existence & condition",
                            "If cannot obtain SAAE via alternatives → modify opinion as per SA 705",
                        ],
                    },
                    {
                        "heading": "Attendance becomes impracticable",
                        "items": [
                            "E.g. inventory held such that attendance not feasible (nature/location)",
                            "General inconvenience / difficulty is **not** equivalent to impracticable",
                        ],
                    },
                    {
                        "heading": "Third-party custody",
                        "items": [
                            "When inventory under custody & control of a third party is material → request confirmation from third party as to quantities & condition; and/or perform inspection or other procedures",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Litigation and Claims",
            data={
                "main": "Design & perform procedures to identify litigation & claims that may give rise to RoMM, including:",
                "subs": [
                    "(a) Inquiry of management and, where applicable, others within entity incl. in-house legal counsel",
                    "(b) Reviewing minutes of meetings of **TCWG** and correspondence between entity & external legal counsel",
                    "(c) Reviewing **legal expense** accounts",
                ],
                "note": "If risk of material misstatement regarding litigation/claims identified, or when audit procedures indicate they may exist — seek direct communication with entity’s external legal counsel",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Segment Information",
            data={
                "main": "Obtain SAAE regarding presentation & disclosure of segment information as per applicable **FRF** by:",
                "subs": [
                    "Obtaining understanding of methods used by management in determining segment information",
                    "Evaluating whether such methods are likely to result in disclosure in accordance with applicable **FRF**",
                    "Where appropriate, testing application of such methods",
                    "Performing analytical procedures or other audit procedures appropriate in the circumstances",
                ],
            },
        ),
        # ========== SA 505 ==========
        ChartPage(
            kind="chain",
            title="External Confirmation (SA 505)",
            data={
                "boxes": [
                    "**External confirmation** = audit evidence obtained as a **direct written response** to the auditor from a third party (confirming party), in paper form, or by electronic or other medium",
                    "Reliability of evidence influenced by source & nature — confirmations often highly persuasive for certain assertions",
                    "SA 505 deals with auditor’s use of external confirmation procedures to obtain audit evidence",
                ]
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Positive vs Negative Confirmation",
            data={
                "main": "Types of confirmation requests",
                "left_title": "Positive",
                "right_title": "Negative",
                "left": [
                    "Request that confirming party respond **directly to the auditor** indicating whether agrees or disagrees with information in request, or providing the requested information",
                    "More persuasive when response received",
                ],
                "right": [
                    "Request that confirming party respond directly to auditor **only if disagrees** with the information in the request",
                    "Provide **less persuasive** evidence than positive confirmations",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="External Confirmation Procedures",
            data={
                "main": "When using external confirmation procedures, auditor shall maintain control over:",
                "subs": [
                    "Determining information to be confirmed / requested",
                    "Selecting the appropriate confirming party",
                    "Designing confirmation requests, incl. determining requests are properly addressed & contain return information for responses to be sent **directly to auditor**",
                    "Sending the requests, including follow-up requests when applicable",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Management Refusal to Allow Confirmations",
            data={
                "main": "If management refuses to allow auditor to send confirmation request",
                "subs": [
                    "Inquire as to management’s reasons & seek audit evidence as to their validity & reasonableness",
                    "Evaluate implications of refusal on auditor’s assessment of relevant RoMM, including fraud risk, and on NTE of other procedures",
                    "Perform alternative procedures designed to obtain relevant & reliable evidence",
                    "If no SAAE → communicate with **TCWG** & determine implications for opinion (SA 705)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="When Negative Confirmations May Be Used Alone",
            data={
                "main": "Shall **not** use negative confirmation requests as sole substantive procedure unless **all** present:",
                "subs": [
                    "(a) Assessed RoMM as **low** and obtained SAAE regarding operating effectiveness of controls relevant to the assertion",
                    "(b) Population comprises a large number of **small, homogeneous** account balances/transactions/conditions",
                    "(c) A very **low exception** rate is expected",
                    "(d) Auditor is not aware of circumstances/conditions that would cause recipients to disregard confirmation requests",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Evaluating Confirmation Evidence",
            data={
                "points": [
                    {
                        "label": "→",
                        "text": "Evaluate whether results of external confirmation procedures provide relevant & reliable audit evidence, or whether further evidence is necessary",
                    },
                    {
                        "label": "→",
                        "text": "Non-responses to positive requests → perform alternative procedures",
                    },
                    {
                        "label": "→",
                        "text": "Oral responses / responses received by entity → generally do not meet definition of external confirmation; seek written response directly to auditor",
                    },
                ]
            },
        ),
        # ========== SA 510 ==========
        ChartPage(
            kind="cascade",
            title="SA 510 — Opening Balances (Initial Audit Engagement)",
            data={
                "main": "Initial audit engagement = either FS audited for first time OR FS audited for prior period by a **predecessor auditor**",
                "subs": [
                    "Objective re opening balances: obtain **SAAE** about whether:",
                    "(a) Opening balances contain misstatements that **materially affect** current period’s FS",
                    "(b) Appropriate accounting policies reflected in opening balances have been **consistently applied** in current period, or changes properly accounted for & adequately presented/disclosed as per applicable **FRF**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Procedures for Opening Balances",
            data={
                "main": "Auditor shall read most recent FS (if any) & predecessor auditor’s report for information relevant to opening balances",
                "subs": [
                    "Obtain SAAE whether opening balances contain misstatements materially affecting current FS by: determining prior closing properly brought forward / restated; determining opening balances reflect appropriate policies; performing one or more of — review predecessor working papers; evaluate whether current procedures provide evidence about opening; performing specific procedures to obtain evidence about opening",
                    "Nature & extent depend on matters such as accounting policies, nature of accounts, significance of opening balances, whether prior FS audited",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Opening Balances — Current vs Non-Current / Reporting",
            data={
                "columns": [
                    {
                        "heading": "Current assets & liabilities",
                        "items": [
                            "Some evidence often obtained as part of current period procedures (e.g. collection/payment of opening receivables/payables)",
                        ],
                    },
                    {
                        "heading": "Non-current assets & liabilities",
                        "items": [
                            "May need to examine underlying records supporting opening balances",
                            "In certain cases, confirmation with third parties / other procedures",
                        ],
                    },
                    {
                        "heading": "Reporting",
                        "items": [
                            "If unable to obtain SAAE on opening → qualified / disclaimer as appropriate",
                            "If opening contain misstatements materially affecting current FS & not properly accounted/presented/disclosed → qualified / adverse as appropriate",
                        ],
                    },
                ]
            },
        ),
        # ========== SA 520 ==========
        ChartPage(
            kind="chain",
            title="Analytical Procedures (SA 520) — Meaning",
            data={
                "boxes": [
                    "Routine checks cannot be depended upon to disclose all mistakes/manipulation — comparisons, trend & ratio analysis + reasonable tests = overall tests",
                    "**Analytical procedures** = evaluations of financial information through analysis of plausible relationships among both financial and non-financial data",
                    "Also encompass investigation of identified fluctuations / relationships inconsistent with other relevant information or that differ from expected values by a significant amount",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Purpose and Timing of Analytical Procedures",
            data={
                "main": "Analytical procedures use comparisons & relationships to assess whether account balances or other data appear **reasonable**",
                "subs": [
                    "Used as **risk assessment procedures** (SA 315)",
                    "Used as **substantive procedures** when their use is more effective/efficient than tests of details in reducing detection risk to acceptable level",
                    "Used near **end of audit** to assist when forming overall conclusion whether FS consistent with auditor’s understanding of the entity (required)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Substantive Analytical Procedures — Factors",
            data={
                "main": "When designing & performing substantive analytical procedures, auditor shall:",
                "subs": [
                    "Determine suitability of particular substantive analytical procedures for given assertions",
                    "Evaluate reliability of data from which auditor’s expectation of recorded amounts/ratios is developed",
                    "Develop an expectation of recorded amounts/ratios & evaluate whether expectation is sufficiently precise to identify a misstatement that may cause FS to be materially misstated",
                    "Determine amount of any difference of recorded amounts from expected values that is acceptable without further investigation",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Techniques of Analytical Procedures",
            data={
                "main": "Common techniques",
                "subs": [
                    "**Trend analysis** — analysis of changes in account balance over time",
                    "**Ratio analysis** — comparison of relationships between FS items / non-financial data",
                    "**Reasonableness tests** — involving development of a model to form expectation",
                    "**Structural modelling** — statistical modelling combining financial & non-financial data",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Reliability of Data for Analytical Procedures",
            data={
                "main": "Reliability of data influenced by source, comparability, nature & relevance, and controls over preparation",
                "subs": [
                    "Whether data obtained from independent sources outside entity",
                    "Whether data from sources within entity is subject to effective controls / independent of those responsible for amount being audited",
                    "Whether data was subjected to audit testing in current or prior period",
                    "Expectations developed from various sources: prior periods, anticipated results (budgets), industry experience, relationships of financial & non-financial information",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Investigating Results of Analytical Procedures",
            data={
                "main": "If analytical procedures identify fluctuations/relationships inconsistent with other information or differing from expected values by significant amount",
                "subs": [
                    "Auditor shall investigate such differences by inquiring of management and obtaining appropriate audit evidence relevant to management’s responses",
                    "Perform other audit procedures as necessary in the circumstances",
                ],
            },
        ),
        # ========== SA 530 ==========
        ChartPage(
            kind="chain",
            title="Audit Sampling (SA 530) — Meaning",
            data={
                "boxes": [
                    "**Audit sampling** = application of audit procedures to **less than 100%** of items within a population relevant to the audit",
                    "such that all sampling units have a chance of selection",
                    "Objective: provide a **reasonable basis** for the auditor to draw conclusions about the population from which the sample is selected",
                    "SA 530 applicable when auditor has decided to use audit sampling in performing audit procedures",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Population & Sampling Unit",
            data={
                "main": "Population = entire set of data from which a sample is selected and about which auditor wishes to draw conclusions",
                "subs": [
                    "Population should be **appropriate** & complete for the specific audit objective",
                    "**Sampling unit** = individual items constituting a population (e.g. cheques listed on deposit slips; credit entries on bank statements; sales invoices; receivable balances)",
                    "Characteristics: appropriate for objective; complete; if sampling for TOC — consider rate of deviation; for tests of details — consider projected misstatement",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Approaches to Sampling",
            data={
                "main": "Audit sampling can be applied using either approach",
                "left_title": "Statistical",
                "right_title": "Non-statistical",
                "left": [
                    "Approach that has: **random selection** of sample units; and use of **probability theory** to evaluate sample results, including measurement of sampling risk",
                    "Sample chosen by applying certain mathematical & statistical methods",
                ],
                "right": [
                    "Sampling approach that does **not** have characteristics of statistical sampling",
                    "Relies more on auditor’s **judgement** in sample selection & evaluation",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Sample Design, Size & Selection",
            data={
                "main": "When designing an audit sample, auditor shall:",
                "subs": [
                    "Consider purpose of audit procedures & characteristics of the population",
                    "Determine a sample size sufficient to reduce **sampling risk** to an acceptably low level",
                    "Select items such that each sampling unit in the population has a chance of selection — sample must be **representative**",
                    "Guidance on **stratification** and **value-weighted selection** (SA 530)",
                ],
            },
        ),
        ChartPage(
            kind="overview",
            title="Methods of Sample Selection",
            data={
                "items": [
                    {"num": "1", "text": "**Random selection** — applied through random number generators / tables"},
                    {"num": "2", "text": "**Systematic selection** — selecting every nth item after random start; need assurance that population not structured to make interval correspond to particular pattern"},
                    {"num": "3", "text": "**Monetary Unit Sampling** — size-weighted; each monetary unit chance of selection"},
                    {"num": "4", "text": "**Haphazard selection** — without structured technique; avoid conscious bias / predictability"},
                    {"num": "5", "text": "**Block selection** — contiguous items; rarely appropriate as primary method"},
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Performing Procedures / Deviations / Projection",
            data={
                "main": "Sampling process — execution & evaluation",
                "subs": [
                    "Perform audit procedures on each item selected; if not applicable → on replacement; if unable → treat as deviation (TOC) / misstatement (details) if no suitable alternative evidence",
                    "Investigate nature & cause of deviations/misstatements; evaluate possible effect on purpose of procedure & other areas",
                    "For tests of details — **project** misstatements found in sample to the population",
                    "Evaluate results of sample: whether provide reasonable basis for conclusions about population tested; may need to revise risk assessment / TOC reliance / nature of substantive procedures / consider effect on opinion",
                ],
            },
        ),
        # ========== SA 550 ==========
        ChartPage(
            kind="cascade",
            title="Related Parties (SA 550) — Scope & Definition",
            data={
                "main": "SA 550 deals with auditor’s responsibilities relating to related party relationships & transactions",
                "subs": [
                    "**Related party** = either a related party as defined in applicable **FRF**; OR where FRF establishes minimal/no RP requirements:",
                    "(a) Person/entity that has **control or significant influence**, directly or indirectly, over reporting entity",
                    "(b) Another entity over which reporting entity has control or significant influence",
                    "(c) Another entity under **common control** with reporting entity (common controlling ownership; owners who are close family; common key management)",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Related Parties — Key Concepts",
            data={
                "columns": [
                    {
                        "heading": "Control / Significant influence",
                        "items": [
                            "**Control** = power to govern financial & operating policies to obtain benefits from activities",
                            "**Significant influence** = power to participate in financial & operating policy decisions — not control",
                            "May be gained by share ownership, statute or agreement",
                        ],
                    },
                    {
                        "heading": "Dominant influence / SPE",
                        "items": [
                            "Related party with **dominant influence** — ability to dominate TCWG / management such that transactions enter without proper consideration of interests of entity/stakeholders",
                            "**Special-purpose entities** may be related parties when substance of relationship indicates control/significant influence",
                        ],
                    },
                    {
                        "heading": "Nature of RP transactions",
                        "items": [
                            "May carry greater RoMM than transactions with unrelated parties",
                            "May not be conducted under normal market terms; complex arrangements; information systems may not identify all RPs/transactions",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Understanding Related Party Relationships & Transactions",
            data={
                "main": "As part of RAP under SA 315 & SA 240, auditor shall inquire of management regarding:",
                "subs": [
                    "Identity of entity’s related parties, including changes from prior period",
                    "Nature of relationships between entity & related parties",
                    "Type & purpose of transactions with related parties during the period",
                    "Obtain understanding of controls (if any) to identify, account for & disclose RP relationships/transactions; authorize & approve significant RP transactions; authorize & approve significant transactions outside normal course of business",
                ],
            },
        ),
        # ========== SA 610 ==========
        ChartPage(
            kind="chain",
            title="Internal Audit Function (SA 610)",
            data={
                "boxes": [
                    "**Internal audit function** = function of an entity that performs assurance and consulting activities designed to evaluate and improve effectiveness of entity’s **governance, risk management and internal control** processes",
                    "External auditor may make use of work of internal audit function OR use internal auditors to provide direct assistance (subject to SA 610)",
                    "External auditor has **sole responsibility** for audit opinion — not reduced by using work of internal audit function / direct assistance",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Evaluating Whether Internal Audit Work Can Be Used",
            data={
                "main": "External auditor shall evaluate:",
                "subs": [
                    "(A) Extent to which internal audit function’s organizational status & relevant policies/procedures support **objectivity** of internal auditors",
                    "(B) Level of **competence** of the internal audit function",
                    "(C) Whether the internal audit function applies a **systematic and disciplined approach**, including quality control",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Using Work of Internal Audit Function",
            data={
                "main": "If using work of internal audit function, external auditor shall:",
                "subs": [
                    "Discuss planned use with internal audit to coordinate activities",
                    "Read reports of internal audit relating to work intended to be used",
                    "Perform sufficient audit procedures on the body of work as a whole that is intended to be used — to evaluate adequacy for external auditor’s purposes (include procedures to evaluate whether work properly planned/performed/supervised/reviewed/documented; sufficient appropriate evidence obtained; conclusions appropriate; reports consistent)",
                    "Nature & extent of procedures responsive to external auditor’s evaluation of objectivity, competence, systematic approach & nature/scope of work",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="When Not to Use Internal Audit Work / Direct Assistance",
            data={
                "main": "Circumstances limiting use",
                "subs": [
                    "Shall **not** use work of internal audit function if determine organizational status/policies do not support objectivity; function lacks sufficient competence; or does not apply systematic & disciplined approach",
                    "Plan to use **less** of the work & perform more of the work directly when: more judgement involved; higher assessed RoMM / significant risk; lower objectivity support; lower competence",
                    "Direct assistance: internal auditors shall not be used for procedures involving significant judgement / higher RoMM / relating to work internal audit already involved in / threats to objectivity",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="Chapter 4 — Revision Hub",
            data={
                "main": "Audit Evidence — SA 500 family",
                "common": "Obtain **SAAE** → reasonable conclusions → opinion",
                "spokes": [
                    "SA 500: relevance, reliability, sufficiency, procedures, assertions",
                    "SA 501: inventory / litigation / segment",
                    "SA 505: external confirmations (positive / negative)",
                    "SA 510: opening balances in initial engagements",
                    "SA 520: analytical procedures (RAP / substantive / overall review)",
                    "SA 530: sampling — statistical / non-statistical; project misstatements",
                    "SA 550: related party relationships & transactions",
                    "SA 610: using work of internal auditors — objectivity, competence, approach",
                ],
            },
        ),
    ]

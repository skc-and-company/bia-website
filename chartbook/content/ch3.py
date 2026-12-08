"""Chapter 3 — Risk Assessment and Internal Control (ICAI wording → RJ chart style)."""

from chartbook.engine.charts import ChartPage

CHAPTER_NO = 3
CHAPTER_TITLE = "Risk Assessment and Internal Control"


def get_charts():
    return [
        # --- Overview ---
        ChartPage(
            kind="overview",
            title="Chapter Overview",
            data={
                "items": [
                    {
                        "num": "I",
                        "text": "Audit Risk (SA 200)",
                        "subs": ["RoMM = IR × CR", "Detection risk", "AR = IR × CR × DR"],
                    },
                    {
                        "num": "II",
                        "text": "Risk Assessment Procedures (SA 315)",
                        "subs": ["Inquiries", "Analytical procedures", "Observation & inspection"],
                    },
                    {
                        "num": "III",
                        "text": "Materiality (SA 320)",
                        "subs": ["Overall / Performance", "Benchmarks", "Revision & documentation"],
                    },
                    {
                        "num": "IV",
                        "text": "Understanding the Entity & Environment",
                        "subs": ["Industry / Nature", "Accounting policies", "Business risks"],
                    },
                    {
                        "num": "V",
                        "text": "Internal Control",
                        "subs": ["Meaning / Objectives", "5 components", "Limitations"],
                    },
                    {
                        "num": "VI",
                        "text": "Relevant Controls & Significant Risks",
                    },
                    {
                        "num": "VII",
                        "text": "Evaluating & Testing IC",
                        "subs": ["Methods", "TOC"],
                    },
                    {
                        "num": "VIII",
                        "text": "Automated Environment / Data Analytics / Digital Audit",
                    },
                    {
                        "num": "IX",
                        "text": "IFC & Auditor’s Responses (SA 330)",
                    },
                ]
            },
        ),
        # --- Audit Risk ---
        ChartPage(
            kind="chain",
            title="Audit Risk — Meaning",
            data={
                "boxes": [
                    "**Audit risk** = risk that the auditor gives an **inappropriate audit opinion** when the FS are **materially misstated**",
                    "Auditor expresses an **unmodified opinion** even though FS are materially misstated",
                    "Auditor shall obtain **SAAE** to reduce audit risk to an **acceptably low level** (SA 200)",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit Risk — What is / is NOT included",
            data={
                "main": "Audit risk is a **technical term** related to the process of auditing",
                "subs": [
                    "✓ Risk of inappropriate opinion when FS are **materially misstated**",
                    "✓ A function of **RoMM** and **detection risk**",
                    "✗ Auditor’s **business risks** (litigation, adverse publicity, other events)",
                    "✗ Risk of opining that FS are misstated when they are **not** (ordinarily insignificant)",
                ],
                "note": "Assessment of risks = matter of **professional judgment**, not precise measurement",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Risks of Material Misstatement (RoMM)",
            data={
                "main": "**RoMM** (SA 200) = risk that FS are materially misstated **prior to audit**",
                "subs": [
                    "**Misstatement** = difference between reported amount/classification/presentation/disclosure and what is required by applicable **FRF** (error or fraud)",
                    "RoMM may exist at **(i) overall FS level** and **(ii) assertion level** (classes of transactions, account balances, disclosures)",
                    "FS-level risks are **pervasive** — may undermine reliability of overall financial reporting",
                    "Assertion-level risks assessed to determine **NTE** of further audit procedures → obtain **SAAE**",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Components of RoMM at Assertion Level",
            data={
                "main": "RoMM at assertion level = **Inherent risk × Control risk** (entity’s risks; exist independently of the audit)",
                "left_title": "Inherent Risk (IR)",
                "right_title": "Control Risk (CR)",
                "left": [
                    "Susceptibility of an assertion to a misstatement that could be material **before** consideration of related controls (SA 200)",
                    "Higher for complex calculations, estimates, cash/theft-susceptible assets, uncertain industries",
                ],
                "right": [
                    "Risk that a material misstatement will **not** be prevented, or detected & corrected, on a timely basis by the entity’s **IC**",
                    "**Inverse** relation: high IC efficiency → low CR; low IC efficiency → high CR",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Detection Risk (DR)",
            data={
                "main": "**Detection risk** (SA 200) = risk that procedures performed by the auditor will **not detect** a misstatement that exists and could be material",
                "subs": [
                    "**Sampling risk** — conclusion based on a sample may differ from conclusion if entire population tested (sample not representative)",
                    "**Non-sampling risk** — erroneous conclusion for any reason not related to sampling (e.g. inappropriate procedure)",
                    "Auditor can only **influence DR**. IR & CR belong to the entity",
                    "Reduce DR by: increasing area of checking, testing **larger samples**, including competent & experienced team members",
                ],
                "note": "**Audit risk = RoMM × DR = IR × CR × DR**",
            },
        ),
        ChartPage(
            kind="hub",
            title="Combined Assessment of RoMM",
            data={
                "main": "SAs ordinarily refer to **combined** assessment of RoMM (not IR & CR separately)",
                "common": "Auditor may make separate or combined assessments of IR & CR — need for appropriate risk assessments is more important than the approach",
                "spokes": [
                    "Assessment may be expressed in **quantitative** terms (e.g. %) or **non-quantitative** terms",
                    "Identify & assess RoMM at **FS level** and **assertion level** (SA 315)",
                    "Provides basis for designing & implementing **responses** to assessed RoMM",
                    "Helps reduce RoMM to an **acceptably low level**",
                ],
            },
        ),
        # --- Risk Assessment Procedures ---
        ChartPage(
            kind="chain",
            title="SA 315 — Objective",
            data={
                "boxes": [
                    "**SA 315** — Identifying and Assessing the Risks of Material Misstatement through Understanding the Entity and its Environment",
                    "Identify & assess RoMM (fraud or error) at **FS and assertion levels**",
                    "Through understanding the entity & its environment, including **IC** → basis for designing & implementing responses",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Risk Assessment Procedures — Meaning",
            data={
                "main": "Audit procedures to obtain understanding of the entity & its environment (incl. **IC**) to identify & assess **RoMM** at FS & assertion level",
                "subs": [
                    "Provide a **basis** for identification and assessment of RoMM",
                    "By themselves, however, do **NOT** provide **SAAE** on which to base the audit opinion",
                    "Risks assessed include those due to **error** and those due to **fraud**",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="What is Included in Risk Assessment Procedures?",
            data={
                "common": "Risk assessment procedures shall include",
                "spokes": [
                    "**(a) Inquiries** of management & of others within the entity who may have information likely to assist in identifying RoMM (fraud or error)",
                    "**(b) Analytical procedures** — may identify aspects auditor was unaware of; unusual relationships → RoMM (esp. fraud)",
                    "**(c) Observation and inspection** — support inquiries; provide information about entity & environment",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Inquiries — Who & What",
            data={
                "main": "Much information obtained from management & those responsible for financial reporting — also inquire of **others**",
                "subs": [
                    "**Internal audit** — design & effectiveness of IC; management response to findings",
                    "**Employees** initiating/processing complex or unusual transactions — selection & application of accounting policies",
                    "**In-house legal counsel** — litigation, compliance, fraud, warranties, joint ventures",
                    "**Marketing / sales** — strategies, sales trends, contractual arrangements",
                    "**Risk management / IS personnel** — operational & regulatory risks; system changes / failures",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Observation & Inspection — Examples",
            data={
                "columns": [
                    {
                        "heading": "Observe / Inspect",
                        "items": [
                            "The entity’s **operations**",
                            "Documents (business plans, strategies), records, **IC manuals**",
                            "Reports by management (quarterly / interim FS)",
                            "Reports by **TCWG** (minutes of board meetings)",
                            "Entity’s premises and plant facilities",
                        ],
                    },
                    {
                        "heading": "As audit evidence",
                        "items": [
                            "Info from RAP may support assessments of **RoMM**",
                            "May also evidence operating effectiveness of controls / assertions",
                            "**Walkthrough** = trace a transaction from initiation to recording",
                            "Auditor may perform substantive / **TOC** concurrently with RAP if efficient",
                        ],
                    },
                ]
            },
        ),
        # --- Materiality ---
        ChartPage(
            kind="chain",
            title="Materiality — SA 320 Meaning",
            data={
                "boxes": [
                    "**SA 320** — Materiality in Planning and Performing an Audit",
                    "Misstatements (incl. omissions) are **material** if they, individually or in aggregate, could reasonably be expected to influence the **economic decisions of users** taken on the basis of the FS",
                    "Materiality is **not always** a matter of relative size (e.g. small fraud may indicate serious IC flaw)",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Materiality — Applied Throughout Audit",
            data={
                "main": "Concept of materiality applied in **planning & performing** audit, evaluating identified / uncorrected misstatements, and forming opinion",
                "subs": [
                    "Judgments about materiality made in light of surrounding circumstances — affected by **size or nature** (or both)",
                    "Based on **common** financial information needs of users as a **group** (not specific individual users)",
                    "In planning: judgments about size of misstatements considered material → basis for **NTE** of RAP, identifying/assessing RoMM, and further procedures",
                    "Circumstances may cause evaluation as material even if **below** materiality",
                ],
                "note": "If statutory disclosure required → considered material **irrespective** of amount (e.g. Schedule III)",
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Overall Materiality vs Performance Materiality",
            data={
                "main": "Materiality determination = matter of **professional judgment**",
                "left_title": "Overall",
                "right_title": "Performance",
                "left": [
                    "Materiality for the **FS as a whole**",
                    "Also, if applicable: materiality level(s) for particular classes of transactions, account balances or disclosures",
                    "Affected by auditor’s perception of financial information needs of **users**",
                ],
                "right": [
                    "Amount(s) set by auditor at **less than** materiality for FS as a whole",
                    "To reduce to appropriately low level the probability that aggregate of **uncorrected + undetected** misstatements exceeds overall materiality",
                    "Lowers risk that auditor will miss misstatements that are material **when added together**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Benchmarks, Revision & Documentation",
            data={
                "main": "Use of **benchmarks** in determining materiality for the FS as a whole",
                "subs": [
                    "Choose appropriate benchmark + determine percentage — both matter of **professional judgment**",
                    "Chosen benchmark — relevant financial data (prior periods, budgets, interim results) adjusted for significant changes",
                    "**Revision**: revise materiality (and performance materiality) as audit progresses if information comes to light that would have caused a different determination initially",
                    "**Document**: materiality for FS as a whole; materiality levels for particular classes (if any); performance materiality; any revision",
                ],
                "note": "Materiality & Audit Risk considered throughout: identifying/assessing RoMM; determining **NTE** of further procedures; evaluating uncorrected misstatements & forming opinion",
            },
        ),
        # --- Understanding Entity ---
        ChartPage(
            kind="overview",
            title="Understanding the Entity — SA 315 Areas",
            data={
                "items": [
                    {"num": "a", "text": "Relevant industry, regulatory & other external factors incl. applicable **FRF**"},
                    {"num": "b", "text": "Nature of the entity (operations, ownership/governance, investments, structure & financing)"},
                    {"num": "c", "text": "Selection & application of **accounting policies** (incl. reasons for changes)"},
                    {"num": "d", "text": "Objectives, strategies & related **business risks** that may result in RoMM"},
                    {"num": "e", "text": "Measurement & review of the entity’s **financial performance**"},
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Why Understanding Entity is Significant",
            data={
                "main": "Understanding entity & environment is a **continuous, dynamic** process throughout the audit",
                "subs": [
                    "Helps in **planning** the audit and identifying areas requiring **special attention**",
                    "Without adequate knowledge of client’s business, a proper audit is **not** possible",
                    "Frame of reference for: assessing RoMM; determining materiality (SA 320); evaluating accounting policies; identifying special considerations (related parties, going concern); developing expectations for analytical procedures; evaluating **SAAE**",
                    "**Business risk** is broader than RoMM — auditor not responsible to identify/assess all business risks",
                ],
            },
        ),
        # --- Internal Control ---
        ChartPage(
            kind="chain",
            title="Internal Control — Meaning (SA 315)",
            data={
                "boxes": [
                    "**IC** = process designed, implemented & maintained by **TCWG**, management & other personnel",
                    "to provide **reasonable assurance** about achievement of entity’s objectives regarding:",
                    "**Reliability of financial reporting**, effectiveness & efficiency of operations, **safeguarding of assets**, and compliance with applicable laws & regulations",
                    "“**Controls**” = any aspects of one or more of the components of IC",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="IC — Objectives & Benefits of Understanding",
            data={
                "main": "IC designed, implemented & maintained to address identified **business risks** threatening entity objectives",
                "subs": [
                    "Reliability of the entity’s **financial reporting**",
                    "Effectiveness and efficiency of its **operations**",
                    "Compliance with applicable **laws and regulations**",
                    "**Safeguarding of assets**",
                ],
                "note": "Understanding IC assists auditor in: (i) identifying types of potential misstatements; (ii) identifying factors affecting RoMM; (iii) designing **NTE** of further audit procedures",
            },
        ),
        ChartPage(
            kind="hub",
            title="Limitations of Internal Control",
            data={
                "main": "IC, no matter how effective, can provide only **reasonable assurance**",
                "common": "Inherent limitations of IC",
                "spokes": [
                    "**Human judgment** in decision-making can be faulty; breakdowns due to human error",
                    "Lack of understanding the **purpose** of a control → ineffective operation",
                    "**Collusion** of two or more people or inappropriate **management override**",
                    "Management judgments on nature/extent of controls vs risks it chooses to assume",
                    "**Small entities** — fewer employees → segregation of duties not practicable; owner-manager may override",
                ],
            },
        ),
        ChartPage(
            kind="overview",
            title="Five Components of Internal Control",
            data={
                "items": [
                    {"num": "A", "text": "Control Environment", "subs": ["Tone at the top", "Integrity & ethics"]},
                    {"num": "B", "text": "Entity’s Risk Assessment Process"},
                    {"num": "C", "text": "Information System & Communication", "subs": ["Relevant to financial reporting"]},
                    {"num": "D", "text": "Control Activities", "subs": ["Policies & procedures"]},
                    {"num": "E", "text": "Monitoring of Controls"},
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="(A) Control Environment",
            data={
                "main": "Sets the **tone** of an organization — influences control consciousness of its people",
                "subs": [
                    "Includes governance & management functions; attitudes, awareness & actions of **TCWG** and management",
                    "Evaluate whether management created culture of **honesty & ethical behaviour**",
                    "Whether strengths collectively provide appropriate **foundation** for other IC components",
                    "Elements: integrity & ethical values; commitment to competence; participation by **TCWG**; management’s philosophy & operating style; organisational structure; assignment of authority; HR policies",
                ],
                "note": "Satisfactory control environment is **not** an absolute deterrent to fraud; does not itself prevent/detect/correct a material misstatement",
            },
        ),
        ChartPage(
            kind="cascade",
            title="(B) Entity’s Risk Assessment Process",
            data={
                "main": "Auditor shall obtain understanding of whether the entity has a process for:",
                "subs": [
                    "Identifying **business risks** relevant to financial reporting objectives",
                    "Estimating the **significance** of the risks",
                    "Assessing the **likelihood** of their occurrence",
                    "Deciding about **actions** to address those risks",
                ],
                "note": "If process is appropriate → assists auditor in identifying RoMM. Risks arise from new technology, business models, products, operating environment etc.",
            },
        ),
        ChartPage(
            kind="split",
            title="(C) Information System & (E) Monitoring",
            data={
                "columns": [
                    {
                        "heading": "Information system",
                        "items": [
                            "Classes of transactions significant to FS",
                            "How transactions initiated, recorded, processed, reported",
                            "Related accounting records & supporting info",
                            "How system captures significant events/conditions",
                            "Financial reporting process to prepare FS",
                            "Controls surrounding **journal entries**",
                            "How entity communicates FR roles & responsibilities",
                        ],
                    },
                    {
                        "heading": "Monitoring of controls",
                        "items": [
                            "Process to assess effectiveness of IC performance **over time**",
                            "Assess whether controls operate as intended",
                            "Modify as appropriate for change in conditions",
                            "Ongoing activities, separate evaluations, or both",
                            "May use external communications (customer complaints, regulator comments)",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="(D) Control Activities",
            data={
                "main": "Policies & procedures that help ensure **management directives** are carried out",
                "subs": [
                    "Auditor needs understanding of only those control activities related to significant classes / balances / disclosures & assertions relevant to risk assessment",
                    "**Performance reviews** — reviews of actual performance with budgets",
                    "**Information processing** — arithmetical accuracy, program change controls etc.",
                    "**Physical controls** — physical security of assets",
                    "**Segregation of duties** — authorising, recording, and custody assigned to different people",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Are All Controls Relevant to the Audit?",
            data={
                "main": "Not all objectives & controls (FR / operations / compliance) are relevant to the auditor’s risk assessment",
                "subs": [
                    "Matter of auditor’s **professional judgment** whether a control (individually or in combination) is relevant to the audit",
                    "Factors: **materiality**; significance of related risk; size of entity; nature of business / organisation / ownership; diversity & complexity of operations; circumstances & applicable components of IC; how a specific control (individually/in combination) prevents/detects/corrects material misstatements",
                    "Controls over completeness & accuracy of information produced by entity may be relevant if auditor intends to use that information",
                    "IC over safeguarding of assets against unauthorised acquisition/use/disposition may include controls relevant to financial reporting reliability",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Nature & Extent of Understanding Relevant Controls",
            data={
                "main": "Evaluating the design of a control and determining whether it has been **implemented**",
                "subs": [
                    "Evaluating design = considering whether control, individually or in combination, is capable of effectively preventing / detecting & correcting material misstatements",
                    "Implementation = control exists and entity is **using** it",
                    "There is little point in assessing implementation of a control that is not effective",
                    "Risk assessment procedures to obtain evidence about design & implementation may include: inquiring of entity personnel; observing application of specific controls; inspecting documents & reports; tracing transactions through IS relevant to FR (**walkthroughs**)",
                ],
                "note": "Inquiry alone is **not** sufficient for design & implementation",
            },
        ),
        # --- Significant Risks ---
        ChartPage(
            kind="hub",
            title="Risks Requiring Special Audit Consideration",
            data={
                "main": "As part of risk assessment, determine whether any identified risks are **significant risks**",
                "common": "In exercising judgment as to which risks are significant, consider at least:",
                "spokes": [
                    "Whether the risk is a risk of **fraud**",
                    "Related to recent significant economic, accounting or other developments (e.g. regulatory changes)",
                    "The **complexity** of transactions",
                    "Whether risk involves significant transactions with **related parties**",
                    "Degree of **subjectivity** in measurement (esp. wide measurement uncertainty)",
                    "Significant transactions outside normal course of business / appear unusual",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Significant Risks — Non-Routine vs Judgmental",
            data={
                "main": "Significant risks often relate to significant **non-routine** transactions or **judgmental** matters",
                "left_title": "Non-routine",
                "right_title": "Judgmental",
                "left": [
                    "Unusual due to size or nature; occur infrequently",
                    "Greater management intervention to specify accounting treatment",
                    "Greater manual intervention for data collection & processing",
                    "Complex calculations / accounting principles",
                    "Difficult to implement effective controls",
                ],
                "right": [
                    "Accounting estimates with significant measurement uncertainty",
                    "Accounting principles for estimates / revenue recognition subject to differing interpretation",
                    "Required judgment may be subjective or complex",
                    "Assumptions about effects of **future events** (e.g. fair value)",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Always Significant Risks",
            data={
                "intro": "Significant risks = inherent risks with both higher **likelihood** and higher **magnitude** of potential misstatement. Auditor assesses affected assertions as higher IR.",
                "points": [
                    {
                        "label": "1)",
                        "text": "Risks of material misstatement due to **fraud** — always significant",
                    },
                    {
                        "label": "2)",
                        "text": "Significant transactions with **related parties** that are outside the normal course of business for the entity — always significant",
                    },
                ],
            },
        ),
        # --- Evaluation & Testing IC ---
        ChartPage(
            kind="cascade",
            title="Evaluation of IC — Benefits to Auditor",
            data={
                "main": "Examination & evaluation of IC is an **indispensable** part of the overall audit programme",
                "subs": [
                    "Whether errors & frauds likely to be located in ordinary course of operations",
                    "Whether adequate IC system in use & operating as planned; whether effective internal audit department operating",
                    "Whether administrative control has bearing on audit work; whether controls adequately **safeguard assets**",
                    "How far management discharging function of correct recording; reliability of reports/records/certificates",
                    "Extent & depth of examination needed; appropriate audit technique & procedure",
                    "Areas where control is **weak** / **excessive**; worthwhile suggestions to improve",
                ],
                "note": "Extent & nature of audit programme substantially influenced by IC in operation",
            },
        ),
        ChartPage(
            kind="hub",
            title="Methods of Evaluation of IC",
            data={
                "common": "Four methods to know, assimilate & evaluate the system",
                "spokes": [
                    "**(A) Narrative record** — complete description of system; suited to small business; hard to comprehend / spot gaps / update",
                    "**(B) Check List** — series of instructions/questions; staff initials when complete",
                    "**(C) Internal Control Questionnaire** — comprehensive questions on controls; Yes/No/N.A. answers highlight weaknesses",
                    "**(D) Flow Chart** — graphic presentation of flow of documents & operations; easy to visualise system & spot missing controls",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Testing of Internal Control (TOC)",
            data={
                "main": "After assimilating IC, examine whether & how far it is **actually in operation** — on a selective basis",
                "subs": [
                    "**TOC** performed to obtain evidence about effectiveness of: (i) **design** of accounting & IC system; (ii) **operation** of IC throughout the period",
                    "Inspection of documents supporting transactions (e.g. verifying authorisation)",
                    "Inquiries about & observation of controls leaving no audit trail (who actually performs each function)",
                    "**Re-performance** — auditor’s independent execution of procedures/controls (e.g. bank reconciliation)",
                    "Testing IC on specific computerised applications / overall IT function (access or program change controls)",
                ],
                "note": "Based on TOC results, evaluate whether IC designed & operating as contemplated; may revise assessed CR → modify **NTE** of planned substantive procedures",
            },
        ),
        # --- Automated Environment ---
        ChartPage(
            kind="cascade",
            title="Automated Environment — Meaning & Key Features",
            data={
                "main": "Business environment where processes, operations, accounting & even decisions carried out using **computer / IT systems**",
                "subs": [
                    "Fundamental principle: less **manual intervention**, more **system driven**",
                    "More automated → likely more **complex** to audit (e.g. integrated ERP: SAP, Oracle)",
                    "Off-the-shelf accounting software → less automated → less complex",
                    "Features: faster operations; accuracy; large volume; integration; better security; less human error; latest info; connectivity",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="Understanding Automated Environment",
            data={
                "common": "Understand & document: how IT organised, IT activities, dependencies, relevant risks & controls",
                "spokes": [
                    "Information systems used & their **purpose** (financial / non-financial)",
                    "Location (local vs global); Architecture (desktop, client-server, web, cloud); Version",
                    "Interfaces within systems; In-house vs Packaged; Outsourced IT activities",
                    "Key persons (CIO, CISO, Administrators)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Risks Arising from Use of IT Systems",
            data={
                "main": "Risks that should be considered from use of IT systems",
                "subs": [
                    "Inaccurate processing of data, processing inaccurate data, or both",
                    "Unauthorised access to data; Direct data changes (**backend** changes)",
                    "Excessive / Privileged access (**super users**); Lack of adequate segregation of duties",
                    "Unauthorised changes to systems/programs; Failure to make necessary changes",
                    "Loss of data",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Impact of IT Related Risks",
            data={
                "columns": [
                    {
                        "heading": "Substantive checking",
                        "items": [
                            "Non-reliance on data from systems",
                            "All info/data/reports tested for completeness & accuracy",
                            "Increased **substantive** / detailed checking",
                        ],
                    },
                    {
                        "heading": "Controls & Reporting",
                        "items": [
                            "Non-reliance on automated controls, system calculations & accounting procedures",
                            "Additional audit work",
                            "May lead to modification of auditor’s report (IFC regulatory requirements)",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="hub",
            title="Types of Controls in Automated Environment",
            data={
                "common": "Three categories of controls",
                "spokes": [
                    "**(A) General IT controls** — policies/procedures relating to many applications; support effective functioning of application controls; “**pervasive**” / “**indirect**” controls",
                    "**(B) Application controls** — automated or manual at business process level; embedded in ERPs → completeness, accuracy, integrity of data (edit checks, sequence checks, limit checks, mandatory fields)",
                    "**(C) IT-dependent controls** — manual controls using data/info/reports from IT; effectiveness depends on reliability of source data → need effective General IT controls",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="General IT Controls — Areas",
            data={
                "main": "General IT controls maintain integrity of information & security of data",
                "subs": [
                    "**Data centre & network operations** — production systems meet FR objectives; BCP & DRP; backups; performance monitoring",
                    "**Program change** — modified systems continue to meet FR objectives; change management, testing",
                    "**Access security** — access to programs & data authenticated & authorised; policies, application/data/OS/network/physical security",
                    "**Application system acquisition, development & maintenance** — systems developed/configured/implemented to meet FR objectives",
                ],
                "note": "General IT Controls needed to support functioning of **application controls**; both needed for complete & accurate information processing",
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Manual vs Automated Elements of IC",
            data={
                "main": "Entity’s IC contains **manual** and often **automated** elements — characteristics relevant to risk assessment",
                "left_title": "Manual more suitable",
                "right_title": "Manual less suitable / less reliable",
                "left": [
                    "Large, unusual or non-recurring transactions",
                    "Errors difficult to define, anticipate or predict",
                    "Changing circumstances outside scope of existing automated control",
                    "Monitoring effectiveness of automated controls",
                ],
                "right": [
                    "More easily bypassed, ignored or overridden; more prone to simple errors",
                    "Consistency of application **cannot** be assumed",
                    "Less suitable for high volume / recurring transactions",
                    "Less suitable where control can be adequately designed & automated",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Data Analytics & Digital Audit",
            data={
                "main": "**Data analytics** = combination of processes, tools & techniques to tap vast electronic data for meaningful information",
                "subs": [
                    "Auditor tools/techniques = **CAATs** (Computer Assisted Auditing Techniques) — e.g. IDEA, ACL, spreadsheets",
                    "Uses: check completeness of data/population; sample selection; re-computation of balances; reperformance of calculations; analysis of journal entries; fraud investigation; evaluating impact of control deficiencies",
                    "**Digital audit**: AI, data analytics & latest technologies from planning to final opinion",
                    "Helps understand business processes better; identify risks; devote more attention to areas requiring greater focus",
                ],
            },
        ),
        # --- IFC ---
        ChartPage(
            kind="cascade",
            title="Internal Financial Controls (IFC)",
            data={
                "main": "**IFC** = policies & procedures for reliability of FR; effectiveness & efficiency of operations; compliance with laws; safeguarding of assets; prevention & detection of frauds",
                "subs": [
                    "**s.134(5)(e)** — Listed cos: Directors’ Responsibility Statement — IFC laid down, adequate & operating effectively",
                    "**s.143(3)(i)** — Auditor’s report shall state whether company has adequate IFC system & operating effectiveness (exemption: OPC/small co. OR turnover < Rs.50 cr **and** borrowings < Rs.25 cr)",
                    "**s.177(4)(vii)** — Audit Committee: evaluation of IFC and risk management systems",
                    "**s.149(8) / Sch. IV** — Independent directors: satisfy themselves that financial controls & risk management systems are robust & defensible",
                ],
                "note": "Directors & management have **primary** responsibility; auditors evaluate, validate & report on design & operating effectiveness",
            },
        ),
        # --- SA 330 ---
        ChartPage(
            kind="chain",
            title="SA 330 — Auditor’s Responses to Assessed Risks",
            data={
                "boxes": [
                    "**SA 330** deals with responsibility to design & implement responses to RoMM identified & assessed per **SA 315**",
                    "Objective: obtain **SAAE** about assessed RoMM through designing & implementing appropriate responses",
                    "Design & implement **overall responses** at FS level + further audit procedures (**NTE** based on assessed RoMM at assertion level)",
                ]
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Further Procedures — When to Test Controls",
            data={
                "main": "Obtain more persuasive evidence the higher the assessment of risk",
                "left_title": "Tests of Controls",
                "right_title": "When TOC required",
                "left": [
                    "Consider reasons for assessment: **IR** (characteristics) & whether assessment takes account of relevant controls (**CR**)",
                    "If intending to rely on operating effectiveness → obtain evidence controls operating effectively",
                    "More persuasive evidence the greater the reliance placed on a control",
                ],
                "right": [
                    "(a) Assessment of RoMM at assertion level includes expectation that controls are operating effectively; **OR**",
                    "(b) Substantive procedures alone **cannot** provide **SAAE** at the assertion level",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Nature, Extent & Timing of TOC",
            data={
                "main": "Inquiry alone is **NOT** sufficient to test operating effectiveness of controls",
                "subs": [
                    "Perform other procedures in combination with inquiry: how controls applied at relevant times; consistency; by whom/by what means",
                    "Determine whether controls depend on **indirect controls** → evidence on those too if necessary",
                    "Inquiry + inspection / reperformance may provide more assurance than inquiry + observation",
                    "Test controls for the particular time, or **throughout the period**, for which auditor intends to rely",
                    "Using previous audit evidence: establish continuing relevance — whether significant changes occurred",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Evaluating Controls & Deviations",
            data={
                "main": "Misstatements detected by substantive procedures may indicate controls are **not** operating effectively",
                "subs": [
                    "Absence of misstatements detected by substantive procedures does **NOT** provide evidence that controls are effective",
                    "A material misstatement detected = strong indicator of a **significant deficiency** in IC",
                    "When deviations detected from controls auditor intends to rely on → specific inquiries; determine whether TOC provide basis for reliance / additional TOC needed / address via substantive procedures",
                    "Irrespective of assessed RoMM → design & perform **substantive procedures** for each material class of transactions, account balance & disclosure",
                ],
                "note": "Reflects: risk assessment is judgmental; inherent limitations of IC incl. management override",
            },
        ),
        ChartPage(
            kind="hub",
            title="Substantive Procedures (SA 330)",
            data={
                "main": "Substantive procedures = designed to detect material misstatements at the **assertion level**",
                "common": "Comprise two types",
                "spokes": [
                    "**Tests of details** — (i) Tests of transactions (**vouching**); (ii) Tests of balances (**verification**)",
                    "**Substantive analytical procedures** — evaluations of financial info through analysis of plausible relationships among financial & non-financial data",
                    "May use only SAP / only TOD / combination — depending on circumstances & assessed risks",
                    "Extent of substantive procedures may need to increase when TOC results are unsatisfactory",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Documenting the Risks (SA 315)",
            data={
                "main": "The auditor shall document:",
                "subs": [
                    "Discussion among engagement team & significant decisions reached",
                    "Key elements of understanding regarding each aspect of entity & environment and each IC component; sources of information; RAP performed",
                    "Identified & assessed RoMM at **FS level** and at **assertion level**",
                    "Risks identified, and related controls about which auditor has obtained an understanding",
                ],
            },
        ),
    ]

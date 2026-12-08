"""Chapter 1 — Nature, Objective and Scope of Audit (ICAI wording → RJ chart style)."""

from chartbook.engine.charts import ChartPage

CHAPTER_NO = 1
CHAPTER_TITLE = "Nature, Objective and Scope of Audit"


def get_charts():
    return [
        # --- Overview ---
        ChartPage(
            kind="overview",
            title="Chapter Overview",
            data={
                "items": [
                    {"num": "I", "text": "Meaning and Nature of Auditing"},
                    {"num": "II", "text": "Interdisciplinary Nature of Auditing"},
                    {
                        "num": "III",
                        "text": "Objectives of Audit (SA 200)",
                        "subs": ["**Reasonable assurance**", "Report & communicate"],
                    },
                    {
                        "num": "IV",
                        "text": "Scope of Audit",
                        "subs": ["What it includes", "What it does NOT include"],
                    },
                    {"num": "V", "text": "Inherent Limitations of Audit"},
                    {
                        "num": "VI",
                        "text": "Engagement, Benefits & Appointment",
                        "subs": ["Mandatory / Voluntary", "Who appoints", "To whom report"],
                    },
                    {
                        "num": "VII",
                        "text": "Assurance Engagements",
                        "subs": ["Reasonable assurance", "Limited assurance"],
                    },
                    {
                        "num": "VIII",
                        "text": "Engagement & Quality Control Standards",
                        "subs": ["SAs", "SREs", "SAEs", "SRSs", "SQC"],
                    },
                ]
            },
        ),
        # --- Meaning ---
        ChartPage(
            kind="chain",
            title="Meaning of Audit",
            data={
                "boxes": [
                    'An audit is an **independent examination** of financial information of any entity',
                    'whether **profit oriented or not**, and irrespective of its **size or legal form**',
                    'when such an examination is conducted with a view to **expressing an opinion** thereon',
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Nature of Auditing — Key Points",
            data={
                "main": "Incisive analysis of meaning of auditing",
                "subs": [
                    "Audit is an **independent examination** of financial information. Independence ⇒ judgement not subordinate to wishes/direction of another",
                    "Entity need **not** be profit oriented (NGO / charitable trust). Any size; any legal form (proprietorship, firm, LLP, company, society, trust)",
                    "Purpose of audit is to **express an opinion** on the FS",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Auditor ensures FS would not mislead",
            data={
                "main": "Preparation & presentation of FS = responsibility of **management**. Auditor expresses opinion by **written audit report**",
                "subs": [
                    "Accounts drawn up with reference to entries in books of account",
                    "Entries adequately supported by **sufficient and appropriate** evidence (SAAE)",
                    "None of the entries omitted in compilation",
                    "Information clear and unambiguous",
                    "Amounts properly classified, described & disclosed as per accounting standards",
                    "Statement of accounts presents a **true and fair** picture of operational results and of assets & liabilities",
                ],
                "note": "Auditing provides **assurance** → confidence to users → lends **credibility** to FS",
            },
        ),
        # --- Interdisciplinary ---
        ChartPage(
            kind="hub",
            title="Interdisciplinary Nature of Auditing",
            data={
                "main": "Auditing is **interdisciplinary** in nature",
                "common": "Draws from diverse subjects & makes use of them",
                "spokes": [
                    "**Accounting** — FS are result of overall accounting process",
                    "**Law** — business & taxation laws affecting the entity",
                    "**Economics** — overall economic environment of client",
                    "**Behavioural Science** — human behaviour for inquiries",
                    "**Statistics & Mathematics** — sampling; inventory verification",
                    "**Data Processing** — EDP auditing",
                    "**Financial Management** — funds flow, WC, ratios, capital budgeting",
                    "**Production** — understand client business functions",
                ],
            },
        ),
        # --- Objectives ---
        ChartPage(
            kind="bilateral",
            title="Objectives of Audit — SA 200",
            data={
                "main": "Overall Objectives of the Independent Auditor (SA 200)",
                "left_title": "(a)",
                "right_title": "(b)",
                "left": [
                    "To obtain **reasonable assurance** about whether the FS as a whole are free from **material misstatement**, whether due to fraud or error",
                    "thereby enabling the auditor to express an opinion on whether FS are prepared, in all material respects, in accordance with an applicable **FRF**",
                ],
                "right": [
                    "To **report** on the FS, and **communicate** as required by the SAs, in accordance with the auditor’s findings",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Reasonable Assurance vs Absolute Assurance",
            data={
                "main": "**Reasonable assurance** is to be distinguished from **absolute assurance**",
                "subs": [
                    "**Absolute assurance** = complete assurance / guarantee that FS are free from material misstatements",
                    "**Reasonable assurance** = high-level of assurance but **NOT** complete assurance / NOT a complete guarantee",
                ],
                "note": "Audit procedures applied as per SAs → evidence obtained & evaluated → conclusions → opinion → high level of assurance = **reasonable assurance**",
            },
        ),
        ChartPage(
            kind="points",
            title="Analysis of Objectives",
            data={
                "points": [
                    {
                        "label": "1)",
                        "text": "Objective = obtain **reasonable assurance** whether FS as a whole are free from **material misstatement** whether due to fraud or error",
                    },
                    {
                        "label": "2)",
                        "text": "Misstatements can occur due to **fraud or error or both**. Effect seen on FS as a whole, in totality",
                    },
                    {
                        "label": "3)",
                        "text": "Enables opinion whether FS prepared, in all material respects, as per applicable **FRF**",
                    },
                    {
                        "label": "4)",
                        "text": "Opinion reported & communicated through a **written report** as required by SAs",
                    },
                ]
            },
        ),
        # --- Scope ---
        ChartPage(
            kind="cascade",
            title="Scope of Audit — Purpose",
            data={
                "main": "Purpose of an audit = enhance the **degree of confidence** of intended users in the FS",
                "subs": [
                    "Users: shareholders, employees, customers, government & regulatory authorities, bankers etc.",
                    "Achieved by expression of an **opinion** whether FS prepared, in all material respects, as per applicable **FRF**",
                    "Applicable **FRF** = framework acceptable in view of nature of entity & objective of FS, or required by law/regulation (e.g. Schedule III, Companies Act, 2013)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Scope — What it INCLUDES",
            data={
                "main": "Points included in scope of audit of FS",
                "subs": [
                    "(1) **Coverage of all aspects of entity** relevant to the FS being audited",
                    "(2) **Reliability and sufficiency** of financial information — underlying accounting records & source data (bills, vouchers) as reliable & sufficient basis; via study of accounting systems & IC + tests/enquiries/procedures",
                    "(3) **Proper disclosure** of financial information — FS properly summarise transactions; evaluate selection & consistent application of accounting policies by management",
                ],
                "note": "FS prepared on **historical financial information** basis ⇒ audit of FS is also based upon historical financial information",
            },
        ),
        ChartPage(
            kind="split",
            title="Scope — What it does NOT include",
            data={
                "columns": [
                    {
                        "heading": "Outside competence",
                        "items": [
                            "Physical condition of sophisticated machinery",
                            "Suitability & life of civil structures (buildings)",
                            "Require different skillsets (qualified engineers)",
                        ],
                    },
                    {
                        "heading": "Not authentication / investigation",
                        "items": [
                            "Auditor is **not** an expert in authentication of documents",
                            "Genuineness of documents cannot be authenticated by him",
                            "Audit is **NOT** an official investigation into alleged wrongdoing",
                            "No specific legal powers of search / recording statements on oath",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Audit vs Investigation",
            data={
                "main": "Audit is **distinct** from investigation",
                "left_title": "Audit",
                "right_title": "Investigation",
                "left": [
                    "Obtain **reasonable assurance** whether FS as a whole free from **material misstatement** (fraud or error) → express opinion",
                    "Scope is **general and broad**",
                ],
                "right": [
                    "Critical examination of accounts with a **special purpose** (e.g. suspected fraud)",
                    "Scope is **specific and narrow**",
                ],
            },
        ),
        # --- Inherent limitations ---
        ChartPage(
            kind="overview",
            title="Inherent Limitations of Audit",
            data={
                "items": [
                    {"num": "1", "text": "Nature of financial reporting"},
                    {"num": "2", "text": "Nature of audit procedures", "subs": ["Practical limitations", "Legal limitations"]},
                    {"num": "3", "text": "Not in nature of investigation"},
                    {"num": "4", "text": "Timeliness of financial reporting & decrease in relevance over time"},
                    {"num": "5", "text": "Future events"},
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="(1) Nature of Financial Reporting",
            data={
                "main": "Preparation of FS involves making many **judgments** by management",
                "subs": [
                    "Judgments may involve **subjective decisions** or a degree of **uncertainty**",
                    "Therefore auditor may **not** obtain absolute assurance that FS are free from material misstatements",
                    "Premise: management acknowledges responsibility for preparation of FS as per **FRF** and for devising suitable **IC**",
                    "Controls may not produce reliable information due to their **own limitations** (e.g. collusion / override)",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="(2) Nature of Audit Procedures",
            data={
                "main": "Practical & **legal limitations** on ability of auditor to obtain audit evidence",
                "left_title": "Practical",
                "right_title": "Legal / Other",
                "left": [
                    "Auditor does **not** test all transactions and balances — forms opinion by testing **samples**",
                ],
                "right": [
                    "Management may not provide complete information — auditor cannot force; can only **report**",
                    "Dishonest management may conceal fraud by sophisticated schemes; produce fabricated documents",
                    "Auditor not expert in authentication → may accept invalid evidence",
                    "Related party paper transactions may not be detected",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="(3)(4)(5) Further Inherent Limitations",
            data={
                "main": "Auditor cannot obtain **absolute assurance** — SA 200",
                "subs": [
                    "(3) Audit is **not** an official investigation into alleged wrongdoing",
                    "(4) Relevance of information tends to diminish over time — balance between reliability & cost",
                    "(5) **Future events** or conditions may affect entity adversely; business may cease due to market/conditions/new models",
                ],
                "note": "Auditor is not expected to, and **cannot**, reduce **audit risk** to zero because of inherent limitations of an audit",
            },
        ),
        # --- Engagement & benefits ---
        ChartPage(
            kind="cascade",
            title="What is an Engagement?",
            data={
                "main": "Engagement = an arrangement to do something",
                "subs": [
                    "In auditing: formal agreement between auditor and client under which auditor agrees to provide auditing services",
                    "Takes the shape of **engagement letter**",
                    "External audit engagements enhance degree of confidence of intended users of FS — also **reasonable assurance** engagements",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Benefits of Audit — Why Audit is Needed?",
            data={
                "main": "Benefits flowing from the process of audit",
                "subs": [
                    "Audited accounts provide **high quality information** & confidence (Auditing Standards recognized globally)",
                    "In companies, safeguards interest of **shareholders** (owners) via independent mechanism",
                    "Acts as a **moral check** on employees from committing frauds",
                    "Helpful to government authorities for determining **tax liabilities**",
                    "Relied upon by lenders/bankers for **credit decisions**",
                    "May also detect **fraud or error** or both",
                    "Reviews existence & operations of various **controls** — useful at pointing out deficiencies",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Audit — Mandatory or Voluntary?",
            data={
                "main": "It is **not** necessary that audit is always legally mandatory",
                "left_title": "Mandatory",
                "right_title": "Voluntary",
                "left": [
                    "Companies compulsorily required under law",
                    "Non-corporate entities under tax laws (turnover threshold)",
                    "Schools etc. for grant / assistance from Government",
                ],
                "right": [
                    "Many entities get accounts audited voluntarily because of benefits",
                    "Internal rules requiring audit due to advantages flowing from audit",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Who Appoints? / To Whom Report?",
            data={
                "columns": [
                    {
                        "heading": "Who appoints an auditor",
                        "items": [
                            "Generally by **owners** or constitutional / government authorities",
                            "Companies → members (shareholders) in **AGM**",
                            "Government companies (India) → **C&AG**",
                            "Firm → partners of firm",
                            "May be appointed by government authority under tax laws",
                        ],
                    },
                    {
                        "heading": "To whom report is submitted",
                        "items": [
                            "Outcome = written **audit report** with opinion",
                            "Submitted to person making the **appointment**",
                            "Companies → **shareholders**",
                            "Firm → partners who engaged him",
                        ],
                    },
                ]
            },
        ),
        # --- Assurance ---
        ChartPage(
            kind="chain",
            title="Meaning of Assurance Engagement",
            data={
                "boxes": [
                    "Engagement in which a **practitioner** expresses a conclusion",
                    "designed to enhance the **degree of confidence** of the intended users other than the responsible party",
                    "about the outcome of the evaluation or measurement of a **subject matter** against **criteria**",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Elements of an Assurance Engagement",
            data={
                "main": "Five elements comprise an assurance engagement",
                "subs": [
                    "1. A **three party relationship** — practitioner, responsible party, and intended users",
                    "2. An **appropriate subject matter**",
                    "3. **Suitable criteria**",
                    "4. **Sufficient appropriate** evidence (SAAE)",
                    "5. A **written assurance report** in the form appropriate to a reasonable assurance engagement or a limited assurance engagement",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Reasonable vs Limited Assurance",
            data={
                "main": "Types of Assurance Engagement",
                "left_title": "Reasonable assurance",
                "right_title": "Limited assurance",
                "left": [
                    "High, but not absolute, level of assurance",
                    "Opinion in **positive** form (e.g. FS give true & fair view / prepared in all material respects as per FRF)",
                    "Example: **Audit** of historical financial information",
                ],
                "right": [
                    "Meaningful level of assurance that is **lower** than reasonable assurance",
                    "Conclusion in **negative** form (e.g. nothing has come to attention…)",
                    "Example: **Review** of historical financial information",
                ],
            },
        ),
        # --- Qualities & Standards ---
        ChartPage(
            kind="cascade",
            title="Qualities of Auditor",
            data={
                "main": "Qualities expected of an auditor",
                "subs": [
                    "Independence, integrity and objectivity",
                    "Professional competence and due care",
                    "**Professional skepticism** and **professional judgement**",
                    "Knowledge of accounting, auditing, laws and business",
                    "Tact, diligence, curiosity and analytical mind",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Engagement Standards — Framework",
            data={
                "main": "Standards issued under authority of ICAI Council",
                "subs": [
                    "**Standards on Auditing (SAs)** — apply in audit of historical financial information",
                    "**Standards on Review Engagements (SREs)** — apply in review of historical financial information",
                    "**Standards on Assurance Engagements (SAEs)** — apply in assurance engagements other than audits and reviews of historical financial information",
                    "**Standards on Related Services (SRSs)** — apply in agreed-upon procedures and compilation engagements",
                ],
                "note": "**SQC 1** — Quality Control for Firms that Perform Audits and Reviews of Historical Financial Information, and Other Assurance and Related Services Engagements",
            },
        ),
        ChartPage(
            kind="points",
            title="Basic Purpose of Engagement Standards",
            data={
                "intro": "Engagement Standards (SAs / SREs / SAEs / SRSs) seek to:",
                "points": [
                    {
                        "label": "→",
                        "text": "Describe the **basic principles** that govern an audit / review / assurance / related service",
                    },
                    {
                        "label": "→",
                        "text": "Provide a **framework** for performing / promoting quality engagements",
                    },
                    {
                        "label": "→",
                        "text": "Introduce necessary considerations / establish related **requirements** / provide guidance",
                    },
                    {
                        "label": "→",
                        "text": "SAs are to be followed in audit of historical FS whenever independent audit required / independently undertaken",
                    },
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="SA 200 — Overall Themes (Revision Hub)",
            data={
                "main": "SA 200 — Overall Objectives of the Independent Auditor",
                "common": "Conduct of an audit in accordance with SAs",
                "spokes": [
                    "Obtain **reasonable assurance** → opinion on FS vs **FRF**",
                    "Report & communicate as required by SAs",
                    "**Professional skepticism** throughout",
                    "**Professional judgement** in planning & performing",
                    "Obtain **SAAE** to reduce audit risk to acceptably low level",
                    "Comply with relevant **ethical requirements** incl. independence",
                    "Recognize **inherent limitations** of audit",
                ],
            },
        ),
    ]

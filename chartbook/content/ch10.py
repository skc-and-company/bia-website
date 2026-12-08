"""Chapter 10 — Audit of Banks (ICAI wording → RJ chart style)."""

from chartbook.engine.charts import ChartPage

CHAPTER_NO = 10
CHAPTER_TITLE = "Audit of Banks"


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
                        "text": "Introduction — Types of Banks & RBI",
                    },
                    {
                        "num": "II",
                        "text": "Regulatory Framework & Peculiarities",
                    },
                    {
                        "num": "III",
                        "text": "Accounting System & Bank Audit Approach",
                    },
                    {
                        "num": "IV",
                        "text": "Form of FS, Appointment & Auditor’s Report",
                        "subs": ["LFAR", "Reporting to RBI"],
                    },
                    {
                        "num": "V",
                        "text": "Conducting an Audit",
                    },
                    {
                        "num": "VI",
                        "text": "Advances — Nature, Security, IRAC & NPA",
                    },
                    {
                        "num": "VII",
                        "text": "Drawing Power & Audit of Advances",
                    },
                    {
                        "num": "VIII",
                        "text": "Audit of Revenue Items (P&L)",
                    },
                ]
            },
        ),
        # --- Introduction ---
        ChartPage(
            kind="cascade",
            title="Banking Sector — Why Audit Matters",
            data={
                "main": "Banking sector = backbone of economy — deals with mammoth amounts of **public monies**; highly sensitive to reputational risk",
                "subs": [
                    "Exposed to various risks in its operations — must stay healthy, safe and sound",
                    "One of the most important factors = **reliable financial information** supported by quality bank audits",
                    "Bank accepts deposits and lends; spread (lending rate − deposit rate) meets costs leaving profits",
                    "Lending → assets in form of **advances** in FS of a bank",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Types of Banks in India",
            data={
                "columns": [
                    {
                        "heading": "Traditional",
                        "items": [
                            "**Commercial Banks** — accepting deposits & granting advances",
                            "**Regional Rural Banks (RRBs)** — rural communities’ basic banking needs",
                            "**Co-operative Banks** — Cooperative Principles; agri & rural sectors",
                        ],
                    },
                    {
                        "heading": "Specialised / Newer",
                        "items": [
                            "**Payments Banks** — restricted deposits; **cannot** issue loans & credit cards; Current/Savings, ATM, Internet/Mobile banking",
                            "**Development Banks** — funds for infrastructure (IFCI, IDBI, SIDBI)",
                            "**Small Finance Banks** — unserved/unorganised sectors (small farmers, micro business)",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="RBI — Regulating Body",
            data={
                "main": "Functioning of banking industry regulated by **Reserve Bank of India** (Central Bank)",
                "subs": [
                    "Development and supervision of Indian financial system (banks & NBFIs)",
                    "Determining monetary and credit policies (with Central Government)",
                    "Regulating activities of commercial and other banks",
                    "Important functions: issuance of currency; regulation of currency issue; banker to Central & State Governments; banker to commercial & other banks",
                    "No bank can commence business or open new branches without **licence** from RBI; RBI has power to **inspect** any bank",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Regulatory Framework — Key Enactments",
            data={
                "points": [
                    {"label": "•", "text": "Banking Regulation Act, 1949"},
                    {"label": "•", "text": "State Bank of India Act, 1955; Banking Companies (Acquisition…) Acts 1970 & 1980"},
                    {"label": "•", "text": "Companies Act, 2013; Regional Rural Banks Act, 1976"},
                    {"label": "•", "text": "Information Technology Act, 2000; Prevention of Money Laundering Act, 2002"},
                    {"label": "•", "text": "SARFAESI Act, 2002; Credit Information Companies Regulation Act, 2005"},
                    {"label": "•", "text": "Payment and Settlement Systems Act, 2007; **RBI Act, 1934** (directions to banks)"},
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Peculiarities of Bank Audit",
            data={
                "main": "Why bank audit is special",
                "subs": [
                    "Huge volumes and complexity of transactions",
                    "Wide geographical spread of banks’ network",
                    "Large range of products and services offered",
                    "Extensive use of **technology** (CBS / Core Banking Solution)",
                    "Strict vigilance by the banking regulator",
                ],
                "note": "Banking operations conducted only at **branches**; other offices = controlling/administrative (policies, systems, IC, monitoring)",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Types of Bank Audit Reports (SCAs)",
            data={
                "main": "Statutory Central Auditors furnish, in addition to main audit report:",
                "subs": [
                    "Report on adequacy & operating effectiveness of **IC** over Financial Reporting (Sec 143(3)(i) — companies)",
                    "**Long Form Audit Report (LFAR)**",
                    "Report on compliance with **SLR** requirements",
                    "Report on treasury operations vs RBI instructions",
                    "Report on income recognition, asset classification & provisioning as per RBI guidelines",
                    "Report on serious irregularity requiring immediate attention",
                    "Report on Ghosh Committee (frauds) & Jilani Committee (IC/inspection/credit) compliance",
                    "Report on instances of adverse credit-deposit ratio in rural areas",
                ],
            },
        ),
        # --- Accounting & Approach ---
        ChartPage(
            kind="cascade",
            title="Understanding Accounting System in Banks",
            data={
                "main": "Computerised / CBS environment — integrity of recording, transmission & storage of data",
                "subs": [
                    "Auditor must be familiar with & satisfied that latest applicable **RBI** norms/parameters are built into the system generating classification / provisions / income recognition",
                    "Should **not** assume system-generated information is correct without evidence that it is based on required parameters",
                    "Use **professional skepticism** and prudence — perform manual checks where needed; document results",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Bank Audit Approach — Audit Plan & Control Environment",
            data={
                "main": "Draw an audit plan based on:",
                "subs": [
                    "Nature and level of operations",
                    "Nature of adverse features",
                    "Level of compliance based on previous reports",
                    "Audit risks based on inadequacy in or breach of **IC** and familiarization exercise",
                ],
                "note": "Bank should have appropriate controls: segregation of duties (front/back office), accurate measurement & reporting, verification & approval, reconciliation, limits, exceptions, physical security, contingency planning",
            },
        ),
        ChartPage(
            kind="hub",
            title="Control Activity Questions — Who / What / When / Where / Why / How",
            data={
                "main": "Common questions while undertaking control activities",
                "common": "Evaluate design & operation of controls",
                "spokes": [
                    "**Who** performs? Knowledge & authority?",
                    "**What** evidence demonstrates control is performed?",
                    "**When** & with what frequency? Enough to prevent/detect/correct RoMM?",
                    "**Where** is evidence retained? Accessible for audit?",
                    "**Why** is control performed? What errors prevented/detected?",
                    "**How** performed? Can it be bypassed? How are exceptions resolved?",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Engagement Team Discussions",
            data={
                "main": "Engagement Team = all personnel performing engagement, including experts contracted by firm",
                "subs": [
                    "Hold discussions to gain better understanding of bank & its environment, including **IC**",
                    "Assess potential for **material misstatements** of the FS",
                    "Discuss susceptibility of bank’s FS to material misstatements due to fraud/error — including how fraud might occur",
                    "All discussions should be appropriately **documented**",
                ],
            },
        ),
        # --- FS Form & Appointment ---
        ChartPage(
            kind="cascade",
            title="Form & Content of Financial Statements",
            data={
                "main": "Sec 29(1)/(2) Banking Regulation Act, 1949 — also applicable to nationalised banks, SBI, RRBs",
                "subs": [
                    "Prepare Balance Sheet & Profit and Loss Account in forms set out in **Third Schedule** (or as near thereto)",
                    "**Form A** = Balance Sheet; **Form B** = Profit and Loss Account",
                    "Comply with disclosure requirements under Accounting Standards (Sec 133 Companies Act / ICAI AS) as applicable to banking companies",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Appointment / Remuneration / Powers",
            data={
                "columns": [
                    {
                        "heading": "Appointment",
                        "items": [
                            "Banking company → appointed at **AGM** of shareholders",
                            "Nationalised bank → by bank through **Board of Directors**",
                            "In either case — **RBI approval** required before appointment",
                            "RRBs → by bank with approval of **Central Government**",
                        ],
                    },
                    {
                        "heading": "Remuneration & Powers",
                        "items": [
                            "Remuneration of auditor of banking company fixed in AGM",
                            "Nationalised bank / SBI / subsidiary / RRB — as determined by RBI with previous approval of Central Government",
                            "Powers & duties of bank auditor same as company auditor under Companies Act (as applicable)",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Auditor’s Report — Nationalised Bank / SBI",
            data={
                "main": "Report to the **Central Government** stating:",
                "subs": [
                    "(a) Whether FS present a **true and fair** view; whether explanations/information called for given & satisfactory",
                    "(b) Whether transactions which came to notice have been within the **powers** of the bank",
                    "(c) Whether returns from offices & branches found **adequate** for purpose of audit",
                    "(d) Any other matter which should be brought to notice of Central Government",
                ],
                "note": "Banking company auditor also states matters under Sec 143 Companies Act; **CARO 2020 not applicable** to banking company (Sec 5(c) BR Act)",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Long Form Audit Report (LFAR) & Reporting to RBI",
            data={
                "main": "LFAR — matters specified by **RBI**; required for public sector, private sector & foreign banks (and branches)",
                "subs": [
                    "Statutory Central Auditors submit LFAR to banks latest by **30th June** every year",
                    "If accounting professional finds anything susceptible to fraud / excess power / foul play — refer matter to **regulator**; deliberate failure → liable for action",
                    "Consider SA 250 (laws & regulations) & SA 240 (fraud) — duty of confidentiality overridden by statute/law/courts",
                    "Auditor not expected to look into each transaction but evaluate system as a whole; if comes across instance — report to RBI **in addition to** Chairman/MD/CEO",
                ],
            },
        ),
        # --- Conducting audit ---
        ChartPage(
            kind="points",
            title="Conducting an Audit — Preliminaries",
            data={
                "intro": "Before commencing bank audit engagement:",
                "points": [
                    {
                        "label": "1)",
                        "text": "Declare **indebtedness** — ensure not disqualified (indebtedness to bank / guarantee beyond prescribed limit)",
                    },
                    {
                        "label": "2)",
                        "text": "Ensure letter of appointment / signed engagement letter is formalised before commencing",
                    },
                    {
                        "label": "3)",
                        "text": "Communicate with previous auditor (Clause 8, Part I, First Schedule, CA Act) — obtain **NOC**",
                    },
                    {
                        "label": "4)",
                        "text": "Agree terms as per **SA 210** for each period before significant fieldwork",
                    },
                    {
                        "label": "5)",
                        "text": "Initial engagements — SA 510 Opening Balances; if opening balances materially misstated & not properly accounted → qualified / adverse opinion",
                    },
                    {
                        "label": "6)",
                        "text": "Assess **engagement risk** before acceptance; establish engagement team; understand bank & environment (SA 315)",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Understanding Bank Environment & Risk Management",
            data={
                "main": "SA 315 — identify & assess RoMM at FS level and assertion level",
                "subs": [
                    "Understanding enables auditor to identify & assess risk and develop audit plan for operating effectiveness of controls & specific risks",
                    "Understand accounting process — produces financial/operational info; contributes to **IC**",
                    "Effective risk management generally requires: oversight by **TCWG**; identification/measurement/monitoring of risks; control activities; monitoring; reliable information systems",
                ],
            },
        ),
        # --- Advances ---
        ChartPage(
            kind="bilateral",
            title="Advances — Funded vs Non-Funded",
            data={
                "main": "Advances generally = largest item on assets side; major source of bank income",
                "left_title": "Funded",
                "right_title": "Non-funded",
                "left": [
                    "Actual transfer of funds from bank to borrower",
                    "Term loans; Cash credits; Overdrafts; Demand Loans",
                    "Bills Discounted and Purchased",
                    "Participation on Risk Sharing basis; Interest-bearing Staff Loans",
                ],
                "right": [
                    "Do **not** involve such transfer of funds",
                    "Letters of credit",
                    "Bank guarantees, etc.",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Legal Disclosure of Advances in Balance Sheet",
            data={
                "main": "Disclosure requirements (BR Act Third Schedule)",
                "subs": [
                    "A: Bills purchased & discounted; Cash credits, Overdrafts & loans repayable on demand; Term Loans",
                    "B: Secured by tangible assets; Covered by Bank/Government guarantees; Unsecured",
                    "C I Advances in India: Priority sectors; Public sector; Banks; Others",
                    "C II Advances outside India: Due from Banks; Due from Others (Bills / Syndicated loans / Others)",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Classification — Sector Wise & Security Wise",
            data={
                "main": "Classification of Advances",
                "left_title": "Sector-wise",
                "right_title": "Security-wise",
                "left": [
                    "RBI common guidelines for lending to **Priority Sector**",
                    "Examples: Agriculture, MSME, Education, Housing, etc.",
                    "RBI issues targets for banks for priority sector lending",
                ],
                "right": [
                    "**Primary security** = security offered / against which credit extended — principal security",
                    "**Collateral security** = additional security (tangible/intangible; movable/immovable)",
                    "Common: guarantor; goods/stocks/debtors; gold; immovable property; plantations; third-party guarantees; banker’s general lien; life policies; stock exchange securities",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="Mode of Creation of Security",
            data={
                "main": "Depending on nature of item — creation of security may take form of:",
                "common": "Modes of creating charge / security",
                "spokes": [
                    "**Mortgage** — Registered Mortgage Deed; Equitable mortgage by delivery of title deeds",
                    "**Pledge** — bailment/delivery of goods; specific charge; ownership with pledger",
                    "**Hypothecation** — equitable charge; neither ownership nor possession transferred; borrower as agent/trustee; DP from stock statements",
                    "**Assignment** — transfer of actionable claims (book debts, life policies)",
                    "**Set-off** — statutory right to adjust debit vs credit balances (same name & right); all branches = one entity",
                    "**Lien** — legal charge with owner’s consent; seize & dispose asset under lien",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="NPA — Definition (RBI Prudential Norms)",
            data={
                "main": "An asset becomes **NPA** when it ceases to generate income for the Bank",
                "subs": [
                    "Interest and/or instalment of principal remain **overdue** for more than **90 days** in respect of a term loan",
                    "Account remains ‘**out of order**’ in respect of an Overdraft/Cash Credit (OD/CC)",
                    "Bill remains overdue for more than **90 days** in case of bills purchased and discounted",
                ],
                "note": "**Overdue** = any amount due under any credit facility not paid on the due date fixed by the bank",
            },
        ),
        ChartPage(
            kind="cascade",
            title="‘Out of Order’ — Meaning",
            data={
                "main": "An account should be treated as ‘out of order’ if:",
                "subs": [
                    "Outstanding balance remains continuously in excess of sanctioned limit / **drawing power**, **or**",
                    "Outstanding balance in principal operating account is less than sanctioned limit/DP, but there are **no credits continuously for 90 days** as on Balance Sheet date, **or**",
                    "Credits are there but **not enough** to cover the interest debited during the same period",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Categories of NPAs & Provisioning",
            data={
                "columns": [
                    {
                        "heading": "Substandard / Loss",
                        "items": [
                            "**Substandard** — remained NPA ≤ 12 months → provision **15%**",
                            "**Loss Assets** — loss identified by bank / internal or external auditors / RBI inspection but not written off wholly → **100%**",
                        ],
                    },
                    {
                        "heading": "Doubtful (after 12 months as substandard)",
                        "items": [
                            "D1 (up to 1 year): Secured **25%** + Unsecured **100%**",
                            "D2 (1 to 3 years): Secured **40%** + Unsecured **100%**",
                            "D3 (more than 3 years): Secured **100%** + Unsecured **100%**",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="points",
            title="NPA Classification — Important Notes",
            data={
                "points": [
                    {
                        "label": "1)",
                        "text": "Classification based on **record of recovery**. Availability of security or net worth of borrower/guarantor **not** taken into account for treating advance as NPA",
                    },
                    {
                        "label": "2)",
                        "text": "Asset classification is **borrower-wise** and not facility-wise — all facilities including investments in securities termed NPA",
                    },
                    {
                        "label": "3)",
                        "text": "Accounts regularised near BS date with solitary/few credits — handle with care; if inherent weakness → deem as NPA; check pre/post year-end reversals",
                    },
                    {
                        "label": "4)",
                        "text": "Central Govt guaranteed advances (guarantee not invoked/repudiated) = Standard for provisioning but NPA for **income recognition**; State Govt guaranteed → NPA if overdue > 90 days for both",
                    },
                    {
                        "label": "5)",
                        "text": "Consortium advances — classification based on record of recovery of **respective** member banks; if remittances pooled & share not parted → NPA in books of other members",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Computation of Drawing Power (DP)",
            data={
                "main": "DP = limit up to which firm/company can withdraw from working capital limit sanctioned",
                "subs": [
                    "Different from **Sanctioned Limit** (total exposure bank can take) — DP calculated based on primary security less margin as on a particular date",
                    "All accounts kept within both DP and sanctioned limit at all times",
                    "DP based on current stock statement — stock statements relied upon should **not** be older than **three months**; older → outstanding deemed irregular",
                    "Stock audit for accounts having funded exposure of more than **Rs.5 crores**",
                    "Special consideration to proper reporting of **sundry creditors** for calculating DP",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Advances — Auditor’s Primary Concerns",
            data={
                "main": "Obtain evidence about:",
                "subs": [
                    "Amounts in BS in respect of advances outstanding at BS date",
                    "Advances represent amounts **due** to the bank",
                    "Amounts appropriately supported by loan documents",
                    "There are **no unrecorded** advances",
                    "Stated basis of valuation appropriate; recoverability recognised",
                    "Disclosed, classified & described as per accounting policies & statutory/regulatory requirements",
                    "Appropriate **provisions** as per RBI norms, AS and GAAP",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Advances — How to Obtain SAAE",
            data={
                "main": "Study & evaluation of **IC** relating to advances, and by:",
                "subs": [
                    "Examining validity of recorded amounts",
                    "Examining loan documentation",
                    "Reviewing operation of the accounts",
                    "Examining existence, enforceability and valuation of the security",
                    "Checking compliance with RBI norms including classification & provisioning",
                    "Carrying out appropriate analytical procedures",
                ],
                "note": "Examine **all large advances** (e.g. year-end balance > Rs.10 crore or 10% of aggregate year-end advances of branch, whichever less); problem accounts in detail; sampling for others based on IC efficacy",
            },
        ),
        ChartPage(
            kind="points",
            title="Internal Controls over Advances — Key Features",
            data={
                "points": [
                    {
                        "label": "→",
                        "text": "Advance only after satisfying credit worthiness & obtaining sanction from appropriate authorities",
                    },
                    {
                        "label": "→",
                        "text": "All necessary documents executed **before** advances are made",
                    },
                    {
                        "label": "→",
                        "text": "Compliance with terms of sanction and **end use** of funds ensured",
                    },
                    {
                        "label": "→",
                        "text": "Sufficient margin kept; availability ensured at regular intervals; DP Register updated monthly",
                    },
                    {
                        "label": "→",
                        "text": "Accounts kept within DP & sanctioned limit; irregularities reported to controlling authority",
                    },
                    {
                        "label": "→",
                        "text": "Operation of each advance reviewed at least once a year (more frequent for large advances)",
                    },
                ],
            },
        ),
        # --- Revenue ---
        ChartPage(
            kind="bilateral",
            title="P&L — Income Heads (Form B, Third Schedule)",
            data={
                "main": "Sec 29(1) BR Act — Profit and Loss Account in Form B",
                "left_title": "Interest Earned",
                "right_title": "Other Income",
                "left": [
                    "Interest/Discount on Advances/Bills",
                    "Interest Income on Investments",
                    "Interest on Balances with RBI and Other Inter-bank Funds",
                    "Others (any other interest/discount income)",
                ],
                "right": [
                    "Commission, Exchange and Brokerage",
                    "Profit on Sale of Investments; P/L on Revaluation of Investments",
                    "Profit on sale of Land, Buildings & Other Assets; P/L on Revaluation of Fixed Assets",
                    "Profit on exchange transactions; Dividends from subsidiaries/JVs; Miscellaneous income",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Income — Approach",
            data={
                "main": "Obtain **reasonable assurance** that recorded income arose from transactions of the period pertaining to the bank; no unrecorded income; recorded at appropriate amount",
                "subs": [
                    "RBI: income exceeding 1% of total income (gross) or 1% of net profit before taxes (net of costs) — consider on **accrual** as per AS 9",
                    "If not material as per norms — may recognise when received; auditors need not qualify",
                    "Banks recognise interest, fees, commission on accrual basis — essential that ultimate collection not unreasonable to expect",
                    "Significant uncertainty for **NPAs** — do **not** recognise income until actually realised; reverse/provide unrealised interest credited in previous year when facility first classified NPA (also Govt guaranteed)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Income — Special Cases & Reversal",
            data={
                "main": "Specific income recognition / reversal rules",
                "subs": [
                    "Interest on advances against Term Deposits, NSCs, IVPs, KVPs, Life policies — to income on due date if adequate **margin** available",
                    "Bills purchased — discount properly apportioned between years; unexpired discount = Other Liabilities",
                    "Bills for collection — customer credited only after actual collection; commission due only then",
                    "Fees/commissions from renegotiation/rescheduling — recognise on accrual over period covered by extension",
                    "If advance becomes NPA as at close of year — reverse/provide entire interest accrued & credited in past periods if not realised; same for fees/commission on NPAs",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Expenses — Broad Approach",
            data={
                "main": "Interest Expense, Operating Expenses, Provisions & Contingencies",
                "subs": [
                    "Verify interest on deposits & borrowings computed correctly and as per agreements / RBI norms",
                    "Operating expenses — vouch with supporting; ensure proper classification & period cut-off",
                    "Provisions & contingencies — verify NPA provisions as per IRAC norms; other provisions as per AS / management estimates with **SAAE**",
                    "Disclosure of prior period items as required",
                ],
            },
        ),
    ]

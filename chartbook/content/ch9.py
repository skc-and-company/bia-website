"""Chapter 9 — Special Features of Audit of Different Types of Entities (ICAI wording → RJ chart style)."""

from chartbook.engine.charts import ChartPage

CHAPTER_NO = 9
CHAPTER_TITLE = "Special Features of Audit of Different Types of Entities"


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
                        "text": "Government Audit & C&AG",
                        "subs": ["Duties & Powers", "Expenditure / Receipts / Stores", "Commercial Accounts"],
                    },
                    {"num": "II", "text": "Audit of Local Bodies"},
                    {"num": "III", "text": "Audit of NGOs"},
                    {
                        "num": "IV",
                        "text": "Sole Trader, Firm & LLP",
                    },
                    {
                        "num": "V",
                        "text": "Charitable, Educational, Hospital, Club, Cinema",
                    },
                    {
                        "num": "VI",
                        "text": "Hire Purchase & Leasing; Hotels",
                    },
                    {
                        "num": "VII",
                        "text": "Co-operative Societies",
                    },
                    {
                        "num": "VIII",
                        "text": "Trusts & Societies",
                    },
                ]
            },
        ),
        ChartPage(
            kind="hub",
            title="Audit of Different Entities — Common Points",
            data={
                "main": "Major points while auditing Educational Institution, Charitable Institutions, Cinema, Hospital etc.",
                "common": "Constitution & governance first",
                "spokes": [
                    "Examine the **constitution** of the organisation",
                    "Examine bye-laws / rules & regulations / trust deed",
                    "Examine powers of members of management and other officers",
                    "Examine minute books of managing committees / general meetings",
                    "Evaluate the **Internal Control** System",
                    "Examine accounting policies followed and accounting records maintained",
                    "Check expenditures (Salary, Rent, General Expenses etc.); verification of assets & liabilities",
                    "Check receipts (fees, rent, income on investment, donations and grants)",
                ],
            },
        ),
        # --- Government Audit ---
        ChartPage(
            kind="chain",
            title="Government Audit — Meaning (UN Handbook)",
            data={
                "boxes": [
                    "Objective, systematic, professional and **independent examination**",
                    "Of financial, administrative and other operations of a **public entity**",
                    "Made subsequently to their execution — for evaluating and verifying them",
                    "Presenting a report with explanatory comments, conclusions and recommendations",
                    "In case of examination of FS — expressing appropriate professional opinion on fairness of presentation",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Government Audit — Objectives",
            data={
                "main": "Aims to ensure **accountability** of the executive in respect of public revenue and expenditure",
                "subs": [
                    "(a) **Accounting for Public Funds** — mechanism for public accounting of government funds",
                    "(b) **Appraisal of Government policies** — operational, management, programme and policy aspects of public administration",
                    "(c) **Base for Corrective actions** — highlight lapses of lower hierarchy; help supervisory officers take corrective measures",
                ],
                "note": "Government audit is neither equipped nor intended to function as an investigating agency. In India, discharged by independent statutory authority of **C&AG** through Indian Audit and Accounts Department",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Parliamentary / Legislative Control",
            data={
                "main": "No expenditure can be incurred unless voted upon by Parliament / State Legislatures",
                "subs": [
                    "Funds for every such expenditure must be provided from out of the **Consolidated Fund** of India or of the State",
                    "Article 266 — Consolidated Fund of India = all revenue from direct & indirect taxes + loans taken by GoI + repayments of loans received",
                    "After expenditure incurred & accounts closed — Appropriation Accounts prepared; scrutinised by **Public Accounts Committee (PAC)**",
                    "Control exercised **before** spending and **after** expenditure is actually incurred",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="C&AG — Appointment, Removal & Tenure",
            data={
                "main": "Constitution guarantees **independence** of C&AG",
                "left_title": "Appointment / Removal",
                "right_title": "Tenure / Service",
                "left": [
                    "Appointed by the **President** of India",
                    "Shall **not** be removed except on ground of proven mis-behaviour or incapacity",
                    "Like Judge of Supreme Court — removed only when each House of Parliament decides by majority of not less than **2/3rd** of members present and voting",
                ],
                "right": [
                    "C&AG (Duties, Powers and Conditions of Service) Act, 1971 — fixed tenure",
                    "Salary equal to Judge of the **Supreme Court**",
                    "Parliament may determine salary & conditions — cannot be varied to his disadvantage after appointment",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Constitutional Provisions — Articles 149, 150, 151",
            data={
                "main": "Key Constitutional Articles relating to C&AG",
                "subs": [
                    "**Article 149** — C&AG shall perform duties & exercise powers in relation to accounts of Union, States and any other authority/body as prescribed by Parliament; Act of 1971 defines functions in detail",
                    "**Article 150** — Accounts of Union and States kept in such form as President may, on advice of C&AG, prescribe",
                    "**Article 151** — Reports of C&AG relating to accounts of Union/States submitted to President/Governor; shall cause them to be laid before Parliament/Legislature",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Duties of C&AG — Compile Accounts & General Audit",
            data={
                "main": "C&AG (Duties, Powers and Conditions of Service) Act, 1971",
                "subs": [
                    "(i) Compile and submit Accounts of Union and States from initial & subsidiary accounts; prepare annual receipts & disbursements accounts; submit to President / Governor / Administrator",
                    "(ii)(a) Audit & report on all expenditure from **Consolidated Fund** — moneys legally available & applicable; expenditure conforms to governing authority",
                    "(ii)(b) Audit & report all transactions relating to Contingency Funds and Public Accounts",
                    "(ii)(c) Audit & report on all trading, manufacturing and P&L accounts, balance-sheets and subsidiary accounts in any department",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Duties of C&AG — Receipts, Grants, Stores, Govt Companies",
            data={
                "main": "Further statutory duties of C&AG",
                "subs": [
                    "(iii) Audit of receipts & expenditure of body/authority **substantially financed** by grants/loans from Consolidated Fund (grant/loan ≥ Rs.25 lakhs **and** ≥ 75% of total expenditure)",
                    "(iv) Audit of Grants or Loans for specific purpose — scrutinise procedures by which sanctioning authority satisfies fulfilment of conditions; right of access to books",
                    "(v) Audit of receipts payable into Consolidated Fund — rules & procedures for assessment, collection & proper allocation of revenue",
                    "(vi) Audit of accounts of stores and inventory",
                    "(vii) Audit of Government Companies & Corporations — as per Companies Act, 2013; C&AG appoints auditor under Sec 139(5)/(7)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Powers of C&AG",
            data={
                "main": "Powers in connection with performance of duties",
                "subs": [
                    "(a) Inspect any office of accounts under control of Union or State Government",
                    "(b) Require accounts, books, papers and other documents relevant to transactions under audit be sent to specified places",
                    "(c) Put questions / make observations; call for information required for any account or report",
                    "(d) Dispense with any part of detailed audit; apply limited checks as he may determine",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="Expenditure Audit — Five Standards",
            data={
                "main": "Basic standards for audit of government expenditure",
                "common": "Ensure provision of funds authorised by competent authority",
                "spokes": [
                    "(i) Audit against **rules and orders** — conforms to statute & Financial Rules",
                    "(ii) Audit of **sanctions** — special or general sanction by competent authority",
                    "(iii) Audit against **provision of funds** — authorised appropriation",
                    "(iv) **Propriety** audit — financial propriety",
                    "(v) **Performance** audit — programmes/schemes run economically & yield expected results",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="(1) Audit against Rules & Orders",
            data={
                "main": "Expenditure conforms to Constitution, laws, financial rules, regulations & orders of competent authority",
                "subs": [
                    "Quasi-judicial type of work — interpretation of Constitution, statutes, rules; final power of interpretation does **not** vest with C&AG",
                    "Categories: powers to incur/sanction expenditure from Consolidated/Contingency Fund; mode of presentation of claims & withdrawals; conditions of service, pay, pensions",
                    "Executive frames rules; audit sees they are applied properly — **not** function of audit to prescribe what rules shall be",
                    "Audit examines rules to see: not inconsistent with Constitution/laws; consistent with essential requirements of audit & accounts (C&AG); not in conflict with higher authority; issuing authority has rule-making power",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="(2)(3) Audit of Sanctions & Against Provision of Funds",
            data={
                "main": "Sanction coverage + appropriation control",
                "subs": [
                    "Audit of sanctions — each item covered by sanction (general or special) of competent authority; authority competent by Constitution/law/rules/delegation",
                    "Audit against provision of funds — expenditure on purpose for which grant/appropriation provided; amount does **not** exceed appropriation made",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="(4) Propriety Audit — Standards of Financial Propriety",
            data={
                "intro": "Bring out improper, avoidable or ineffective expenditure even though conforming to rules. Looking into wisdom, faithfulness and economy of transactions.",
                "points": [
                    {
                        "label": "(a)",
                        "text": "Expenditure should not be prima facie more than the occasion demands — same vigilance as person of ordinary prudence with his own money",
                    },
                    {
                        "label": "(b)",
                        "text": "No authority should exercise powers of sanctioning expenditure to pass an order directly or indirectly to its **own advantage**",
                    },
                    {
                        "label": "(c)",
                        "text": "Public moneys should not be utilised for benefit of a particular person/section unless: amount insignificant; **or** claim enforceable in Court; **or** expenditure in pursuance of recognised policy/custom",
                    },
                    {
                        "label": "(d)",
                        "text": "Allowances (e.g. travelling) so regulated that they are not, on the whole, sources of **profit** to recipients",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="(5) Performance Audit — 3Es",
            data={
                "main": "Efficiency, Economy and Effectiveness audit (full scope / performance audit)",
                "subs": [
                    "**Efficiency audit** — schemes/projects executed & operations conducted economically; yielding expected results (relationship between goods/services produced and resources used)",
                    "**Economy audit** — whether government acquired financial, human & physical resources economically; sanctioning & spending authorities observed economy",
                    "**Effectiveness audit** — appraisal of performance of programmes/schemes/projects vs overall targeted objectives and efficiency of means adopted",
                ],
                "note": "Procedure: identification of topic → preliminary study → planning → execution of audit → reporting",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Receipts",
            data={
                "main": "Basic principle — more important to look at the **general** than the particular",
                "subs": [
                    "Whether all revenues/debts due correctly assessed, realised and credited",
                    "Whether adequate regulations & procedures framed for assessment, collection & proper allocation",
                    "Whether such regulations & procedures actually carried out",
                    "Adequate checks for prompt detection of irregularities, double/fraudulent refunds, loss of revenue through fraud/omission/negligence",
                    "Review systems & procedures for correct accounting of demands, collection, refunds; suggest improvement",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Stores and Inventories",
            data={
                "main": "Developed as part of expenditure audit — duties entrusted to C&AG",
                "subs": [
                    "Whether Regulations governing purchase, receipt, issue, custody, sale & inventory taking well devised and properly carried out",
                    "Bring to notice deficiencies in quantities or defects in system of control",
                    "Purchases properly sanctioned, economical, as per Rules; prices reasonable & agree with contract; quality/quantity certificates furnished",
                    "Check accounts of receipts, issues & balances; excess or idle inventory specifically mentioned; periodical verification",
                    "When priced accounts maintained — prices reasonable & reviewed; valuation so value accounts tally with physical accounts",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Commercial Accounts — Categories",
            data={
                "main": "Public enterprises generally classified under three categories",
                "subs": [
                    "(a) **Departmental enterprises** — commercial/trading operations; same laws & regulations as other government departments — audited like any department where commercial accounts kept",
                    "(b) **Statutory bodies/corporations** — created by specific statutes; mostly financed by loans/grants — audit depends on governing statute; financial/accounts audit by C&AG",
                    "(c) **Government companies** under Companies Act, 2013 — audited by own auditors appointed by C&AG; C&AG also conducts supplementary test audit & performance appraisal; issues directions to company auditors",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="C&AG Role — Sec 143 Companies Act, 2013",
            data={
                "main": "Role prescribed under Sec 143(5), (6) and (7)",
                "subs": [
                    "(1) Power to appoint Government Company Auditor — Sec 143(5); direct manner of audit; auditor submits copy of audit report to C&AG incl. directions, action taken & impact",
                    "(2) Supplementary audit within **60 days** of receipt of audit report — Sec 143(6)(a); comment upon or supplement audit report — Sec 143(6)(b)",
                    "Comments/supplement sent to every person entitled to audited FS (Sec 136) and placed before AGM",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Reporting Procedures — Government Audit",
            data={
                "main": "Effectiveness of audit depends on reporting results to proper authority",
                "subs": [
                    "**Article 151** — C&AG reports on accounts of Union/States to President/Governor; latter causes report to be laid before legislatures",
                    "Reports should also be publicised adequately to create proper climate of public opinion for remedial action",
                    "In India, reporting is **factual** and conclusions left to be drawn by the reader — for total objectivity",
                    "Nothing debars C&AG from making recommendations, but traditionally left to **PAC**",
                ],
            },
        ),
        # --- Local Bodies ---
        ChartPage(
            kind="cascade",
            title="Audit of Local Bodies — Background",
            data={
                "main": "Municipality = unit of local self-government in an urban area",
                "subs": [
                    "Administration of a locality by a body representing local inhabitants; fairly large autonomy; raises part of revenue through local taxation",
                    "Five types: municipal corporations; municipal councils; notified area committees; town area committees; cantonment committees",
                    "Functions: (a) regulatory (b) maintenance (c) development activities",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Local Bodies — Expenditure & Revenue",
            data={
                "main": "Financial profile of municipalities / corporations",
                "left_title": "Expenditure heads",
                "right_title": "Revenue sources",
                "left": [
                    "General administration and revenue collection",
                    "Public health; Public safety; Education; Public works",
                    "Others such as interest payments",
                ],
                "right": [
                    "Major: Property taxes and octroi",
                    "Others: profession tax, non-mechanised vehicles tax, advertisement tax, animal/boat tax, tolls, show-tax",
                    "Grants: General purpose; Specific purpose; Statutory & compensatory",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Objective of Audit of Local Bodies",
            data={
                "main": "Main objectives of audit of local bodies",
                "subs": [
                    "Reporting on fairness of presentation of financial information content in financial reports",
                    "Reporting upon accuracy/completeness of financial statements & supporting accounts",
                    "Reporting on existence of proper systems for budgeting, accounting and financial control",
                    "Detection of fraud, errors and mistakes in accounts",
                    "Detection of misuse/misapplication of resources and reporting thereon",
                    "Reporting on achievement of objectives of projects/programmes",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit Programme for Local Bodies — Key Areas",
            data={
                "main": "Typical audit programme considerations",
                "subs": [
                    "Budgetary control — comparison of actuals with budget; reasons for variations",
                    "Verification of taxes, rates, fees — assessment, demand, collection, arrears",
                    "Grants — utilisation as per conditions attached",
                    "Stores, works contracts, establishment — sanctions, tenders, measurements",
                    "Debt, sinking funds, investments — as per rules",
                ],
            },
        ),
        # --- NGOs ---
        ChartPage(
            kind="cascade",
            title="NGO — Meaning & Incorporation",
            data={
                "main": "Non-profit making organisations raising funds from members/donors/contributors for social objectives",
                "subs": [
                    "Includes religious organisations, voluntary health & welfare agencies, charitable organisations, hospitals, old age homes, research foundations etc.",
                    "Generally incorporated as societies (Societies Registration Act, 1860) or trust (Indian Trust Act, 1882) or Sec 8 company (Companies Act, 2013)",
                    "Registration under IT Act, 1961 and FCRA, 2010 often invoked",
                    "Sec 8 company NGOs — books on **accrual** basis (Sec 128); others may use accrual or cash basis",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="NGO — Sources & Application of Funds",
            data={
                "main": "Funds profile of an NGO",
                "left_title": "Sources",
                "right_title": "Application",
                "left": [
                    "Grants & donations; fund raising; advertisements",
                    "Fees from members; technical assistance / service fees; subscriptions; gifts; sale of produce/publications",
                    "**Corpus** contribution = capital receipt / liability; Sec 11(1)(d) IT Act — corpus voluntary contributions not in total income",
                    "Revolving Fund; grants for specific fixed assets; contributions in kind",
                ],
                "right": [
                    "Establishment Costs",
                    "Office and Administrative Expenses",
                    "Maintenance Expenses",
                    "Programme / Project Expenses",
                    "Charity, Donations and Contributions given",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="NGO Audit — Planning Focus",
            data={
                "points": [
                    {
                        "label": "(i)",
                        "text": "Knowledge of NGO’s work, mission, vision, areas of operations & environment",
                    },
                    {
                        "label": "(ii)",
                        "text": "Updating knowledge of relevant statutes (FCRA 2010, Societies Registration Act, IT Act 1961) & Rules",
                    },
                    {
                        "label": "(iii)",
                        "text": "Review legal form, MoA/AoA, Rules & Regulations",
                    },
                    {
                        "label": "(iv)",
                        "text": "Organisation chart, Financial & Administrative Manuals, Project Guidelines, Funding Agency formats, budgets",
                    },
                    {
                        "label": "(v)",
                        "text": "Examination of minutes of Board/Managing Committee for impact on financial records",
                    },
                    {
                        "label": "(vi)",
                        "text": "Study accounting system, procedures, **IC** and internal checks",
                    },
                    {
                        "label": "(vii)–(x)",
                        "text": "Materiality levels; nature/timing of reports; involvement of experts; review previous year’s Audit Report",
                    },
                ],
            },
        ),
        # --- Sole / Firm / LLP ---
        ChartPage(
            kind="cascade",
            title="Audit of Sole Trader",
            data={
                "main": "Sole trader under **no** legal obligation to have accounts audited",
                "subs": [
                    "Many get FS audited due to regulatory requirements (e.g. inventory brokers) or bank instructions for loan approval",
                    "Auditor appointed by the sole proprietor himself",
                    "On change of auditor — duty of **incoming auditor** to communicate with previous auditor",
                    "Sole proprietor can determine the **scope** of audit and conditions (partial audit; continuous vs year-end; auditor may prepare final FS)",
                ],
                "note": "Contract of appointment should be **in writing** defining scope & limitations — prevents misunderstanding. Advantages & procedures similar to partnership firm",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Firm — Special Considerations",
            data={
                "main": "Matters specially considered in audit of a partnership",
                "subs": [
                    "**Letter of Appointment** — signed by authorised partner; nature, scope & limitations clearly stated",
                    "**Partnership Documents** — study deed & minute book (policy decisions; capital expenditure; loans; asset purchases)",
                    "**Objects** — verify business engaged in is authorised by partnership agreement",
                    "**Books of Account** — appear reasonable & adequate for nature of business",
                    "**Mutual Interest** — no partner’s interest suffered by unauthorised activity / violation of deed",
                    "**Provision for Taxes** — firm’s tax provided before profit divisible among partners",
                    "**Division of Profits** — profits & losses divided in agreed profit-sharing ratio",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="Advantages of Audit of a Partnership Firm",
            data={
                "common": "Audited accounts — practical benefits for partners",
                "spokes": [
                    "**Disputes** — convenient & reliable means of settling accounts; mitigates disputes; often binding unless manifest error within specified period",
                    "**Dissolution / Death / Retirement** — reliable evidence for amounts due (capital, profits, goodwill)",
                    "**Reliable** — relied upon by banks for loans & by prospective purchasers as evidence of profitability & financial position",
                    "**Admission** — helpful in negotiations to admit a new partner (esp. multi-year FS)",
                    "**Control** — safeguard against undue advantage by working partner(s), esp. for non-active partners",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="LLP Audit — Basics",
            data={
                "main": "Limited Liability Partnership Act, 2008 — advantages of company + partnership",
                "subs": [
                    "Minimum **2 partners**; at least **2 Designated Partners** with DPIN; rights & duties governed by LLP agreement",
                    "**Small LLP** — contribution ≤ Rs.25 lakh (or higher prescribed ≤ Rs.5 crore) **and** turnover ≤ Rs.40 lakh (or higher prescribed ≤ Rs.50 crore)",
                    "Obligation to maintain annual accounts reflecting **true and fair** view (receipts/payments; assets/liabilities; inventories/COGS etc.)",
                    "Rule 24 LLP Rules 2009 — audit **not** required if turnover ≤ Rs.40 lakh **or** contribution ≤ Rs.25 lakh (unless partners opt in)",
                    "Returns — Annual Return **Form 11** (within 60 days of FY close); Statement of Account & Solvency **Form 8** (within 30 days from end of 6 months of FY)",
                    "Auditor appointed by **designated partners** (first FY; ≥30 days before FY end; casual vacancy / removal); partners may appoint if designated partners fail",
                ],
            },
        ),
        # --- Charitable / Edu / Hospital / Club / Cinema ---
        ChartPage(
            kind="cascade",
            title="Audit of Charitable Institution — Key Checks",
            data={
                "main": "Special features for charitable institutions",
                "subs": [
                    "Examine Trust Deed / Rules — objects, powers of trustees, investment powers",
                    "Verify donations & subscriptions — countersigned receipts; distinguish corpus vs specific purpose vs general",
                    "Check grants from government / local bodies — utilisation certificates & conditions",
                    "Verify investments authorised; income properly accounted; no diversion of funds",
                    "Expenditure only for charitable objects; establishment expenses reasonable",
                    "Compliance with IT Act provisions for exemption (application of income etc.)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Educational Institutions — Key Checks",
            data={
                "main": "Special features for schools / colleges / universities",
                "subs": [
                    "Examine Trust Deed / Bye-laws / Government / University regulations",
                    "Verify fees — admission, tuition, examination, hostel, library; reconcile with student rolls",
                    "Check free studentships / concessions authorised & properly recorded",
                    "Verify government grants & their utilisation as per conditions",
                    "Verify hostel & mess accounts; caution deposits; library deposits",
                    "Check salaries as per scales; provident fund; deductions; capital expenditure on buildings/equipment with sanctions",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Hospital — Key Checks",
            data={
                "main": "Special features for hospitals",
                "subs": [
                    "Examine constitution, bye-laws, powers of managing committee",
                    "Verify patient receipts — indoor/outdoor; reconcile with registers; free/concessional treatment authorised",
                    "Check property income, donations, grants, investments",
                    "Verify purchases of medicines, stores, equipment — tenders, stock records, physical verification",
                    "Check salaries of medical & other staff; fees to visiting doctors as per agreements",
                    "Verify billing for operations, room rent, pathology, radiology etc.; billing vs collection control",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Club — Key Checks",
            data={
                "main": "Special features for clubs",
                "subs": [
                    "Examine Rules & Bye-laws; minute books of managing committee / AGM",
                    "Verify entrance fees, subscriptions, life membership — members’ register",
                    "Check arrears of subscriptions; proper recovery action",
                    "Verify income from catering, games, rooms, functions — control over cash & stocks",
                    "Check purchases of provisions/wines/cigars; stock inventories; wastage norms",
                    "Verify that expenditure authorised; capital expenditure as per bye-laws / member approval",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Cinema — Key Checks",
            data={
                "main": "Special features for cinema halls / multiplexes",
                "subs": [
                    "Examine licence under relevant cinema / entertainment laws; renewals",
                    "Verify ticket collections — machine/electronic records; unused tickets; free passes authorised",
                    "Reconcile daily show statements with cash collections & bank deposits",
                    "Check entertainment tax / GST compliance & remittances",
                    "Verify share of distributors / producers as per agreements; advances & adjustments",
                    "Check advertisement income, canteen/parking income; fixed assets & insurance",
                ],
            },
        ),
        # --- HP / Hotels ---
        ChartPage(
            kind="cascade",
            title="Audit of Hire Purchase & Leasing Companies",
            data={
                "main": "Special considerations for HP and leasing business",
                "subs": [
                    "Examine Hire Purchase / Lease agreements — terms, ownership, default clauses",
                    "Verify that HP sales / lease rentals recorded as per accounting policy & AS",
                    "Check allocation between principal and finance charges / unearned finance income",
                    "Verify security deposits, advances, repossessed assets accounting",
                    "Evaluate credit appraisal, documentation, follow-up & recovery procedures (**IC**)",
                    "Check provisioning for NPAs / overdue instalments as per applicable norms / prudence",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit of Hotels — Key Checks",
            data={
                "main": "Special features for hotels",
                "subs": [
                    "Examine licences (food, liquor, entertainment); compliance with local laws",
                    "Room sales — occupancy registers / PMS; reconcile with bills & collections; complementary rooms authorised",
                    "Food & beverage — kitchen & bar controls; costing; wastage; banquets & outdoor catering",
                    "Verify foreign exchange transactions if any — RBI / FEMA compliance",
                    "Check commission to travel agents / OTAs; loyalty programmes",
                    "Fixed assets, renovations, inventories of linen/crockery/provisions; internal control over cash & credit sales",
                ],
            },
        ),
        # --- Co-operative ---
        ChartPage(
            kind="cascade",
            title="Co-operative Societies — Background & Sec 17 Audit",
            data={
                "main": "Autonomous association of persons united voluntarily to meet common economic, social & cultural needs through jointly-owned enterprise",
                "subs": [
                    "Co-operative Societies Act, 1912 (Central) — fundamental law; many states have specific State Acts",
                    "Sec 17 — Registrar shall audit (or cause to be audited) accounts of every registered society **at least once every year**",
                    "Audit includes examination of overdue debts and valuation of assets & liabilities",
                    "Registrar / authorised person — access to all books, accounts, papers & securities; officers shall furnish information",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Co-operative Audit — Appointment & Qualifications",
            data={
                "columns": [
                    {
                        "heading": "Qualifications",
                        "items": [
                            "CA within meaning of CA Act, 1949",
                            "Some State Acts also permit persons holding government diploma in co-operative accounts / co-operation & accountancy",
                            "Person who has served as auditor in co-operative department of government",
                        ],
                    },
                    {
                        "heading": "Appointment & Fees",
                        "items": [
                            "Appointed by **Registrar** of Co-operative Societies",
                            "Conducts audit on behalf of Registrar; reports to Registrar and to society",
                            "Audit fees paid by society on statutory scale prescribed by Registrar as per category",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Co-operative — Statutory Restrictions (Central Act)",
            data={
                "main": "Auditor watches breaches of statutory restrictions",
                "subs": [
                    "**Share holdings (Sec 5)** — member (other than registered society) cannot hold > 20% of shares or value > Rs.1,000 (State Acts may differ)",
                    "**Loans (Sec 29)** — shall not make loan to any person other than a member (exception: to another registered society with special sanction of Registrar)",
                    "**Borrowings (Sec 30)** — accept loans/deposits from non-members only subject to bye-law restrictions",
                    "**Investment of funds (Sec 32)** — Central/State Co-op Bank; securities under Sec 20 Indian Trusts Act; shares/securities of other limited-liability society; other co-op bank approved by Registrar; other moneys permitted by Government",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Co-operative — Profits, Charity & Education Fund",
            data={
                "main": "Appropriation & contributions",
                "subs": [
                    "**Appropriation of profits (Sec 33)** — prescribed % of profits transferred to Reserve Fund before distribution as dividends/bonus",
                    "**Charitable purposes (Sec 34)** — with Registrar’s sanction, contribute ≤ **10%** of net profits remaining after compulsory transfer to reserve fund",
                    "Some State Acts — Reserve Fund may be used as working capital / invested / used for public purposes promoting objects (subject to rules)",
                    "Contribution to Education Fund of State Federal Society (where State Act provides) = **charge** on profits, not appropriation",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Special Features of Co-operative Audit",
            data={
                "main": "Special features typically emphasised in co-operative audit",
                "subs": [
                    "Examination of overdue debts and assessment of recoverability",
                    "Verification that meetings, elections, appointments as per Act & bye-laws",
                    "Check adherence to co-operative principles and objects of society",
                    "Ensure proper maintenance of members’ register, share register, loan ledgers",
                    "Verify that borrowings, investments, appropriation of profits comply with Act, Rules & bye-laws",
                    "Report specifically on matters required by Registrar / State Act (overdues, bad debts, misapplication etc.)",
                ],
            },
        ),
        # --- Trusts & Societies ---
        ChartPage(
            kind="cascade",
            title="Audit of Trusts & Societies",
            data={
                "main": "Special considerations for trusts and societies",
                "subs": [
                    "Examine Trust Deed / Memorandum & Rules — objects, powers of trustees/managing committee, investment clauses",
                    "Verify that activities confined to authorised objects; no diversion of funds",
                    "Check donations, subscriptions, grants — capital vs revenue; specific purpose funds separately accounted",
                    "Verify investments as authorised by deed / law (e.g. Sec 20 Indian Trusts Act where applicable)",
                    "Examine minutes; sanctions for expenditure; related party dealings",
                    "Compliance with registration conditions, IT exemption provisions, FCRA (if foreign contributions)",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Trusts & Societies — Verification Focus",
            data={
                "points": [
                    {
                        "label": "→",
                        "text": "Title deeds of immovable properties; mutations; insurance; income from properties fully accounted",
                    },
                    {
                        "label": "→",
                        "text": "Corpus / endowment funds intact; only income applied (unless deed permits otherwise)",
                    },
                    {
                        "label": "→",
                        "text": "Application of income for charitable/religious purposes as claimed for tax exemption",
                    },
                    {
                        "label": "→",
                        "text": "Proper books as required by governing Act / Rules; annual returns filed with Registrar / Charity Commissioner",
                    },
                    {
                        "label": "→",
                        "text": "Internal control over cash collections at events / donation boxes; timely banking",
                    },
                ],
            },
        ),
    ]

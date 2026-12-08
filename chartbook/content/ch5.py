"""Ch. 5 — Audit of Items of Financial Statements chart pages."""

CHAPTER_NO = 5
CHAPTER_TITLE = "Audit of Items of Financial Statements"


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
                        "text": "Assertions — Meaning & Types",
                        "subs": [
                            "Classes of transactions",
                            "Account balances",
                            "Presentation & disclosure",
                            "Building example",
                        ],
                    },
                    {
                        "num": "II",
                        "text": "Equity & Borrowings",
                        "subs": ["Share capital", "Reserves & surplus", "Borrowings"],
                    },
                    {
                        "num": "III",
                        "text": "Assets",
                        "subs": [
                            "Trade receivables; Cash & bank; Inventories",
                            "PPE; Intangibles; Loans & advances",
                        ],
                    },
                    {
                        "num": "IV",
                        "text": "Liabilities & P&L",
                        "subs": [
                            "Trade payables; Provisions & contingents",
                            "Revenue; Purchases; Employee costs; Expenses",
                        ],
                    },
                    {
                        "num": "V",
                        "text": "Key Disclosures & FRF",
                        "subs": ["Schedule III", "AS / Ind AS", "Ratio / ARI notes"],
                    },
                ]
            },
        ),
        # ════════════ ASSERTIONS ══════════════════════════════════
        ChartPage(
            kind="hub",
            title="Definition of Assertion",
            data={
                "common": "**Assertion** = representations by management, explicit or otherwise, that are embodied in the FS, as used by the auditor to consider the different types of potential misstatements that may occur",
                "spokes": [
                    "Preparation & presentation of FS is the responsibility of **management**",
                    "Each FS purports to present something as a whole (e.g., results of operations; financial position)",
                    "Auditor verifies **specific assertions** → arrives at judgement on FS as a whole",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Claims Embodied in FS",
            data={
                "main": "In preparing FS, management makes implicit or explicit claims regarding",
                "subs": [
                    "**Completeness**",
                    "**Cut-off**",
                    "**Existence / Occurrence**",
                    "**Valuation and allocation / Accuracy or measurement**",
                    "**Rights and obligations**",
                    "**Presentation and disclosure**",
                ],
                "note": "Of Assets, Liabilities, Equity, Income, Expenses and Disclosures in accordance with applicable accounting standards",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Assertions — Three Categories",
            data={
                "main": "Auditor uses assertions to consider different types of potential misstatements",
                "subs": [
                    "**Classes of transactions** and events for the period under audit",
                    "**Account balances** at the period end",
                    "**Presentation and disclosure**",
                ],
            },
        ),
        ChartPage(
            kind="table",
            title="Assertions — Classes of Transactions",
            data={
                "headers": ["Assertion", "Meaning"],
                "col_weights": [1.2, 3.2],
                "rows": [
                    ["**Occurrence**", "Transactions & events that have been recorded have occurred and pertain to the entity"],
                    ["**Completeness**", "All transactions & events that should have been recorded have been recorded"],
                    ["**Accuracy**", "Amounts and other data relating to recorded transactions & events have been recorded appropriately"],
                    ["**Cut-off**", "Transactions & events have been recorded in the correct accounting period"],
                    ["**Classification**", "Transactions & events have been recorded in the proper accounts"],
                ],
            },
        ),
        ChartPage(
            kind="table",
            title="Assertions — Account Balances",
            data={
                "headers": ["Assertion", "Meaning"],
                "col_weights": [1.2, 3.2],
                "rows": [
                    ["**Existence**", "Assets, liabilities and equity interests exist"],
                    ["**Rights & obligations**", "Entity holds or controls the rights to assets; liabilities are the obligations of the entity"],
                    ["**Completeness**", "All assets, liabilities and equity interests that should have been recorded have been recorded"],
                    ["**Valuation & allocation**", "Assets, liabilities and equity interests are included in FS at appropriate amounts and any resulting valuation / allocation adjustments are appropriately recorded"],
                ],
            },
        ),
        ChartPage(
            kind="table",
            title="Assertions — Presentation & Disclosure",
            data={
                "headers": ["Assertion", "Meaning"],
                "col_weights": [1.4, 3.0],
                "rows": [
                    ["**Occurrence & rights/obligations**", "Disclosed events, transactions and other matters have occurred and pertain to the entity"],
                    ["**Completeness**", "All disclosures that should have been included in the FS have been included"],
                    ["**Classification & understandability**", "Financial information is appropriately presented and described; disclosures are clearly expressed"],
                    ["**Accuracy & valuation**", "Financial and other information are disclosed fairly and at appropriate amounts"],
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Assertions — P&L vs BS Captions (ICAI SM)",
            data={
                "main": "Assertions may also be viewed by FS caption",
                "left_title": "Income Statement",
                "left": [
                    "**Occurrence**",
                    "**Completeness**",
                    "**Cut-off**",
                    "**Accuracy or Measurement**",
                    "**Presentation & Disclosure**",
                ],
                "right_title": "Balance Sheet",
                "right": [
                    "**Existence**",
                    "**Completeness**",
                    "**Cut-off**",
                    "**Valuation and allocation**",
                    "**Rights & Obligations**",
                    "**Presentation & Disclosure**",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Income Statement Assertions — Explained",
            data={
                "intro": "Revenue and expense balances:",
                "points": [
                    {
                        "label": "1.",
                        "text": "**Occurrence** — Transactions recognised in the FS have occurred and relate to the entity (e.g., recorded sales represent goods ordered by valid customers, despatched & invoiced)",
                    },
                    {
                        "label": "2.",
                        "text": "**Completeness** — All transactions that were supposed to be recorded have been recognised; transactions have not been omitted",
                    },
                    {
                        "label": "3.",
                        "text": "**Cut-off** — All income and expenses reported in the **correct accounting period**; substantive procedures typically differ from other completeness tests",
                    },
                    {
                        "label": "4.",
                        "text": "**Accuracy or Measurement** — Recorded at appropriate amounts; no errors in documents or posting; figures not misstated",
                    },
                    {
                        "label": "5.",
                        "text": "**Presentation & Disclosure** — Classified and presented fairly; disclosures complete & accurate; do not omit, distort or mislead the user",
                    },
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Balance Sheet Assertions — Explained",
            data={
                "intro": "Assets, liabilities and equity balances:",
                "points": [
                    {
                        "label": "1.",
                        "text": "**Existence** — Assets, liabilities and equity balances exist as at the period end",
                    },
                    {
                        "label": "2.",
                        "text": "**Completeness** — All balances that were supposed to be recorded have been recognised (incl. inventory with third parties; exclude consignee stock)",
                    },
                    {
                        "label": "3.",
                        "text": "**Cut-off** — All assets and liabilities reported in the appropriate period",
                    },
                    {
                        "label": "4.",
                        "text": "**Valuation and allocation** — Amounts at which recorded are appropriate; no overstatement or understatement (e.g., inventory at lower of cost & NRV per **AS 2**)",
                    },
                    {
                        "label": "5.",
                        "text": "**Rights & Obligations** — Entity has ownership / legal title to assets; liabilities represent entity's obligations to repayment as at a given date",
                    },
                    {
                        "label": "6.",
                        "text": "**Presentation & Disclosure** — Properly classified, described and disclosed under applicable **FRF**",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Building Example — How Assertions Apply",
            data={
                "main": "Balance Sheet shows Building at carrying amount Rs. 50 lakh — management's assertions",
                "subs": [
                    "**Existence** — the building recognised in the FS exists as at the period end",
                    "**Rights & obligations** — the entity owns / controls the building (title deeds, ownership)",
                    "**Completeness** — all buildings owned / controlled are included in the Rs. 50 lakh; none omitted",
                    "**Valuation & allocation** — building measured accurately per applicable measurement principles (cost less depreciation / impairment)",
                    "**Cut-off** — additions / disposals of buildings recorded in the correct period",
                    "**Presentation & disclosure** — classified under PPE; disclosures (gross block, depreciation, restrictions) complete & accurate per **FRF**",
                ],
                "note": "Auditor designs the audit programme to obtain **SAAE** for each assertion on the building balance and related disclosures",
            },
        ),
        ChartPage(
            kind="table",
            title="Building Example — Assertion → Audit Focus",
            data={
                "headers": ["Assertion", "Illustrative audit focus on Building"],
                "col_weights": [1.2, 3.2],
                "rows": [
                    ["**Existence**", "Physical verification / site visit; match fixed-asset register to FS"],
                    ["**Rights & obligations**", "Inspect title deeds / ownership documents; check encumbrances"],
                    ["**Completeness**", "Reconcile register ↔ GL; review additions from CAPEX / board minutes"],
                    ["**Valuation & allocation**", "Recalculate depreciation; test cost components; impairment indicators"],
                    ["**Presentation & disclosure**", "Schedule III / AS presentation; gross block, accumulated depreciation, useful life"],
                ],
            },
        ),
        # ════════════ SHARE CAPITAL ═══════════════════════════════
        ChartPage(
            kind="cascade",
            title="Share Capital — Context of Issue",
            data={
                "main": "Every company's lifecycle starts with raising of capital",
                "subs": [
                    "Other than private company — prospectus / Statement in lieu of Prospectus before allotment",
                    "Prospectus defines allotment conditions (e.g. **minimum subscription**), projects, expense limits",
                    "Applications & allotment — each party must perform within allotted time",
                    "Underwriting contracts also important for verification",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Share Capital — Existence & Completeness",
            data={
                "main": "Audit procedures — Share Capital",
                "subs": [
                    "Tally period-end share capital (authorised, issued, paid-up) to **previous year audited FS**",
                    "If no change → obtain WR / confirmation from Company Secretary that capital structure unchanged",
                    "If change → verify paid-up capital within **authorised** limits (examine MOA); obtain certified board / shareholder resolutions",
                    "Fresh issue → compliance with Companies Act 2013: Return of Allotment, Minimum Subscription, separate bank account, underwriting commission (Sec 40), etc.",
                    "Verify MCA forms (SH-7, PAS-3) and RBI Form FCGPR (FDI) where applicable",
                    "Cash vs consideration other than cash; SEBI regulations; stamp duty / fee to MCA on increase",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Shares at Premium vs at Discount",
            data={
                "main": "Issue price considerations",
                "left_title": "At Premium (Sec 52)",
                "left": [
                    "Transfer amount received as premium to **Securities Premium Account**",
                    "SPA may be applied for: bonus shares; write off preliminary expenses; write off issue expenses/commission/discount; premium on redemption; buy-back (Sec 68)",
                    "No restriction/conditions prescribed for issue at premium",
                    "Auditor verifies transfer to SPA and application only for permitted purposes",
                ],
                "right_title": "At Discount (Sec 53)",
                "right": [
                    "Company shall **not** issue shares at a discount (except sweat equity under Sec 54)",
                    "Share issued at discounted price shall be **void**",
                    "Exception: discount to creditors when debt converted into shares under statutory resolution plan / debt restructuring (RBI guidelines)",
                    "Auditor checks movement & issue price via board/shareholder minutes",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Sweat Equity Shares (Sec 54)",
            data={
                "main": "**Sweat Equity Shares** = equity shares issued to employees or directors at a discount or for consideration other than cash for know-how / IP rights / value additions",
                "subs": [
                    "Must be of a class of shares **already issued**",
                    "Issue authorised by **special resolution** specifying number, current market price, consideration, class of directors/employees",
                    "Listed → issue in accordance with **SEBI** regulations; unlisted → prescribed rules",
                    "Holders rank **pari passu** with other equity shareholders",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Reduction of Capital (Sec 66) — Audit Checks",
            data={
                "intro": "Auditor examines compliance with Sec 66:",
                "points": [
                    {
                        "label": "(i)",
                        "text": "Shareholders' meeting for special resolution properly convened; proposal circularised in advance",
                    },
                    {
                        "label": "(ii)",
                        "text": "Articles authorise reduction of capital",
                    },
                    {
                        "label": "(iii)",
                        "text": "No default in repayment of deposits / interest — reduction shall not be effected if such default exists",
                    },
                    {
                        "label": "(iv)",
                        "text": "Examine **Tribunal order** confirming reduction; copy of order & minutes registered/filed with RoC",
                    },
                    {
                        "label": "(v)",
                        "text": "Registrar's Certificate; vouch accounting entries; Schedule III presentation; 'and reduced' if required by Tribunal; MOA suitably altered",
                    },
                    {
                        "label": "•",
                        "text": "Sec 66 does **not** apply to buy-back under Sec 68 — ensure Sec 68 compliance if buy-back made",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Share Capital — Key Schedule III Disclosures",
            data={
                "main": "For each class of share capital, disclose (inter alia)",
                "subs": [
                    "Number & amount authorised; issued, subscribed & fully paid / not fully paid; par value",
                    "Reconciliation of number of shares outstanding beginning → end",
                    "Rights, preferences & restrictions; shares held by holding / ultimate holding & subsidiaries / associates",
                    "Shareholders holding > 5%; shares reserved under options; 5-year history (bonus, buy-back, allotment without cash)",
                    "**Shareholding of Promoters** with % change during the year",
                ],
            },
        ),
        # ════════════ RESERVES ════════════════════════════════════
        ChartPage(
            kind="bilateral",
            title="Reserves and Surplus — Nature",
            data={
                "main": "Reserves = amounts appropriated out of profits not intended to meet liability, contingency, commitment or diminution known at BS date",
                "left_title": "Revenue reserves",
                "left": [
                    "Available for distribution to shareholders",
                    "Supplement divisible profits in lean years; finance extension; augment WC; strengthen financial position",
                ],
                "right_title": "Capital reserves",
                "right": [
                    "Not free for distribution — utilised only for limited purposes",
                    "E.g., Securities premium, Capital Redemption Reserve (Secs 52 & 55)",
                    "Capital profits (sale of fixed assets / shares); may write down fictitious assets / losses; bonus (if Articles permit)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Reserves & Surplus — Audit Focus",
            data={
                "main": "Key procedures",
                "subs": [
                    "**Existence** — Trace opening balances to previous year audited FS",
                    "P&L movement → surplus/deficit; trace in Statement of Changes in Equity",
                    "Dividend: board recommendation + shareholder declaration; note AS-4 (Revised) / Ind AS 10 — dividends proposed/declared **after** BS date are non-adjusting",
                    "**Valuation** — Ensure transfers / utilisations comply with law & Articles",
                    "**Disclosures** — Schedule III classification (Capital Reserve, Securities Premium, Revaluation Reserve, etc.)",
                ],
            },
        ),
        # ════════════ BORROWINGS ══════════════════════════════════
        ChartPage(
            kind="cascade",
            title="Borrowings — Existence",
            data={
                "main": "All borrowings on BS represent valid claims by banks / third parties (**EXISTENCE**)",
                "subs": [
                    "Review board minutes for approval of new lending agreements / bond issuances / significant debt commitments",
                    "Agree loan details (rate, nature, repayment) to loan agreement; borrowing limits not exceeded",
                    "Independent balance confirmations (**SA 505**) from lenders",
                    "Agree leases / hire-purchase to underlying contracts; examine debenture trust deed (redemption, covenants)",
                    "On retirement of debt — ensure discharge received on assets securing the debt; obtain WR that recorded liabilities are valid claims",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Borrowings — Completeness, Valuation & Disclosure",
            data={
                "points": [
                    {
                        "label": "C",
                        "text": "**Completeness** — Schedule of ST/LT borrowings (opening, new, repaid, closing); evidence of additional debt from minutes, contracts, bank confirmations; subsequent transactions for unrecorded liabilities / correct period",
                    },
                    {
                        "label": "V",
                        "text": "**Valuation** — Interest accrued correctly; foreign currency borrowings per **AS 11**; classification current vs non-current; defaults disclosed",
                    },
                    {
                        "label": "D",
                        "text": "**Disclosure** — Schedule III (nature of security, terms of repayment, guarantees); related party borrowings per AS 18 / Ind AS 24; CARO reporting where applicable",
                    },
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Borrowings — Schedule III Classification",
            data={
                "columns": [
                    {
                        "heading": "Long-term",
                        "items": [
                            "Bonds / debentures",
                            "Term loans — banks / others",
                            "Deferred payment liabilities",
                            "Deposits",
                            "Loans from related parties",
                            "Finance lease maturities",
                            "Other loans (specify nature)",
                        ],
                    },
                    {
                        "heading": "Short-term",
                        "items": [
                            "Loans repayable on demand — banks / others",
                            "Loans from related parties",
                            "Deposits",
                            "Other loans (specify)",
                            "Show secured vs unsecured",
                            "Nature of security noted",
                        ],
                    },
                ]
            },
        ),
        # ════════════ TRADE RECEIVABLES ═══════════════════════════
        ChartPage(
            kind="cascade",
            title="Trade Receivables — Control Context",
            data={
                "main": "Perform **Test of Controls** over sales as part of debtors' audit",
                "subs": [
                    "Only bona fide sales lead to trade receivables; sales to approved customers; properly recorded",
                    "Debtors settled only by cash receipt or authority of responsible official",
                    "**Segregation of duties** (accounting, collecting, reminders)",
                    "Timely collection; follow-up & legal action; regular review; ageing schedule & adequate provision for bad debts",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="Trade Receivables — Direct Confirmation (SA 505)",
            data={
                "common": "Direct confirmation is a **significant and important** audit activity — contact customers to confirm unpaid accounts receivable balances",
                "spokes": [
                    "Selection of debtors to be **circularised** should not be disclosed to client staff",
                    "Confirmations as well as undelivered letters should be given / returned **directly to auditor**",
                    "Investigate differences; alternative procedures if no reply",
                    "Large long-outstanding balances — ask reasons & justification",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Trade Receivables — Other Assertions",
            data={
                "points": [
                    {
                        "label": "E",
                        "text": "**Existence** — Controls so invoices not recorded more than once; AR ageing to GL; realisation invoice-wise / FIFO; account realisations supported by confirmations",
                    },
                    {
                        "label": "C",
                        "text": "**Completeness** — Cut-off of sales/despatches near year-end; subsequent receipts",
                    },
                    {
                        "label": "V",
                        "text": "**Valuation** — Adequacy of provision for doubtful debts; FX balances per AS 11; related party disclosures AS 18 / Ind AS 24",
                    },
                    {
                        "label": "D",
                        "text": "**Disclosure** — Schedule III ageing, disputed dues; CARO 2020 reporting on receivables where applicable",
                    },
                ],
            },
        ),
        # ════════════ CASH ════════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="Cash & Cash Equivalents — Existence",
            data={
                "main": "Most liquid assets — exercise utmost **professional scepticism**; prone to misappropriation",
                "subs": [
                    "**Surprise check** of cash — not only on last day of year but also after year-end without notice",
                    "Multiple cash balances (cashier, petty, branch, imprest) — check **simultaneously** so shortage cannot be covered by transfer",
                    "Cashier present while counting; sign statement with denominations",
                    "Test rough Cash Book ↔ Cash Book; IOUs / chits only if authorised & recorded",
                    "Cash sensitivity analysis — monthly receipts/payments trends",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Cash & Bank — Completeness & Confirmations",
            data={
                "main": "Bank balances & reconciliations",
                "left_title": "Bank reconciliations",
                "left": [
                    "Obtain BRS for all accounts; verify reconciling items",
                    "Trace deposits in transit & outstanding cheques to subsequent statements",
                    "Investigate long-outstanding / unusual reconciling items",
                ],
                "right_title": "Confirmations & disclosure",
                "right": [
                    "Direct confirmation from bank (**SA 505**)",
                    "Fixed deposits, margin money, cash credit debit balances",
                    "Schedule III disclosures of cash & cash equivalents",
                ],
            },
        ),
        # ════════════ INVENTORIES ═════════════════════════════════
        ChartPage(
            kind="hub",
            title="Inventories — AS 2 & Existence",
            data={
                "main": "**AS 2** — Valuation of Inventories",
                "common": "Inventory valued at **lower of cost and net realisable value**; basis applied consistently; change in policy → adequate disclosure",
                "spokes": [
                    "Assets held for sale in ordinary course; in process of production; materials/supplies for production or services",
                    "Review entity's inventory count plan; segregate consigned goods",
                    "Auditor should **participate** in inventory count with management",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Inventory Count — Auditor's Test Counts",
            data={
                "intro": "Test counts should include:",
                "points": [
                    {
                        "label": "→",
                        "text": "Observe employees adhering to agreed plan; appropriate supervision; items properly tagged; amounts on tags correct",
                    },
                    {
                        "label": "→",
                        "text": "Tags & summary sheets controlled and reconciled; reconcile test counts; summarise discrepancies with client personnel",
                    },
                    {
                        "label": "→",
                        "text": "Stay alert — empty boxes, obsolete items; **cut-off testing** (last 5–10 receiving & shipping documents)",
                    },
                    {
                        "label": "→",
                        "text": "Exclude third-party & damaged/obsolete stock from 'good' inventory; account for all stock sheets; investigate book vs physical differences; get client sign-off on count sheets",
                    },
                    {
                        "label": "→",
                        "text": "Periodic system → count at period end; perpetual with adequate records → interim dates possible; confirm inventory lying with third parties (job work)",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Inventories — Completeness, Rights, Valuation, Disclosure",
            data={
                "main": "Other assertions",
                "subs": [
                    "**Completeness / Rights** — Only inventories held/owned by entity recorded; exclude third-party stock held as consignee; include own stock with third parties; obtain confirmations",
                    "**Valuation** — Costing method (FIFO / weighted average); exclude abnormal wastage & general admin; follow up damaged / obsolete / slow-moving; NRV testing",
                    "**Disclosure** — Schedule III classification (RM, WIP, FG, stock-in-trade, stores, loose tools); goods-in-transit; **mode of valuation** stated",
                ],
            },
        ),
        # ════════════ PPE ═════════════════════════════════════════
        ChartPage(
            kind="cascade",
            title="PPE — Recognition & Cost (AS 10 Revised)",
            data={
                "main": "Recognise cost of PPE as asset if, and only if",
                "subs": [
                    "(a) Probable that **future economic benefits** will flow to the enterprise",
                    "(b) Cost of the item can be **measured reliably**",
                    "Measure at **cost**: purchase price (duties, non-refundable taxes, less discounts) + directly attributable costs + initial decommissioning / restoration estimate",
                    "Includes costs initially to acquire/construct **and** subsequently to add / replace part / service",
                    "Analyse capital vs revenue — regular repairs charged to P&L",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="PPE Cost — Include vs Charge to P&L",
            data={
                "columns": [
                    {
                        "heading": "Directly attributable (include)",
                        "items": [
                            "Employee benefits (AS 15) from construction / acquisition",
                            "Site preparation",
                            "Initial delivery & handling",
                            "Installation & assembly",
                            "Testing (net of sample proceeds)",
                            "Professional fees",
                        ],
                    },
                    {
                        "heading": "Not cost of PPE",
                        "items": [
                            "Inauguration / opening new facility",
                            "Advertising new product / service",
                            "New location or new customer class (training)",
                            "Administration & general overheads",
                            "Regular repairs (revenue nature)",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="points",
            title="PPE — Audit Procedures by Assertion",
            data={
                "points": [
                    {
                        "label": "E",
                        "text": "**Existence** — Physical verification; Fixed Asset Register; inspect major assets; board approvals for additions/disposals",
                    },
                    {
                        "label": "C",
                        "text": "**Completeness** — Trace additions from CAPEX budgets / invoices / GRNs; arithmetic accuracy of movement schedule; CWIP → capitalisation timing",
                    },
                    {
                        "label": "V",
                        "text": "**Valuation** — Cost / revaluation per AS 10 (Revised); depreciation policy; impairment per **AS 28**; component accounting where applicable",
                    },
                    {
                        "label": "R",
                        "text": "**Rights** — Title deeds / registration; vehicles — RC books; assets under hypothecation / charge",
                    },
                    {
                        "label": "D",
                        "text": "**Disclosure** — Schedule III PPE movement; revaluation (if ≥10% change — registered valuer); CARO physical verification / title deeds clauses",
                    },
                ],
            },
        ),
        # ════════════ INTANGIBLES ═════════════════════════════════
        ChartPage(
            kind="hub",
            title="Intangible Assets — Meaning (AS 26)",
            data={
                "common": "Identifiable non-monetary asset **without physical substance**, held for use in production/supply, rental or administration",
                "spokes": [
                    "Must meet **identifiability**, **control**, and expectation of **future economic benefits**",
                    "Examples — software, patents, copyrights, licences, franchises, brands; goodwill on acquisition",
                    "Internally generated **goodwill** shall **not** be recognised",
                    "Software integral to hardware → PPE; standalone software → intangible",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Intangible Assets — Audit Focus",
            data={
                "main": "**AS 26** — audit procedures",
                "subs": [
                    "**Existence** — legal documents (patents, licences); evidence of **active use** (software via related sales; designs via production data)",
                    "Not in active use → deletion after approval; stop amortisation",
                    "**Completeness / Valuation** — movement schedule; research vs development capitalisation; amortisation; impairment (**AS 28**)",
                    "**Rights** — ownership / licence rights",
                    "**Disclosure** — Schedule III classes; intangibles under development **ageing**",
                ],
            },
        ),
        # ════════════ TRADE PAYABLES ══════════════════════════════
        ChartPage(
            kind="cascade",
            title="Trade Payables & Other Current Liabilities",
            data={
                "main": "Key audit procedures",
                "subs": [
                    "**Existence** — Supplier statements; direct confirmations (SA 505); selection of creditors to circularise **not disclosed** to client; investigate non-replies",
                    "**Completeness** — Search for unrecorded liabilities; subsequent payments; unmatched GRNs; cut-off of purchases",
                    "FX payables per AS 11; MSME disclosures; ageing & disputed dues per Schedule III",
                    "CARO 2020 reporting on payments to MSMEs / statutory dues where applicable",
                ],
            },
        ),
        # ════════════ LOANS & ADVANCES ════════════════════════════
        ChartPage(
            kind="cascade",
            title="Loans & Advances and Other Current Assets",
            data={
                "main": "Audit focus",
                "subs": [
                    "**Existence** — Circularisation of direct confirmations; agreements / board sanctions for loans given",
                    "**Completeness & Valuation** — Classification current/non-current; recoverability & provisions; FX per AS 11",
                    "**Disclosure** — Schedule III; loans/advances to promoters, directors, KMPs & related parties — prescribed additional disclosures",
                    "Compliance with Companies Act restrictions on loans / investments where applicable",
                ],
            },
        ),
        # ════════════ PROVISIONS ══════════════════════════════════
        ChartPage(
            kind="bilateral",
            title="Provision vs Contingent Liability (AS 29)",
            data={
                "main": "**AS 29** concepts",
                "left_title": "Provision",
                "left": [
                    "Present obligation (legal / constructive) from past event",
                    "Probable outflow of resources embodying economic benefits",
                    "Reliable estimate of amount can be made",
                    "Examples — litigation, warranties",
                ],
                "right_title": "Contingent liability",
                "right": [
                    "Possible obligation confirmed by uncertain future events not wholly within control; **OR**",
                    "Present obligation not recognised — outflow not probable **or** amount not reliably measurable",
                    "Disclose unless possibility of outflow is remote",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Provisions — Audit Procedures",
            data={
                "main": "Existence, completeness & valuation",
                "subs": [
                    "List of provisions → compare with ledger; inspect underlying agreements (warranties, claims)",
                    "Management workings / basis — test completeness & accuracy",
                    "Expert / actuarial reports for complex warranties / employee benefits",
                    "Legal confirmations; board minutes; subsequent events",
                    "WR on completeness of provisions & contingents; Schedule III LT vs ST classification",
                ],
            },
        ),
        # ════════════ P&L — SALES ═════════════════════════════════
        ChartPage(
            kind="cascade",
            title="Revenue — Understanding & Controls",
            data={
                "main": "Per **SA 315**, RoMM in revenue items is generally **high**",
                "subs": [
                    "Understand revenue centres — products/services, demand, major customers, credit vs cash, new/discontinued lines",
                    "TOC — segregation, credit limits, order authorisation, invoicing, despatch, collection, transfer of risks & rewards",
                    "Strong effective controls → reduce extent of substantive testing; deficiencies → **SA 265**",
                    "Common controls — pre-numbered invoices, authority for orders, PO authorisation over limit, write-off authorisation",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Sale of Products & Services — Substantive",
            data={
                "main": "Substantive procedures (incl. analytical) are a must",
                "subs": [
                    "**Occurrence** — Match invoices to despatch / customer orders; confirmations; year-end cut-off",
                    "**Completeness** — Sequence checks; despatch ↔ sales; build sales expectation vs client records",
                    "**Accuracy** — Price × quantity; discounts/returns; FX sales per **AS 11**",
                    "**Disclosure** — Schedule III Part II: sale of products, services, other operating revenues; grants (Sec 8); less excise duty",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Other Income",
            data={
                "main": "Interest, dividend, rental, gain on sale of investments / assets, etc.",
                "subs": [
                    "**Occurrence** — Trace to bank statements / deposit receipts / dividend warrants / sale agreements",
                    "**Completeness** — Ensure income not understated; compare to expected yields on investments / deposits",
                    "**Accuracy** — Measurement per applicable AS; arithmetical accuracy",
                    "**Disclosure** — Schedule III Part II other income disclosures",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Purchases — Controls & Understanding",
            data={
                "main": "Purchases & disbursement cycle — indent to vendor payment",
                "subs": [
                    "Understand sources (domestic/overseas), major vendors, credit terms, quality checks",
                    "Control points — competitive quotes, purchase committee, PO authorisation, GRN, inspection, **2-way / 3-way match**, invoice approval",
                    "Effective controls → reduce substantive extent",
                    "Sample — POs, GRNs, invoices, inward gate register, vendor statements",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Purchases — Substantive Assertions",
            data={
                "main": "Ensure purchases not understated / overstated",
                "subs": [
                    "**Occurrence** — No fictitious vendors; gate inward entry; GRN; match to PO / invoice",
                    "**Completeness** — Unmatched GRNs accrued; subsequent invoices; cut-off",
                    "**Accuracy** — Rates per PO; quantity per GRN; taxes & discounts; FX per **AS 11**",
                    "Analytical — purchase expectation linked to sales / production; WR on completeness",
                    "**Disclosure** — Schedule III Part II purchase / cost of materials",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Employee Benefits Expenses",
            data={
                "main": "Salaries, wages, PF, ESI, gratuity, leave encashment, ESOP/ESPP, staff welfare",
                "subs": [
                    "**Occurrence** — Only authorised personnel; ghost employees testing; attendance ↔ payroll",
                    "**Completeness** — All personnel accounted for; year-end accruals (bonus, leave, gratuity)",
                    "**Accuracy** — TDS reconciliations; statutory deposits; AS 15 measurement for defined benefit plans",
                    "**Disclosure** — Schedule III: salaries & wages; contribution to PF & other funds; ESOP/ESPP expense; staff welfare",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Depreciation and Amortisation",
            data={
                "main": "Link to PPE & intangible assertions",
                "subs": [
                    "Verify rates / useful lives / residual values consistent with Companies Act / AS 10 / AS 26",
                    "Check arithmetic accuracy of depreciation / amortisation workings",
                    "Additions & disposals — depreciation for part of year as per policy",
                    "Revalued assets — depreciation on revalued amount; transfer from revaluation reserve where applicable",
                    "Useful life revisions & impairment knock-on effects",
                    "Schedule III / notes disclosures of depreciation & amortisation",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Other Expenses (Power, Rent, Repairs, etc.)",
            data={
                "main": "Power & fuel, rent, repairs to building/machinery, insurance, travel, professional fees, etc.",
                "subs": [
                    "**Occurrence** — Vouch to invoices, contracts, payment proofs; authorised expense policies",
                    "**Completeness / Cut-off** — Accruals at year-end; prepaid vs outstanding analysis",
                    "**Accuracy** — Rates, quantities, tax; analytical review vs production / prior periods",
                    "Related party expenses — AS 18 / Ind AS 24 disclosure",
                    "Presentation per Schedule III Part II additional information requirements",
                ],
            },
        ),
        # ════════════ KEY DISCLOSURES ════════════════════════════
        ChartPage(
            kind="cascade",
            title="Key Disclosures — Schedule III & AS",
            data={
                "main": "Presentation & disclosure assertions — complete and accurate",
                "subs": [
                    "Significant accounting policies; consistency with applicable **FRF**",
                    "Related party disclosures (**AS 18** / Ind AS 24); contingent liabilities & commitments",
                    "Additional Regulatory Information — title deeds, benami, ratios (>25% change), undisclosed income, CSR, wilful defaulter etc.",
                    "Utilisation of borrowings & share premium; intermediary / ultimate beneficiary notes",
                    "MSME dues; ageing of receivables, payables, CWIP, intangibles under development",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Analytical Ratios often Reviewed",
            data={
                "columns": [
                    {
                        "heading": "Activity",
                        "items": [
                            "Inventory turnover",
                            "Trade receivables turnover",
                            "Trade payables turnover",
                            "Net capital turnover",
                        ],
                    },
                    {
                        "heading": "Liquidity / Solvency / Profit",
                        "items": [
                            "Current ratio",
                            "Debt-equity ratio",
                            "Debt service coverage",
                            "Net profit ratio / ROCE / ROE",
                        ],
                    },
                ]
            },
        ),
        # ════════════ SUMMARY ═════════════════════════════════════
        ChartPage(
            kind="chain",
            title="Chapter Summary — Assertions → Evidence → Opinion",
            data={
                "boxes": [
                    "**Assertion** = management representations embodied in FS used to consider types of potential misstatements",
                    "BS captions → Existence, Completeness, Cut-off, Rights & Obligations, Valuation, Presentation & Disclosure",
                    "Income statement captions → Occurrence, Completeness, Cut-off, Measurement, Presentation & Disclosure",
                    "Audit procedures verify these assertions → obtain **SAAE**; keep Schedule III / AS requirements in view → crystallise opinion in audit report",
                ]
            },
        ),
    ]

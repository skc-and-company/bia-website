"""Chapter 2 — Audit Strategy, Audit Planning and Audit Programme (ICAI wording → RJ chart style)."""

from chartbook.engine.charts import ChartPage

CHAPTER_NO = 2
CHAPTER_TITLE = "Audit Strategy, Audit Planning and Audit Programme"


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
                        "text": "Auditor’s Responsibility to Plan (SA 300)",
                        "subs": ["Benefits of planning", "Continual & iterative"],
                    },
                    {
                        "num": "II",
                        "text": "Planning Process — Elements",
                        "subs": ["Preliminary engagement activities", "Planning activities"],
                    },
                    {
                        "num": "III",
                        "text": "Overall Audit Strategy",
                        "subs": ["Scope, timing & direction", "Resource decisions"],
                    },
                    {
                        "num": "IV",
                        "text": "Developing the Audit Plan",
                        "subs": ["NTE of RAP", "Further procedures", "Other procedures"],
                    },
                    {
                        "num": "V",
                        "text": "Strategy ↔ Plan Relationship",
                        "subs": ["Changes during audit", "Auditor’s responsibility"],
                    },
                    {
                        "num": "VI",
                        "text": "Supervision, Review & Documentation",
                    },
                    {
                        "num": "VII",
                        "text": "Audit Programme",
                        "subs": ["Construction", "Advantages / Disadvantages"],
                    },
                ]
            },
        ),
        # --- SA 300 / Why plan ---
        ChartPage(
            kind="chain",
            title="SA 300 — Objective",
            data={
                "boxes": [
                    "**SA 300** — Planning an Audit of Financial Statements",
                    "Deals with the auditor’s responsibility to **plan** an audit of FS",
                    "Objective: plan the audit so that it will be performed in an **effective** manner",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Why Planning is Necessary — Benefits",
            data={
                "main": "Adequate planning benefits the audit of FS in several ways",
                "subs": [
                    "Helping the auditor devote **appropriate attention** to important areas of the audit",
                    "Helping the auditor **identify and resolve** potential problems on a timely basis",
                    "Helping the auditor properly **organize and manage** the engagement → effective & efficient",
                    "Assisting in **selection** of engagement team members with appropriate capabilities & competence",
                    "Facilitating **direction, supervision** of team members and **review** of their work",
                    "Assisting, where applicable, in **coordination** of work done by others such as experts",
                ],
                "note": "Planning ensures **audit risk** is reduced to an acceptably low level → reduces risk of inappropriate opinion",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Nature of Audit Planning",
            data={
                "main": "Planning is **NOT** a discrete phase — it is a **continual and iterative** process",
                "subs": [
                    "Often begins shortly after (or in connection with) completion of the **previous** audit",
                    "Continues until completion of the **current** audit engagement",
                    "Includes timing of activities & procedures that need to be completed **prior** to further audit procedures",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Matters to Consider Prior to Risk Assessment",
            data={
                "main": "Prior to identification & assessment of risks of material misstatement, planning includes considering:",
                "subs": [
                    "The **analytical procedures** to be applied as risk assessment procedures",
                    "Obtaining a general understanding of the **legal and regulatory framework** applicable to the entity & how the entity is complying",
                    "The determination of **materiality**",
                    "The involvement of **experts**",
                    "The performance of other **risk assessment procedures**",
                ],
                "note": "**Risk assessment procedures** = procedures to obtain understanding of the entity & its environment, incl. IC, to identify & assess RoMM (fraud or error) at FS & assertion levels",
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Key Team Involvement & Discussion with Management",
            data={
                "main": "Planning — people aspects",
                "left_title": "Engagement team",
                "right_title": "With management",
                "left": [
                    "Engagement partner & other **key members** shall be involved in planning",
                    "Including planning & participating in **discussion** among engagement team members",
                    "Draws on their **experience and insight** → enhances effectiveness & efficiency of planning",
                ],
                "right": [
                    "Auditor **may** discuss elements of planning with entity’s management to facilitate conduct & management of engagement",
                    "Care required so as **not to compromise** the effectiveness of the audit",
                ],
            },
        ),
        # --- Elements of planning ---
        ChartPage(
            kind="bilateral",
            title="Planning Process — Elements",
            data={
                "main": "Elements of planning (SA 300)",
                "left_title": "(I) Preliminary",
                "right_title": "(II) Planning activities",
                "left": [
                    "(A) Continuance of client relationship & audit engagement",
                    "(B) Evaluating compliance with **ethical** requirements incl. **independence**",
                    "(C) Establishing an understanding of **terms of engagement**",
                ],
                "right": [
                    "[A] Establishing the **overall audit strategy**",
                    "[B] Developing an **audit plan**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="(I)(A) Continuance of Client Relationship",
            data={
                "main": "Ensure appropriate procedures regarding **acceptance and continuance** have been followed & conclusions are appropriate",
                "subs": [
                    "Obtain information considered necessary before accepting engagement with a **new** client",
                    "When deciding whether to **continue** an existing engagement",
                    "When considering acceptance of a **new** engagement with an existing client",
                    "Consider: integrity of principal owners & key management; competence of engagement team; implications of matters from current/previous audit",
                    "Initial engagements: communication with **predecessor auditor** where there has been a change of auditors",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="(I)(B) Ethical Requirements incl. Independence",
            data={
                "main": "Auditor shall continuously evaluate compliance with ethical requirements including **independence**",
                "subs": [
                    "**Independence** = judgement of a person is **not** subordinate to the wishes or direction of another person who might have engaged him",
                    "Throughout engagement, partner shall remain **alert** (observation & inquiries) for evidence of non-compliance by team members",
                    "If non-compliance indicated → partner, in consultation with others in the firm, shall determine **appropriate action**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Engagement Partner — Independence Conclusion",
            data={
                "main": "Engagement partner shall form a conclusion on compliance with independence requirements",
                "subs": [
                    "(i) Obtain relevant information from the firm to identify & evaluate circumstances/relationships that create **threats** to independence",
                    "(ii) Evaluate information on identified **breaches** of firm’s independence policies/procedures → whether they create a threat for the engagement",
                    "(iii) Take appropriate action to **eliminate** threats or reduce to acceptable level by applying safeguards; or **withdraw** where permitted by law/regulation",
                ],
                "note": "Partner shall promptly report to the firm any inability to resolve the matter for appropriate action",
            },
        ),
        ChartPage(
            kind="cascade",
            title="(I)(C) Understanding Terms of Engagement",
            data={
                "main": "In the interests of both entity & auditor — send an **audit engagement letter** before commencement",
                "subs": [
                    "Helps avoid **misunderstandings** with respect to the audit",
                    "Ensures there is no confusion with the client regarding terms of the engagement",
                    "Preliminary engagement activities assist in identifying & evaluating events/circumstances that may affect ability to **plan and perform** the engagement",
                ],
            },
        ),
        # --- Overall audit strategy ---
        ChartPage(
            kind="chain",
            title="Overall Audit Strategy — Meaning",
            data={
                "boxes": [
                    "Overall audit strategy sets the **scope, timing and direction** of the audit",
                    "and guides the development of the more detailed **audit plan**",
                    "Auditor **shall** establish an overall audit strategy that sets scope, timing & direction and guides development of the audit plan",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Strategy Assists the Auditor to Determine",
            data={
                "main": "Subject to completion of risk assessment procedures, establishing strategy assists auditor to determine:",
                "subs": [
                    "(i) The **resources** to deploy for specific audit areas (experienced team for high-risk; experts on complex matters)",
                    "(ii) The **amount** of resources to allocate (e.g. team members for inventory count; review of other auditors; budget hours for high-risk areas)",
                    "(iii) **When** these resources are to be deployed (interim stage / key cut-off dates)",
                    "(iv) How such resources are **managed, directed and supervised** (briefings, partner/manager reviews on-site/off-site, EQCR)",
                ],
            },
        ),
        ChartPage(
            kind="overview",
            title="Factors for Establishing Audit Strategy",
            data={
                "items": [
                    {"num": "a", "text": "Identify characteristics of engagement that define its **scope**"},
                    {"num": "b", "text": "Ascertain **reporting objectives** → plan timing & nature of communications"},
                    {"num": "c", "text": "Consider factors significant in directing engagement team’s **efforts**"},
                    {"num": "d", "text": "Consider results of **preliminary engagement activities** & knowledge from other engagements"},
                    {"num": "e", "text": "Ascertain **NTE of resources** necessary to perform the engagement"},
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="(a) Characteristics Defining Scope",
            data={
                "main": "Only a well-identified **scope** can lead to establishment of a sound audit strategy",
                "subs": [
                    "Applicable **FRF** applicable to the entity",
                    "Nature of **business segments** to be audited incl. need for specialized knowledge",
                    "Industry-specific reporting requirements required by industry regulators",
                    "Expected use of audit evidence obtained in **previous audits**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="(b) Reporting Objectives & Communications",
            data={
                "main": "Ascertaining reporting objectives helps plan **timing** of procedures & **nature** of communications",
                "subs": [
                    "The entity’s **timetable** for reporting",
                    "Organization of meetings to discuss **NTE** of audit work with management",
                    "Discussion with management regarding expected **type and timing** of reports (incl. auditor’s report)",
                    "Expected communications on the **status** of audit work throughout the engagement",
                    "Expected nature & timing of communications among engagement team (team meetings; timing of review of work)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="(c) Factors Significant in Directing Team Efforts",
            data={
                "main": "Direct efforts towards matters that in auditor’s **professional judgement** are significant",
                "subs": [
                    "Preliminary identification of material classes of transactions, account balances & disclosures",
                    "**Volume of transactions** — may determine whether more efficient to rely on IC",
                    "Significant **industry developments** (changes in industry regulations; new reporting requirements)",
                    "Significant changes in the **FRF** (e.g. changes in accounting standards)",
                    "Other significant relevant developments (e.g. changes in legal environment affecting the entity)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="(d)(e) Preliminary Results & Resources",
            data={
                "main": "Considering preliminary results & ascertaining resources",
                "subs": [
                    "(d) Results of previous audits evaluating **operating effectiveness of IC** (deficiencies & action taken)",
                    "(d) Emphasize to team need to maintain a **questioning mind** & exercise **professional skepticism**",
                    "(e) Selection of engagement team & assignment of work — significant factor in strategy",
                    "(e) Experienced members for areas of **higher RoMM**; more time budgeted to higher-risk areas",
                ],
            },
        ),
        # --- Audit plan ---
        ChartPage(
            kind="cascade",
            title="Development of Audit Plan",
            data={
                "main": "Once overall audit strategy established → audit plan developed to address matters identified in strategy",
                "subs": [
                    "Taking into account need to achieve audit objectives through **efficient** use of auditor’s resources",
                    "Understanding **client’s business** is one of the important principles in developing an audit plan",
                    "Without adequate knowledge of client’s business, a proper audit is **not** possible",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Audit Plan Shall Include Description of (SA 300)",
            data={
                "main": "Auditor shall develop an audit plan that shall include description of:",
                "subs": [
                    "(i) The **NTE** of planned **risk assessment procedures**",
                    "(ii) The **NTE** of planned **further audit procedures** at assertion level",
                    "(iii) Other planned audit procedures required so that the engagement **complies with SAs**",
                ],
                "note": "Audit plan is **more detailed** than overall audit strategy — includes NTE of procedures to be performed by engagement team members",
            },
        ),
        ChartPage(
            kind="chain",
            title="Planning Develops Over the Course of Audit",
            data={
                "boxes": [
                    "Planning of auditor’s **risk assessment procedures** occurs early in the audit process",
                    "Planning NTE of specific **further audit procedures** depends on outcome of those risk assessment procedures",
                    "Auditor may begin execution of further procedures for some COT / AB / disclosures **before** planning all remaining further procedures",
                ]
            },
        ),
        # --- Relationship / responsibility / changes ---
        ChartPage(
            kind="bilateral",
            title="Relationship — Strategy vs Plan",
            data={
                "main": "Strategy and plan are closely **inter-related**",
                "left_title": "Audit Strategy",
                "right_title": "Audit Plan",
                "left": [
                    "Sets the **broad overall approach** to the audit",
                    "Determines **scope, timing and direction** of audit",
                ],
                "right": [
                    "Addresses various matters identified in overall audit strategy",
                    "Describes **how strategy is going to be implemented**",
                    "More detailed — NTE of audit procedures by team members",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Strategy & Plan — Key Links",
            data={
                "points": [
                    {
                        "label": "→",
                        "text": "Once overall strategy established, plan can be developed to address matters identified, using resources efficiently",
                    },
                    {
                        "label": "→",
                        "text": "Establishment of strategy & detailed plan are **not** necessarily discrete or sequential processes",
                    },
                    {
                        "label": "→",
                        "text": "They are closely inter-related since **changes in one** may result in consequential changes to the other",
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Strategy & Plan — Auditor’s Responsibility",
            data={
                "main": "Overall audit strategy and the audit plan remain the **auditor’s responsibility**",
                "subs": [
                    "It is the auditor who is responsible for establishing overall audit strategy and developing audit plan",
                    "Auditor **may** discuss elements of planning with entity’s management",
                    "Without compromising **effectiveness** of audit",
                ],
                "note": "Management / finance head preparing strategy or detailed procedures for the auditor → **wrong**; effectiveness of audit compromised",
            },
        ),
        ChartPage(
            kind="cascade",
            title="Changes to Planning Decisions During Audit",
            data={
                "main": "Auditor **shall** update and change the overall audit strategy and the audit plan as necessary during the course of the audit",
                "subs": [
                    "As a result of **unexpected events**, changes in conditions, or audit evidence obtained from results of procedures",
                    "May need to modify strategy & plan → resulting planned **NTE** of further audit procedures",
                    "Based on the revised consideration of **assessed risks**",
                    "When information differs significantly from information available when procedures were planned",
                ],
                "note": "E.g. evidence from detailed checking may **contradict** evidence obtained through testing IC",
            },
        ),
        # --- Supervision & documentation ---
        ChartPage(
            kind="cascade",
            title="Planning Supervision & Review of Team Work",
            data={
                "main": "Auditor shall plan the **NTE** of direction and supervision of engagement team members and the review of their work",
                "subs": [
                    "The size and **complexity** of the entity",
                    "The **area** of the audit",
                    "The assessed **risks of material misstatement**",
                    "The **capabilities and competence** of the individual team members performing the audit work",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Documentation (SA 300)",
            data={
                "main": "The auditor shall document:",
                "subs": [
                    "(a) the overall **audit strategy**",
                    "(b) the **audit plan**",
                    "(c) any **significant changes** made during the engagement to overall strategy or audit plan, and the **reasons** for such changes",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="What Documentation Records",
            data={
                "columns": [
                    {
                        "heading": "Overall audit strategy",
                        "items": [
                            "Record of **key decisions** considered necessary to properly plan the audit",
                            "Communicate significant matters to the engagement team",
                        ],
                    },
                    {
                        "heading": "Audit plan",
                        "items": [
                            "Record of planned **NTE** of RAP & further procedures at assertion level",
                            "Record of proper planning that can be reviewed & approved prior to performance",
                            "May use standard programs / completion checklists, tailored as needed",
                        ],
                    },
                    {
                        "heading": "Significant changes",
                        "items": [
                            "Explains **why** significant changes were made",
                            "Overall strategy & plan finally adopted",
                            "Reflects appropriate response to significant changes during audit",
                        ],
                    },
                ]
            },
        ),
        # --- Audit programme ---
        ChartPage(
            kind="chain",
            title="Audit Programme — Meaning",
            data={
                "boxes": [
                    "Desirable that for each audit (esp. bigger audits) an **audit programme** should be drawn up",
                    "List of examination & verification steps set out so **interrelationship** of one step to another is clearly shown",
                    "Designed keeping in view **assertions** in FS / appraisal of accounting records of the client",
                    "Series of verification procedures applied to FS & accounts to obtain **sufficient evidence** for an informed opinion",
                    "Detailed plan of applying audit procedures with instructions for appropriate **techniques** to accomplish audit objectives",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="One Programme for All Businesses — Not Practicable",
            data={
                "main": "Evolving **one** audit programme applicable to all business under all circumstances is **not** practicable",
                "subs": [
                    "Businesses vary in **nature, size and composition**",
                    "Work suitable to one business may not be suitable to others",
                    "Efficiency & operation of **IC** and exact nature of service to be rendered by auditor also vary",
                    "Necessity to specify in detail the nature of work so no time wasted on matters not pertinent",
                    "Any special matter or specific situation can be taken care of",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Assistant to Keep an Open Mind",
            data={
                "main": "Start with a **standard programme** — minimum essential work having regard to nature, size, composition, dependability of IC & scope",
                "subs": [
                    "As experience is gained, programme may be **altered** for situations left out originally but found relevant",
                    "Work originally provided that proves unnecessary/irrelevant may be **dropped**",
                    "Assistant should be encouraged to keep an **open mind** beyond the programme given",
                    "Instructed to note & **report** significant matters to seniors / partners / proprietor",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Periodic Review of Audit Programme",
            data={
                "main": "There should be **periodic review** of the audit programme",
                "subs": [
                    "Assess whether it continues to be adequate for obtaining requisite knowledge & evidence",
                    "Unless done, change in client’s **business policy** may not be adequately known",
                    "Audit work may continue on an **obsolete** programme",
                    "For this negligence, whole audit may be held as negligently conducted → legal consequences",
                ],
                "note": "Utility retained & enhanced only by keeping programme **and** client’s operations & IC under periodic review",
            },
        ),
        ChartPage(
            kind="points",
            title="Programme — Instructions vs Rigidity",
            data={
                "points": [
                    {
                        "label": "→",
                        "text": "As a basic feature, programme not only lists tasks but contains relevant instructions (extent of checking, sampling plan, etc.)",
                    },
                    {
                        "label": "→",
                        "text": "So long as programme is **not** officially changed by principal, every assistant should unfailingly carry out detailed work as per instructions",
                    },
                    {
                        "label": "→",
                        "text": "Many believe this brings **rigidity** — not true if periodic review undertaken & assistants encouraged to observe salient features of accounting functions",
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Constructing an Audit Programme",
            data={
                "main": "Audit planning ideally commences at conclusion of **previous year’s** audit; reconsidered for modification as audit progresses",
                "subs": [
                    "Based on review of IC, preliminary evaluation thereof, and results of compliance & substantive procedures",
                    "May conclude relying on certain IC is an effective & efficient way — or decide **not** to rely when other more efficient ways of obtaining **SAAE** exist",
                    "Consider timing of procedures, coordination of assistance from client, availability of assistants, involvement of other auditors/experts",
                    "Normally flexibility in **when** to perform procedures — but sometimes no discretion (inventory observation; year-end cash/securities)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Points for Programme Construction",
            data={
                "main": "For the purpose of programme construction, keep in mind:",
                "subs": [
                    "(1) Stay within the **scope and limitation** of the assignment",
                    "(2) Prepare a **written** audit programme setting forth procedures needed to implement the audit plan",
                    "(3) Determine evidence reasonably available & identify the **best evidence** for deriving necessary satisfaction",
                    "(4) Apply only steps & procedures **useful** in accomplishing verification purpose in the specific situation",
                    "(5) Include audit **objectives** for each area & sufficient details as instructions for assistants & for controlling execution",
                    "(6) Consider all possibilities of **error**",
                    "(7) **Co-ordinate** the procedures to be applied to related items",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="Audit Programme Designed to Provide Evidence",
            data={
                "main": "Evidence is the very basis for formulation of opinion",
                "common": "Audit programme is designed to provide evidence by prescribing procedures & techniques",
                "spokes": [
                    "(a) Documentary examination",
                    "(b) Physical examination",
                    "(c) Statements & explanation of management, officials & employees",
                    "(d) Statements & explanations of third parties",
                    "(e) Arithmetical calculations by the auditor",
                    "(f) State of IC and internal checks",
                    "(g) Inter-relationship of various accounting data",
                    "(h) Subsidiary and memorandum records",
                    "(i) Minutes",
                    "(j) Subsequent action by the client and by others",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="Best Evidence — Examples",
            data={
                "columns": [
                    {
                        "heading": "Cash in hand",
                        "items": ["Best evidence is **count**"],
                    },
                    {
                        "heading": "Investment pledged with bank",
                        "items": ["**Banker’s certificate**"],
                    },
                    {
                        "heading": "Book debts assertions",
                        "items": [
                            "Client’s ledger invoices, debit/credit notes, monthly statements",
                            "Some corroborative, others complementary",
                            "**Balance confirmation** often for greater satisfaction",
                        ],
                    },
                ]
            },
        ),
        ChartPage(
            kind="points",
            title="Weighing Evidence",
            data={
                "points": [
                    {
                        "label": "→",
                        "text": "Auditor places appropriate **weight** on each piece of evidence and accordingly prescribes priority of verification",
                    },
                    {
                        "label": "→",
                        "text": "In all cases one procedure may not bring highest satisfaction — dangerous to ignore any available evidence",
                    },
                    {
                        "label": "→",
                        "text": "“Available” ≠ only evidence with the client — auditor should know what normally should be available having regard to circumstances and usage",
                    },
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Advantages of an Audit Programme",
            data={
                "main": "Advantages of an audit programme",
                "subs": [
                    "(a) Provides assistant with total and **clear set of instructions** of work generally to be done",
                    "(b) Essential for major audits — provides **total perspective** of work to be performed",
                    "(c) Selection of assistants on basis of **capability** becomes easier when work rationally planned, defined & segregated",
                    "(d) Without written pre-determined programme, work on ‘mental’ plan → danger of overlooking books/records; properly framed programme → significantly less danger; audit proceeds systematically",
                    "(e) Assistants by putting **signature** accept responsibility; work may be traced back",
                    "(f) Principal can **control progress** of various audits by examining programmes initiated by assistants",
                    "(g) Serves as a **guide** for audits to be carried out in the succeeding year",
                    "(h) Properly drawn programme serves as **evidence** against charge of negligence — value in establishing reasonable skill & care",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Disadvantages of an Audit Programme",
            data={
                "main": "Some disadvantages — most removable by concrete steps",
                "subs": [
                    "(a) Work may become **mechanical** — parts carried out without understanding object in whole audit scheme",
                    "(b) Programme often tends to become **rigid and inflexible**; business/staff/IC may change but old programme continues",
                    "(c) Inefficient assistants may take **shelter** behind the programme (defend deficiencies — no instruction contained)",
                    "(d) Hard and fast programme may **kill initiative** of efficient and enterprising assistants",
                ],
                "note": "Eliminated by **imaginative supervision**; receptive attitude; assistants encouraged to observe objectively & bring significant matters to supervisor/principal",
            },
        ),
        ChartPage(
            kind="hub",
            title="Chapter 2 — Revision Hub",
            data={
                "main": "SA 300 — Planning an Audit of FS",
                "common": "Plan so audit is performed in an **effective** manner",
                "spokes": [
                    "Planning = **continual & iterative** (not discrete)",
                    "Preliminary activities → Strategy → Plan → Programme",
                    "Strategy = **scope, timing, direction**",
                    "Plan = **NTE** of RAP + further procedures + other SA procedures",
                    "Strategy & plan = **auditor’s responsibility**",
                    "Update strategy/plan as necessary during audit",
                    "Document strategy, plan & significant changes + reasons",
                    "Programme = detailed verification steps for **SAAE** / opinion",
                ],
            },
        ),
    ]

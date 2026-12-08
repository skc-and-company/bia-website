"""Chapter 11 — Ethics and Terms of Audit Engagements (ICAI wording → RJ chart style)."""

from chartbook.engine.charts import ChartPage

CHAPTER_NO = 11
CHAPTER_TITLE = "Ethics and Terms of Audit Engagements"


def get_charts():
    return [
        # --- Overview ---
        ChartPage(
            kind="overview",
            title="Chapter Overview",
            data={
                "items": [
                    {"num": "I", "text": "Meaning of Ethics & Need for Professional Ethics"},
                    {
                        "num": "II",
                        "text": "Principles vs Rules Based Approach",
                    },
                    {
                        "num": "III",
                        "text": "Fundamental Principles of Professional Ethics",
                        "subs": [
                            "Integrity",
                            "Objectivity",
                            "Professional competence & due care",
                            "Confidentiality",
                            "Professional behaviour",
                        ],
                    },
                    {
                        "num": "IV",
                        "text": "Independence of Auditors",
                        "subs": ["Independence of **mind**", "Independence in **appearance**"],
                    },
                    {
                        "num": "V",
                        "text": "Threats & Safeguards to Independence",
                        "subs": [
                            "Self-interest",
                            "Self-review",
                            "Advocacy",
                            "Familiarity",
                            "Intimidation",
                        ],
                    },
                    {"num": "VI", "text": "**Professional skepticism**"},
                    {
                        "num": "VII",
                        "text": "SA 210 — Agreeing Terms of Audit Engagement",
                        "subs": ["Preconditions", "Engagement letter"],
                    },
                    {
                        "num": "VIII",
                        "text": "Audit Quality — SQC 1 & SA 220",
                    },
                ]
            },
        ),
        # --- Meaning & Need ---
        ChartPage(
            kind="chain",
            title="Meaning of Ethics — A State of Mind",
            data={
                "boxes": [
                    '“Ethics” = **moral principles** which govern a person’s behaviour or conducting of an activity',
                    "Branch of knowledge that deals with moral principles; comes from an individual **intrinsically**",
                    "State of mind to act and perform in accordance with moral principles — science of morals in human conduct",
                    "Such moral principles and rules of conduct impose **obligations** upon individuals",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Need for Professional Ethics",
            data={
                "main": "Auditing profession — requirement of ethics is **manifold**",
                "subs": [
                    "Society, governments, clients, taxing authorities, employees, investors, business & financial community have reposed tremendous **trust** in CAs",
                    "Purpose of assurance engagements = enhance **confidence** of intended users → users need to trust the practitioner",
                    "Distinguishing feature of accountancy profession = acceptance of responsibility to act in the **public interest**",
                    "Respect & confidence depend on strictness with which ethics are adhered to by **self-discipline**",
                ],
                "note": "CAs (practice or service) must comply with **Code of Ethics**. Deviation → disciplinary action (fines, suspension, removal)",
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Principles Based vs Rules Based Approach",
            data={
                "main": "Ethical guidance — two approaches",
                "left_title": "Principles-based",
                "right_title": "Rules-based",
                "left": [
                    "Requires compliance with **spirit of ethics**",
                    "Accountants exercise **professional judgement** in every situation based on knowledge, skill & expertise",
                ],
                "right": [
                    "Strictly follows clearly established **rules**",
                    "May lead to narrow outlook; spirit of ethics may be overlooked",
                    "Rigid — may not deal with every practical situation",
                ],
            },
        ),
        # --- Fundamental principles ---
        ChartPage(
            kind="cascade",
            title="Fundamental Principles of Professional Ethics",
            data={
                "main": "A professional accountant shall comply with **each** of the fundamental principles",
                "subs": [
                    "**Integrity**",
                    "**Objectivity**",
                    "**Professional competence and due care**",
                    "**Confidentiality**",
                    "**Professional Behaviour**",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="1) Integrity",
            data={
                "intro": "Be **straightforward and honest** in all professional and business relationships. Also be honest and upright as a citizen and in personal affairs.",
                "points": [
                    {
                        "label": "→",
                        "text": "Imbibe ideal of **Satyameva Jayate** — ‘Truth alone triumphs’",
                    },
                    {
                        "label": "→",
                        "text": "Fair dealing, truthfulness, strength of character to act appropriately even under pressure",
                    },
                    {
                        "label": "→",
                        "text": "Acting appropriately = standing one’s ground in dilemmas; challenging others when circumstances warrant",
                    },
                    {
                        "label": "→",
                        "text": "Shall **not** knowingly be associated with reports/returns/communications containing materially false or misleading statement; information provided in grossly negligent manner; or omitting/obscuring required information so as to mislead",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="2) Objectivity",
            data={
                "main": "Principle of **objectivity**",
                "subs": [
                    "Auditor shall **not** compromise **professional judgement** because of bias, conflict of interest or undue influence of others",
                    "Shall **not** undertake a professional activity if a circumstance or relationship unduly influences the accountant’s professional judgement regarding that activity",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="3) Professional Competence and Due Care",
            data={
                "main": "Attain and maintain professional knowledge & skill; act **diligently**",
                "subs": [
                    "Ensure client / employing organisation receives competent professional service based on current technical & professional standards and relevant legislation",
                    "Act diligently and in accordance with applicable technical and professional standards",
                    "**Diligence** = responsibility to act carefully, thoroughly and on a timely basis as per requirements of an assignment",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="4) Confidentiality",
            data={
                "main": "Respect confidentiality of information acquired from professional or business relationships",
                "subs": [
                    "Facilitates free flow of information from client / employer with understanding it will **not** be disclosed to a third party",
                    "May be disclosed when: required by **law**; permitted by law and authorised by client/employer; or professional duty/right to disclose when not prohibited by law",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="5) Professional Behaviour",
            data={
                "main": "Comply with relevant laws & regulations; act in the **public interest**",
                "subs": [
                    "Behave consistent with profession’s responsibility to act in public interest in all professional activities and business relationships",
                    "Avoid any conduct that accountant knows or should know might **discredit** the profession",
                    "Shall **not** knowingly engage in employment/occupation/activity that impairs or might impair integrity, objectivity or good reputation of the profession",
                ],
            },
        ),
        # --- Independence ---
        ChartPage(
            kind="chain",
            title="Independence of Auditors — Meaning",
            data={
                "boxes": [
                    "Professional integrity and **independence** are essential — more so in accountancy profession",
                    "Independence ⇒ judgement of a person is **not subordinate** to the wishes or direction of another who might have engaged him, or to his own self-interest",
                    "Not possible to define “independence” precisely — rules alone cannot create or ensure independence",
                    "Independence is a **condition of mind** as well as personal character — not to be confused with superficial / visible legal standards",
                ]
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Two Interlinked Perspectives of Independence",
            data={
                "main": "Auditor’s Independence",
                "left_title": "Of Mind",
                "right_title": "In Appearance",
                "left": [
                    "State of mind that permits provision of an opinion **without** being affected by influences that compromise professional judgement",
                    "Allows individual to act with **integrity**, and exercise **objectivity** and **professional skepticism**",
                ],
                "right": [
                    "Avoidance of facts & circumstances so significant that a **reasonable and informed third party**, knowing all relevant information (incl. safeguards), would reasonably conclude integrity, objectivity or professional skepticism had been compromised",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Independence — Significance",
            data={
                "main": "Independence must **exist in fact** and also **appear** to exist to all reasonable persons",
                "subs": [
                    "Auditor himself satisfied about his independence; **and** no unbiased person would conclude there is likely abridgement of independence",
                    "Assumes significance for providing **confidence** to users of FS",
                    "Duty of every CA to determine whether he can act independently — in no case place himself in a position which would compromise independence",
                ],
            },
        ),
        # --- Threats ---
        ChartPage(
            kind="hub",
            title="Threats to Independence — Five Types",
            data={
                "main": "Impossible to define every situation creating threats; nature of engagements may differ",
                "common": "Five types of threats to independence",
                "spokes": [
                    "**Self-interest** threats",
                    "**Self-review** threats",
                    "**Advocacy** threats",
                    "**Familiarity** threats",
                    "**Intimidation** threats",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="1) Self-interest Threats",
            data={
                "main": "Occur when firm / partner / associate could benefit from a **financial interest** in an audit client",
                "subs": [
                    "Direct financial interest or materially significant **indirect** financial interest in a client",
                    "Loan or guarantee to or from the concerned client",
                    "Undue dependence on a client’s fees → concerns about **losing** the engagement",
                    "Close business relationship with an audit client",
                    "Potential employment with the client",
                    "**Contingent fees** for the audit engagement",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="2) Self-review Threats",
            data={
                "main": "Review of judgement/conclusion from previous audit or non-audit engagement; or team member was previously director/senior employee of client",
                "subs": [
                    "Non-audit services = any professional services other than audit/review of FS (management services, internal audit, investment advisory etc.)",
                    "Auditor having recently been a **director or senior officer** of the company",
                    "Auditors perform services that are themselves **subject matters of audit**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="3) Advocacy Threats",
            data={
                "main": "Auditor promotes, or is **perceived** to promote, a client’s opinion to a point where objectivity appears compromised",
                "subs": [
                    "Auditor deals with shares or securities of the audited company",
                    "Becomes the client’s **advocate** in litigation and third-party disputes",
                    "Perceived as backing/championing causes of auditee → belief auditor is not acting objectively",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="4) Familiarity Threats",
            data={
                "main": "Auditors form relationships where they become too **sympathetic** to client’s interests",
                "subs": [
                    "Close relative of audit team working in a **senior position** in the client company",
                    "Former partner of audit firm being a director or senior employee of the client",
                    "Long association between specific auditors and their specific client counterparts",
                    "Acceptance of significant **gifts or hospitality** from client / directors / employees",
                ],
                "note": "Companies Act, 2013 **rotation of auditors** mainly addresses familiarity threats",
            },
        ),
        ChartPage(
            kind="cascade",
            title="5) Intimidation Threats",
            data={
                "main": "Auditors deterred from acting objectively with adequate **professional skepticism**",
                "subs": [
                    "Threat of **replacement** over disagreements with application of accounting principles",
                    "Pressure to disproportionately **reduce work** in response to reduced audit fees",
                    "Being threatened with **litigation**",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Safeguards to Independence — Guiding Principles",
            data={
                "intro": "Safeguards = actions that effectively reduce threats to comply with fundamental principles to an **acceptable level**.",
                "points": [
                    {
                        "label": "1)",
                        "text": "For public confidence — auditors should always **be and appear** to be independent of entities they audit",
                    },
                    {
                        "label": "2)",
                        "text": "Before taking any work — conscientiously consider whether it involves **threats** to independence",
                    },
                    {
                        "label": "3)",
                        "text": "When threats exist — desist from task, **or** eliminate threat, **or** put in place safeguards reducing threats to acceptable level; record safeguards as evidence of due process",
                    },
                    {
                        "label": "4)",
                        "text": "If unable to fully implement credible & adequate safeguards — must **not** accept the work",
                    },
                ],
            },
        ),
        # --- Professional skepticism ---
        ChartPage(
            kind="chain",
            title="Professional Skepticism — Meaning",
            data={
                "boxes": [
                    "Attitude that includes a **questioning mind**",
                    "Being alert to conditions which may indicate possible misstatement due to **error or fraud**",
                    "And a **critical assessment** of audit evidence",
                    "Plan and perform audit with professional skepticism recognising circumstances may cause FS to be **materially misstated**",
                ]
            },
        ),
        ChartPage(
            kind="cascade",
            title="Professional Skepticism — Being Alert To",
            data={
                "main": "Professional skepticism includes being alert to, for example:",
                "subs": [
                    "**Audit evidence** that contradicts other audit evidence obtained",
                    "Information that brings into question the **reliability** of documents and responses to inquiries",
                    "Conditions that may indicate possible **fraud**",
                    "Circumstances that suggest need for audit procedures **in addition** to those required by the SAs",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Why Maintain Professional Skepticism Throughout",
            data={
                "main": "Necessary to reduce the risks of:",
                "subs": [
                    "Overlooking **unusual** circumstances",
                    "**Over generalising** when drawing conclusions from audit observations",
                    "Using **inappropriate assumptions** in determining **NTE** of audit procedures and evaluating results",
                ],
                "note": "Belief that management & **TCWG** are honest does **not** relieve auditor of need to maintain professional skepticism. May accept records as genuine unless reason to believe contrary — but must consider reliability of information used as evidence",
            },
        ),
        # --- SA 210 ---
        ChartPage(
            kind="cascade",
            title="SA 210 — Agreeing the Terms of Audit Engagements",
            data={
                "main": "Auditor’s responsibilities in agreeing terms with management and, where appropriate, **TCWG**",
                "subs": [
                    "Includes establishing that certain **preconditions for an audit** (responsibility of management / TCWG) are present",
                    "Objective: accept or continue engagement **only** when basis upon which it is to be performed has been agreed",
                    "(A) Establishing whether the **preconditions** for an audit are present",
                    "(B) Confirming there is a **common understanding** between auditor and management / TCWG of the terms of the audit engagement",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Preconditions for an Audit — SA 210",
            data={
                "main": "Preconditions for an audit",
                "left_title": "FRF",
                "right_title": "Premise",
                "left": [
                    "Use by management of an **acceptable financial reporting framework** in the preparation of the FS",
                ],
                "right": [
                    "Agreement of management and, where appropriate, **TCWG** to the premise on which an audit is conducted",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Establishing Whether Preconditions Are Present",
            data={
                "main": "Auditor shall:",
                "subs": [
                    "(a) Determine whether the **FRF** is acceptable",
                    "(b) Obtain agreement of management that it acknowledges and understands its responsibility:",
                    "(i) For preparation of FS in accordance with applicable **FRF** (incl. fair representation where relevant)",
                    "(ii) For such **IC** as management considers necessary so FS are free from **material misstatement** (fraud or error)",
                    "(iii) To provide auditor with: access to all relevant information; additional information requested; **unrestricted access** to persons within the entity",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Agreement on Audit Engagement Terms",
            data={
                "main": "Agreed terms shall be recorded in an **audit engagement letter** or other suitable written agreement",
                "subs": [
                    "Except where law requires audit (e.g. companies), audit is a matter of **contract** between auditor and client",
                    "Engagement letter sent by auditor to client — reduces possibility of **misunderstanding**",
                    "(a) Objective and **scope** of the audit of the FS",
                    "(b) Responsibilities of the **auditor**",
                    "(c) Responsibilities of **management**",
                    "(d) Identification of applicable **FRF**",
                    "(e) Reference to expected form & content of reports + statement that report may differ from expected form/content",
                ],
                "note": "If law/regulation prescribes terms in sufficient detail — need not record them in writing, except that such law applies and management acknowledges responsibilities",
            },
        ),
        ChartPage(
            kind="cascade",
            title="If Preconditions Are NOT Present",
            data={
                "main": "Discuss with management. Unless required by law/regulation — shall **not** accept proposed engagement if:",
                "subs": [
                    "(a) Auditor determined that the **FRF** to be applied is **unacceptable**, **or**",
                    "(b) Agreement of management **not** obtained on matters relating to understanding of management’s responsibility (preparation of FS, IC, access to information, unrestricted access to persons)",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Limitation on Scope Prior to Engagement Acceptance",
            data={
                "main": "If management / **TCWG** impose a limitation on scope such that auditor believes limitation will result in **disclaimer of opinion**",
                "subs": [
                    "Auditor shall **not** accept such a limited engagement as an audit engagement",
                    "Unless required by law or regulation to do so",
                ],
            },
        ),
        ChartPage(
            kind="bilateral",
            title="Change in Terms of Audit Engagement",
            data={
                "main": "Shall **not** agree to a change where there is **no reasonable justification**",
                "left_title": "Reasonable",
                "right_title": "Not reasonable",
                "left": [
                    "Change in circumstances affecting need for the service",
                    "Misunderstanding as to nature of an audit as originally requested",
                ],
                "right": [
                    "Change relates to information that is incorrect, incomplete or otherwise unsatisfactory",
                    "E.g. unable to obtain **SAAE** regarding receivables → entity asks change to **review** to avoid qualified opinion / disclaimer",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Change to Lower Level of Assurance / Recourse",
            data={
                "points": [
                    {
                        "label": "→",
                        "text": "Before agreeing change to review/related service — assess legal or contractual implications; work to date may be relevant but report must suit **revised** engagement",
                    },
                    {
                        "label": "→",
                        "text": "Report on related service would **not** include reference to original audit engagement or procedures performed (except agreed-upon procedures)",
                    },
                    {
                        "label": "→",
                        "text": "If terms changed — agree and record **new terms** in engagement letter / written agreement",
                    },
                    {
                        "label": "→",
                        "text": "If unable to agree to change and not permitted to continue original engagement: **withdraw** (where possible) and determine obligation to report to **TCWG** / owners / regulators",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="Terms of Engagement in Recurring Audits",
            data={
                "main": "Auditor shall assess whether circumstances require revision of terms and whether there is need to remind entity of existing terms",
                "subs": [
                    "May decide **not** to send a new engagement letter each period",
                    "However, factors may make it appropriate to revise terms or remind entity of existing terms",
                    "E.g. indication entity misunderstands objective/scope; revised/special terms; change in senior management; significant change in ownership/nature/size of entity; change in legal/regulatory requirements; change in **FRF**; change in other reporting requirements",
                ],
            },
        ),
        # --- SQC 1 & SA 220 ---
        ChartPage(
            kind="cascade",
            title="Audit Quality — SQC 1 Overview",
            data={
                "main": 'SQC 1 — “Quality Control for Firms that Perform Audits and Reviews of Historical Financial Information, and Other Assurance and Related Services Engagements”',
                "subs": [
                    "Firm should establish a system of quality control to provide **reasonable assurance** that: firm & personnel comply with professional standards and regulatory/legal requirements; and reports issued are appropriate",
                    "Applies to **all** firms — nature & extent of policies depend on size, operating characteristics, whether network firm",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="SQC 1 — Elements of System of Quality Control",
            data={
                "main": "Firm’s system of quality control — policies & procedures addressing each element",
                "common": "Documented and communicated to firm’s personnel",
                "spokes": [
                    "(A) **Leadership** responsibilities for quality within the firm",
                    "(B) **Ethical** requirements",
                    "(C) Acceptance & continuance of client relationships and specific engagements",
                    "(D) **Human resources**",
                    "(E) Engagement **performance**",
                    "(F) **Monitoring**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SQC 1 (A) Leadership Responsibilities",
            data={
                "main": "Promote internal culture based on recognition that **quality is essential**",
                "subs": [
                    "Firm’s CEO / managing partners assume **ultimate responsibility** for firm’s system of quality control",
                    "Example set by firm’s leadership encourages culture recognising high quality audit work",
                    "Persons assigned operational responsibility should have sufficient & appropriate experience, ability and necessary **authority**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SQC 1 (B) Ethical Requirements",
            data={
                "main": "Reasonable assurance that firm & personnel comply with Code of Ethics (ICAI)",
                "subs": [
                    "Fundamental principles: integrity, objectivity, professional competence & due care, confidentiality, professional behaviour",
                    "Observance of **Independence** in all engagements is basic requirement",
                    "Policies enable firm to: communicate independence requirements; identify & evaluate threats; eliminate / reduce by safeguards / withdraw",
                    "At least **annually** — written confirmation of compliance with independence policies from all firm personnel required to be independent",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SQC 1 (C) Acceptance & Continuance",
            data={
                "main": "Before accepting — acquire vital information about the client",
                "subs": [
                    "**Integrity** of client",
                    "**Competence** (capabilities, time and resources) to perform engagement",
                    "Compliance with **ethical** requirements",
                    "Where issues identified and firm still accepts/continues — **document** how issues were resolved",
                    "Conflict of interest between firm and client should be properly resolved before accepting",
                ],
            },
        ),
        ChartPage(
            kind="points",
            title="Integrity of Client — Matters Considered",
            data={
                "points": [
                    {
                        "label": "•",
                        "text": "Identity & business reputation of principal owners, key management, related parties and **TCWG**",
                    },
                    {
                        "label": "•",
                        "text": "Nature of client’s operations, including business practices",
                    },
                    {
                        "label": "•",
                        "text": "Attitude towards aggressive interpretation of accounting standards and the **IC** environment",
                    },
                    {
                        "label": "•",
                        "text": "Whether client aggressively concerned with maintaining firm’s fees as low as possible",
                    },
                    {
                        "label": "•",
                        "text": "Indications of inappropriate limitation in scope of work",
                    },
                    {
                        "label": "•",
                        "text": "Indications client might be involved in money laundering or other criminal activities",
                    },
                    {
                        "label": "•",
                        "text": "Reasons for proposed appointment of firm and non-reappointment of previous firm",
                    },
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SQC 1 (D) Human Resources",
            data={
                "main": "Sufficient personnel with capabilities, competence & commitment to ethical principles",
                "subs": [
                    "Perform engagements in accordance with professional standards and regulatory/legal requirements",
                    "Enable firm / engagement partners to issue reports that are **appropriate** in the circumstances",
                    "Address recruitment, compensation, training, career development, performance evaluation etc.",
                    "Emphasis on **continuing professional development** of firm’s personnel",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SQC 1 (E) Engagement Performance",
            data={
                "main": "Consistency in quality of engagement performance",
                "subs": [
                    "Briefing of engagement teams; processes for complying with engagement standards; supervision & training; reviewing performance; appropriate documentation",
                    "**Consultation** on difficult or contentious matters — within or outside firm",
                    "Significant judgements reviewed by **engagement quality control reviewer** before report issued (mandatory for audits of **listed** entities)",
                    "Report issued only after resolution of differences of opinion",
                    "Assembly of final engagement files — ordinarily not more than **60 days** after date of auditor’s report (audits)",
                    "Retention of audit engagement documentation — ordinarily no shorter than **seven years**",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SQC 1 (F) Monitoring",
            data={
                "main": "Policies & procedures relating to system of quality control are relevant, adequate, operating effectively and complied with",
                "subs": [
                    "Ongoing consideration and evaluation of firm’s system of quality control",
                    "Periodic **inspection** of a selection of completed engagements",
                ],
            },
        ),
        ChartPage(
            kind="cascade",
            title="SA 220 — Quality Control for an Audit of FS",
            data={
                "main": "Premised on firm being subject to **SQC 1**. Engagement partner responsible for QC procedures of a particular audit engagement",
                "subs": [
                    "Objective: implement QC procedures at engagement level providing **reasonable assurance** that:",
                    "(a) Audit complies with professional standards and regulatory/legal requirements; **and**",
                    "(b) Auditor’s report issued is **appropriate** in the circumstances",
                ],
            },
        ),
        ChartPage(
            kind="hub",
            title="SA 220 — Responsibilities of Engagement Partner",
            data={
                "main": "SA 220 modelled on lines of SQC 1",
                "common": "Engagement partner responsibilities",
                "spokes": [
                    "(A) Leadership responsibilities for quality on audits",
                    "(B) Relevant ethical requirements",
                    "(C) Acceptance & continuance of client relationships and audit engagements",
                    "(D) Assignment of engagement teams",
                    "(E) Engagement performance",
                    "(F) Monitoring",
                ],
            },
        ),
        ChartPage(
            kind="split",
            title="SA 220 — Key Engagement Partner Duties",
            data={
                "columns": [
                    {
                        "heading": "Leadership / Ethics / Teams",
                        "items": [
                            "Take responsibility for overall **quality** on each audit engagement",
                            "Emphasise complying with standards, firm QC policies, appropriate reports, raising concerns without fear",
                            "Identify threats to independence; report to firm for appropriate action / withdraw",
                            "Ensure team (and experts) collectively have appropriate competence & capabilities",
                        ],
                    },
                    {
                        "heading": "Performance / Monitoring / Docs",
                        "items": [
                            "Direction, supervision & performance of audit; report appropriate",
                            "Review of audit documentation; obtain **SAAE**",
                            "Appropriate consultation; EQCR for listed / required engagements — do **not** date report until EQCR complete",
                            "Consider results of firm’s monitoring process",
                            "Document ethics issues, independence conclusions, acceptance/continuance, consultations",
                        ],
                    },
                ]
            },
        ),
    ]

"""Scene-by-scene script for the HCM Intelligence proposal video.

Each scene: type, chapter, layout fields, and `say` (narration).
Facts trace to reports/HCM Intelligence blueprint validation.md (baseline 31 Dec 2026).
"""

S = []
def add(**k): S.append(k)

# ---------------------------------------------------------------- OPENING
add(type="cover", chapter="Opening",
    title="HCM Intelligence",
    subtitle="One platform for people, work, payroll and workforce intelligence",
    meta="Product proposal  |  Baseline 31 December 2026  |  India first, built for global",
    say="Welcome. This is the end to end proposal for HCM Intelligence, a global human capital management and workforce operations platform that launches first in India. In the next few minutes we will cover the problem we are solving, the complete product, every capability domain in detail, how we compare with the market, how we will build it, and what we need from each team.")

add(type="agenda", chapter="Opening", title="What this proposal covers",
    items=["The problem and the market", "Vision, principles and the universal workforce model",
           "Feature tour: all 24 product domains", "Workforce intelligence and governed AI",
           "Global localisation and the India country pack", "Industries, workspaces and integrations",
           "Architecture, security and compliance", "Competitive comparison", "Editions, pricing and onboarding",
           "Roadmap, risks and next steps"],
    say="Here is the route, in ten chapters. We start with the problem and the market. Then the vision and the data foundation. Then a full tour of all twenty four product domains. After that, intelligence and AI, global localisation with the India country pack, industries and integrations, architecture and security, a detailed competitive comparison, commercial model, and finally the roadmap, risks and what we ask of you.")

add(type="chapter", chapter="The problem", num="01", title="The problem and the market",
    sub="Why organisations still struggle to run their workforce",
    say="Chapter one. The problem and the market.")

add(type="cards", chapter="The problem", kicker="The problem", title="HR runs on disconnected systems and spreadsheets",
    cols=2, cards=[
        ["Fragmented stack", "Attendance, leave, payroll, recruitment and finance live in separate tools. Data is re-keyed, reconciled by hand and rarely trusted."],
        ["Rigid small-business tools", "Easy to start, but hard to configure. Review themes include manual leave corrections and limited policy flexibility."],
        ["Slow enterprise suites", "Powerful but heavy. G2's 2026 analysis reports an average 6.1 month go-live for its reviewed Workday population."],
        ["Constant regulatory change", "India's four Labour Codes took effect on 21 November 2025, with Central and state rules still arriving month by month."],
    ],
    say="Most organisations still run HR on disconnected systems. Attendance, leave, payroll, recruitment and finance sit in separate tools, so data is re-keyed and reconciled by hand. Small business tools are easy to start but rigid to configure. Enterprise suites are powerful but heavy: G2 reports an average go-live of about six months for the Workday implementations it reviewed. And regulation keeps moving. India's four Labour Codes took effect in November 2025, and the rules are still arriving state by state.")

add(type="stats", chapter="The problem", kicker="Market reality", title="Big incumbents, a smaller India market, and AI everywhere",
    stats=[["$9.55B", "Workday FY2026 revenue", "SEC 10-K"],
           ["$21.9B", "ADP FY2026 revenue", "SEC filing"],
           ["~$1B", "India HR software market estimate, 2024-25", "IMARC, Grand View"],
           ["~$94M", "Darwinbox, Keka and greytHR combined FY25 revenue", "Inc42 filings"]],
    say="The market reality is sobering. Workday reported nine point five billion dollars of revenue in fiscal 2026, and ADP almost twenty two billion. Both already ship AI agents across HR and payroll. In India, analysts size HR software at roughly one billion dollars, yet the three best known Indian vendors earned only about ninety four million dollars combined in fiscal 2025. The conclusion is simple: we will not win by counting features, and AI alone is no longer a differentiator.")

add(type="quote", chapter="The problem", kicker="Our answer",
    statement="A better-connected, more configurable, more accessible platform, with operational intelligence grounded in verified data.",
    sub="Launch focus: India's frontline-heavy, multi-state mid-market, 200 to 5,000 employees, in manufacturing, logistics, retail and facilities.",
    say="Our answer is not more features. It is a better connected, more configurable and more accessible platform, with intelligence grounded in verified data. The research points to a sharp launch segment: Indian mid-market employers of roughly two hundred to five thousand people, with frontline workers, multiple states, shifts and contract labour. These employers are poorly served by rigid small business tools and by slow enterprise suites.")

# ---------------------------------------------------------------- VISION
add(type="chapter", chapter="Vision", num="02", title="Vision, pillars and principles",
    sub="One product, one data foundation, every organisation size",
    say="Chapter two. Vision, pillars and principles.")

add(type="cards", chapter="Vision", kicker="Six pillars", title="The product is organised into six pillars",
    cols=3, cards=[
        ["People Foundation", "One authoritative, effective-dated record for every person and work relationship."],
        ["HR Operations", "The complete employee lifecycle, from offer to exit, with documents and service desk."],
        ["Talent Intelligence", "Recruitment, skills, performance, learning and succession on one profile."],
        ["Workforce Operations", "Attendance, shifts, scheduling, contract labour and labour cost control."],
        ["Enterprise Automation", "Workflows, approvals, integrations and employee services without code."],
        ["Workforce Intelligence", "Governed analytics, forecasting and AI that explain and recommend."],
    ],
    say="The product is organised into six pillars. People Foundation is one authoritative record for every person. HR Operations covers the full lifecycle. Talent Intelligence brings recruitment, skills, performance and learning together. Workforce Operations runs attendance, shifts and labour. Enterprise Automation provides workflows, approvals and integrations. And Workforce Intelligence turns all of it into governed analytics and AI.")

add(type="cards", chapter="Vision", kicker="Product principles", title="Five principles every team builds to",
    cols=1, cards=[
        ["1. One product, multiple editions", "No customer forks. Every edition runs the same code."],
        ["2. One workforce data foundation", "Every module reads and writes the same people model."],
        ["3. Modular capabilities, independent entitlements", "Customers buy what they need and switch on more later."],
        ["4. Localised business and compliance rules", "Country and state rules are versioned data, never hardcoded."],
        ["5. Consistent experience at every size", "A five-person startup and a 100,000-person enterprise use the same product."],
    ],
    say="Five principles guide every decision. One product with multiple editions, never a customer fork. One workforce data foundation shared by every module. Modular capabilities with independent entitlements, so customers start small and expand. Localised business and compliance rules, held as versioned data rather than code. And a consistent experience at every organisation size.")

add(type="model", chapter="Vision", kicker="The universal workforce model", title="People, work and organisation are modelled separately",
    say="The most important engineering investment is the universal workforce model. A traditional HR system revolves around one employee table. We separate the concepts. A Person is the actual individual. A Worker is that person participating in a workforce, as an employee, contractor, intern, temporary worker or consultant. Employment is the legal relationship with a legal entity. A Position is a seat that can be filled or vacant. An Assignment places a worker into a position or project, and several can run at once. Payroll relationship, compensation, work location, cost centre and reporting lines are all separate and all effective dated.")

add(type="flow", chapter="Vision", kicker="Why it matters", title="A career across countries, with nothing overwritten",
    steps=["Joins Indian subsidiary", "Promoted within India", "Transferred to Singapore entity", "Becomes regional manager", "New payroll jurisdiction"],
    note="Every change is effective-dated and bitemporal: we record when it is true and when we learned it. History is never overwritten, so retro pay and audits always reproduce.",
    say="Here is why it matters. A person joins our customer's Indian subsidiary, is promoted, transfers to the Singapore entity, becomes a regional manager and moves to a new payroll jurisdiction. Every step is a new effective dated record. We also store when each change was entered, which makes the model bitemporal. Nothing is overwritten, so a retro payroll calculation or an audit can always reproduce exactly what was known at the time.")

# ---------------------------------------------------------------- FEATURE TOUR
add(type="chapter", chapter="Feature tour", num="03", title="Feature tour: all 24 product domains",
    sub="Five domain groups, supported by shared platform services",
    say="Chapter three. A complete tour of all twenty four product domains, in five groups, supported by shared platform services.")

F = lambda **k: add(type="feature", chapter="Feature tour", **k)

F(code="D01", group="Platform and organisation", title="Tenant Management",
  tagline="Register, provision and isolate every customer safely",
  caps=[["Self-service registration", "Sign-up, organisation verification and plan selection in minutes."],
        ["Automated provisioning", "Tenant, region, default roles and policies created by the control plane."],
        ["Isolation tiers", "Shared by default, isolated or dedicated for large and regulated customers."],
        ["Data residency", "Region is a tenant attribute; data, backups and logs stay in it."],
        ["Lifecycle", "Trial, active, suspended, exit and verified data deletion."],
        ["Sandboxes", "Copy configuration to a test tenant before changes go live."]],
  why="The same code serves a five-person startup and a regulated bank; only configuration differs.",
  edition="All editions", release="R1",
  say="Domain one, Tenant Management. Customers register themselves, verify their organisation and pick a plan. The control plane provisions the tenant, its region, default roles and policies automatically. Tenants run in shared infrastructure by default, or in isolated and dedicated tiers for large and regulated customers. Region is a tenant attribute, so data, backups and logs stay where they must. Sandboxes let customers test configuration before it goes live.")

F(code="D02", group="Platform and organisation", title="Organisation Management",
  tagline="Model any structure, from one office to a global group",
  caps=[["Legal entities", "Multiple companies, registrations and statutory identifiers per country."],
        ["Business units and departments", "Hierarchies with effective-dated changes and reorganisation planning."],
        ["Locations", "Offices, plants, stores, sites and approved remote locations, with state mapping."],
        ["Cost centres", "Finance mapping for payroll accounting and budgets."],
        ["Reporting lines", "Solid and dotted lines, matrix and project structures."],
        ["Org charts", "Live, as-of-date and what-if views."]],
  why="Payroll, compliance and analytics all depend on knowing exactly which entity, state and cost centre a worker belonged to on a given date.",
  edition="All editions", release="R1",
  say="Domain two, Organisation Management. It models legal entities with their statutory identifiers, business units, departments, locations such as plants, stores and remote sites, cost centres and reporting lines, including dotted line and matrix structures. Every change is effective dated, so the org chart can be viewed as of any date, or as a what-if plan before a reorganisation.")

F(code="D03", group="Platform and organisation", title="Identity and Access",
  tagline="The right people see exactly the right data",
  caps=[["Authentication", "Password, MFA, OTP for frontline workers, and SSO with OIDC and SAML."],
        ["Role-based access", "Employee, manager, HR, payroll, finance, auditor and admin roles."],
        ["Attribute rules", "Access scoped by entity, location, department or employee group."],
        ["Field-level security", "Salary, bank, ID and health fields masked unless permitted."],
        ["Delegation", "Time-bound proxies for approvers on leave."],
        ["Provisioning", "SCIM sync with Entra ID, Okta and Google Workspace."]],
  why="HR data is among the most sensitive a company holds. Access is enforced in the API and the database, never only in the screen.",
  edition="All editions; SSO and SCIM from Business", release="R1",
  say="Domain three, Identity and Access. Users sign in with passwords and multi-factor authentication, one-time passcodes for frontline workers, or single sign-on. Access combines roles with attribute rules, such as a plant HR manager who sees only their plant. Sensitive fields like salary, bank details and government IDs are masked unless permitted. Approvers can delegate for a fixed period, and enterprise customers sync users automatically from Entra ID, Okta or Google.")

F(code="D04", group="Platform and organisation", title="Configuration Studio",
  tagline="Customers shape the product without developers",
  caps=[["Custom fields", "Typed, validated fields on any entity, governed by a metadata registry."],
        ["Forms and layouts", "Drag-and-drop forms per role, entity and country."],
        ["Policy engine", "Leave, attendance, overtime and expense policies as rules."],
        ["Formula builder", "Safe, sandboxed formulas for pay components and eligibility."],
        ["Templates", "Letters, emails and documents with merge fields."],
        ["Versioning", "Every configuration change is versioned, previewed and auditable."]],
  why="Configuration replaces custom code. Two customers who want different behaviour get one configurable capability, not two forks.",
  edition="Core in all editions; advanced from Professional", release="R1",
  say="Domain four, the Configuration Studio. Administrators add typed custom fields, design forms and layouts per role and country, define leave, attendance, overtime and expense policies as rules, and build pay formulas in a safe sandboxed formula language. Letters and email templates use merge fields. Every configuration change is versioned and can be previewed before it goes live. This is how we serve many customers without forking the code.")

F(code="D05", group="Platform and organisation", title="Subscription and Billing",
  tagline="Start small, expand naturally",
  caps=[["Plans and editions", "Essential to Enterprise, with module add-ons."],
        ["Dynamic entitlements", "Switch modules on or off without changing applications."],
        ["Metering", "Active workers, processed payroll and AI usage measured accurately."],
        ["Invoicing", "GST-compliant invoices, proration, credits and renewals."],
        ["Self-service", "Upgrade, add seats and manage payment methods in-app."],
        ["Usage alerts", "Caps and alerts so AI and usage costs never surprise a customer."]],
  why="Commercial flexibility is product functionality: a 40-person firm and a 3,000-person firm buy different modules on the same platform.",
  edition="All editions", release="R1",
  say="Domain five, Subscription and Billing. Plans and module entitlements are switched on or off without changing applications. We meter active workers, processed payroll and AI usage, generate GST compliant invoices with proration and credits, and let customers upgrade themselves. Usage alerts and caps make sure AI costs never surprise a customer.")

F(code="D06", group="Core HR", title="Core HR",
  tagline="One authoritative record for every worker",
  caps=[["Person and worker profile", "Identity, contacts, family, qualifications, skills and documents."],
        ["Employment records", "Contract type, entity, grade, position and probation."],
        ["Effective-dated history", "Every change kept, with who changed it and when."],
        ["Multiple worker types", "Employees, contractors, interns, temporary and contingent workers."],
        ["Bulk operations", "Imports, mass updates and validations with rollback."],
        ["Data quality", "Duplicate detection, mandatory-document checks and completeness scores."]],
  why="Every other module reads from Core HR. If this record is wrong, payroll, compliance and analytics are wrong.",
  edition="All editions", release="R1",
  say="Domain six, Core HR. This is the authoritative record of every person and worker: identity, contacts, family, qualifications, skills and documents, plus employment details such as contract type, entity, grade and position. Every change is effective dated and attributed. Employees, contractors, interns and temporary workers all live in the same model. Bulk imports and mass updates are validated and can be rolled back, and data quality checks flag duplicates and missing documents.")

F(code="D07", group="Core HR", title="Employee Lifecycle",
  tagline="Joining, moves and exits as guided, auditable processes",
  caps=[["Pre-boarding and joining", "Offer acceptance, document collection, appointment letter and day-one tasks."],
        ["Probation and confirmation", "Reviews, extensions and confirmation letters."],
        ["Transfers and promotions", "Department, location, entity and grade changes with approvals."],
        ["Salary changes", "Revisions with effective dates and arrears handled by payroll."],
        ["Separation", "Resignation, notice, clearance, exit interview and asset return."],
        ["Full and final settlement", "Two-working-day wage settlement tracked under the Labour Codes."]],
  why="Every lifecycle event emits a business event, such as EMPLOYEE_TRANSFERRED, that updates hierarchy, access, payroll and integrations automatically.",
  edition="All editions", release="R1",
  say="Domain seven, Employee Lifecycle. Joining, probation, confirmation, transfers, promotions, salary changes and separation are guided processes with approvals and tasks. Appointment letters, which the Labour Codes make mandatory, are generated automatically. On exit, clearance, asset return and exit interviews are tracked, and full and final settlement is monitored against the two working day deadline. Each event updates hierarchy, access, payroll and connected systems automatically.")

F(code="D08", group="Core HR", title="Employee Experience",
  tagline="Mobile-first self-service for every worker",
  caps=[["Self-service", "Profile, leave, attendance, payslips, tax declarations and letters."],
        ["Mobile app", "Works on low-end phones and slow networks, with regional languages."],
        ["Manager self-service", "Team view, approvals and actions in one inbox."],
        ["Announcements", "Targeted news, policies and acknowledgements."],
        ["Directory and org chart", "Find people, teams and experts."],
        ["Contextual help", "Policy answers and guided tasks where the user is working."]],
  why="Frontline workers judge the whole product by the phone app. If it fails on a factory floor, adoption fails.",
  edition="All editions", release="R1",
  say="Domain eight, Employee Experience. Every worker gets self-service for their profile, leave, attendance, payslips, tax declarations and letters. The mobile app is designed for low cost phones, slow networks and regional languages, because frontline workers judge the whole product by it. Managers get a single inbox for team approvals, and HR can target announcements and track policy acknowledgements.")

F(code="D09", group="Core HR", title="Documents and Contracts",
  tagline="Secure employee files with a full document lifecycle",
  caps=[["Employee file", "Structured folders per worker with access by document type."],
        ["Generation", "Offer, appointment, transfer and experience letters from templates."],
        ["E-signature", "Sign and countersign with audit trail."],
        ["Expiry tracking", "Visas, licences, certifications and contracts with reminders."],
        ["Retention rules", "Keep and delete documents per policy and law."],
        ["Encryption", "Encrypted storage with access logging for restricted documents."]],
  why="Documents are evidence. Inspections, audits and disputes depend on finding the right signed version quickly.",
  edition="All editions", release="R1",
  say="Domain nine, Documents and Contracts. Each worker has a secure, structured file. Letters are generated from templates and signed electronically with an audit trail. Expiry tracking covers visas, licences and certifications. Retention rules keep and delete documents as law and policy require, and restricted documents are encrypted with every access logged.")

F(code="D10", group="Core HR", title="HR Service Management",
  tagline="An employee helpdesk with real service levels",
  caps=[["Case management", "Queries, requests and issues routed to the right HR team."],
        ["Knowledge base", "Policy articles that answer common questions first."],
        ["SLAs and escalation", "Response and resolution targets with automatic escalation."],
        ["Grievances", "Confidential grievance handling with restricted visibility."],
        ["Multichannel", "Portal, mobile, email and chat intake."],
        ["Insights", "Volumes, themes and satisfaction by location and topic."]],
  why="Native service management removes the need for a separate HR ticketing product and links every case to the worker's record.",
  edition="From Professional", release="R2",
  say="Domain ten, HR Service Management. Employees raise queries and requests through the portal, mobile, email or chat. Cases route to the right HR team with service level targets and automatic escalation. A knowledge base answers common questions first. Grievances are handled confidentially with restricted visibility, and dashboards show volumes and themes by location and topic.")

F(code="D11", group="Workforce operations", title="Attendance and Time",
  tagline="Accurate time from every kind of workplace",
  caps=[["Capture methods", "Biometric devices, mobile app, GPS geofence, kiosk and web."],
        ["Field attendance", "Visit check-ins and route tracking for sales and service teams."],
        ["Regularisation", "Missed punches and corrections with approvals and audit."],
        ["Overtime", "Rules per state and policy, at least double rate under the Codes."],
        ["Timesheets", "Project and task time for IT and consulting."],
        ["Anomaly detection", "Buddy-punching and pattern alerts for review."]],
  why="Attendance is the largest input to payroll for frontline employers. Errors here become wage disputes.",
  edition="Basic in Essential; advanced from Starter", release="R1",
  say="Domain eleven, Attendance and Time. Time is captured from biometric devices, the mobile app with GPS geofencing, kiosks and the web. Field sales and service teams check in at visits. Missed punches are regularised with approval and audit. Overtime follows state and company rules, at no less than twice the normal rate under the Labour Codes, and anomaly detection flags suspicious patterns for a human to review.")

F(code="D12", group="Workforce operations", title="Leave and Absence",
  tagline="Every leave policy, accurately accrued",
  caps=[["Policy builder", "Accrual, carry-forward, encashment and eligibility rules."],
        ["Statutory leave", "Earned leave after 180 days worked, per the Labour Codes."],
        ["Holiday calendars", "By state, location and religion-optional holidays."],
        ["Balances", "Real-time balances with full accrual history."],
        ["Requests and approvals", "Mobile requests, team calendar and conflict warnings."],
        ["Encashment", "Leave above carry-forward caps paid correctly through payroll."]],
  why="Manual leave corrections are a top complaint about existing tools. Accrual must be right by construction.",
  edition="All editions", release="R1",
  say="Domain twelve, Leave and Absence. A policy builder handles accrual, carry forward, encashment and eligibility. Statutory rules such as earned leave after one hundred and eighty days worked are built in. Holiday calendars vary by state and location. Balances are real time with full accrual history, and encashment flows correctly into payroll. Manual leave corrections are one of the most common complaints about existing tools, so accuracy here is designed in.")

F(code="D13", group="Workforce operations", title="Shift and Scheduling",
  tagline="Rosters that match demand and the law",
  caps=[["Shift patterns", "Fixed, rotational, split and night shifts."],
        ["Rostering", "Drag-and-drop rosters by plant, store or site."],
        ["Coverage", "Minimum staffing, skills and certification checks per shift."],
        ["Swaps", "Worker-initiated shift swaps with approval."],
        ["Compliance checks", "Rest periods, weekly hours and women's night-shift consent and safeguards."],
        ["Labour cost view", "Planned versus actual hours and cost."]],
  why="For plants, stores and hospitals, the roster is the operation. Linking it to attendance and payroll removes a whole reconciliation step.",
  edition="From Professional", release="R2",
  say="Domain thirteen, Shift and Scheduling. Supervisors build fixed, rotational, split and night shift rosters by plant, store or site. Coverage checks enforce minimum staffing and required skills or certifications. Workers can swap shifts with approval. Compliance checks cover rest periods, weekly hours and the consent and safety conditions for women working night shifts. Planned versus actual labour cost is visible in real time.")

F(code="D14", group="Workforce operations", title="Workforce Planning",
  tagline="Positions, capacity and labour allocation",
  caps=[["Position management", "Approved, filled and vacant positions with budgets."],
        ["Capacity planning", "Demand versus available workforce by unit and skill."],
        ["Scenario modelling", "What-if headcount and cost scenarios."],
        ["Requisition link", "Vacancies flow directly into recruitment."],
        ["Labour allocation", "Workers allocated to lines, projects or territories."],
        ["Succession links", "Critical positions linked to successors."]],
  why="Planning on the same data as operations means the plan and reality are always comparable.",
  edition="From Business", release="R3",
  say="Domain fourteen, Workforce Planning. Positions are managed as approved, filled or vacant seats with budgets attached. Capacity planning compares demand with available workforce by unit and skill, and scenario modelling tests headcount and cost changes before they happen. Vacancies flow straight into recruitment, and critical positions are linked to successors.")

F(code="D15", group="Workforce operations", title="Contract and Contingent Workforce",
  tagline="Contractors and agency workers, fully compliant",
  caps=[["Contractor registry", "Agencies, licences, expiry dates and documents."],
        ["Threshold tracking", "Contract labour count per establishment against the 50-worker threshold."],
        ["Onboarding and exit", "Gate passes, safety induction and deactivation."],
        ["Wage verification", "Evidence that contractors paid correct wages on time."],
        ["Principal-employer compliance", "Registers and returns for contract labour."],
        ["Gig workers", "Optional aggregator levy tracking under the Social Security Code."]],
  why="Contract labour is often the majority of a plant's workforce, and principal employers carry liability for it. Few tools treat it as core.",
  edition="From Professional", release="R2",
  say="Domain fifteen, Contract and Contingent Workforce. This is a core capability for our launch segment. We keep a registry of agencies, licences and expiry dates, track contract labour per establishment against the fifty worker threshold under the occupational safety code, manage gate passes and safety induction, and collect evidence that contractors paid correct wages on time, because the principal employer carries that liability. An optional module tracks the gig and platform worker levy.")

F(code="D16", group="Compensation and finance", title="Payroll",
  tagline="Gross-to-net that is correct, explainable and reproducible",
  caps=[["Rule-driven engine", "Components, slabs and ceilings from versioned country packs."],
        ["India statutory", "PF, ESI, TDS, Professional Tax, LWF, gratuity and bonus."],
        ["Retro and arrears", "Back-dated changes recalculated and paid as differences."],
        ["Exception review", "Pre-payroll validation and variance checks before approval."],
        ["Outputs", "Payslips, bank files, statutory returns and GL postings."],
        ["Parallel runs", "Compare with legacy payroll, employee by employee, before go-live."]],
  why="Every result stores its input snapshot, rule-pack version and engine version, so any run reproduces exactly. Finalised runs are never edited.",
  edition="From Starter (supported) / Professional (full)", release="R2",
  say="Domain sixteen, Payroll. The engine calculates gross to net from versioned rule packs, never from hardcoded rates. India statutory components include provident fund, ESI, income tax deducted at source, professional tax, labour welfare fund, gratuity and bonus. Back dated changes produce arrears automatically. Before approval, validation checks flag exceptions and variances. Outputs include payslips, bank files, statutory returns and general ledger postings. Every run stores its inputs and rule versions so it can be reproduced exactly, and a finalised run is never edited.")

F(code="D17", group="Compensation and finance", title="Compensation and Benefits",
  tagline="Fair, planned and transparent reward",
  caps=[["Salary structures", "Grades, bands and component templates."],
        ["Code-wage check", "Structures tested against the 50% wage rule before rollout."],
        ["Merit cycles", "Budgeted increments with manager worksheets and approvals."],
        ["Bonus and incentives", "Formula and target-based plans, including sales incentives."],
        ["Benefits", "Insurance, allowances and flexible benefit plans."],
        ["Total reward statements", "Clear view of everything an employee receives."]],
  why="The Labour Codes changed what counts as wages. Structures must be designed with PF and gratuity impact visible upfront.",
  edition="From Professional", release="R2",
  say="Domain seventeen, Compensation and Benefits. HR defines grades, bands and salary structures, and every structure is tested against the Labour Code rule that excluded components cannot exceed half of remuneration, so the provident fund and gratuity impact is visible before rollout. Merit cycles run against a budget with manager worksheets. Bonus and incentive plans, benefits and flexible benefit plans are managed in one place, with total reward statements for employees.")

F(code="D18", group="Compensation and finance", title="Expenses and Reimbursements",
  tagline="Claims that are quick to file and hard to abuse",
  caps=[["Mobile claims", "Photograph receipts and submit on the go."],
        ["Policy checks", "Limits by grade, city and category, applied automatically."],
        ["Travel requests", "Pre-approval for trips and advances."],
        ["Approvals", "Multi-level approval with finance review."],
        ["Payout", "Reimbursement through payroll or direct transfer."],
        ["Accounting export", "Postings to Tally, Zoho Books and ERP systems."]],
  why="Field sales teams in FMCG and pharma file claims daily. Policy enforcement at submission saves finance hours every week.",
  edition="From Starter", release="R2",
  say="Domain eighteen, Expenses and Reimbursements. Employees photograph receipts and submit claims from their phone. Policy limits by grade, city and category are applied at submission. Trips and advances can be pre-approved. Claims pass through multi-level approval and finance review, are reimbursed through payroll or direct transfer, and post to accounting systems such as Tally, Zoho Books or an ERP.")

F(code="D19", group="Compensation and finance", title="Manpower Budgeting",
  tagline="Headcount and salary budgets against actuals",
  caps=[["Headcount budget", "Approved headcount by unit, location and position."],
        ["Salary budget", "Planned cost including statutory employer costs."],
        ["Variance tracking", "Budget versus actual, live, by department."],
        ["Approval controls", "Hiring beyond budget needs explicit approval."],
        ["Forecasts", "Year-end projections from current run rates."],
        ["Finance alignment", "Shared view for HR and finance teams."]],
  why="Budget, positions, recruitment and payroll share one data foundation, so variance is calculated, not estimated.",
  edition="From Business", release="R2",
  say="Domain nineteen, Manpower Budgeting. Finance and HR set headcount and salary budgets by unit, location and position, including statutory employer costs. Budget versus actual variance is live, hiring beyond budget needs explicit approval, and year end forecasts project from current run rates. Because budgets, positions, recruitment and payroll share one data foundation, variance is calculated rather than estimated.")

F(code="D20", group="Compensation and finance", title="Payroll and Financial Reconciliation",
  tagline="Payroll that ties out to the books, every month",
  caps=[["GL mapping", "Components mapped to accounts and cost centres."],
        ["Journal postings", "Accruals and payments posted to ERP or accounting."],
        ["Payment reconciliation", "Bank confirmations matched to payroll results."],
        ["Statutory reconciliation", "PF, ESI and TDS payments matched to returns."],
        ["Cost allocation", "Split by project, plant or territory."],
        ["Audit pack", "Month-end evidence for finance and auditors."]],
  why="Finance teams sign off payroll only when it reconciles. Building reconciliation in removes the spreadsheet step entirely.",
  edition="From Business", release="R2",
  say="Domain twenty, Payroll and Financial Reconciliation. Pay components map to general ledger accounts and cost centres, and journals post to the ERP or accounting system. Bank confirmations are matched to payroll results, statutory payments are matched to returns, and costs are allocated by project, plant or territory. A month end audit pack gives finance and auditors the evidence they need.")

F(code="D21", group="Talent management", title="Talent Acquisition",
  tagline="Structured hiring from requisition to offer",
  caps=[["Requisitions", "Linked to approved positions and budgets."],
        ["Job posting", "Careers site and job portal integrations."],
        ["Candidate CRM", "Talent pools, sourcing and re-engagement."],
        ["Structured interviews", "Scorecards, panels and scheduling."],
        ["Assessments", "Integrated tests with consistent evaluation."],
        ["Offers", "Offer approval, letters and seamless handover to onboarding."]],
  why="AI may help screen and schedule, but people make the hiring decision, with notice, logging and bias auditing where the law requires.",
  edition="From Starter", release="R2",
  say="Domain twenty one, Talent Acquisition. Requisitions are tied to approved positions and budgets. Jobs are posted to a careers site and job portals. A candidate relationship module manages talent pools and re-engagement. Interviews use structured scorecards and scheduling, assessments are integrated, and offers flow straight into onboarding. AI can help screen and schedule, but people make the final hiring decision, with notices, logging and bias audits where the law requires them.")

F(code="D22", group="Talent management", title="Performance and Talent",
  tagline="Goals, reviews and succession on one profile",
  caps=[["Goals and OKRs", "Cascaded goals with progress tracking."],
        ["KPIs", "Role and industry KPIs, such as sales or production targets."],
        ["Reviews", "Configurable cycles, self, manager and 360 feedback."],
        ["Calibration", "Distribution views and moderation sessions."],
        ["Development plans", "Linked to learning and skills."],
        ["Succession", "Talent pools and readiness for critical roles."]],
  why="Performance data drives pay, promotion and succession. One profile keeps those decisions consistent and explainable.",
  edition="From Professional", release="R2",
  say="Domain twenty two, Performance and Talent. Goals and objectives cascade through the organisation, alongside role specific KPIs such as sales or production targets. Review cycles are configurable, with self, manager and three sixty feedback, followed by calibration. Development plans link to learning, and succession planning identifies ready successors for critical roles.")

F(code="D23", group="Talent management", title="Learning and Skills",
  tagline="Build and certify the skills the business needs",
  caps=[["Course catalogue", "Internal and external courses, paths and assignments."],
        ["Compliance training", "Mandatory and safety training with completion tracking."],
        ["Certifications", "Expiry tracking linked to shifts and assignments."],
        ["Skills inventory", "Skills profiles from roles, training and projects."],
        ["Recommendations", "Suggested learning based on goals and gaps."],
        ["External LMS", "Integration with existing learning platforms."]],
  why="In manufacturing and healthcare, an expired certification means a worker cannot be rostered. Skills data must reach scheduling.",
  edition="From Professional", release="R3",
  say="Domain twenty three, Learning and Skills. A course catalogue supports learning paths and assignments, mandatory and safety training is tracked to completion, and certifications are tracked to expiry and checked by the rostering engine. A skills inventory builds from roles, training and project work, recommendations suggest learning for gaps, and existing learning platforms integrate rather than being replaced.")

F(code="D24", group="Talent management", title="Engagement and Culture",
  tagline="Listen, recognise and act",
  caps=[["Surveys", "Pulse and engagement surveys with anonymity thresholds."],
        ["Recognition", "Peer and manager recognition with optional rewards."],
        ["Feedback", "Continuous feedback and one-to-one notes."],
        ["Communication", "Targeted campaigns and acknowledgements."],
        ["Action planning", "Manager action plans from survey results."],
        ["Insights", "Engagement trends by team, without exposing individuals."]],
  why="Engagement data is sensitive. Small-group suppression and consent rules protect individuals while still showing trends.",
  edition="From Professional", release="R3",
  say="Domain twenty four, Engagement and Culture. Pulse and engagement surveys enforce anonymity thresholds. Peers and managers can recognise each other, feedback and one-to-one notes are continuous, and managers turn survey results into action plans. Trends are shown by team without exposing individuals.")

add(type="cards", chapter="Feature tour", kicker="Shared platform services", title="Twelve services every domain uses",
    cols=4, cards=[["Workflow engine", "Approvals, tasks and durable processes"], ["Notifications", "Email, SMS, push and chat"],
                   ["Integration Hub", "Connectors, APIs and webhooks"], ["Audit platform", "Immutable who-did-what-when"],
                   ["Reporting engine", "Governed reports and exports"], ["Analytics platform", "Metrics, snapshots, dashboards"],
                   ["AI orchestration", "Grounded, permissioned AI"], ["Search", "Global, permission-aware search"],
                   ["Document storage", "Encrypted object storage"], ["Data governance", "Classification, retention, deletion"],
                   ["Compliance config", "Versioned country and state rules"], ["Developer APIs", "Public API and sandbox"]],
    say="Underneath the twenty four domains are twelve shared services that are never optional: the workflow engine, notifications, the integration hub, audit, reporting, analytics, AI orchestration, search, document storage, data governance, compliance configuration and developer APIs. Building them once is what makes the product feel like one product.")

# ---------------------------------------------------------------- INTELLIGENCE
add(type="chapter", chapter="Intelligence", num="04", title="Workforce intelligence and governed AI",
    sub="AI grounded in verified data, permissions and approvals",
    say="Chapter four. Workforce intelligence and governed AI.")

add(type="flow", chapter="Intelligence", kicker="AI execution pipeline", title="Every AI request follows the same controlled path",
    steps=["Authenticate", "Validate tenant", "Check permissions", "Classify intent", "Fetch permitted context",
           "Select tool or agent", "Validate policy", "Human approval", "Controlled action", "Audit and verified result"],
    note="The AI sees only what the user may see, acts only through the same APIs and approvals as people, and every action is recorded in the AI decision ledger.",
    say="Every AI request follows the same controlled path. We authenticate the user, validate the tenant and check permissions. We classify the intent and fetch only the context that user is allowed to see. We select a tool or agent, validate the action against policy, and require human approval for anything sensitive. The action then runs through the same APIs as a person would use, and the result is audited and returned with references to the underlying data.")

add(type="cards", chapter="Intelligence", kicker="Intelligence products", title="Ten copilots and intelligence services",
    cols=5, cards=[["HR Copilot", "Employee and HR answers from policy and records"], ["Recruitment", "Job descriptions, screening support, scheduling"],
                   ["Payroll", "Pre-payroll anomaly and variance checks"], ["Workforce", "Capacity and cost analysis"],
                   ["Attendance", "Anomaly and pattern detection"], ["Policy", "Retrieval with citations"],
                   ["Performance", "KPI and review summaries"], ["Learning", "Skills and development suggestions"],
                   ["Manager Copilot", "Team insights and actions"], ["Executive Copilot", "Organisation-wide decision support"]],
    say="Ten intelligence products sit on this pipeline. An HR copilot answers employee and HR questions from policy and records. Recruitment intelligence drafts job descriptions and supports screening and scheduling. Payroll intelligence checks for anomalies before every run. Workforce and attendance intelligence analyse capacity, cost and unusual patterns. Policy intelligence answers with citations. And manager and executive copilots bring team and organisation level insight with suggested actions.")

add(type="flow", chapter="Intelligence", kicker="Example", title="CHRO asks: which departments exceed their manpower budget?",
    steps=["Retrieve approved budgets", "Retrieve positions and workers", "Retrieve current costs", "Apply governed metric definitions",
           "Calculate variance", "Explain the calculation", "Offer a review workflow"],
    note="The answer cites the actual records and metric definitions. Nothing is invented, and the follow-up action goes through normal approvals.",
    say="Here is an example. The CHRO asks which departments are exceeding their manpower budgets. The system retrieves the approved budgets, the actual positions and workers, and current compensation costs. It applies the governed metric definitions, calculates the variances, shows the financial impact, explains exactly how it calculated them, and offers to start a review workflow. Every number links back to a record.")

add(type="cards", chapter="Intelligence", kicker="AI governance", title="What AI may and may not do",
    cols=2, cards=[["AI may", "Analyse, explain, summarise, recommend, draft, and initiate approved workflows under the user's own permissions."],
                   ["AI may not", "Decide payroll amounts, statutory compliance, termination or final hiring. Authorised people and business rules stay in control."],
                   ["AI decision ledger", "Inputs, model and prompt version, output, reviewer and notice sent, kept at least four years for US and EU AI rules."],
                   ["Jurisdiction controls", "Workplace emotion recognition blocked for EU tenants; AI disclosure, opt-outs and bias audits where required."]],
    say="Governance is explicit. AI may analyse, explain, recommend, draft and start approved workflows, always under the user's own permissions. AI may not decide payroll amounts, statutory compliance, termination or final hiring. Every AI decision is recorded in a ledger with its inputs, model version, reviewer and any notice sent, kept for at least four years, which covers the new US state rules from January 2027 and the EU AI Act. Emotion recognition at work is blocked for EU tenants, as that law already requires.")

# ---------------------------------------------------------------- GLOBAL
add(type="chapter", chapter="Global", num="05", title="Global localisation and the India country pack",
    sub="A universal engine with versioned country and state rules",
    say="Chapter five. Global localisation and the India country pack.")

add(type="layers", chapter="Global", kicker="Country pack architecture", title="Universal engine, localised by versioned packs",
    layers=[["Global HCM platform", "Core HR, workflows, analytics, AI: identical everywhere"],
            ["Universal HR and payroll engine", "Rules as code, statutory parameters as dated data"],
            ["Country pack", "Employment rules, payroll and statutory rules, leave, time, documents, reports, privacy, change log"],
            ["State and local layer", "Professional Tax, Labour Welfare Fund, minimum wages, holidays, state Labour Code rules"]],
    say="Localisation is layered. The global platform and universal engine are identical in every country. A country pack adds that country's employment classifications, payroll and statutory rules, leave and working time rules, required documents, statutory reports, privacy requirements and a change log. Below that, a state and local layer handles things like professional tax and minimum wages. Rules are code, and statutory values such as rates and ceilings are dated data with an official reference.")

add(type="cards", chapter="Global", kicker="India country pack", title="Built for the Labour Codes, not legacy templates",
    cols=3, cards=[["Appropriate government resolver", "Decides per establishment whether Central or state rules apply."],
                   ["Code-wage engine", "Monthly 50% test with configurable component classification."],
                   ["Social security", "PF, EPS, EDLI, ESI with date-effective ceilings and part-month splits."],
                   ["Dual income-tax Acts", "Income-tax Act 2025 forms (130, 138, 124) alongside the old Act where it still applies."],
                   ["State tables", "PT, LWF, minimum wages, holidays and state rule status as data."],
                   ["Registers and returns", "Electronic registers (Forms I, IV, V, IX) and statutory returns generated natively."]],
    say="India is our first complete country pack, built for the Labour Codes rather than legacy templates. First it resolves, for each establishment, whether the Central or a state government's rules apply. A Code wage engine runs the monthly fifty percent test with configurable component classification. Social security handles provident fund, pension and ESI with date effective ceilings. Tax supports the new Income-tax Act 2025 and its new form numbers alongside the old Act where it still applies. State tables hold professional tax, welfare fund and minimum wages, and statutory registers and returns are generated natively.")

add(type="timeline", chapter="Global", kicker="India regulatory change, 2025 to 2027", title="Why the rules engine must be versioned",
    items=[["21 Nov 2025", "Four Labour Codes commence; single wage definition", "In force"],
           ["1 Apr 2026", "Income-tax Act 2025; new section and form numbers", "In force"],
           ["8 May 2026", "Final Central Rules under all four Codes", "In force"],
           ["17 Sep 2026", "EPF wage ceiling Rs 15,000 to Rs 25,000, split month", "In force"],
           ["Monthly", "State rules notified one by one; trackers disagree", "Rolling"],
           ["13 May 2027", "DPDP Rules core obligations apply", "Upcoming"]],
    note="Figures rest largely on law-firm summaries and will be verified against the Gazette before entering any rule pack.",
    say="This timeline shows why the engine must be versioned. The Labour Codes commenced in November 2025. A new Income-tax Act took effect in April 2026 with new form numbers. Final Central Rules arrived in May 2026. In September 2026 the provident fund wage ceiling rose from fifteen thousand to twenty five thousand rupees part way through the month, so September pay had to be split. State rules keep arriving monthly. That September split month becomes one of our payroll engine's acceptance tests. Every figure will be verified against the official Gazette before it enters a rule pack.")

add(type="cards", chapter="Global", kicker="Payroll operating models", title="Three ways to deliver payroll in any country",
    cols=3, cards=[["A. Native payroll", "We build, run and file. Kept to two to four countries in the first years, starting with India."],
                   ["B. Partner payroll", "Certified local providers calculate; we integrate inputs, results and payslips."],
                   ["C. Payroll orchestration", "We consolidate inputs, approvals, results, costs and reconciliation from any external payroll."]],
    say="Outside India, we deliver payroll in three ways. Native payroll, where we calculate and file ourselves, is kept to two to four countries in the first years. Partner payroll uses certified local providers through our connectors. Payroll orchestration consolidates inputs, approvals, results and costs from any external system. This mirrors how the major vendors work: every one of them runs a small native core and reaches most countries through partners.")

add(type="table", chapter="Global", kicker="Country roadmap", title="Expansion order, revised by the research",
    head=["Priority", "Market", "Payroll model", "Why"],
    rows=[["1", "India", "Native", "Launch market and deepest compliance moat"],
          ["2", "UAE and Saudi Arabia", "Native or partner", "Indian vendors' proven second market; simpler payroll in the UAE"],
          ["3", "Singapore", "Partner, then native", "Darwinbox's second-largest region; IRAS validation"],
          ["4", "United Kingdom", "Partner first", "HMRC software recognition required"],
          ["5", "United States", "HR plus partner payroll", "7,000+ tax jurisdictions; licensed tax engines are the norm"],
          ["6+", "Canada, Australia, Germany, France", "Partner first", "Certification gates such as ITSG and ATO registration"]],
    say="The research changed our country order. After India come the UAE and Saudi Arabia, the proven second market for Indian HR vendors, then Singapore, then the United Kingdom. The United States enters with HR and partner payroll rather than a native engine, because it has more than seven thousand tax jurisdictions. Canada, Australia, Germany and France start partner first. We will not advertise payroll in any country until its calculations, filings and support model are validated.")

# ---------------------------------------------------------------- INDUSTRY & EXPERIENCE
add(type="chapter", chapter="Industries", num="06", title="Industries, workspaces and integrations",
    sub="Configured for each industry and role, connected to existing systems",
    say="Chapter six. Industries, role workspaces and integrations.")

add(type="cards", chapter="Industries", kicker="Industry templates", title="Fifteen installable industry templates, one codebase",
    cols=5, cards=[["FMCG", "Sales hierarchy, territories, incentives"], ["Manufacturing", "Plants, shifts, contract labour"],
                   ["Retail", "Store rostering and scheduling"], ["IT and software", "Projects, skills, utilisation"],
                   ["Banking", "Restricted access, audit"], ["Healthcare", "Clinical rosters, credentials"],
                   ["Logistics", "Drivers, warehouse shifts"], ["Construction", "Site workforce, contractors"],
                   ["Hospitality", "Seasonal staffing"], ["Education", "Faculty and academic contracts"],
                   ["Consulting", "Staffing and utilisation"], ["Telecom", "Field service teams"],
                   ["Public sector", "Grades and service history"], ["Agriculture", "Seasonal, distributed work"],
                   ["Media", "Project and freelance work"]],
    say="Industry templates are installable configurations on the same product: fields, rules, workflows, reports and integrations. We plan fifteen, from FMCG, manufacturing and retail to IT, banking, healthcare, logistics, construction, hospitality, education, consulting, telecom, the public sector, agriculture and media. Templates never create a separate codebase.")

add(type="cards", chapter="Industries", kicker="Template examples", title="What a template switches on",
    cols=3, cards=[["FMCG", "Head office and plant HR, sales hierarchy, territory mapping, field attendance, incentive integration, travel and expense, regional reporting, manpower budgets."],
                   ["Manufacturing", "Plant-wise organisation, multiple and rotational shifts, contract labour, overtime, skill certifications, safety training, contractor onboarding and exit."],
                   ["IT and services", "Project allocation, utilisation, skills inventory, internal job marketplace, remote work, learning paths, project-based workforce cost."]],
    say="For example, the FMCG template sets up head office and plant HR, the sales hierarchy and territories, field attendance, incentives, travel and expenses, and manpower budgets. The manufacturing template configures plants, rotational shifts, contract labour, overtime, certifications and safety training. The IT template brings project allocation, utilisation, a skills inventory, an internal job marketplace and project based cost.")

add(type="cards", chapter="Industries", kicker="Role workspaces", title="Eleven workspaces, each showing what that role needs first",
    cols=4, cards=[["Employee", "Profile, leave, attendance, payslips"], ["Manager", "Team, approvals, performance"],
                   ["HR Executive", "Employee operations"], ["Recruiter", "Vacancies and candidates"],
                   ["Payroll Admin", "Runs and exceptions"], ["Finance", "Costs and budgets"],
                   ["Plant HR", "Shifts and workforce"], ["CHRO", "Workforce and talent intelligence"],
                   ["CEO", "Executive workforce KPIs"], ["Auditor", "Controlled audit access"],
                   ["SaaS Administrator", "Tenant and platform operations"]],
    say="Instead of one generic dashboard, each role gets a workspace that shows what it needs first. Employees, managers, HR executives, recruiters, payroll administrators, finance, plant HR, the CHRO, the CEO, auditors and platform administrators each have their own view. Employee experiences are mobile first, HR administration is desktop first, and everything is accessible, multilingual and optimised for low bandwidth.")

add(type="cards", chapter="Industries", kicker="Integration Hub", title="Work alongside existing systems, migrate gradually",
    cols=4, cards=[["ERP", "SAP, Oracle, Microsoft Dynamics"], ["Accounting", "Tally, Zoho Books"],
                   ["Identity", "Entra ID, Okta, Google"], ["Payroll partners", "Local and global providers"],
                   ["Attendance", "Biometric devices, time clocks"], ["Recruitment", "Job portals, assessments"],
                   ["Collaboration", "Microsoft Teams, Slack"], ["Analytics", "Power BI, Tableau"],
                   ["Hub features", "Catalogue, OAuth, webhooks, events, mapping"], ["Reliability", "Retry, replay, dead-letter, monitoring"],
                   ["Developers", "Public API, portal, sandbox"], ["AI tools", "MCP server with approval gates"]],
    say="The Integration Hub is a product, not a set of scripts. It connects to ERPs, accounting systems like Tally and Zoho Books, identity providers, payroll partners, biometric devices, job portals, Teams and Slack, and BI tools. It provides a connector catalogue, OAuth, webhooks, event subscriptions, field mapping, retries, replay and monitoring, plus a developer portal and sandbox. A customer can keep its existing payroll and adopt our other modules first, which lowers the barrier to switching.")

# ---------------------------------------------------------------- ARCHITECTURE
add(type="chapter", chapter="Architecture", num="07", title="Architecture, security and compliance",
    sub="Simple to operate today, ready to scale tomorrow",
    say="Chapter seven. Architecture, security and compliance.")

add(type="layers", chapter="Architecture", kicker="Logical architecture", title="A modular monolith with clear boundaries",
    layers=[["Clients", "Web (React, TypeScript), mobile, partner API"],
            ["Edge and identity", "API gateway, OIDC identity, rate limits"],
            ["Control plane", "Tenants, billing, entitlements, region assignment"],
            ["Business domains", "Core HR, payroll, talent, workforce, finance, service: Python and FastAPI"],
            ["Events and automation", "Transactional outbox, workflows (Temporal), notifications, integrations"],
            ["Data platform", "PostgreSQL, analytics projections, object storage"],
            ["Intelligence platform", "Separate AI service: retrieval, agents, forecasting"]],
    say="Technically, the platform is a modular monolith. Web and mobile clients reach an API gateway and identity layer. A control plane manages tenants, billing, entitlements and regions. The business domains are separate Python packages with enforced boundaries, built on FastAPI. Events flow through a transactional outbox to workflows, notifications and integrations. Data lives in PostgreSQL with analytics projections and object storage, and the AI runs as a separate intelligence service.")

add(type="cards", chapter="Architecture", kicker="Data rules", title="Decisions that are cheap now and expensive later",
    cols=3, cards=[["Bitemporal history", "Valid time plus entry time on assignments, compensation, positions and org membership."],
                   ["Immutable payroll", "Finalised runs never change; corrections are retro or off-cycle runs."],
                   ["Exact money", "Decimal arithmetic everywhere, rounding defined by country packs."],
                   ["Reliable events", "Transactional outbox, idempotent consumers, no lost or duplicated effects."],
                   ["Tenant integrity", "Tenant ID in every key, forced row-level security, fail-closed."],
                   ["Fewer moving parts", "Temporal for durable work and a Postgres outbox; Kafka only when justified."]],
    say="Some decisions are cheap now and very expensive after the first hundred customers, so we make them on day one. History is bitemporal. Finalised payroll is immutable. Money uses exact decimal arithmetic. Events go through a transactional outbox with idempotent consumers. Tenant ID is part of every key, with forced row level security as a backstop. And we keep moving parts few: durable workflows and a database outbox, with streaming platforms added only when measured need justifies them.")

add(type="table", chapter="Architecture", kicker="Deployment models", title="One codebase, five ways to deploy",
    head=["Model", "Target customers", "Isolation"],
    rows=[["Shared SaaS", "Micro, small and mid-sized organisations", "Shared database, row-level isolation"],
          ["Isolated tenant", "Larger organisations", "Dedicated database"],
          ["Dedicated environment", "Large enterprises", "Dedicated application and data"],
          ["Regional deployment", "Data residency needs", "In-region data, backups and logs"],
          ["Private deployment", "Exceptional regulated needs", "Customer-specific environment"]],
    say="The same code runs in five deployment models: shared SaaS for small and mid-sized customers, isolated tenant databases for larger ones, dedicated environments for large enterprises, regional deployments for data residency, and private deployment for exceptional regulated requirements. The tier is configuration, not a different product.")

add(type="cards", chapter="Architecture", kicker="Security and privacy", title="Enterprise-grade by default",
    cols=3, cards=[["Access", "MFA, SSO, RBAC plus ABAC, field-level masking"],
                   ["Protection", "Encryption in transit and at rest, managed secrets"],
                   ["Audit", "Immutable business and security audit trails"],
                   ["Privacy", "Lawful basis per purpose, retention and deletion controls"],
                   ["India readiness", "DPDP processor duties by 13 May 2027; CERT-In 6-hour reporting and in-India logs"],
                   ["Certifications", "ISO 27001 and SOC 2 Type II first, then ISO 27701 and ISO 42001, claimed only after audit"]],
    say="Security is enterprise grade by default: multi-factor authentication, single sign-on, role and attribute based access with field masking, encryption in transit and at rest, and immutable audit trails. Privacy is designed per purpose, with retention and deletion controls. For India we prepare for the data protection rules that apply from May 2027 and for CERT-In's six hour incident reporting and in-country logs. Certifications start with ISO 27001 and SOC 2 Type Two, and are claimed only after independent audit.")

add(type="timeline", chapter="Architecture", kicker="Regulatory calendar", title="Dates the product must be ready for",
    items=[["1 Jan 2027", "Colorado SB 26-189 and California CPPA rules on automated decisions", "US"],
           ["13 May 2027", "India DPDP Rules: notice, security, breach and retention duties", "India"],
           ["2 Dec 2027", "EU AI Act high-risk duties for employment AI", "EU"],
           ["31 Dec 2027", "California risk assessments due", "US"],
           ["Ongoing", "State Labour Code rules, floor wage, gig levy rates", "India"]],
    note="Each date becomes a product milestone with a named owner. Legal sources are summarised; primary texts are verified before contracts.",
    say="These are the dates the product must be ready for. New US state rules on automated decisions in employment apply from January 2027. India's data protection obligations apply from May 2027. EU high-risk duties for employment AI apply from December 2027. And Indian state Labour Code rules keep arriving. Each date becomes a product milestone with a named owner.")

# ---------------------------------------------------------------- COMPARISON
add(type="chapter", chapter="Comparison", num="08", title="Competitive comparison",
    sub="Where incumbents are strong, and where we intend to compete",
    say="Chapter eight. Competitive comparison. Everything in this chapter describes our intended position. These are hypotheses to validate with customers, not claims that we already outperform anyone.")

add(type="table", chapter="Comparison", kicker="Global enterprise HCM", title="Their established strength and our intended position",
    head=["Vendor", "Established strength", "Our intended position"],
    rows=[["Workday", "Unified data, planning, AI agents via Flex Credits", "Faster implementation, modular adoption"],
          ["SAP SuccessFactors", "Global talent, 53 native payroll versions", "Configuration-led experience"],
          ["Oracle Fusion HCM", "Enterprise integration, complex structures", "Accessible unified workforce operations"],
          ["ADP", "Payroll scale and compliance, 1.1M+ clients", "Integrated workforce and payroll intelligence"],
          ["Dayforce", "Connected HR, time and payroll", "India-first frontline depth"],
          ["UKG", "Scheduling, time, Agentic Pay validation", "Connected HR and frontline management"]],
    say="Against global enterprise suites: Workday leads in unified data and AI agents, paid through Flex Credits. SAP leads in global localisation, with fifty three native payroll versions. Oracle leads in complex enterprise integration, ADP in payroll scale, Dayforce in connected time and payroll, and UKG in scheduling. We intend to compete on faster implementation, modular adoption, configuration without developers, and deep frontline operations for our launch market.")

add(type="table", chapter="Comparison", kicker="Indian HRMS", title="Strong products, and a gap in the frontline mid-market",
    head=["Vendor", "Strength", "Reported pricing or scale", "Gap we target"],
    rows=[["Darwinbox", "Enterprise HCM, Cortex AI (early access)", "~Rs 534 Cr FY25; 63% of new sales international", "Moving upmarket and global"],
          ["Keka", "Usability, HR and payroll", "Rs 133.9 Cr FY25; ~Rs 90-150 PEPM (third-party)", "Rigid policy customisation"],
          ["greytHR", "Indian payroll and compliance", "Rs 3,495 per month for 50, plus Rs 45 each", "Single-entity, rigid workflows"],
          ["Zoho People and Payroll", "Modular ecosystem", "Payroll free to 10 employees (third-party)", "Limited frontline depth"],
          ["PeopleStrong, ZingHR, HROne, factoHR", "Lifecycle, frontline, workflow, attendance", "Not publicly verified", "Contract labour and Labour Code depth"]],
    say="In India, Darwinbox is the leading enterprise platform, with its new Cortex AI in early access, and most of its new sales now come from outside India. Keka is known for usability, and greytHR for payroll and compliance, at around forty five rupees per employee above its base plan. Zoho offers payroll free for very small teams. The opportunity we see is the multi-state, frontline-heavy mid-market, with contract labour and the Labour Codes handled in depth.")

add(type="table", chapter="Comparison", kicker="Specialist platforms", title="Best-in-class ideas we incorporate natively",
    head=["Specialist", "What they do best", "How we respond"],
    rows=[["Rippling", "HR, IT and finance automation", "Cross-functional workflows on one worker record"],
          ["Deel and Remote", "Global employment, EOR from ~$599 PEPM", "Integrate with EOR providers, do not compete"],
          ["Greenhouse and Lever", "Structured hiring; Greenhouse MCP server", "Native structured hiring plus our own MCP server"],
          ["Visier", "People analytics", "Analytics connected directly to HR workflows"],
          ["ServiceNow HRSD", "HR case management", "Native HR service management"],
          ["Cornerstone", "Learning and skills", "Skills linked to rostering and succession"]],
    say="Specialists show what best in class looks like. Rippling connects HR, IT and finance. Deel and Remote run global employment, and we will integrate with them rather than compete. Greenhouse brings structured hiring and now an AI connection server. Visier leads people analytics, ServiceNow HR service delivery, and Cornerstone learning. We build these ideas natively, connected to the same worker record.")

add(type="table", chapter="Comparison", kicker="AI approach", title="How vendors package AI today",
    head=["Vendor", "AI packaging (reported)", "Our approach"],
    rows=[["Workday", "Prepaid Flex Credits; no public price per credit", "Core agents included in per-worker price"],
          ["SAP", "Joule Base; premium actions in AI Units", "Metering only for heavy usage, with caps and alerts"],
          ["ADP", "Assist agents bundled across clients", "Grounded in verified data, every number cited"],
          ["Darwinbox", "Cortex AI-native platform, early access", "Approval gates and an AI decision ledger"],
          ["UKG", "Agentic Pay pre-payroll validation", "Pre-payroll validation on day one"]],
    say="AI packaging differs widely. Workday sells prepaid credits, SAP charges premium actions in AI units, ADP bundles its assistants, Darwinbox's Cortex is in early access, and UKG validates payroll before each run. Our approach is to include core AI in the per worker price, meter only heavy usage with caps, ground every answer in cited data, and put approval gates and a decision ledger around every action.")

add(type="cards", chapter="Comparison", kicker="Differentiation", title="Six reasons a customer would switch",
    cols=3, cards=[["1. Universal architecture", "One foundation from five to 100,000+ workers."],
                   ["2. Industry intelligence", "Deep frontline workflows for plants, stores, fleets and sites."],
                   ["3. Configuration without complexity", "Policies, workflows and dashboards without developers."],
                   ["4. Unified workforce intelligence", "HR, finance and operations on one data model."],
                   ["5. Integration-first", "Works with existing ERP, payroll and identity; migrate gradually."],
                   ["6. Governed AI automation", "AI that acts only through permissions, approvals and audit."]],
    say="So why would a customer switch? Six reasons. A universal architecture that grows with them. Industry intelligence for frontline operations. Configuration without complexity. Unified workforce intelligence across HR, finance and operations. An integration first approach that lets them migrate gradually. And governed AI that can act, but only through permissions, approvals and audit. Underneath all six is our real moat: a statutory rules engine, and a compliance content team that keeps it current faster than incumbents can.")

# ---------------------------------------------------------------- COMMERCIAL
add(type="chapter", chapter="Commercial", num="09", title="Editions, pricing and onboarding",
    sub="Start small, expand naturally",
    say="Chapter nine. Editions, pricing and onboarding.")

add(type="table", chapter="Commercial", kicker="Five editions", title="One product, packaged by organisation size",
    head=["Edition", "Typical size", "Highlights"],
    rows=[["Essential", "1-20", "Employee records, leave, basic attendance, documents, ESS, basic reports"],
          ["Starter", "21-100", "Plus recruitment, payroll, expenses, onboarding, advanced attendance"],
          ["Professional", "101-500", "Full HRMS, performance, helpdesk, workflow builder, multi-location, APIs"],
          ["Business", "501-5,000", "Multi-entity, workforce planning, contract workforce, SSO, custom reports"],
          ["Enterprise", "5,001+", "Multi-country, dedicated infrastructure, data residency, advanced AI governance"]],
    note="Sizes are sales guidelines, not technical limits. Editions will be re-tested against Indian price anchors before launch.",
    say="We package one product into five editions. Essential for up to about twenty people, Starter to one hundred, Professional to five hundred, Business to five thousand, and Enterprise beyond. Each adds capability, from basic records and leave up to multi-country payroll, dedicated infrastructure and advanced AI governance. Sizes are sales guidelines, not limits, and we will test the editions against Indian price points before launch.")

add(type="table", chapter="Commercial", kicker="Pricing model", title="Base subscription plus active workers plus modules",
    head=["Component", "Charging model"],
    rows=[["Core platform", "Base subscription"], ["Employee management", "Per active worker per month"],
          ["Payroll", "Per processed worker or pay run"], ["Recruitment", "Module subscription or usage tier"],
          ["Workforce management", "Per worker or per site"], ["AI", "Included allowance, then metered with caps"],
          ["Integrations", "Standard connectors included; premium connectors priced"],
          ["Infrastructure and services", "Dedicated environments, implementation, premium support"]],
    note="Indian anchors: about Rs 45 to 150 per employee per month; Zoho Payroll free to 10 employees (third-party). We avoid charging for every small feature.",
    say="Pricing combines a base subscription, a per active worker charge, optional modules, and priced infrastructure and services. AI comes with an included allowance, metered beyond that with caps. Standard connectors are included. Indian competitors anchor at roughly forty five to one hundred and fifty rupees per employee per month, so we keep the model simple and avoid charging separately for every small feature.")

add(type="flow", chapter="Commercial", kicker="Self-service onboarding", title="A small business is live the same day",
    steps=["Register", "Verify organisation", "Select plan", "Create legal entity", "Configure departments",
           "Import employees", "Set leave and attendance", "Invite employees", "Start using"],
    note="Enterprise path: implementation plan, data migration, integrations, parallel payroll run, testing, security review and phased go-live.",
    say="A small business onboards itself: register, verify, pick a plan, create the legal entity, configure departments, import employees, set leave and attendance policies, invite employees and start. Enterprise customers follow a guided implementation with data migration, integrations, at least one parallel payroll run, security review and a phased go-live.")

# ---------------------------------------------------------------- DELIVERY
add(type="chapter", chapter="Delivery", num="10", title="Roadmap, risks and next steps",
    sub="A usable product early, a global platform over 24 months",
    say="Chapter ten. Roadmap, risks and next steps.")

add(type="cards", chapter="Delivery", kicker="Three releases", title="Usable first, reliable next, global last",
    cols=3, cards=[["Release 1: Commercial MVP", "Tenants, identity, organisation, Core HR, lifecycle, leave, attendance, ESS, workflow, notifications, billing, basic reports, audit, documents."],
                   ["Release 2: Business HCM", "India payroll, recruitment, onboarding, performance, expenses, helpdesk, scheduling, contract workforce, manpower budgets, analytics, Integration Hub."],
                   ["Release 3: Enterprise Global", "Country packs (UAE, KSA, Singapore), payroll orchestration, succession, skills, strategic planning, enterprise SSO, AI agents, dedicated infrastructure."]],
    say="We deliver in three releases. Release one is a commercial MVP that small and mid-sized businesses can use: tenants, identity, organisation, Core HR, lifecycle, leave, attendance, self service, workflows, billing, reports, audit and documents. Release two adds India payroll, recruitment, performance, expenses, the helpdesk, scheduling, contract workforce, budgets, analytics and the integration hub. Release three goes global with new country packs, payroll orchestration, advanced talent, AI agents and dedicated infrastructure.")

add(type="table", chapter="Delivery", kicker="24-month programme", title="Phases P0 to P11",
    head=["Phase", "Months", "Deliverables"],
    rows=[["P0", "1", "Validation, Master PRD, architecture decisions"], ["P1", "2-3", "Multi-tenant SaaS foundation"],
          ["P2", "3-5", "Core HR, organisation, lifecycle"], ["P3", "5-7", "Attendance, leave, ESS"],
          ["P4", "7-9", "India payroll and compliance"], ["P5", "8-10", "Recruitment and onboarding"],
          ["P6", "10-12", "Expenses, helpdesk, performance"], ["P7", "12-14", "Workforce planning and analytics"],
          ["P8", "14-16", "AI intelligence and automation"], ["P9", "16-18", "Enterprise integrations and security"],
          ["P10", "18-21", "International country packs"], ["P11", "21-24", "Global enterprise readiness"]],
    note="A planning framework, not a guaranteed schedule. Payroll, certification and localisation can move dates.",
    say="Across twenty four months, the programme runs from validation and architecture in month one, through the SaaS foundation, Core HR, attendance and leave, India payroll from month seven, recruitment, expenses and performance, analytics, AI, enterprise integrations, and finally international country packs and global readiness. This is a planning framework, not a guaranteed schedule.")

add(type="cards", chapter="Delivery", kicker="How we build", title="A governed team of human owners and specialist AI agents",
    cols=3, cards=[["Strategy", "Product strategist, commercial strategist"],
                   ["Architecture", "Domain, platform and AI architects"],
                   ["Compliance", "India compliance specialist, localisation architect"],
                   ["Build", "Backend, frontend, payroll engine, integration, data, UX, DevOps"],
                   ["Assurance", "QA, security and privacy, documentation governance"],
                   ["Gates", "Spec, design, compliance and verify gates, each signed off by a named person"]],
    say="We build with a governed team: human owners supported by eighteen specialist AI agents covering strategy, architecture, compliance, engineering and assurance. Work passes through four gates, specification, design, compliance and verification, and each gate is signed off by a named person. Twenty governing documents, starting with the Master PRD, keep every team aligned.")

add(type="table", chapter="Delivery", kicker="Risks", title="Three risks we manage from day one",
    head=["Risk", "What could go wrong", "Mitigation"],
    rows=[["Scope", "Building everything before the first customer", "Sharp launch segment, Release 1 MVP, customer advisory programme"],
          ["Regulatory responsibility", "Payroll or compliance errors in live customers", "Compliance content team, Gazette-verified rule packs, parallel runs, expert review"],
          ["Differentiation", "Features alone do not make customers switch", "Fast implementation, frontline depth, integration-first, governed AI"]],
    say="Three risks could invalidate even a good architecture. Scope, if we try to build everything before the first customer, which we manage with a sharp launch segment and a focused first release. Regulatory responsibility, if payroll or compliance is wrong in production, which we manage with a compliance content team, verified rule packs, parallel runs and expert review. And differentiation, because features alone do not make customers switch.")

add(type="cards", chapter="Delivery", kicker="What we need from you", title="Next steps by team",
    cols=3, cards=[["Leadership", "Approve the baseline and the 18 research amendments; name gate owners."],
                   ["Product", "Write the Master PRD V1.0 with requirement IDs and acceptance criteria."],
                   ["Engineering", "Draft the six foundation ADRs: tenancy, temporal model, rule packs, async, AI ledger, payroll schema."],
                   ["Compliance", "Verify India figures against the Gazette; set up the regulatory calendar."],
                   ["Sales and marketing", "Validate the launch segment and pricing with 15 to 20 discovery interviews."],
                   ["Implementation", "Draft migration templates and the manufacturing and FMCG templates."]],
    say="Here is what we need from each team. Leadership: approve the baseline and the research amendments, and name gate owners. Product: write the Master PRD version one. Engineering: draft the six foundation architecture decisions. Compliance: verify the India figures against the Gazette and own the regulatory calendar. Sales and marketing: validate the launch segment and pricing through customer discovery interviews. Implementation: draft migration templates and the first industry templates.")

add(type="cover", chapter="Close",
    title="HCM Intelligence",
    subtitle="Universal applicability. Validated functionality. Built one step at a time.",
    meta="Next milestone: Master PRD V1.0, then domain database design and architecture specification",
    say="To close. HCM Intelligence is designed to serve a five person startup and a hundred thousand person enterprise on one foundation. We aim for universal applicability, not universal functionality on day one. Every module and every country will be introduced only after proper engineering, legal validation and customer testing. Our next milestone is the Master PRD, followed by the database design and architecture specification. Thank you.")

SCENES = S

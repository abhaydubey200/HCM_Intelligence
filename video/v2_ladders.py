"""Basic -> Advanced -> Enterprise feature ladders for all 24 domains (v2 video).

Each entry: basic, advanced, enterprise (lists of short features) and `say` narration.
Edition mapping: Basic = Essential/Starter, Advanced = Professional/Business, Enterprise = Enterprise edition or add-on.
"""

L = {}

L["D01"] = dict(
    basic=["Self-service sign-up and verification", "Plan selection and free trial", "Default roles and policies", "Shared secure hosting"],
    advanced=["Sandbox tenant and config copy", "Region selection (India hosting)", "Tenant health and usage dashboard", "Scheduled data exports"],
    enterprise=["Isolated or dedicated database", "Regional and private deployment", "Customer-managed encryption keys", "Verified exit and data deletion"],
    say="Tenant Management, from basic to enterprise. At the basic level a company signs up, verifies itself, chooses a plan and gets default roles and policies on secure shared hosting. Advanced customers get a sandbox to test configuration, a choice of hosting region, usage dashboards and scheduled exports. Enterprise customers can have an isolated or dedicated database, regional or private deployment, their own encryption keys, and a verified exit with certified data deletion.")

L["D02"] = dict(
    basic=["Company, locations, departments", "Simple reporting manager", "Org chart", "Holiday calendar per location"],
    advanced=["Multiple legal entities", "Cost centres and business units", "Effective-dated reorganisations", "Dotted-line and matrix reporting"],
    enterprise=["Multi-country group structures", "What-if org modelling", "Position-based hierarchy", "Statutory registrations per establishment"],
    say="Organisation Management. Basic covers the company, its locations and departments, reporting managers, an org chart and holiday calendars. Advanced adds multiple legal entities, cost centres, business units, effective dated reorganisations and matrix reporting. Enterprise supports multi-country group structures, what-if organisation modelling, position based hierarchies and statutory registrations for every establishment, which India's Labour Codes depend on.")

L["D03"] = dict(
    basic=["Password and OTP login", "Standard roles: employee, manager, HR", "Multi-factor authentication", "Login history"],
    advanced=["Custom roles and permission sets", "Attribute-based scoping by entity or site", "Field-level masking of salary and IDs", "Approval delegation"],
    enterprise=["SSO with SAML or OIDC", "SCIM user provisioning", "Segregation-of-duties rules", "Privileged access reviews"],
    say="Identity and Access. Basic gives password and one-time passcode login, multi-factor authentication, standard employee, manager and HR roles, and login history. Advanced adds custom roles, access scoped by entity, location or department, masking of salary and ID fields, and delegation. Enterprise adds single sign-on, automatic provisioning from Entra ID, Okta or Google, segregation of duties rules and periodic privileged access reviews.")

L["D04"] = dict(
    basic=["Custom fields and picklists", "Letter and email templates", "Policy setup wizards", "Branding and logo"],
    advanced=["Form and layout designer", "Rule-based policy engine", "Sandboxed formula builder", "Configuration versioning and preview"],
    enterprise=["Custom objects", "Configuration promotion across environments", "Extension points and webhooks", "Configuration audit and rollback"],
    say="The Configuration Studio. Basic customers add custom fields, templates for letters and emails, and set up policies through wizards. Advanced customers design forms and layouts, express policies as rules, build formulas in a safe sandbox, and preview every change before release. Enterprise customers create custom objects, promote configuration from test to production, use extension points and webhooks, and can audit or roll back any configuration change.")

L["D05"] = dict(
    basic=["Monthly or annual plans", "Online payment and GST invoices", "Add or remove workers", "Usage summary"],
    advanced=["Module add-ons and entitlements", "Proration, credits and renewals", "AI usage allowance with alerts", "Multiple billing entities"],
    enterprise=["Enterprise licence agreements", "Purchase orders and custom terms", "Chargeback by business unit", "Dedicated infrastructure pricing"],
    say="Subscription and Billing. Basic customers choose monthly or annual plans, pay online with GST invoices, and add or remove workers. Advanced customers buy module add-ons, get proration and credits, and receive alerts as AI usage approaches its allowance. Enterprise customers sign enterprise licences with purchase orders and custom terms, charge costs back to business units, and price dedicated infrastructure.")

L["D06"] = dict(
    basic=["Employee profile and documents", "Personal, family and bank details", "Bulk import from Excel", "Employee directory"],
    advanced=["Effective-dated job and pay history", "Multiple worker types", "Data-quality checks and duplicates", "Mass updates with approval"],
    enterprise=["Person, worker and employment separation", "Concurrent assignments", "Cross-entity transfers with history", "Bitemporal audit of every change"],
    say="Core HR. At the basic level every employee has a profile with personal, family and bank details and documents, can be imported in bulk from Excel, and appears in the directory. Advanced adds effective dated job and pay history, multiple worker types such as contractors and interns, data quality checks and approved mass updates. Enterprise unlocks the full universal workforce model: person, worker and employment kept separate, concurrent assignments, cross-entity transfers with history preserved, and a bitemporal audit of every change.")

L["D07"] = dict(
    basic=["Joining checklist and documents", "Appointment letter generation", "Probation confirmation", "Resignation and exit checklist"],
    advanced=["Pre-boarding portal for new joiners", "Transfers and promotions with approvals", "Asset and access clearance", "Exit interviews and analytics"],
    enterprise=["Global mobility moves", "Mass lifecycle events (restructuring)", "Two-working-day final settlement tracking", "Event-driven updates to all systems"],
    say="Employee Lifecycle. Basic covers joining checklists, appointment letters, probation confirmation and exit checklists. Advanced adds a pre-boarding portal, transfers and promotions with approvals, asset and access clearance, and exit interview analytics. Enterprise supports global mobility moves, mass events during restructuring, tracking of the two working day final settlement rule, and event driven updates that keep every connected system in step.")

L["D08"] = dict(
    basic=["Web and mobile self-service", "Payslips and tax declarations", "Leave and attendance requests", "Company announcements"],
    advanced=["Manager approvals inbox", "Regional language interface", "Policy acknowledgements", "Personalised home feed"],
    enterprise=["Kiosk and shared-device mode", "Offline-tolerant frontline app", "Teams and Slack actions", "Contextual AI help"],
    say="Employee Experience. Basic gives every worker web and mobile self service for payslips, tax declarations, leave and attendance, plus company announcements. Advanced adds a manager approvals inbox, regional language interfaces, policy acknowledgements and a personalised home feed. Enterprise adds kiosk mode for shared devices on the factory floor, an offline tolerant frontline app, actions inside Microsoft Teams and Slack, and contextual AI help.")

L["D09"] = dict(
    basic=["Employee document folders", "Upload and download with access control", "Standard letter templates", "Expiry reminders"],
    advanced=["E-signature with audit trail", "Bulk letter generation", "Retention policies", "Document verification workflows"],
    enterprise=["Legal hold", "Encrypted restricted documents", "Digital registers for inspections", "Integration with document systems"],
    say="Documents and Contracts. Basic gives structured employee folders with access control, standard letter templates and expiry reminders. Advanced adds electronic signatures with an audit trail, bulk letter generation, retention policies and verification workflows. Enterprise adds legal hold, encryption for restricted documents, digital registers ready for labour inspections, and integration with corporate document systems.")

L["D10"] = dict(
    basic=["Raise a query or request", "Category-based routing", "Status tracking", "FAQ articles"],
    advanced=["SLA targets and escalation", "Knowledge base with search", "Confidential grievance cases", "Satisfaction surveys"],
    enterprise=["Tiered service centre model", "Multichannel intake incl. email and chat", "AI-suggested answers", "Case analytics by site and theme"],
    say="HR Service Management. Basic lets employees raise a query, routes it by category and shows its status, with FAQ articles. Advanced adds service level targets and escalation, a searchable knowledge base, confidential grievance handling and satisfaction surveys. Enterprise supports a tiered HR shared services model, intake from email and chat, AI suggested answers for agents, and case analytics by site and theme.")

L["D11"] = dict(
    basic=["Web and mobile punch", "Biometric device integration", "Attendance regularisation", "Monthly attendance summary"],
    advanced=["GPS geofencing and selfie check-in", "Field visit tracking", "Overtime rules by state", "Timesheets by project"],
    enterprise=["Multi-plant device management", "Contract labour gate attendance", "Anomaly and buddy-punch detection", "Real-time labour cost dashboard"],
    say="Attendance and Time. Basic captures punches from web, mobile and biometric devices, handles regularisation of missed punches, and produces a monthly summary. Advanced adds GPS geofencing with selfie check-in, field visit tracking, overtime rules by state, and project timesheets. Enterprise manages devices across many plants, records contract labour at the gate, detects anomalies such as buddy punching, and shows labour cost in real time.")

L["D12"] = dict(
    basic=["Standard leave types", "Leave requests and approvals", "Holiday calendars", "Balance view"],
    advanced=["Accrual, carry-forward and encashment rules", "Statutory earned-leave rules", "Team calendar and conflict warnings", "Comp-off and short leave"],
    enterprise=["Country and state leave packs", "Long-term absence cases", "Leave liability reporting for finance", "Policy simulation before rollout"],
    say="Leave and Absence. Basic offers standard leave types, requests and approvals, holiday calendars and balances. Advanced adds accrual, carry forward and encashment rules, statutory earned leave, team calendars with conflict warnings, and compensatory off. Enterprise adds country and state leave packs, long term absence case management, leave liability reporting for finance, and simulation of a policy change before it goes live.")

L["D13"] = dict(
    basic=["Fixed shifts", "Shift assignment by team", "Weekly off configuration", "Shift calendar"],
    advanced=["Rotational and night shifts", "Drag-and-drop rostering", "Shift swaps with approval", "Rest-period and hours checks"],
    enterprise=["Demand-based auto-scheduling", "Skill and certification coverage rules", "Multi-site labour pooling", "Planned vs actual cost analytics"],
    say="Shift and Scheduling. Basic covers fixed shifts, assignment by team, weekly offs and a shift calendar. Advanced adds rotational and night shifts, drag and drop rostering, approved shift swaps and checks on rest periods and weekly hours. Enterprise adds demand based automatic scheduling, coverage rules for skills and certifications, labour pooling across sites, and planned versus actual cost analytics.")

L["D14"] = dict(
    basic=["Headcount by department", "Vacancy list", "Simple hiring plan", "Org-level headcount report"],
    advanced=["Position management", "Approved vs filled vs vacant", "Requisition from position", "Capacity by skill and unit"],
    enterprise=["Scenario modelling", "Strategic workforce plans", "Labour allocation to lines or projects", "Succession-linked critical roles"],
    say="Workforce Planning. Basic shows headcount by department, vacancies and a simple hiring plan. Advanced introduces position management, tracking approved, filled and vacant positions, raising requisitions directly from a position, and capacity by skill and unit. Enterprise adds scenario modelling, multi-year strategic workforce plans, allocation of labour to production lines or projects, and links to succession for critical roles.")

L["D15"] = dict(
    basic=["Contractor worker records", "Agency master", "Contract worker attendance", "Basic contractor reports"],
    advanced=["Licence registry and expiry alerts", "Per-establishment threshold tracking", "Gate pass and safety induction", "Contractor wage-payment evidence"],
    enterprise=["Principal-employer compliance registers", "Agency performance and cost analytics", "Gig and platform levy tracking", "Vendor portal for agencies"],
    say="Contract and Contingent Workforce. Basic keeps records of contract workers and agencies, with attendance and simple reports. Advanced adds a licence registry with expiry alerts, tracking against the fifty worker threshold per establishment, gate passes and safety induction, and evidence that contractors paid wages on time. Enterprise adds principal employer compliance registers, agency cost and performance analytics, gig and platform levy tracking, and a portal where agencies upload their own documents.")

L["D16"] = dict(
    basic=["Salary structure templates", "Monthly payroll run", "PF, ESI, PT and TDS", "Payslips and bank file"],
    advanced=["Arrears and retro pay", "Pre-payroll validation and variance checks", "Full and final settlement", "Statutory returns and challans"],
    enterprise=["Multi-entity and multi-state payroll", "Parallel run vs legacy payroll", "Partner and orchestrated global payroll", "Reproducible runs with rule versions"],
    say="Payroll, from basic to enterprise. Basic provides salary structure templates, a monthly payroll run with provident fund, ESI, professional tax and income tax, plus payslips and bank files. Advanced adds arrears and retro pay, validation and variance checks before approval, full and final settlement, and statutory returns and challans. Enterprise runs payroll across many entities and states, compares results with the legacy payroll in a parallel run, connects to partner and orchestrated payroll in other countries, and stores the rule versions behind every run so any result can be reproduced.")

L["D17"] = dict(
    basic=["Grades and salary ranges", "CTC breakup templates", "Increment letters", "Reimbursement components"],
    advanced=["Code-wage 50% rule checks", "Merit cycles with budgets", "Bonus and incentive plans", "Flexible benefit plans"],
    enterprise=["Pay equity analysis", "Long-term incentives", "Global compensation planning", "Total reward statements"],
    say="Compensation and Benefits. Basic covers grades, salary ranges, cost to company breakup templates and increment letters. Advanced checks every structure against the Labour Code wage rule, runs merit cycles against budgets, and manages bonus, incentive and flexible benefit plans. Enterprise adds pay equity analysis, long term incentives, global compensation planning and total reward statements.")

L["D18"] = dict(
    basic=["Mobile claim with receipt photo", "Expense categories and limits", "Manager approval", "Reimbursement via payroll"],
    advanced=["Travel requests and advances", "Per-diem and mileage rules", "Policy checks at submission", "Multi-level and finance approval"],
    enterprise=["Corporate card reconciliation", "Duplicate and fraud detection", "ERP and Tally posting", "Spend analytics by territory"],
    say="Expenses and Reimbursements. Basic lets employees submit a claim with a receipt photo, applies category limits and routes it to the manager, with reimbursement through payroll. Advanced adds travel requests and advances, per diem and mileage rules, policy checks at submission and finance approval. Enterprise adds corporate card reconciliation, duplicate and fraud detection, posting to the ERP or Tally, and spend analytics by sales territory.")

L["D19"] = dict(
    basic=["Annual headcount budget", "Budget vs actual headcount", "Department budget owners", "Simple variance report"],
    advanced=["Salary and employer-cost budgets", "Hiring approval against budget", "Monthly forecast", "Position-level budgeting"],
    enterprise=["Multi-scenario budget planning", "Rolling forecasts", "Finance system integration", "AI explanations of variance"],
    say="Manpower Budgeting. Basic sets an annual headcount budget, compares it with actual headcount, and assigns budget owners. Advanced budgets salary and employer costs, enforces hiring approvals against budget, forecasts monthly and budgets by position. Enterprise adds scenario planning, rolling forecasts, integration with finance systems and AI explanations of where and why variance occurs.")

L["D20"] = dict(
    basic=["Payroll register and summary", "GL code mapping", "Journal export file", "Statutory payment summary"],
    advanced=["Automated journal posting", "Cost-centre and project allocation", "Bank payment reconciliation", "PF, ESI and TDS reconciliation"],
    enterprise=["Multi-entity consolidation", "Accrual and provision automation", "Month-end audit pack", "Intercompany cost recharges"],
    say="Payroll and Financial Reconciliation. Basic provides the payroll register, general ledger mapping and a journal export. Advanced posts journals automatically, allocates cost by cost centre and project, and reconciles bank payments and statutory payments against returns. Enterprise consolidates across entities, automates accruals and provisions, produces a month end audit pack and handles intercompany recharges.")

L["D21"] = dict(
    basic=["Job requisition and posting", "Careers page", "Candidate pipeline", "Interview scheduling"],
    advanced=["Job portal integrations", "Structured scorecards", "Assessments", "Offer approval and letters"],
    enterprise=["Candidate CRM and talent pools", "Campus and bulk frontline hiring", "AI screening with human decision and audit", "Hiring analytics and bias audits"],
    say="Talent Acquisition. Basic covers requisitions, job posting, a careers page, the candidate pipeline and interview scheduling. Advanced integrates job portals and assessments, uses structured scorecards, and manages offer approvals and letters. Enterprise adds a candidate relationship module with talent pools, campus and bulk frontline hiring, AI assisted screening where a person always makes the decision and every step is audited, and hiring analytics with bias audits where the law requires them.")

L["D22"] = dict(
    basic=["Goal setting", "Annual review form", "Manager rating", "Review history"],
    advanced=["OKRs and KPIs", "Continuous feedback and check-ins", "360-degree feedback", "Calibration sessions"],
    enterprise=["Succession and talent pools", "Nine-box talent review", "Performance-linked pay", "Internal mobility marketplace"],
    say="Performance and Talent. Basic offers goal setting, a review form, manager ratings and history. Advanced adds objectives and key results, KPIs, continuous check-ins, three sixty feedback and calibration. Enterprise adds succession planning and talent pools, nine box talent reviews, performance linked pay and an internal mobility marketplace.")

L["D23"] = dict(
    basic=["Course catalogue", "Assign mandatory training", "Completion tracking", "Certificates"],
    advanced=["Learning paths", "Safety and compliance training", "Certification expiry alerts", "Assessments and quizzes"],
    enterprise=["Skills inventory and taxonomy", "Skills-based rostering checks", "AI learning recommendations", "External LMS and content integration"],
    say="Learning and Skills. Basic provides a course catalogue, mandatory training assignments, completion tracking and certificates. Advanced adds learning paths, safety and compliance training, certification expiry alerts and assessments. Enterprise builds a skills inventory and taxonomy, checks skills and certifications in rostering, recommends learning with AI, and integrates external learning systems and content.")

L["D24"] = dict(
    basic=["Announcements and polls", "Peer recognition", "Birthday and anniversary wishes", "Simple surveys"],
    advanced=["Engagement and pulse surveys", "Anonymity thresholds", "Manager action plans", "Rewards and points"],
    enterprise=["Lifecycle surveys (onboarding, exit)", "Engagement analytics by site", "Attrition-risk signals with safeguards", "Integration with Teams and Slack"],
    say="Engagement and Culture. Basic includes announcements, polls, peer recognition, celebrations and simple surveys. Advanced adds engagement and pulse surveys with anonymity thresholds, manager action plans and reward points. Enterprise adds lifecycle surveys from onboarding to exit, engagement analytics by site, attrition risk signals with privacy safeguards, and integration with Teams and Slack.")

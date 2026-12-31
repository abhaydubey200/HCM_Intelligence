"""v2 proposal video: complete product, business areas, basic-to-advanced features,
market comparison matrix and business value.

Sources: reports/HCM Intelligence blueprint validation.md and
reports/HCM vendor feature matrix and value.md (matrix parsed from its Appendix A).
"""
import re
from pathlib import Path
from scenes import SCENES as V1
from v2_ladders import L

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "reports" / "HCM vendor feature matrix and value.md"

by_title = {s.get("title"): s for s in V1}
def reuse(title, **over):
    s = dict(by_title[title]); s.update(over); return s

S = []
def add(**k): S.append(k)

def chapter(num, title, sub, chap):
    add(type="chapter", chapter=chap, num=num, title=title, sub=sub, say=f"Chapter {int(num)}. {title}.")

# ================================================================ OPENING
add(type="cover", chapter="Opening", title="HCM Intelligence",
    subtitle="The complete product proposal: every business area, every feature, and how we compare with the market",
    meta="Version 2  |  Baseline 31 December 2026  |  India first, built for global",
    say="Welcome to the complete proposal for HCM Intelligence, our global human capital management and workforce operations platform, launching first in India. This version goes deeper than before. It shows every business area the product serves and how each one benefits, every module from its basic to its most advanced features, a detailed feature by feature comparison with ten vendors in the market, and the business value evidence behind the proposal.")

add(type="agenda", chapter="Opening", title="Twelve chapters",
    items=["The problem and the market", "Vision and the universal workforce model", "Business areas and how each benefits",
           "Product tour: basic to advanced, all 24 domains", "Workforce intelligence and governed AI",
           "Global localisation and the India country pack", "Industries, workspaces and integrations",
           "Architecture, security and compliance", "Market comparison: ten vendors, feature by feature",
           "Business value and evidence", "Editions, pricing and onboarding", "Roadmap, risks and next steps"],
    say="The proposal has twelve chapters. The problem and the market. Vision and the data foundation. The business areas we serve. A full product tour from basic to advanced features. Intelligence and AI. Global localisation and India. Industries and integrations. Architecture and security. A detailed market comparison. Business value. The commercial model. And finally the roadmap, risks and next steps.")

add(type="cards", chapter="Opening", kicker="Executive summary", title="The proposal on one page", cols=3, cards=[
    ["What", "One platform for core HR, attendance, payroll, talent, workforce operations and analytics, with governed AI."],
    ["Who first", "India's multi-state, frontline-heavy mid-market: 200 to 5,000 employees in manufacturing, logistics, retail and facilities."],
    ["Why now", "Labour Codes since November 2025, a new Income-tax Act in April 2026, and DPDP duties from May 2027."],
    ["Market gap", "No vendor we reviewed documents principal-employer contract labour compliance; workforce planning and vernacular mobile are thin."],
    ["How we win", "A versioned statutory rules engine, frontline depth, configuration without code, integration-first, AI included."],
    ["The ask", "Approve the baseline, staff the gates, and start the Master PRD and foundation architecture decisions."]],
    say="Here is the proposal on one page. We are building one platform for HR, attendance, payroll, talent, workforce operations and analytics, with governed AI. Our first customers are India's multi-state, frontline-heavy mid-market companies. The timing is driven by the Labour Codes, the new Income-tax Act and the data protection rules. Our research found real gaps: none of the ten vendors we reviewed documents principal employer compliance for contract labour, and workforce planning and vernacular mobile are thin. We win with a versioned statutory rules engine, frontline depth, configuration without code, an integration first approach, and AI included in the price.")

# ================================================================ PROBLEM
chapter("01", "The problem and the market", "Why organisations still struggle to run their workforce", "The problem")
S.append(reuse("HR runs on disconnected systems and spreadsheets"))
S.append(reuse("Big incumbents, a smaller India market, and AI everywhere"))
add(type="timeline", chapter="The problem", kicker="Why now", title="Regulation is forcing Indian employers to re-platform",
    items=[["21 Nov 2025", "Four Labour Codes commence, replacing 29 central laws", "India"],
           ["1 Apr 2026", "Income-tax Act 2025: new sections and form numbers", "India"],
           ["17 Sep 2026", "EPF wage ceiling raised to Rs 25,000 mid-month", "India"],
           ["1 Jan 2027", "US state rules on AI in employment decisions", "US"],
           ["13 May 2027", "DPDP Rules: core data protection duties", "India"],
           ["2 Dec 2027", "EU AI Act high-risk duties for employment AI", "EU"]],
    note="Rigid tools need re-configuration or upgrades for each change. A versioned rules engine absorbs them as data.",
    say="Why now? Because regulation is forcing Indian employers to rethink their systems. The Labour Codes replaced twenty nine central laws in November 2025. A new Income-tax Act arrived in April 2026. The provident fund ceiling changed in the middle of September 2026. Data protection duties apply from May 2027, and AI rules in the US and EU follow. Every one of these changes lands in payroll, attendance and HR data. A versioned rules engine absorbs them as data instead of as emergency upgrades.")
S.append(dict(next(s for s in V1 if s["type"] == "quote")))

# ================================================================ VISION
chapter("02", "Vision and the universal workforce model", "One product, one data foundation, every organisation size", "Vision")
for t in ["The product is organised into six pillars", "Five principles every team builds to",
          "People, work and organisation are modelled separately", "A career across countries, with nothing overwritten"]:
    S.append(reuse(t, chapter="Vision"))

# ================================================================ BUSINESS AREAS
chapter("03", "Business areas and how each benefits", "Ten parts of the company, one connected platform", "Business areas")
add(type="cards", chapter="Business areas", kicker="Who benefits", title="Ten business areas served by one platform", cols=5, cards=[
    ["HR operations", "Lifecycle, records, letters, service desk"], ["Payroll and finance", "Accurate pay, statutory, GL, budgets"],
    ["Plant and frontline", "Shifts, attendance, overtime, contractors"], ["Sales and field", "Field attendance, territories, claims, incentives"],
    ["Talent acquisition", "Requisition to offer to day one"], ["People managers", "Approvals, team insight, performance"],
    ["Employees", "Mobile self-service in their language"], ["Compliance and legal", "Registers, returns, audit evidence"],
    ["IT and security", "SSO, provisioning, data protection"], ["Leadership", "Cost, capacity, attrition, decisions"]],
    say="An HR platform is not only for HR. We designed HCM Intelligence around ten business areas: HR operations, payroll and finance, plant and frontline operations, sales and field teams, talent acquisition, people managers, employees themselves, compliance and legal, IT and security, and leadership. Let us look at each one: the pain it has today, what we provide, and the outcome we target.")

A = lambda **k: add(type="area", chapter="Business areas", **k)
A(kicker="Business area 1", title="HR operations",
  pain=["Data re-keyed across Excel and tools", "Letters and checklists done by hand", "Employee queries by email and phone", "No single trusted employee record"],
  give=["One effective-dated record for every worker", "Guided lifecycle workflows and auto letters", "HR helpdesk with SLAs and knowledge base", "Bulk imports, mass updates and audit"],
  gain=["Less manual administration", "Faster joining and exits", "Queries answered first time", "Clean data for payroll and analytics"],
  evidence="In a vendor-commissioned Forrester study of Dayforce (Jan 2026), retiring legacy systems was worth USD 2.59M for a composite 7,500-employee firm.",
  say="Business area one, HR operations. Today HR teams re-key data across spreadsheets and tools, prepare letters and checklists by hand, and answer the same questions by email and phone. We give them one effective dated record for every worker, guided lifecycle workflows that generate letters automatically, a helpdesk with service levels, and audited bulk updates. The outcome is less administration, faster joining and exits, and clean data for payroll and analytics. In one vendor commissioned Forrester study, retiring legacy systems alone was worth two point six million dollars for a model company of seven and a half thousand employees.")

A(kicker="Business area 2", title="Payroll and finance",
  pain=["Errors from late attendance and changes", "Statutory rules changing every quarter", "Manual reconciliation to the books", "No live view of people cost vs budget"],
  give=["Rule-driven engine with versioned rule packs", "Pre-payroll validation and variance checks", "Automated GL, bank and statutory reconciliation", "Manpower budgets with live variance"],
  gain=["Fewer payroll errors and re-runs", "On-time PF, ESI and TDS payments", "Month-end close without spreadsheets", "Cost decisions on live data"],
  evidence="EY for Paycom (Oct 2026, US, vendor-commissioned): one in five payrolls contains errors; USD 339 average cost per error. India: EPF s.7Q interest 12% a year plus s.14B damages of 5% to 25% a year for delays.",
  say="Business area two, payroll and finance. Payroll errors come from late attendance, last minute changes and rules that keep changing, and finance reconciles payroll to the books by hand. We provide a rule driven engine with versioned rule packs, validation before every run, automated reconciliation of bank, ledger and statutory payments, and manpower budgets with live variance. The evidence on errors is stark: a US study by EY for Paycom found errors in one in five payrolls, at three hundred and thirty nine dollars per error. In India, late provident fund payments attract interest at twelve percent a year plus damages of five to twenty five percent.")

A(kicker="Business area 3", title="Plant and frontline operations",
  pain=["Rosters on whiteboards and Excel", "Proxy punches and overtime leakage", "Contract labour tracked outside HR", "Certifications expire unnoticed"],
  give=["Rotational rosters with rest and hours checks", "Biometric, face and geofenced attendance", "Contract labour registry and threshold tracking", "Skill and certification checks in scheduling"],
  gain=["Right people on every shift", "Overtime paid for hours actually worked", "Principal-employer liability under control", "Safer, compliant operations"],
  evidence="Forrester for Dayforce (vendor-commissioned): 60% less manager time on frontline scheduling and hourly turnover down from 65% to 52% in a composite 90%-hourly firm.",
  say="Business area three, plant and frontline operations. This is where our launch customers feel the most pain. Rosters live on whiteboards, proxy punches and overtime leak money, contract labour is tracked outside HR, and certifications expire without anyone noticing. We provide rotational rostering with rest and hours checks, biometric, face and geofenced attendance, a contract labour registry tracked against legal thresholds, and skill checks inside scheduling. In a vendor commissioned Forrester study, frontline scheduling took sixty percent less manager time and hourly turnover fell from sixty five to fifty two percent.")

A(kicker="Business area 4", title="Sales and field workforce",
  pain=["No proof of field attendance", "Territory changes break reporting lines", "Expense claims slow and hard to verify", "Incentives calculated offline"],
  give=["Geofenced visit check-ins and route logs", "Territory-mapped hierarchy, effective-dated", "Mobile claims with policy checks", "Incentive plans fed by targets and payroll"],
  gain=["Trusted field attendance", "Accurate regional reporting", "Faster, cleaner reimbursements", "Incentives paid right and on time"],
  evidence="Research gap: we found no reliable published benchmark for field-workforce value. We will measure claim cycle time and incentive disputes with pilot customers.",
  say="Business area four, sales and field teams, especially in FMCG and pharma. Managers cannot prove field attendance, territory changes break reporting lines, expense claims are slow and incentives are calculated offline. We provide geofenced visit check-ins, a territory mapped hierarchy, mobile claims with automatic policy checks, and incentive plans fed directly by targets and payroll. We found no reliable published benchmark for this area, so we will measure claim cycle time and incentive disputes with our pilot customers instead of quoting a number.")

A(kicker="Business area 5", title="Talent acquisition",
  pain=["Requisitions approved outside the budget", "Candidates tracked in inboxes", "Unstructured interviews", "Offer to joining hand-offs lost"],
  give=["Requisitions tied to approved positions", "ATS with portal integrations and CRM", "Structured scorecards and scheduling", "Offer flows straight into onboarding"],
  gain=["Hiring within budget", "Shorter time to fill", "Fairer, consistent decisions", "Day-one readiness"],
  evidence="SHRM benchmarks (independent): median time to fill about 1.5 months; median non-executive cost per hire about USD 1,300 in 2026.",
  say="Business area five, talent acquisition. Requisitions are often approved outside the budget, candidates are tracked in inboxes, interviews are unstructured, and hand-offs between offer and joining get lost. We tie every requisition to an approved position, provide an applicant tracking system with job portal integrations, structured scorecards and scheduling, and flow the accepted offer straight into onboarding. For reference, SHRM puts the median time to fill a role at about one and a half months, and the median cost per non-executive hire at around thirteen hundred dollars.")

A(kicker="Business area 6", title="People managers",
  pain=["Approvals scattered across email", "No view of team attendance and leave", "Reviews once a year from memory", "Attrition noticed too late"],
  give=["One approvals inbox on mobile", "Team dashboard: presence, leave, overtime", "Continuous goals, check-ins and feedback", "Manager copilot with team insights"],
  gain=["Decisions in minutes, not days", "Fewer staffing surprises", "Better, fairer reviews", "Earlier action on retention"],
  evidence="Gallup (May 2026, independent): manager engagement in India fell from 39% to 30%; overall engagement in India is 23%.",
  say="Business area six, people managers. Their approvals are scattered across email, they lack a clear view of team attendance and leave, reviews happen once a year from memory, and attrition is noticed too late. We give them one mobile approvals inbox, a team dashboard, continuous goals and feedback, and a manager copilot that surfaces team insights. This matters: Gallup reports that manager engagement in India fell from thirty nine to thirty percent, and managers drive most of a team's engagement.")

A(kicker="Business area 7", title="Employees",
  pain=["Payslips and letters only via HR", "Apps that fail on basic phones", "English-only interfaces", "No answer to simple policy questions"],
  give=["Mobile self-service for pay, leave, attendance", "Low-bandwidth app and kiosk mode", "Regional language interfaces", "AI policy answers with citations"],
  gain=["Information on demand", "Adoption on the shop floor", "Inclusion for every worker", "Fewer tickets to HR"],
  evidence="Gallup (May 2026): India engagement at 23%, a four-year low; Gallup estimates disengagement costs India about USD 351B a year.",
  say="Business area seven, employees themselves. Many still have to ask HR for payslips and letters, use apps that fail on basic phones, and work in English only interfaces. We provide mobile self service for pay, leave and attendance, a low bandwidth app and shared kiosk mode, regional language interfaces and AI answers to policy questions with citations. Engagement is a business issue: Gallup puts India's employee engagement at twenty three percent, a four year low.")

A(kicker="Business area 8", title="Compliance, legal and audit",
  pain=["State-by-state rule changes", "Registers and returns compiled manually", "Contractor compliance invisible", "Evidence hard to find during inspections"],
  give=["Versioned country and state rule packs", "Electronic registers and statutory returns", "Contract labour and licence tracking", "Immutable audit trail and evidence packs"],
  gain=["Fewer penalties and notices", "Inspection-ready at any time", "Principal-employer risk reduced", "Defensible decisions"],
  evidence="EPF Act: s.7Q interest 12% a year; s.14B damages 5%, 10%, 15% and 25% a year by delay band. ESI: 12% a year interest; damages up to the contribution amount. Legal review pending under the Codes.",
  say="Business area eight, compliance, legal and audit. Rules change state by state, registers and returns are compiled by hand, contractor compliance is invisible, and evidence is hard to find during an inspection. We provide versioned rule packs, electronic registers and returns, contract labour and licence tracking, and an immutable audit trail with evidence packs. The cost of getting it wrong is real: delayed provident fund attracts twelve percent interest and damages of up to twenty five percent a year, and ESI carries similar charges.")

A(kicker="Business area 9", title="IT and information security",
  pain=["Joiners and leavers provisioned by hand", "Shared passwords and weak access control", "Sensitive data in spreadsheets", "Vendors without security evidence"],
  give=["SSO and SCIM provisioning", "MFA, RBAC plus ABAC, field masking", "Encryption, audit and data residency", "ISO 27001 and SOC 2 roadmap"],
  gain=["Access correct on day one and removed on exit", "Lower breach risk", "Data protection compliance", "Faster security reviews"],
  evidence="IBM Cost of a Data Breach 2026 (as reported): India average INR 25.5 crore per breach; global average USD 4.99M; extensive security automation reduced cost by USD 1.93M.",
  say="Business area nine, IT and information security. Joiners and leavers are provisioned by hand, access control is weak, and sensitive salary and identity data sits in spreadsheets. We provide single sign-on and automatic provisioning, multi-factor authentication, fine grained access with field masking, encryption, audit and data residency, and a certification roadmap. IBM's 2026 study, as reported in India, puts the average cost of a breach here at twenty five and a half crore rupees.")

A(kicker="Business area 10", title="Leadership: CEO, CHRO and CFO",
  pain=["Headcount and cost numbers disagree", "Attrition seen after the fact", "Budgets reviewed quarterly in slides", "No single source of workforce truth"],
  give=["Governed metrics used by every report", "Attrition, cost and capacity dashboards", "Live manpower budget variance", "Executive copilot with explained answers"],
  gain=["One version of the truth", "Earlier, better decisions", "Cost under control", "Board-ready workforce reporting"],
  evidence="Aon (Oct 2026): India attrition 18% in 2026. Gallup estimates replacing an employee costs 0.5x to 2x annual salary (circa 2019).",
  say="Business area ten, leadership. CEOs, CHROs and CFOs see headcount and cost numbers that disagree, attrition after the fact, and budgets reviewed quarterly in slides. We provide governed metrics used by every report, dashboards for attrition, cost and capacity, live budget variance and an executive copilot that explains its answers. With Indian attrition at eighteen percent according to Aon, and replacement costing half to twice a salary according to Gallup, retention alone justifies better workforce intelligence.")

# ================================================================ PRODUCT TOUR
chapter("04", "Product tour: basic to advanced", "All 24 domains, each from first steps to enterprise depth", "Product tour")
add(type="cards", chapter="Product tour", kicker="How to read the tour", title="Every module grows with the customer", cols=3, cards=[
    ["Basic", "Essential and Starter editions. What a small business needs on day one, ready without consultants."],
    ["Advanced", "Professional and Business editions. Configuration, automation and multi-location control."],
    ["Enterprise", "Enterprise edition and add-ons. Multi-entity, multi-country, governance and deep integration."]],
    say="In this tour, every one of the twenty four domains is shown as a ladder. Basic features are what a small business needs on day one, in the Essential and Starter editions. Advanced features add configuration, automation and multi-location control in the Professional and Business editions. Enterprise features bring multi-entity, multi-country, governance and deep integration. Customers climb the ladder without changing products.")

for s in V1:
    if s["type"] == "feature":
        lad = L[s["code"]]
        add(type="ladder", chapter="Product tour", code=s["code"], group=s["group"], title=s["title"], tagline=s["tagline"],
            edition=s["edition"], release=s["release"], why=s["why"],
            basic=lad["basic"], advanced=lad["advanced"], enterprise=lad["enterprise"], say=lad["say"])
S.append(reuse("Twelve services every domain uses", chapter="Product tour"))

# ================================================================ INTELLIGENCE
chapter("05", "Workforce intelligence and governed AI", "AI grounded in verified data, permissions and approvals", "Intelligence")
for t in ["Every AI request follows the same controlled path", "Ten copilots and intelligence services",
          "CHRO asks: which departments exceed their manpower budget?", "What AI may and may not do"]:
    S.append(reuse(t))
add(type="ladder", chapter="Intelligence", code="AI", group="Intelligence layer", title="AI features, basic to advanced",
    tagline="Useful on day one, autonomous only under control", edition="Included allowance, metered beyond", release="R2",
    why="Incumbents meter AI with credits or units. We include core AI in the per-worker price and cap heavy usage, so cost stays predictable.",
    basic=["Policy Q&A with citations", "Smart search across HR", "Draft letters and job descriptions", "Payslip explanations"],
    advanced=["Pre-payroll anomaly checks", "Attendance pattern alerts", "Manager team insights", "Natural-language reports"],
    enterprise=["Agents that propose workflow actions", "Executive what-if analysis", "MCP server with approval gates", "AI decision ledger and bias audits"],
    say="AI features also follow the ladder. Basic AI answers policy questions with citations, searches across HR, drafts letters and job descriptions, and explains payslips. Advanced AI checks payroll for anomalies before every run, flags attendance patterns, gives managers team insights and builds reports from plain language. Enterprise AI adds agents that propose actions for human approval, executive what-if analysis, a governed connection for external AI tools, and a decision ledger with bias audits. Core AI is included in the per worker price rather than sold as credits.")

# ================================================================ GLOBAL
chapter("06", "Global localisation and the India country pack", "A universal engine with versioned country and state rules", "Global")
for t in ["Universal engine, localised by versioned packs", "Built for the Labour Codes, not legacy templates",
          "Why the rules engine must be versioned", "Three ways to deliver payroll in any country", "Expansion order, revised by the research"]:
    S.append(reuse(t))

# ================================================================ INDUSTRIES
chapter("07", "Industries, workspaces and integrations", "Configured for each industry and role, connected to existing systems", "Industries")
for t in ["Fifteen installable industry templates, one codebase", "What a template switches on",
          "Eleven workspaces, each showing what that role needs first", "Work alongside existing systems, migrate gradually"]:
    S.append(reuse(t))

# ================================================================ ARCHITECTURE
chapter("08", "Architecture, security and compliance", "Simple to operate today, ready to scale tomorrow", "Architecture")
for t in ["A modular monolith with clear boundaries", "Decisions that are cheap now and expensive later",
          "One codebase, five ways to deploy", "Enterprise-grade by default", "Dates the product must be ready for"]:
    S.append(reuse(t))

# ================================================================ MARKET COMPARISON
chapter("09", "Market comparison: ten vendors, feature by feature", "Sourced from vendor documentation, December 2026", "Comparison")
add(type="cards", chapter="Comparison", kicker="Method", title="How we compared", cols=2, cards=[
    ["Ten vendors", "Darwinbox, Keka, greytHR, Zoho, PeopleStrong and ZingHR in India; Workday, SAP SuccessFactors, Rippling and Deel globally."],
    ["Twenty capability areas", "From core HR to AI, plus integrations and Labour Codes readiness. Each rated from public documentation."],
    ["Five ratings", "Native, add-on or higher tier, via partner, limited, or not found in public docs. Not found does not mean absent."],
    ["Our column", "Shows the planned release, not a shipped feature. We are pre-build; this is a target, not a claim."]],
    say="Before the comparison, a word on method. We reviewed ten vendors: six in India and four global. We rated twenty capability areas from each vendor's public documentation in December 2026, using five ratings: native, add-on or higher tier, via a partner, limited, or not found in public documents. Not found does not mean a vendor lacks the feature; it means we could not verify it publicly. Our own column shows the planned release, because we have not built the product yet. It is a target, not a claim.")

add(type="table", chapter="Comparison", kicker="Vendor landscape: India", title="Six Indian vendors at a glance",
    head=["Vendor", "Primary segment", "Published pricing", "AI (Dec 2026)"],
    rows=[["Darwinbox", "Enterprise, 1,000+ employees", "Not published", "Sense, Super Agent; Cortex early access"],
          ["Keka", "SMB to mid-market", "Not published on site", "Copilot, MCP server; some coming soon"],
          ["greytHR", "SMB to mid-market", "Rs 3,495 / month for 50 (Essential)", "NAVOS assistant, paid plans"],
          ["Zoho", "SMB", "Payroll free to 10; from Rs 1,250 / org", "Zia assistant"],
          ["PeopleStrong", "Large enterprise, APAC", "AWS listing ~USD 10 PEPM bundle", "Jinie and Jinie MAAX agents"],
          ["ZingHR", "Enterprise, frontline verticals", "Not published", "Eight agents, status unstated"]],
    note="Sources: vendor pages and listings, accessed 31 Dec 2026. Zoho People per-user prices unverified.",
    say="First, the Indian landscape. Darwinbox serves enterprises above a thousand employees and is moving to its new Cortex AI platform, still in early access. Keka and greytHR serve small and mid-sized companies; greytHR publishes prices from three thousand four hundred and ninety five rupees a month for fifty employees and includes its NAVOS assistant on paid plans. Zoho offers payroll free for up to ten employees. PeopleStrong and ZingHR focus on large enterprises, and both announce several AI agents.")

add(type="table", chapter="Comparison", kicker="Vendor landscape: global", title="Four global vendors, and how they serve India",
    head=["Vendor", "Primary segment", "India payroll", "AI (Dec 2026)"],
    rows=[["Workday", "Enterprise, Gartner Leader", "Via partner: Neeyamo (announced Sep 2026)", "Illuminate agents, Flex Credits"],
          ["SAP SuccessFactors", "Enterprise, Gartner Leader", "Native Employee Central Payroll, separate licence", "Joule assistants and agents"],
          ["Rippling", "SMB to mid-market, global teams", "Native per Rippling: PF, ESI, income tax", "Rippling AI with human approval"],
          ["Deel", "Global hiring and EOR", "EOR from USD 599 / month; payroll for own entities", "AI Workforce, Akai agents"]],
    note="No vendor in this group published Labour Codes readiness material we could find. Pricing for Workday and SAP is quote-only.",
    say="Globally, Workday and SAP lead the enterprise market. Workday serves Indian payroll through a partner, Neeyamo, announced in September 2026, while SAP has its own India payroll sold as a separate licence. Rippling runs Indian payroll itself, covering provident fund, ESI and income tax by its own description. Deel focuses on global hiring, with employer of record services from five hundred and ninety nine dollars a month. None of these four published Labour Codes readiness material that we could find.")

MATRIX_NOTE = "Ratings from public vendor documentation accessed 31 Dec 2026; some cells low-confidence (see report Appendix A). Our column is a planned release, not a shipped feature."
OURS = {"Core HR": "R1", "Onboarding and exit": "R1", "Attendance (biometric, GPS)": "R1", "Leave": "R1", "Shift rostering": "R2",
        "India statutory payroll": "R2", "Multi-country payroll": "R3", "Expenses": "R2", "Recruitment": "R2", "Performance": "R2",
        "Learning": "R3", "Compensation": "R2", "HR helpdesk": "R2", "Engagement": "R3", "Contract labour compliance": "R2",
        "Workforce planning": "R3", "Analytics": "R2", "No-code workflow": "R1", "Mobile and vernacular": "R1",
        "AI assistant or agents": "R2", "Integrations and API": "R2", "Labour Codes readiness messaging": "R2"}

def load_matrix():
    txt = REPORT.read_text(encoding="utf-8")
    sec = txt.split("## Appendix A")[1]
    rows = []
    for line in sec.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 11 and all(re.fullmatch(r"[NAPLX]", c) for c in cells[1:]):
            rows.append(cells)
    return rows

VENDORS = ["Darwinbox", "Keka", "greytHR", "Zoho", "PeopleStrong", "ZingHR", "Workday", "SAP SF", "Rippling", "Deel", "HCM Intelligence"]
try:
    MROWS = load_matrix()
except (FileNotFoundError, IndexError):
    MROWS = []
if MROWS:
    for part, (a, b) in enumerate([(0, 8), (8, 15), (15, len(MROWS))]):
        rows = [r + [OURS.get(r[0], "Plan")] for r in MROWS[a:b]]
        names = ", ".join(r[0] for r in MROWS[a:b])
        add(type="matrix", chapter="Comparison", kicker=f"Feature matrix, part {part+1} of 3",
            title=["Core HR and workforce operations", "Pay, talent and service", "Workforce planning, platform and AI"][part],
            vendors=VENDORS, rows=rows, note=MATRIX_NOTE, matrix_part=part,
            say="")

add(type="cards", chapter="Comparison", kicker="What the matrix shows", title="Five gaps an India-first platform can fill", cols=1, cards=[
    ["1. Contract labour compliance", "No vendor documents principal-employer compliance: threshold tracking, licences, contractor wage evidence."],
    ["2. Labour Codes readiness", "Messaging is thin or blog-only; release notes confirming Code-driven payroll changes were not found."],
    ["3. Workforce and position planning", "Weak across Indian vendors; mostly higher-tier or newly announced."],
    ["4. Vernacular frontline mobile", "Evidenced for ZingHR only among the vendors reviewed."],
    ["5. Predictable AI pricing", "Global leaders meter AI through credits or units; Indian vendors bundle unevenly."]],
    say="The matrix points to five gaps. First, contract labour compliance: no vendor we reviewed documents principal employer features such as threshold tracking, licences and contractor wage evidence. Second, Labour Codes readiness is mostly blog posts rather than product documentation. Third, workforce and position planning is weak or sits in the top tiers. Fourth, vernacular frontline mobile is evidenced only for ZingHR. And fifth, AI pricing is unpredictable, with global leaders metering it through credits or units. These gaps map directly onto our launch segment.")
S.append(reuse("How vendors package AI today"))
S.append(reuse("Their established strength and our intended position"))
S.append(reuse("Six reasons a customer would switch"))

# ================================================================ BUSINESS VALUE
chapter("10", "Business value and evidence", "What the research says, and how we will prove it", "Value")
add(type="evidence", chapter="Value", kicker="Payroll and compliance", title="The cost of getting pay wrong",
    items=[["1 in 5", "payrolls contain errors (US survey)", "EY for Paycom, Oct 2026, vendor-commissioned"],
           ["USD 339", "average cost to fix one payroll error", "EY for Paycom, inflation-adjusted 2022 data"],
           ["12% a year", "EPF interest on late contributions, s.7Q", "EPF Act, per tribunal and court orders"],
           ["5% to 25%", "EPF damages a year by delay band, s.14B", "EPF Act, per tribunal and court orders"]],
    note="EPF Act sections cited; their status under the Code on Social Security awaits compliance sign-off. No India payroll error rate found; we will baseline it in pilots.",
    say="Now the business value. Start with pay. A US survey by EY, commissioned by Paycom, found errors in one in five payrolls and an average cost of three hundred and thirty nine dollars to fix each one. In India, late provident fund contributions attract twelve percent interest a year, plus damages of five to twenty five percent depending on the delay. We found no India specific payroll error rate, so we will measure it with pilot customers.")
add(type="evidence", chapter="Value", kicker="People and risk", title="Retention, engagement, hiring and security",
    items=[["18%", "India attrition in 2026", "Aon, Oct 2026, independent"],
           ["0.5x to 2x", "of salary to replace an employee", "Gallup estimate, circa 2019"],
           ["23%", "India employee engagement, a four-year low", "Gallup, May 2026, independent"],
           ["1.5 months", "median time to fill a role", "SHRM, independent"],
           ["INR 25.5 Cr", "average breach cost in India", "IBM 2026, as reported by Entrepreneur India"],
           ["USD 1.93M", "lower breach cost with extensive security automation", "IBM 2026, global"]],
    say="On people and risk: Aon puts Indian attrition at eighteen percent in 2026. Gallup estimates replacing an employee costs half to twice their annual salary, and puts Indian engagement at twenty three percent. SHRM reports a median of about one and a half months to fill a role. And IBM reports an average breach cost in India of twenty five and a half crore rupees, with extensive security automation reducing breach cost by almost two million dollars globally.")
add(type="table", chapter="Value", kicker="Published ROI studies", title="What HCM platforms report, and how to read it",
    head=["Study", "Result", "Basis"],
    rows=[["Forrester TEI for Dayforce, Jan 2026", "176% ROI, NPV USD 6.8M, payback under 6 months", "Composite 7,500 employees, 90% hourly; vendor-commissioned"],
          ["Forrester TEI for ADP Lyric", "259% ROI", "Composite organisation; vendor-commissioned"],
          ["Forrester TEI for Workday People Analytics", "331% ROI", "Composite organisation; vendor-commissioned"],
          ["Nucleus Research case studies", "96% to 205% ROI", "Individual customer cases"],
          ["Darwinbox", "No ROI study found", "Forrester Wave Q4 2025 Strong Performer, not ROI"]],
    note="Vendor-commissioned studies use composite organisations. We cite them as direction, not as a promise of our own results.",
    say="Published return on investment studies point the same way, but they need careful reading. Forrester's study for Dayforce reports a hundred and seventy six percent return and payback in under six months for a model company of seven and a half thousand mostly hourly workers. Studies for ADP and Workday report higher figures, and Nucleus case studies range from ninety six to two hundred and five percent. These are vendor commissioned and based on composite organisations, so we use them as direction, not as a promise.")
add(type="table", chapter="Value", kicker="Illustrative value model", title="A 1,000-employee, multi-state manufacturer",
    head=["Value lever", "Assumption (to validate in discovery)", "Illustrative annual value"],
    rows=[["Lower attrition", "18% baseline; avg salary Rs 4 lakh; replacement 0.5x salary; 2-point reduction", "20 fewer leavers x Rs 2 lakh = Rs 40 lakh"],
          ["HR administration", "10 HR staff at Rs 6 lakh; 20% of time freed by self-service and workflows", "Rs 12 lakh of capacity"],
          ["Statutory delay avoided", "PF of about Rs 60 lakh a month paid 2 months late once a year", "About Rs 1.7 lakh interest and damages avoided"],
          ["Overtime and attendance accuracy", "Measured in pilot against biometric and roster data", "To be measured, not assumed"],
          ["Payroll error reduction", "Measured in pilot via parallel runs", "To be measured, not assumed"]],
    note="Illustrative only, built from the cited figures and stated assumptions. Not a forecast or guarantee; each customer's case is built in discovery.",
    say="Here is an illustrative model for a one thousand employee manufacturer across several states. If attrition falls by two points from the eighteen percent baseline, and replacing someone costs half a salary of four lakh rupees, the company keeps about forty lakh rupees a year. Freeing a fifth of a ten person HR team's time is worth about twelve lakh rupees of capacity. Avoiding one two-month delay on provident fund saves about one point seven lakh rupees in interest and damages. Overtime accuracy and payroll error reduction we will measure in pilots rather than assume. This is an illustration with stated assumptions, not a forecast.")
add(type="cards", chapter="Value", kicker="How we will prove it", title="Value KPIs measured with every pilot customer", cols=3, cards=[
    ["Payroll accuracy", "Errors and re-runs per cycle; parallel-run differences explained"],
    ["Compliance timeliness", "PF, ESI, TDS paid and filed on time; notices received"],
    ["Time to hire and onboard", "Requisition to offer; offer to productive day one"],
    ["Attrition and engagement", "Monthly attrition by site; pulse scores; manager engagement"],
    ["Operations", "Overtime hours vs roster; contractor compliance gaps closed"],
    ["Adoption and service", "Mobile active users; HR tickets per 100 employees; resolution time"]],
    say="We will prove value with measurements, not claims. Every pilot customer gets a baseline and monthly tracking of payroll accuracy, compliance timeliness, time to hire and onboard, attrition and engagement, overtime against rosters and contractor compliance, and adoption and service metrics such as mobile active users and HR tickets per hundred employees.")

# ================================================================ COMMERCIAL
chapter("11", "Editions, pricing and onboarding", "Start small, expand naturally", "Commercial")
for t in ["One product, packaged by organisation size", "Base subscription plus active workers plus modules", "A small business is live the same day"]:
    S.append(reuse(t))

# ================================================================ DELIVERY
chapter("12", "Roadmap, risks and next steps", "A usable product early, a global platform over 24 months", "Delivery")
for t in ["Usable first, reliable next, global last", "Phases P0 to P11", "A governed team of human owners and specialist AI agents",
          "Three risks we manage from day one", "Next steps by team"]:
    S.append(reuse(t))
S.append(dict(V1[-1]))

# ---------------------------------------------------------------- matrix narration (built from the data)
SPEAK = {"SAP SF": "SAP", "Attendance (biometric, GPS)": "Biometric and GPS attendance"}
def matrix_say(s):
    vend = s["vendors"][:-1]
    sp = lambda v: SPEAK.get(v, v)
    lines = []
    for r in s["rows"]:
        cells = r[1:-1]; name = sp(r[0])
        nat = [sp(v) for v, c in zip(vend, cells) if c == "N"]
        miss = [sp(v) for v, c in zip(vend, cells) if c == "X"]
        if r[0].startswith("Labour Codes"):
            lines.append(f"Labour Codes readiness: published material only from {', '.join(nat[:-1])} and {nat[-1]}, mostly blogs and guides." if nat else "Labour Codes readiness: no published material found.")
        elif len(nat) == len(vend):
            lines.append(f"{name}: every vendor has it natively.")
        elif not nat:
            lines.append(f"{name}: no vendor documents a native capability.")
        elif len(nat) <= 3:
            lines.append(f"{name}: native only at {', '.join(nat[:-1]) + ' and ' + nat[-1] if len(nat) > 1 else nat[0]}.")
        else:
            lines.append(f"{name}: native at {len(nat)} of {len(vend)} vendors" + (f", not found for {', '.join(miss)}." if miss and len(miss) <= 3 else "."))
    by = {}
    for r in s["rows"]:
        by.setdefault(r[-1], []).append(sp(r[0]).replace("Labour Codes readiness messaging", "Labour Codes readiness"))
    plan = "; ".join(f"release {k[1:]}: {', '.join(v)}" for k, v in sorted(by.items()))
    return " ".join(lines) + f" Our targets for this group are {plan}."
for s in S:
    if s.get("type") == "matrix":
        s["say"] = ["Here is part one of the matrix: core HR and workforce operations. ",
                    "Part two covers pay, talent and service. ",
                    "Part three covers workforce planning, the platform and AI. "][s["matrix_part"]] + matrix_say(s)

SCENES = S

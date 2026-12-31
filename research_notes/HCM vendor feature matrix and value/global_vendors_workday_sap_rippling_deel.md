# Global HCM vendors: Workday HCM, SAP SuccessFactors, Rippling, Deel - module capability matrix with India focus (as of 31 Dec 2026)

Rating scale: NATIVE (vendor's own module, documented) / ADDON (separately licensed module or SKU) / PARTNER (via certified partner or marketplace) / LIMITED (basic only) / NOT FOUND (no evidence found; not a claim the capability is absent).

Evidence tag on every rating:
- [V] = verified this session from the cited page or search result (access date 2026-12-31).
- [U] = rating rests on the vendor's public product catalogue / long-standing module naming, but the page was NOT fetched in this session. Treat as provisional; re-check the URL before putting it on a slide. URLs for [U] rows are the vendor's top-level product pages and were not accessed this session.

Important caveat on commercial packaging: Workday and SAP license almost every module as a separate SKU on top of the core HCM subscription. So for those two, "NATIVE" means "vendor's own module"; most are commercially ADDON. Where the module is a separate SKU this is written as "NATIVE (ADDON SKU)". Rippling is explicitly modular (each product priced separately). Deel's Core HRIS is free; Engage, Workforce Planning, Payroll and EOR are paid.

## Q1. Workday HCM capability matrix

### Takeaway
Workday is a full-suite enterprise HCM with own modules for nearly every area; its India payroll is NOT native but delivered via partner, most recently "Workday Payroll provided by Neeyamo" (announced 23 Sep 2026) sold on a single Workday contract. AI agents are sold through Flex Credits.

### Cited Findings

| # | Area | Rating | Note | Source (access) |
|---|---|---|---|---|
| 1 | Core HR | NATIVE [U] | Workday Human Capital Management is the core object model | https://www.workday.com/en-us/products/human-capital-management/overview.html (not accessed) |
| 2 | Onboarding/offboarding | NATIVE [U] | Onboarding is part of HCM; Workday also announced AI agents across HR | same as above |
| 3 | Attendance/time, biometric/GPS | NATIVE (ADDON SKU) for time + GPS; PARTNER for biometric [V] | Workday Time Tracking offers native mobile, desktop and kiosk check-in, mobile geofencing (recommended radius >100 m); physical clocks integrate via APIs; no Workday source found naming biometric devices | https://www.workday.com/en-in/products/workforce-management/time.html ; https://doc.workday.com/admin-guide/en-us/workday-feature-descriptions/workday-workforce-management/future--time-tracking.html ; https://www.workday.com/content/dam/web/en-us/documents/datasheets/datasheet-workday-time-tracking.pdf (2026-12-31, via search summary) |
| 4 | Leave/absence | NATIVE [U] | Workday Absence Management | https://www.workday.com/en-us/products/human-capital-management/overview.html (not accessed) |
| 5 | Shift scheduling | NATIVE (ADDON SKU) [U] | Workday Scheduling under Workforce Management | https://www.workday.com/en-in/products/workforce-management/time.html (time page accessed; scheduling page not) |
| 6 | India payroll statutory | PARTNER [V] | "Workday Payroll provided by Neeyamo": India payroll inside the Workday experience, buyable through a single Workday contract; Neeyamo separately for implementation/managed service; "localized statutory updates" claimed but no statutes listed. Ramco Payce is also certified on Workday Global Payroll Connect | https://www.tribuneindia.com/news/business/neeyamo-brings-india-payroll-into-the-workday-experience/ (2026-12-31); https://www.ramco.com/press-release/ramco-payce-now-certified-with-workday-global-payroll-connect (search result only) |
| 7 | Multi-country payroll | NATIVE in a few countries + PARTNER elsewhere [V-partial] | Workday's strategy: native payroll in select countries, Global Payroll Connect for partner countries | https://blog.workday.com/en-us/2024/workdays-global-payroll-strategy-a-connected-hr-and-payroll-experience.html (search result only) |
| 8 | Expenses | NATIVE (Workday Financials SKU) [U] | Workday Expenses is part of Financial Management, not HCM | not accessed |
| 9 | Recruitment/ATS | NATIVE (ADDON SKU) [U] | Workday Recruiting; Workday also acquired HiredScore and Paradox (verify) | not accessed |
| 10 | Performance | NATIVE [V-partial] | Illuminate "Performance Agent" announced Sep 2025, availability "in 2026" | https://newsroom.workday.com/2025-09-16-Workday-Illuminate-TM-Expands-with-New-AI-Agents-for-HR,-Finance,-and-Industry (search result) |
| 11 | Learning | NATIVE (ADDON SKU) [U] | Workday Learning | not accessed |
| 12 | Compensation planning | NATIVE [U] | Workday Compensation / Advanced Compensation | not accessed |
| 13 | HR helpdesk/case | NATIVE (ADDON SKU) [U] | Workday Help (case management, knowledge base) | not accessed |
| 14 | Engagement/recognition | NATIVE (ADDON SKU, Peakon Employee Voice) for engagement; recognition PARTNER/LIMITED [U] | Peakon acquired 2021 | not accessed |
| 15 | Contingent/contract labour | NATIVE (VNDLY, ADDON) [U] | Workday VNDLY VMS; India-specific contract labour (CLRA) compliance NOT FOUND | not accessed |
| 16 | Workforce planning/position mgmt | NATIVE (Adaptive Planning SKU for headcount planning) [U] | Position management in core HCM | not accessed |
| 17 | Analytics/reporting | NATIVE [U] | Built-in reporting, Prism Analytics / People Analytics (ADDON) | not accessed |
| 18 | No-code workflow/config | NATIVE [U] | Business process framework; Workday Extend (ADDON) for custom apps | not accessed |
| 19 | Mobile incl. frontline | NATIVE [V] | Native mobile, kiosk check-in, geofenced clock-in | https://www.workday.com/en-in/products/workforce-management/time.html (2026-12-31, via search) |
| 20 | AI assistant/agents | NATIVE, credit-priced [V] | Workday Illuminate agents (HR, Finance, Industry); Flex Credits = prepaid wallet applied to agents/AI features, initial allotment included in subscription, renewed annually, consumed only in production. New agents announced Sep 2025 "available in 2026"; per-agent GA status as of Dec 2026 NOT verified | https://newsroom.workday.com/2025-09-16-Workday-Illuminate-TM-Expands-with-New-AI-Agents-for-HR,-Finance,-and-Industry ; https://blog.workday.com/en-sg/introducing-workday-flex-credits-smarter-more-flexible-way-access-ai-innovation.html (search results, 2026-12-31) |
| + | Integrations/API | NATIVE [U] | REST/SOAP APIs, Workday Integration Cloud, Global Payroll Connect | not accessed |
| + | India Labour Codes readiness | NOT FOUND [V] | Neeyamo announcement does not mention the Labour Codes | https://www.tribuneindia.com/news/business/neeyamo-brings-india-payroll-into-the-workday-experience/ |

- Workday named a Leader in the 2026 Gartner Magic Quadrant for Cloud HCM Suites for 1,000+ Employee Enterprises, eleventh consecutive year (press release 2 Sep 2026) - [Workday newsroom](https://newsroom.workday.com/2026-09-02-Workday-Named-a-Leader-in-2026-Gartner-R-Magic-Quadrant-TM-for-Cloud-HCM-Suites-for-1,000-Employee-Enterprises-for-Eleventh-Consecutive-Year)
- The Neeyamo release is a PRNewswire advertorial; Tribune disclaims accuracy - [Tribune India](https://www.tribuneindia.com/news/business/neeyamo-brings-india-payroll-into-the-workday-experience/)
- A Remote.com country guide suggests part of a Workday India service is delivered via partner Remote; single source, unclear scope - [workdaygo.remote.com](https://workdaygo.remote.com/country-guides/india)

### Inferences
- For India, Workday is a "global suite + partner payroll" proposition. A slide can honestly say "India payroll: partner (Neeyamo), single contract since Sep 2026".
- Biometric attendance for Indian factories/retail would need a third-party device vendor integrating through APIs.

### Gaps
- Per-agent GA status and Flex Credit pricing rates as of Dec 2026.
- Whether Workday Payroll-by-Neeyamo covers PT/LWF in all states, statutory returns (ECR, ESIC, Form 24Q/16) and Labour Codes wage-definition changes.
- Rows tagged [U] were not re-verified this session.

## Q2. SAP SuccessFactors capability matrix

### Takeaway
SAP is the only one of the four with a vendor-owned India payroll localisation (SAP SuccessFactors Employee Central Payroll, India country version, built on SAP HCM payroll). It has the broadest module set; AI is delivered through Joule assistants/agents (1H and 2H 2026 releases).

### Cited Findings

| # | Area | Rating | Note | Source (access) |
|---|---|---|---|---|
| 1 | Core HR | NATIVE [V] | Employee Central | https://www.sap.com/sea/products/hcm/employee-central-hris.html (search result, 2026-12-31) |
| 2 | Onboarding/offboarding | NATIVE (ADDON SKU) [V] | SuccessFactors Onboarding; Joule "Onboarding Assistant" in 2H 2026 | https://news.sap.com/?p=248372 (2026-12-31) |
| 3 | Attendance/time, biometric/GPS | NATIVE (Time Tracking / Time Management) + PARTNER for biometric [U] | SAP Time Tracking within Employee Central; biometric devices via partners (no SAP source found this session) | not accessed |
| 4 | Leave/absence | NATIVE [U] | Employee Central Time Off | not accessed |
| 5 | Shift scheduling | LIMITED / PARTNER [U] | SAP relies on partners (e.g., workforce scheduling on SAP Store) for advanced shift rostering; verify | not accessed |
| 6 | India payroll statutory | NATIVE (ADDON SKU) [V] | Employee Central Payroll is SAP's own cloud payroll; India-specific EC features (income tax declarations, proofs, advances, recoveries) documented in SAP blogs (2013, 2017); SAP KB 3785567 references India payroll objects (IN81, INWG, schema updates) but content not readable | https://sap.com/india/products/hcm/employee-central-payroll.html ; https://blogs.sap.com/2013/11/15/employee-central-localization-and-cloud-payroll-part-2/ ; https://blogs.sap.com/2017/07/17/what-is-localization-at-sap-successfactors/ ; https://userapps.support.sap.com/sap/support/knowledge/en/3785567 (search results) |
| 7 | Multi-country payroll | NATIVE (ADDON) [V] | SAP regional pages cite payroll localisation for ~60 countries, maintained by 100+ in-country product managers | https://www.sap.com/assetdetail/2025/01/c07745d2-ef7e-0010-bca6-c68f7e60039b.html (search result) |
| 8 | Expenses | ADDON (SAP Concur, separate product) [U] | Not part of SuccessFactors | not accessed |
| 9 | Recruitment/ATS | NATIVE (ADDON) [V] | SuccessFactors Recruiting plus SmartRecruiters (Winston Screen/Match/Companion/Interview, Interview Summary Agent) in 2H 2026 | https://news.sap.com/?p=248372 |
| 10 | Performance | NATIVE (ADDON) [U] | Performance & Goals | not accessed |
| 11 | Learning | NATIVE (ADDON) [V] | SuccessFactors Learning; Joule Learning Assistant | https://news.sap.com/?p=248372 |
| 12 | Compensation planning | NATIVE (ADDON) [U] | SuccessFactors Compensation | not accessed |
| 13 | HR helpdesk/case | NATIVE / PARTNER [U] | HR service delivery historically via SAP Service Cloud or partner (ServiceNow); verify current offering | not accessed |
| 14 | Engagement/recognition | PARTNER / ADDON [U] | Qualtrics partnership for surveys; recognition via partners | not accessed |
| 15 | Contingent/contract labour | ADDON (SAP Fieldglass) [U] | India CLRA-specific compliance NOT FOUND | not accessed |
| 16 | Workforce planning/position mgmt | NATIVE [U] | Position Management in EC; Workforce Planning | not accessed |
| 17 | Analytics/reporting | NATIVE [V-partial] | Report Builder referenced (Winston Match results reportable in Report Builder); People Analytics | https://news.sap.com/?p=248372 |
| 18 | No-code workflow/config | NATIVE [U] | MDF/Business Rules; SAP BTP for extensions (ADDON) | not accessed |
| 19 | Mobile incl. frontline | NATIVE [U] | SAP SuccessFactors Mobile | not accessed |
| 20 | AI assistant/agents | NATIVE [V] | Joule. 1H 2026: six Joule agents expected GA May 2026 incl. Payroll Agent, Payroll Explanation Agent, Payroll Validation Rule Agent. 2H 2026 (12 Oct 2026): Payroll Assistant, HR Operations Assistant, HR System Assistant, Onboarding Assistant, Learning Assistant, Career and Talent Development Assistant, all in "Joule Work". GA of 2H items not stated. AI pricing model not found in these sources | https://news.sap.com/2026/05/sap-successfactors-innovations-new-era-autonomous-hcm/ ; https://news.sap.com/?p=248372 ; https://enterprisedna.co/resources/news/sap-successfactors-joule-agentic-hr-1h-2026 |
| + | Integrations/API | NATIVE [U] | OData APIs, SAP Integration Suite (BTP) | not accessed |
| + | India Labour Codes readiness | NOT FOUND [V] | No SAP SuccessFactors document on Labour Codes located; only an unreadable KB article on India payroll schema updates | https://userapps.support.sap.com/sap/support/knowledge/en/3785567 |

- SAP named a Leader in the Gartner Magic Quadrant for HCM Suites for 1,000+ Employees for the 11th consecutive time (Sep 2026) - [SAP News](https://news.sap.com/2026/09/sap-leader-gartner-magic-quadrant-hcm-suites-1000-employees/)
- A SAP partner (SAVIC) calls the Payroll Explanation Agent the most impactful 1H 2026 feature for Indian HR teams; partner opinion - [SAVIC](https://www.savictech.com/insights/sap-successfactors-1h-2026-ai-payroll-agents-hr-india/)
- SAP Store lists Indian partner payroll apps too (e.g., FactoHR), showing a partner route also exists - [SAP Store](https://www.sap.com/mena-ar/products/erp/partners/version-systems-pvt-limited-factohr-payroll-software.html)

### Inferences
- On a slide, SAP is the "native India payroll among global suites" vendor, but it is a heavy, implementation-led product.

### Gaps
- Current (2026) India localisation feature list for ECP (PF/ESI/PT/LWF/TDS returns) and Labour Codes changes; requires SAP Help Portal / SAP Notes access.
- Joule pricing (AI units / bundled) not found.

## Q3. Rippling capability matrix

### Takeaway
Rippling is a modular all-in-one HR/IT/Finance platform aimed at SMB to mid-market; it markets India as a native local-payroll market (authorized payroll provider) plus EOR. Rippling AI launched 18 Mar 2026 with permission-scoped answers and human-approved actions.

### Cited Findings

| # | Area | Rating | Note | Source (access) |
|---|---|---|---|---|
| 1 | Core HR | NATIVE [V] | Rippling HRIS | https://www.rippling.com/products.md (search result, 2026-12-31) |
| 2 | Onboarding/offboarding | NATIVE [V] | Onboarding incl. device and app provisioning | https://www.rippling.com/platform/ai.md (2026-12-31) |
| 3 | Attendance/time, biometric/GPS | NATIVE (ADDON) for time; biometric NOT FOUND; GPS NOT FOUND this session [V] | Time & Attendance: clock in/out, local-law compliance | https://www.rippling.com/products.md |
| 4 | Leave/absence | NATIVE [U] | PTO management | not accessed |
| 5 | Shift scheduling | NATIVE (ADDON) [V] | Scheduling: shift breaks, labor plans, attendance monitoring | https://www.rippling.com/pricing (search result) |
| 6 | India payroll statutory | NATIVE (per vendor) [V] | "Authorized payroll provider for employees in India"; India listed among Local Payroll markets; withholds PF (12%), ESI (4.75%), income tax by slab; calculates and files taxes. PT, LWF, gratuity not mentioned on the guide (last updated 14 Jan 2025). Own Indian entity for payroll not stated | https://www.rippling.com/blog/how-to-pay-employees-in-india.md (2026-12-31); https://www.rippling.com/lp/paid-global-india |
| 7 | Multi-country payroll | NATIVE (ADDON) [V] | Global Payroll + EOR; AI page cites payroll actions in 185+ countries | https://www.rippling.com/en-CA/products/payroll/global-payroll ; https://www.rippling.com/platform/ai.md |
| 8 | Expenses | NATIVE (ADDON) [V-partial] | Corporate cards / spend referenced | https://www.rippling.com/platform/ai.md |
| 9 | Recruitment/ATS | NATIVE (ADDON) [V] | Recruiting with automation, AI and funnel analytics | https://www.rippling.com/products.md |
| 10 | Performance | NATIVE (ADDON) [V] | Performance management referenced | https://www.rippling.com/platform/ai.md |
| 11 | Learning | NATIVE (ADDON) [V] | LMS: compliance training, prebuilt courses, auto-enrolment, upload own | https://www.rippling.com/products.md |
| 12 | Compensation planning | NATIVE (ADDON) [V] | Compensation Bands with policy enforcement | https://www.rippling.com/products.md |
| 13 | HR helpdesk/case | LIMITED / NOT FOUND [V] | Employee self-service via Rippling AI; no dedicated case-management module found | https://www.rippling.com/platform/ai.md |
| 14 | Engagement/recognition | NATIVE (surveys) [U]; recognition NOT FOUND | Surveys product | not accessed |
| 15 | Contingent/contract labour | NATIVE for global contractors [V]; India contract labour (CLRA) NOT FOUND | Contractor payments from USD 30/month | https://www.rippling.com/lp/paid-global-payroll.md (search result) |
| 16 | Workforce planning/position | NATIVE (ADDON) [V] | Headcount Planning | https://www.rippling.com/products.md |
| 17 | Analytics/reporting | NATIVE [V] | AI-built reports/dashboards | https://www.rippling.com/platform/ai.md |
| 18 | No-code workflow/config | NATIVE [U] | Workflow Studio / custom objects | not accessed |
| 19 | Mobile incl. frontline | NATIVE [V-partial] | Hourly staff clock-in from mobile | https://www.rippling.com/products.md |
| 20 | AI assistant/agents | NATIVE [V] | Rippling AI (blog 18 Mar 2026), AI skills, AI automations (waitlist), Rippling AI in Slack, Rippling MCP; actions need human confirmation; data not used for training. Named discrete agents NOT FOUND; pricing NOT FOUND | https://www.rippling.com/blog/introducing-rippling-ai.md ; https://www.rippling.com/platform/ai.md |
| + | Integrations/API | NATIVE [V-partial] | Rippling MCP, plugins, IAM-connected apps, webhooks | https://www.rippling.com/platform/ai.md |
| + | India Labour Codes readiness | NOT FOUND [V] | India guide predates codes (Jan 2025) and does not mention them | https://www.rippling.com/blog/how-to-pay-employees-in-india.md |

- Rippling is hiring an India Payroll Operations Specialist in Bangalore requiring TDS, PT, EPF knowledge - suggests in-house India ops - [Rippling ATS](https://ats.rippling.com/rippling/jobs/aebf8907-a8d4-463e-b1c9-6d6831f6f878)
- Pricing: Global payroll from USD 35/employee/month (own entity), contractors from USD 30/month (marketing page; verify) - [Rippling](https://www.rippling.com/lp/paid-global-payroll.md)

### Inferences
- Rippling's India story targets foreign companies with Indian employees, not Indian-headquartered frontline-heavy employers (no evidence of biometric, CLRA, state LWF/PT coverage).

### Gaps
- Biometric device integration, GPS geofencing, PT/LWF state coverage, statutory returns, Labour Codes changes.

## Q4. Deel capability matrix

### Takeaway
Deel is an EOR/global-payroll-first platform with a free Core HRIS and paid Engage (performance, learning), Workforce Planning and compensation tiers. In India it runs EOR through its own Indian entity (per Deel) from USD 599/month and payroll for own-entity customers. AI Workforce agents launched (beta Aug 2025, broad launch Mar 2026); Akai agentic platform May 2026.

### Cited Findings

| # | Area | Rating | Note | Source (access) |
|---|---|---|---|---|
| 1 | Core HR | NATIVE (free) [V] | Org chart, reporting, workflows, time-off policies, roles/permissions free | https://deel.com/hr-platform (search result, 2026-12-31) |
| 2 | Onboarding/offboarding | NATIVE [V] | Onboarding with tax document collection; onboarding AI agent orders equipment | https://www.deel.com/hiring/employees/India/ (2026-12-31); https://www.deel.com/blog/big-deel-recap-2026/ |
| 3 | Attendance/time, biometric/GPS | LIMITED [V-partial]; biometric/GPS NOT FOUND | Time-off tracking documented; shift time-clock with biometric not found | https://www.deel.com/hiring/employees/India/ |
| 4 | Leave/absence | NATIVE [V] | Time-off policies; PTO agent | https://deel.com/hr-platform ; https://www.deel.com/blog/big-deel-recap-2026/ |
| 5 | Shift scheduling | NOT FOUND [V] | No evidence found | - |
| 6 | India payroll statutory | NATIVE via own entity for EOR; NATIVE (per vendor) Global Payroll/PEO for own-entity customers [V] | EOR fee from USD 599/month; employer cost estimate 13.1% of basic + fixed fees; covers EPF 12% + 0.5% admin, EDLI INR 75/month, ESI 3.25% (<INR 21,000), LWF INR 100/yr, gratuity, old/new tax regimes. Labour Codes not mentioned. Product naming (Global Payroll vs PEO) inconsistent across Deel pages | https://www.deel.com/hiring/employees/India/ (2026-12-31); https://www.deel.com/blog/employer-of-record-india/ |
| 7 | Multi-country payroll | NATIVE (core business) [V-partial] | EOR + Global Payroll; country count not verified this session | https://www.deel.com/hiring/employees/India/ |
| 8 | Expenses | NATIVE (expense reimbursements in payroll/EOR) [U] | not verified this session | - |
| 9 | Recruitment/ATS | NATIVE (Deel Hire, ADDON) [V-partial] | G2 lists "Deel Hire" | https://www.g2.com/products/deel-hire/features (search result) |
| 10 | Performance | ADDON (Deel Engage) [V] | Goals/OKRs, review cycles; Engage ~USD 22/person/month on top of Core HR (third-party listing; verify) | https://www.deel.com/plp/performance-v2/ ; https://www.deel.com/plp/engage-overview-v2/ |
| 11 | Learning | ADDON (Deel Engage LMS) [V] | Global LMS built into HR system | https://www.deel.com/plp/engage-learning-v2/ |
| 12 | Compensation planning | ADDON (Elite tier) [V] | Elite tier adds compensation management | https://www.deel.com/solutions/hr/ (search result) |
| 13 | HR helpdesk/case | NOT FOUND [V] | - | - |
| 14 | Engagement/recognition | ADDON (surveys in Advanced tier) [V]; recognition NOT FOUND | - | https://www.deel.com/solutions/hr/ |
| 15 | Contingent/contract labour | NATIVE (contractor management is Deel's origin) [U]; India CLRA NOT FOUND | - | - |
| 16 | Workforce planning/position | ADDON (Deel Workforce Planning, Elite tier) [V] | Headcount, cost, scenario modelling, role approvals | https://www.deel.com/solutions/hr/ |
| 17 | Analytics/reporting | NATIVE (in free core) [V] | Reporting in free core | https://deel.com/hr-platform |
| 18 | No-code workflow/config | NATIVE [V] | Workflows in free core; Akai agentic workflow platform (May 2026) | https://deel.com/hr-platform ; https://www.cpapracticeadvisor.com/2026/05/12/deel-launches-agentic-workflow-platform-akai/183249/ |
| 19 | Mobile incl. frontline | NATIVE app [U]; frontline features NOT FOUND | - | - |
| 20 | AI assistant/agents | NATIVE [V] | "AI Workforce": beta Aug 2025 (waitlist signals), expanded at The Big Deel Mar 2026 (hiring, onboarding, payroll, IT, compliance, PTO, custom benefits agent); first B2B HR/payroll app in ChatGPT; Akai by Deel (12 May 2026). Pricing NOT FOUND; GA status mixed | https://www.deel.com/blog/big-deel-recap-2026/ ; https://www.cpapracticeadvisor.com/2025/08/25/deel-rolls-out-ai-workforce-for-payroll-and-hr-teams/167801/ ; https://www.cpapracticeadvisor.com/2026/05/12/deel-launches-agentic-workflow-platform-akai/183249/ |
| + | Integrations/API | NATIVE [U] | Public API, HRIS/accounting integrations | not accessed |
| + | India Labour Codes readiness | NOT FOUND [V] | India hiring page lists pre-code statutory items only | https://www.deel.com/hiring/employees/India/ |

### Inferences
- Deel competes for "foreign company hiring in India" (EOR), not for Indian enterprise attendance/payroll operations.

### Gaps
- Biometric/GPS attendance, shift scheduling, PT coverage (not listed on India page), Labour Codes updates, AI pricing.

## Q5. India payroll model and Labour Codes readiness (cross-vendor), segment, implementation time, pricing

### Takeaway
India payroll: SAP = native (own localisation, separate SKU); Workday = partner (Neeyamo, single Workday contract since Sep 2026; Ramco certified on GPC); Rippling = native per vendor marketing (authorized payroll provider); Deel = native via own Indian EOR entity plus payroll for own-entity customers. None of the four had a public, findable statement of India Labour Codes readiness (codes in force 21 Nov 2025). India pricing is quote-only for Workday and SAP; Rippling and Deel publish USD starting prices.

### Cited Findings
- The four Labour Codes came into force on 21 Nov 2025; a uniform "wages" definition (basic + DA + retaining allowance at least 50% of total remuneration) shifts PF, gratuity, leave encashment and overtime bases - [EY alert](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/alerts-hub/2025/11/new-labour-codes-implemented-across-the-country-effective-21-november-2025.pdf); [PayrollOrg](https://payroll.org/news-resources/news/news-detail/2025/12/17/india-s-new-labour-codes-are-in-force-payroll-teams-must-act)
- Sources frame the 50% rule differently (allowance cap vs basic-pay floor); EY notes ambiguity on salary components - [TechRepublic](https://www.techrepublic.com/article/india-labour-codes-payroll-impact/); [EY](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-in/alerts-hub/2025/11/new-labour-codes-implemented-across-the-country-effective-21-november-2025.pdf)
- No Labour Codes readiness statement found from Workday/Neeyamo, SAP SuccessFactors, Rippling or Deel - searches this session (see Q1-Q4 rows).
- Pricing evidence: Deel EOR India from USD 599/month - [Deel](https://www.deel.com/hiring/employees/India/); Rippling global payroll from USD 35/employee/month - [Rippling](https://www.rippling.com/lp/paid-global-payroll.md); Rippling's India guide says pricing depends on employees, frequency and add-ons and routes to a demo - [Rippling](https://www.rippling.com/blog/how-to-pay-employees-in-india.md); Workday and SAP: no public price found (quote-only).
- Segment: Workday and SAP are Gartner MQ Leaders for 1,000+ employee enterprises (Sep 2026) - [Workday](https://newsroom.workday.com/2026-09-02-Workday-Named-a-Leader-in-2026-Gartner-R-Magic-Quadrant-TM-for-Cloud-HCM-Suites-for-1,000-Employee-Enterprises-for-Eleventh-Consecutive-Year); [SAP](https://news.sap.com/2026/09/sap-leader-gartner-magic-quadrant-hcm-suites-1000-employees/). Gartner abstract dated 31 Aug 2026 - [Gartner](https://www.gartner.com/doc/8319653)
- One secondary source lists 2026 MQ Leaders as Workday, Oracle, SAP, Dayforce, UKG; Darwinbox lone Challenger; Rippling and Deel not listed (single source, unverified) - [Dutch IT Channel](https://www.dutchitchannel.nl/research/759480/gartner-belicht-cloud-hcm-suites-spelers)
- Rippling and Deel: SMB/mid-market and global-distributed teams (inferred from product positioning and free/low-entry pricing above).

### Inferences
- Honest slide framing: global suites are strong on breadth and AI; India-specific depth (state PT/LWF, CLRA contract labour, biometric attendance, Labour Codes wage restructuring) is either partner-delivered or not publicly evidenced. That is the gap an India-first product can claim, provided it is phrased as "no public evidence found" not "absent".
- Darwinbox (Indian vendor) appearing as MQ Challenger means "India-native" competitors also exist at enterprise grade.

### Gaps
- Implementation time: no vendor-published or reliable independent figures were found this session for any of the four. Do not put numbers on a slide without a source (commonly cited ranges for Workday/SAP of many months are anecdotal and were not verified).
- India-rupee pricing for any vendor: not found.
- G2 ratings were not collected this session.
- Many module rows are [U]; a follow-up pass should fetch each vendor product page before publication.

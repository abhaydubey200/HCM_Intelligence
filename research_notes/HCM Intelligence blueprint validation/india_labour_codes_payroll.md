# India Labour Codes and Payroll Statutory Requirements (as of 31 Dec 2026)

Method note: Official sites (pib.gov.in, labour.gov.in) returned HTTP 403 to automated fetch, so most points below rest on law-firm, Big-4 and legal-publisher summaries (EY, KPMG, BDO, Nishith Desai, HSF Kramer, SCC Online) plus regulatory trackers. Every figure must be re-verified against the Gazette / MoLE PDF before it is coded into a rules engine. Points that come only from commercial blogs or trackers are marked [secondary-low].

## 1. Commencement status: Codes, Central Rules, State Rules

### Takeaway
All four Codes commenced on 21 Nov 2025. Final Central Rules under all four Codes were notified on 8 May 2026 (some trackers say 8-9 May), but they apply only where the Centre is the "appropriate government". State rules are patchy: as of late 2026 only roughly 7 to 9 states/UTs have final rules under all four Codes, so a multi-state employer runs on a mix of Code + Central Rules + state final rules + legacy state rules.

### Cited Findings
- The Code on Wages 2019, IR Code 2020, Code on Social Security 2020 and OSH&WC Code 2020 took effect on 21 November 2025 — [KPMG India blog, Dec 2025](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html); [HSF Kramer](https://www.hsfkramer.com/notes/employment/2025-posts/india-labour-codes-implemented-a-landmark-reform)
- The Codes replaced and consolidated 29 central labour laws — [MoLE/PIB release hosted on labour.gov.in](https://labour.gov.in/sites/default/files/pib2192463.pdf) (fetch blocked; figure from search snippet)
- At commencement, final Central and State rules were not yet notified; existing rules continue where they do not conflict with the Codes — [KPMG India](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html)
- The EPF & MP Act 1952 had not been repealed as of KPMG's Dec 2025 note and remained in force until notified otherwise — [KPMG India](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html)
- Draft Central Rules were published on 30 Dec 2025 — search summary of [Business Standard](https://www.business-standard.com/india-news/centre-notifies-final-ir-wage-code-rules-issues-model-standing-orders-126050801633_1.html) / [Bar & Bench](https://www.barandbench.com/law-firms/view-point/the-next-phase-of-workforce-compliance-what-the-newly-notified-central-labour-rules-mean-for-employers)
- Final Central Rules notified 8 May 2026 under all four Codes; "immediately applicable" to establishments where the Central Government is the appropriate government — [EY PAS Alert, 10 May 2026](https://www.ey.com/en_in/technical/alerts-hub/2026/05/final-rules-published-by-central-government-under-new-labour-codes)
- Rule names reported: Code on Wages (Central) Rules 2026, Social Security (Central) Rules 2026, OSH&WC (Central) Rules 2026, Industrial Relations (Central) Rules 2026; Model Standing Orders 2026 for mining, manufacturing and services also issued — [Business Standard](https://www.business-standard.com/india-news/centre-notifies-final-ir-wage-code-rules-issues-model-standing-orders-126050801633_1.html) (via search summary)
- Central Rules apply mainly to central-sphere establishments (banking, insurance, telecom, mines, air transport, railways, CPSUs); multi-state organisations must follow Central COSS Rules — [BDO India alert, 12 May 2026](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- MoLE FAQs state the Central Rules apply only where the Centre is the appropriate government — [Bar & Bench](https://www.barandbench.com/law-firms/view-point/the-next-phase-of-workforce-compliance-what-the-newly-notified-central-labour-rules-mean-for-employers)
- Wage-related clarifications/exclusions proposed in the draft rules were NOT retained in the final rules — [EY](https://www.ey.com/en_in/technical/alerts-hub/2026/05/final-rules-published-by-central-government-under-new-labour-codes); [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- MoLE FAQ sets: an FAQ set dated 30.12.2025 and an additional set dated 16.03.2026 — search summary of [Bombay Chamber compilation](https://bombaychamber.com/wp-content/uploads/2026/03/a4ccf4c6d97c4f1f36a6d83f8c64213d.pdf); official FAQ page at [labour.gov.in FAQs](https://labour.gov.in/en/faqs-labour-codes)
- State status (tracker, last checked 24 Nov 2026) [secondary-low]: all four final in Gujarat and Uttar Pradesh (UP Wages final 12 Aug 2026; SS and OSH final 27 Aug 2026); Maharashtra Wage Rules 2026 final 5 Nov 2026, others draft; Karnataka IR final 23 Jan 2026, SS/OSH draft; Telangana, Haryana, Delhi, Tamil Nadu at draft; Kerala and West Bengal had published no drafts as of July 2026 — [Remunance tracker](https://remunance.com/blog/labour-codes-state-tracker/)
- Business Today list (20 Nov 2026) of states/UTs with final rules under all four Codes: Andhra Pradesh, Arunachal Pradesh, Bihar, DNH&DD, Gujarat, Lakshadweep, Puducherry (omits UP) — cited in [Remunance tracker](https://remunance.com/blog/labour-codes-state-tracker/)
- Another tracker reports, as on 20 Dec 2026, 8 states/UTs final under all four Codes; final Wages Rules in 16 jurisdictions, IR 14, SS 12, OSH 13; Maharashtra Wages, IR and SS notified between 5 Nov and 1 Dec 2026; Delhi IR on 8 Dec 2026 — search summary of trackers (e.g. [labourcodesadvisor](https://labourcodesadvisor.com/state-rules/), [ksmg](https://ksmg.co/explainers/labour-codes/labour-code-state-rules-tracker)) [secondary-low; conflicts with Remunance on Maharashtra]

### Inferences
- The rules engine must resolve "appropriate government" per establishment (central vs state sphere) and then select rule-sets per Code per state with effective-from dates; a single national rule-set is wrong.
- State status is moving monthly; store it as data (jurisdiction x code x status x gazette ref x effective date), not code.

### Gaps
- Official Gazette numbers (G.S.R.) for the four Central Rules not captured (official sites blocked).
- No authoritative state-by-state list; trackers conflict (count ranges 7 to 11). Needs verification per state gazette.
- Whether the EPF & MP Act 1952 / ESI Act 1948 are now formally superseded by COSS Chapters III/IV, and the status of an "EPF Scheme 2026" (one source mentions a 29 June 2026 "biggest overhaul" notification — [Moneylife](https://www.moneylife.in/article/lessons-from-the-past-161-choosing-an-employer/article/epfos-biggest-overhaul-in-70-years-what-changed-why-it-matters-and-what-comes-next/81689.html)) was not verified.

## 2. Wage definition and the 50% rule

### Takeaway
One "wages" definition applies across all four Codes from 21 Nov 2025: basic + DA + retaining allowance, with excluded components capped at 50% of total remuneration and any excess added back. MoLE FAQs (per secondary summaries) say the test is monthly and applies without any further circular. The exact denominator is contested between summaries.

### Cited Findings
- Wage definition (basic pay, DA, retaining allowance; allowances above 50% of remuneration added back) effective 21 Nov 2025, no further circular needed (FAQ 46-49) — [SGC compilation of MoLE FAQs, 7 Dec 2026](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/)
- 50% test applied monthly (FAQ 24); basic + DA must be at least 50% of remuneration (FAQ 67) — [SGC](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/)
- Remuneration in kind counts up to 15%; food coupons included; car lease, housing, insurance premiums and employer NPS excluded; reimbursements, ESOPs, performance incentives and one-time leave encashment excluded — [SGC](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/) [secondary; verify against FAQ text]
- Denominator conflict: one summary says only statutory components (employer PF/pension, statutory bonus) are included; another says it includes overtime, employer PF and statutory bonus but excludes gratuity and ESI — [SCC Online](https://www.scconline.com/blog/post/2026/04/26/ministry-faqs-four-labour-codes-india-2026/); [Petpooja blog](https://blog.petpooja.com/finance-compliance/march-mole-faq-labour-codes-decoded/)
- Detailed wage exclusions in the draft SS Rules were dropped from the final Rules; employers to rely on the Codes and Ministry FAQs — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- Gratuity calculated on new wages for exits on or after 21.11.2025; employers to recompute past-service liability (FAQ 106-107) — [SGC](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/)

### Inferences
- Payroll needs a per-month "wage-for-Codes" computation: classify each pay component (included / excluded / in-kind / outside remuneration), compute exclusions vs 50% of remuneration, add back excess. That derived "Code wage" feeds PF (subject to ceiling), gratuity, bonus eligibility/computation, leave encashment and retrenchment compensation. Component classification must be configurable and versioned because FAQ interpretation is unsettled.
- PF impact is limited for employees already above the PF wage ceiling unless the employer contributes on full wages.

### Gaps
- Official MoLE FAQ PDFs not read directly; FAQ numbering above is per SGC.
- No clarification found on whether the 50% test is per employee per month vs annual for variable pay; treat as unsettled.

## 3. Gratuity

### Takeaway
Fixed-term employees are eligible after one year (vs five years for permanent); gratuity computed on the new wage definition; ceiling remains INR 20 lakh; payable within 30 days.

### Cited Findings
- Fixed-term employees eligible after one year of service; computed on revised wage definition — [KPMG India](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html); [Business Today](https://www.businesstoday.in/personal-finance/news/story/new-labour-codes-2025-who-will-now-qualify-for-gratuity-after-one-year-of-service-instead-of-five-503630-2025-11-25)
- Cap remains INR 20 lakh; payable within 30 days (not within the 2-day F&F window) — [SGC](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/)
- Fixed-term employment has no maximum duration — [SGC](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/)

### Inferences
- Engine must support employment-type-specific eligibility (permanent 5 yrs; FTE 1 yr), and a 30-day payment SLA separate from F&F.

### Gaps
- Whether the 15/26 formula is unchanged and whether "one year" for FTEs requires a 240-day test (one snippet hints at 240 days, truncated) — unverified.

## 4. Code on Social Security: gig/platform workers, ESIC, EPFO, e-Shram

### Takeaway
Aggregators owe 1-2% of annual turnover capped at 5% of amounts paid/payable to gig/platform workers (Sec 114(4)); final Central SS Rules add self-assessment, provisional contribution and return procedures and 45-day worker registration. ESIC is now pan-India (district notifications still rolling), 10+ employees mandatory, voluntary below 10, single-employee coverage for hazardous work. EPF wage ceiling raised to INR 25,000 from 17 Sep 2026.

### Cited Findings
- Sec 114(4): aggregator contribution not less than 1% and not more than 2% of annual turnover, capped at 5% of amounts paid/payable to gig and platform workers — [Chambers article](https://chambers.com/articles/epf-compliance-in-the-gig-economy-is-indias-new-social-security-framework-enough); [Business Standard](https://www.business-standard.com/industry/news/gig-workers-welfare-aggregators-turnover-contribution-125112101188_1.html)
- SS (Central) Rules 2026 add self-assessment, provisional contribution and final returns for aggregator contributions — search summary of [Chambers/Mondaq](https://www.mondaq.com/epf-compliance-in-the-gig-economy-is-indias-new-social-security-framework-enough/1831806)
- Aggregators must register gig/platform workers on the designated portal within 45 days — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- Draft rules proposed eligibility of 90 days with one aggregator or 120 days across aggregators in a financial year; survival into final rules not confirmed — [The Quint](https://www.thequint.com/news/breaking-news/centre-sets-90-day-rule-gig-workers-strike-social-security-benefits-latest) (search summary)
- Karnataka's separate state gig-worker Act levies a 1-5% welfare fee on payouts — [Mondaq](https://www.mondaq.com/india/constitutional-administrative-law/1759312/social-security-for-gig-workers-in-india-do-central-and-state-laws-signal-higher-costs-for-online-platforms)
- ESIC: voluntary for fewer than 10 employees; mandatory for hazardous industries regardless of size — [KPMG India](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html)
- ESIC coverage extended to entire area of 25 Madhya Pradesh districts from 1 Oct 2026, showing district-wise rollout continues — [indianpaycalculator (secondary-low)](https://indianpaycalculator.in/govt-news/esic-coverage-25-mp-districts-oct-2026); see also [Corpseed](https://www.corpseed.com/law-update/esi-coverage-expansion-october-2026)
- ESIC clarified schools, colleges and hospitals in Maharashtra are covered — [SCC Online, 5 Aug 2026](https://www.scconline.com/blog/post/2026/08/05/esic-clarifies-esi-coverage-educational-medical-institutions-maharashtra/)
- Creche facility or creche allowance of at least INR 500/month/child (Central SS Rules) — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- EPF: see section 6.

### Inferences
- If the product serves aggregators, it needs a separate turnover-based levy computation and a gig-worker registry distinct from employee payroll; the rate per aggregator category requires a central notification that was not found.
- ESIC applicability must be driven by establishment location (district coverage date) plus headcount plus hazardous flag.

### Gaps
- No notified aggregator rate (within 1-2%) per category, nor a notified gig-worker scheme with contribution mechanics, was found.
- e-Shram linkage obligations for employers not researched (not found in sources read).
- ESIC wage threshold and rates: sources say threshold stays INR 21,000 ([SGC](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/)); 0.75%/3.25% rates not re-verified in this pass.

## 5. Working hours, overtime, leave, women, appointment letters, wages timing

### Takeaway
Central sphere: 8 h/day, 48 h/week; OT at not less than 2x; OT cap 144 h/quarter; earned leave after 180 days worked; carry-forward cap 30 days with encashment on demand; women permitted on night shifts with consent and safety; mandatory appointment letters; F&F wages within 2 working days.

### Cited Findings
- Overtime at not less than twice the normal rate under both CoW and OSH&WC; CoW OT applies to employees whose minimum wage is fixed under the Code — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- Central sphere: 8 h/day, 48 h/week; OT cap 144 h/quarter; 15-30 min fractions count as 30 min — [SGC](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/)
- Earned leave requires 180 days worked; carry-forward up to 30 days; excess encashable on demand at calendar year-end — [SGC](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/); encashment on request also per [KPMG](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html)
- Women may work in all establishments and night shifts, subject to consent and safety measures — [KPMG](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html)
- Appointment letters mandatory for all employees — [KPMG](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html)
- Wages due within two working days of removal, dismissal, retrenchment or resignation — [KPMG](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html)
- National floor wage: Centre to notify; states cannot fix minimum wages below it; method prescribed in Central Rules but skill-category limits not yet notified — [KPMG](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html); [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- Lay-off/retrenchment/closure government approval threshold raised from 100 to 300 workers; standing orders apply at 300+ workers — [KPMG](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html); [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- Worker re-skilling fund: 15 days' last drawn wages per retrenched worker, deposited within 10 days, transferred to worker within 45 days — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- Damage-recovery deductions: final rules require intimation only to the employee (draft required inspector intimation) — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- Free annual health check-ups for workers above a specified age (40+ in dock/building/construction per Central OSH Rules) — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)

### Inferences
- Time/attendance must compute OT by quarter against a jurisdiction-configurable cap with rounding rules; F&F workflow needs a 2-working-day SLA with working-day calendars per state.
- Leave accrual rule (1 day per 20 days worked under legacy law) not confirmed for Codes; keep configurable.

### Gaps
- State-specific hours/OT caps (states may differ from central 144 h/quarter); leave accrual ratio under the Codes; floor wage amount (not notified).
- Section number for 2-day F&F (believed CoW s.17(2)) not verified.

## 6. PF, ESI, PT, LWF, Income Tax (TDS)

### Takeaway
PF wage ceiling raised from INR 15,000 to INR 25,000 effective 17 Sep 2026 (S.O. 5109(E)), with split-month treatment for September 2026. ESI threshold INR 21,000. Income-tax Act 2025 effective 1 April 2026 ("Tax Year" concept; s.192 -> s.392; Form 16 -> Form 130; Form 24Q -> Form 138; Form 12BB -> Form 124). Slabs for Tax Year 2026-27 unchanged from FY 2025-26. PT and LWF lists are state-specific and no authoritative 2026 consolidated source was found.

### Cited Findings
- PF wage ceiling INR 25,000 per month via S.O. 5109(E) dated 17 Sep 2026 under COSS s.2(89), superseding S.O. 2702(E) dated 29 May 2026 (which prescribed INR 15,000); Cabinet approval per PIB release 16 Sep 2026; followed a Jan 2026 Supreme Court direction — search summary of [SCC Online, 19 Sep 2026](https://www.scconline.com/blog/post/2026/09/19/labour-ministry-notifies-25000-wage-ceiling-under-social-security-code/) and [Nishith Desai, 21 Sep 2026](https://www.nishithdesai.com/research-and-articles/hotline/hr-law-hotline/raising-the-epfo-bar-central-government-increases-the-wage-ceiling-to-inr-25000-15634); [News On AIR, 16 Sep 2026](https://newsonair.gov.in/govt-raises-epf-wage-ceiling-from-rs-15000-to-rs-25000-per-month/)
- At the new ceiling, 12% employee contribution rises from INR 1,800 to INR 3,000/month with matching employer increase; EPF/EPS split still applies; ~51 lakh more workers covered — [Nishith Desai](https://www.nishithdesai.com/research-and-articles/hotline/hr-law-hotline/raising-the-epfo-bar-central-government-increases-the-wage-ceiling-to-inr-25000-15634)
- EPFO transition: September 2026 contributions split, 1-16 Sep at INR 15,000 ceiling, 17-30 Sep at INR 25,000 — search summary of [KS&K](https://ksandk.com/labour-employment/epf-wage-ceiling-25000-employer-compliance/) [verify with EPFO circular]
- Existing EPF members excluded from EPS with wages INR 15,000-25,000 need to be made EPS members — [StaffNews FAQ](https://www.staffnews.in/2026/10/revision-of-epfo-statutory-wage-ceiling.html) [secondary-low]
- ESI ceiling remains INR 21,000; bonus ceiling remains INR 21,000 — [SGC](https://www.sgcms.com/regulatory-updates/mole-faq-compilation-all-four-codes-central-sphere/)
- Income-tax Act 2025 effective 1 April 2026; Income-tax Rules 2026 notified 20 Mar 2026 (G.S.R. 198(E)); "Tax Year" replaces previous year/assessment year — [Zoho Payroll Academy](https://www.zoho.com/in/payroll/academy/taxes-and-compliance/new-income-tax-act-2025.html); official [Salient features PDF](https://www.incometaxindia.gov.in/documents/d/guest/english-salient-features-of-new-income-tax-act-pdf)
- Transition: earlier of payment or credit decides which Act applies (pre-1 Apr 2026 -> 1961 Act) — [Income Tax Dept TDS compliance FAQ](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20tds%20compliance-faq); [Zoho](https://www.zoho.com/in/payroll/academy/taxes-and-compliance/new-income-tax-act-2025.html)
- Section mapping: 192 -> 392; 80C -> s.123 read with Schedule XV (INR 1.5 lakh unchanged); Chapter VI-A -> Chapter VIII (ss.122-154) — [Zoho](https://www.zoho.com/in/payroll/academy/taxes-and-compliance/new-income-tax-act-2025.html); [Taxguru](https://taxguru.in/?p=1036926)
- Forms: Form 16 -> Form 130 (from Tax Year 2026-27; FY 2025-26 Form 16 still under old Act); Form 24Q -> Form 138; Form 12BB -> Form 124; new Form 122 declaration (regime choice, prior employer income/TDS, HP loss, TCS) — [Zoho](https://www.zoho.com/in/payroll/academy/taxes-and-compliance/new-income-tax-act-2025.html); [Business Today](https://www.businesstoday.in/personal-finance/tax/story/new-income-tax-act-2025-explained-12-key-tax-forms-changing-from-april-1-2026-530661-2026-05-10); [ClearTax](https://cleartax.in/s/tds-and-tcs-changes-from-april-2026)
- Due dates: TDS deposit by 7th of next month (March by 30 April); Form 138 Q1 31 Jul, Q2 31 Oct, Q3 31 Jan, Q4 31 May; Form 130 by 15 June — [Zoho](https://www.zoho.com/in/payroll/academy/taxes-and-compliance/new-income-tax-act-2025.html)
- Budget 2026 kept slabs unchanged under both regimes for 2026-27 — [BW Legal World](https://www.bwlegalworld.com/article/budget-2026-keeps-income-tax-slabs-unchanged-for-fy-2026-27-591689); [Zoho](https://www.zoho.com/in/payroll/academy/taxes-and-compliance/new-income-tax-act-2025.html)
- New regime slabs: 0-4L nil; 4-8L 5%; 8-12L 10%; 12-16L 15%; 16-20L 20%; 20-24L 25%; >24L 30%; rebate up to INR 60,000 for income up to INR 12 lakh (not for NRIs); standard deduction INR 75,000 (new) / INR 50,000 (old); old regime basic exemption INR 2.5 lakh — search summaries of [Tata Capital](https://www.tatacapital.com/blog/wealth-services/personal-income-tax-slabs/), [BankBazaar](https://vicky.bankbazaar.com/tax/income-tax-slabs.html) [secondary; one source wrongly states INR 50,000 new-regime SD; verify against Finance Act 2026]
- PT and LWF: applicability, rates, frequency vary by state; no reliable consolidated 2026 list; LWF 2026 rates confirmed by one source only for Haryana, Maharashtra, West Bengal, Tamil Nadu, Goa, Chandigarh, Odisha — [Taxguru LWF 2026](https://taxguru.in/corporate-law/labour-welfare-fund-2026-payroll-months-amounts-change-state.html); [Apni Law](https://www.apnilaw.com/resources/professional-tax-by-state-which-states-levy-it/)

### Inferences
- The PF engine needs date-effective ceilings with intra-month proration (the Sept 2026 split is a real test case), EPS eligibility re-evaluation when ceilings change, and support for contributions on full wages.
- The tax engine needs dual-Act support keyed on earlier of credit/payment date, versioned section/form references, and Tax Year 2026-27 outputs as Form 130/138.
- PT/LWF should be a per-state data table maintained by a compliance content team with gazette references.

### Gaps
- EPS 8.33% contribution cap at new ceiling (8.33% of 25,000 = 2,083) and any government EPS subsidy change (a 15 Oct 2026 notification on government EPS contribution was mentioned but not verified) — not confirmed.
- EDLI/admin charges at new ceiling not verified. ESI 0.75%/3.25% not re-verified this pass.
- Surcharge/cess, marginal relief, and old regime slabs beyond basic exemption not verified from primary text.
- Authoritative PT state list and slabs not obtained.

## 7. Statutory filings, portals, registers, inspection

### Takeaway
Central Rules prescribe electronic-capable registers (Form I employee register, Form IV wages/OT/deductions, Form V wage slip, Form IX attendance-cum-muster roll) and an inspector-cum-facilitator model. Unified return / Shram Suvidha specifics were not found.

### Cited Findings
- Registers/forms: Form I employee register; Form IV register of wages, OT, advances, fines, deductions; Form V wage slip; Form IX attendance register cum muster roll; Form (ii) service record under standing orders — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)
- Inspector-cum-facilitator referenced in rules (draft required intimation of damage deductions to the inspector-cum-facilitator) — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)

### Inferences
- Product should generate Forms I, IV, V, IX natively from payroll/attendance data, versioned per jurisdiction.

### Gaps
- Single registration / single return mechanics, Shram Suvidha portal role, filing frequencies and due dates under Central Rules, and EPFO ECR/ESIC portal format changes post-Codes were not found in this pass.

## 8. Contract labour under the OSH Code

### Takeaway
Contract labour provisions apply to establishments/contractors with 50+ contract labour (previously 20); contractor licence under s.47 valid five years; core-activity engagement prohibited with exceptions; principal employer liability for wages/benefits.

### Cited Findings
- Threshold 50 contract labourers in preceding 12 months (from 20), s.45; licence under s.47 valid five years; s.49 bars contractors charging workers fees — search summaries of [KS&K](https://ksandk.com/labour-employment/contract-labour-licensing-osh-code/) and [India Briefing](https://www.india-briefing.com/news/india-contract-labour-laws-osh-code-47641.html/)
- Sources conflict on licence model: an all-India single five-year licence vs work-specific licence — same search summaries [unsettled]
- Core-activity prohibition with exceptions; contract workers' wages/benefits aligned; principal employer liable — [KPMG](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html)
- Central OSH Rules enhance principal employer/contractor obligations on wages, minimum bonus, settlements, experience certificates and common licensing — [BDO](https://www.bdo.in/en-gb/insights/alerts-updates/alert-final-central-rules-notified-under-all-four-labour-codes)

### Inferences
- A vendor/contractor workforce module is needed with headcount tracking against the 50 threshold per establishment, licence registry with expiry, and principal-employer wage-payment verification.

### Gaps
- Final licence model and fee schedule under Central OSH Rules 2026 not verified from primary text.

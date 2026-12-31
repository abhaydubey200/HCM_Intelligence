---
description: Verify a statutory rule or compliance claim against primary sources
argument-hint: <rule, rate or claim, plus country/state>
---

Use the `india-compliance-specialist` agent (or `localisation-architect` for non-India) to verify: $ARGUMENTS

Return:
- Verdict: Verified | Changed | Unverified | Interpretation required.
- Statutory source: act, section/rule, notification number and date, URL, access date.
- Effective dates and applicability (state, size, worker type, wage band).
- Formula, rounding and a worked example.
- Test vectors for `qa-engineer`.
- Whether qualified legal/payroll review is required before release (it is, for anything customer-facing).

Update `docs/country-packs/<country>/rules.md` and the regulatory calendar.

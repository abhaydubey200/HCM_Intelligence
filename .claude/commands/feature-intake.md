---
description: Classify a new product request and route it to the right agents
argument-hint: <request description>
---

Classify this request for HCM Intelligence: $ARGUMENTS

1. Use the `product-strategist` agent to produce:
   - Problem statement and persona/workspace.
   - Class: Core | Configuration | Industry pack | Country pack | Premium module | Integration | Enterprise extension. Explain why it is not a customer-specific fork.
   - Domain (D01-D24), edition, target release (R1/R2/R3).
   - Draft requirement ID and Given/When/Then acceptance criteria.
   - Out of scope.
2. If the class is Country pack or touches statutory rules, also consult `india-compliance-specialist` or `localisation-architect`.
3. If it touches personal data, list the data categories for `security-privacy-officer`.
4. Output the routing plan using the standard plays in `docs/operating-model/agent-team.md`.
5. Append the request to `docs/backlog/intake-log.md`.

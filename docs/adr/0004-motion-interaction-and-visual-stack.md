# ADR-0004: Motion, interaction, physics and 3D visual stack

Status: Proposed (founder direction 2027-01-01: premium UI, advanced motion, real physics and interactive graphics; founder accepts by merging)
Date: 2027-01-01
Deciders: Founder; ux-designer, frontend-engineer, supply-chain-security-engineer
Traces to: CLAUDE.md section 2 (Frontend), docs/engineering/motion-and-interaction.md

## Context
The founder wants the product to look and feel like India's best software: premium UI and UX, motion graphics, interactive graphics and real physics. The users who decide whether the product is good are payroll admins on payroll day, managers approving on phones, and frontline workers punching attendance on low-end Android over weak networks. For them, premium means fast, clear and trustworthy first; motion must serve that, never slow it. The frontend is React 19, TypeScript strict and Vite (ADR-0003).

## Decision
Adopt motion by tier, with a library per job and nothing loaded where it is not used.

| Tier | Where | Allowed | Library (verified on npm 2027-01-01) |
|---|---|---|---|
| T0 Product core | Payroll, attendance, leave, forms, tables, approvals | CSS transitions; layout, enter and exit, shared-element and gesture motion at 100 to 300 ms | `motion` 15.1.0 (MIT), `@use-gesture/react` 10.3.1 (MIT) |
| T1 Moments | Onboarding, empty states, payroll completed, success and error states, mobile punch confirmation | Vector animation, state-machine illustrations, line art that answers the pointer | `@rive-app/react-canvas` 4.45.0 (MIT), `@lottiefiles/dotlottie-react` 0.22.6 (MIT), Hairline figures |
| T2 Showcase | Marketing site, product tours, demo tenant, proposal and sales material, executive workforce visualisations | 3D, real-time physics, scroll-driven storytelling, shaders | `three` 0.188.0 (MIT), `@react-three/fiber` 9.8.2 (MIT), `@react-three/drei` 10.7.9 (MIT), `@react-three/rapier` 2.2.0 (licence to confirm from its repository; engine `@dimforge/rapier3d-compat` 0.21.0 Apache-2.0), `matter-js` 0.20.0 (MIT) for 2D physics, `lenis` 1.3.32 (MIT) for smooth scroll on marketing pages only |

Not adopted now:
- GSAP 3.15.1 is published under the GSAP Standard "no charge" licence, not an open-source licence. It is used only after `legal-contracts-advisor` reviews the licence terms for a commercial SaaS; until then, use `motion`.
- Astryx (Meta design system) is a candidate, not the design system. Adopting it would add StyleX and replace our own tokens, so it needs its own evaluation and ADR.

## Business reason
A product that feels crafted wins demos and trust against Darwinbox, Keka and Zoho, and motion explains state changes (what was approved, what moved, what failed) better than text alone. Spending that effort where it sells (T2) and where it reassures (T1) while keeping the daily core fast (T0) gives the premium impression without a payroll-day performance cost.

## Engineering justification
- One motion library in the app core avoids two animation runtimes fighting over the same elements.
- Heavy 3D and physics bundles are route-split and lazy-loaded, so product routes never download them.
- Every library here is React 19 compatible by its published peer ranges (`@react-three/fiber` 9.8.2 declares react >=19 <19.4; we are on 19.3).

## Alternatives considered
- Motion everywhere, including 3D in the app: rejected; low-end devices and payroll-day load.
- No motion beyond CSS: rejected; does not meet the founder's product direction and loses clarity in transitions.
- GSAP as the single library: strong tooling, but licence review first.

## Performance implications
Budgets and device tests in the standard. Animate only `transform` and `opacity` in T0. T2 scenes pause when off screen and when the tab is hidden, and fall back to a static image below a capability threshold.

## Security implications
New npm dependencies under the dependency policy: exact versions in the lock file, Dependabot, npm audit in CI. No third-party CDN scripts at run time; assets (Rive, dotLottie, 3D models) are self-hosted and reviewed. No personal data in animation assets, analytics of interactions, or shader uniforms.

## Operational implications
Visual regression tests for key screens (Playwright) with animations disabled; reduced-motion run of the end-to-end suite.

## Cost implications
All adopted libraries are free. Rive and LottieFiles editors have paid tiers; use their free tiers until a designer needs more.

## Migration plan
Nothing to migrate. Add each library in the pull request that first uses it, not in advance.

## Rollback plan
Each tier is optional; removing a library removes its effects and the static fallback remains.

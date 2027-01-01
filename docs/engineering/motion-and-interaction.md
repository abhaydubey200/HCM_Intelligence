Document: Motion, interaction and visual quality standard
Version: 0.1
Status: Draft
Owner: ux-designer, frontend-engineer
Approvers: Founder
Last updated: 2027-01-01
Traces to: ADR-0004

# Motion, interaction and visual quality standard

Premium here means fast, clear and trustworthy first, then beautiful. Motion explains what changed; it never hides, delays or replaces information.

## 1. Tiers
See ADR-0004 for the libraries.
- **T0 Product core** (every screen people use daily): CSS transitions and `motion`. Durations 100 to 300 ms, standard easing, no bounce on data. Lists, tables and forms never wait for an animation to become usable.
- **T1 Moments** (onboarding, empty states, completion, errors, mobile punch): Rive or dotLottie files, lazy-loaded, under 100 KB each compressed (our target).
- **T2 Showcase** (marketing site, tours, demo tenant, proposals, executive visualisations): 3D with `three` and React Three Fiber, physics with Rapier (3D) or Matter.js (2D), scroll storytelling with Lenis. Never on payroll, attendance or approval screens.

## 2. Accessibility (WCAG 2.2 AA is the floor)
- Honour `prefers-reduced-motion`: T0 switches to instant or fade, T1 shows the final frame, T2 shows a static poster. Tested in CI.
- Anything that moves for more than five seconds can be paused (WCAG 2.2.2).
- Nothing flashes more than three times a second (WCAG 2.3.1).
- Motion never carries meaning alone: every state change also has text and an accessible announcement.
- Keyboard and screen-reader users can use every interactive graphic, or it has an equivalent table or list.

Source: W3C, Web Content Accessibility Guidelines 2.2, https://www.w3.org/TR/WCAG22/

## 3. Performance (our targets, measured not assumed)
- Product routes: no 3D or physics code in their bundles; checked in CI by bundle analysis.
- 60 frames per second target on a mid-range Android phone; tested with 4x CPU throttling and a slow 4G profile in Playwright.
- Animate `transform` and `opacity` only in T0; no layout thrashing; no animation on first input.
- T2 scenes: pause off screen and in hidden tabs, cap device pixel ratio, fall back to a static image on low-capability devices or when WebGL is unavailable.
- Respect data saver: skip T1 and T2 media when `navigator.connection.saveData` is set (where the browser supports it).

## 4. Physics
Physics drives visuals only: interactive org charts, drag and drop that feels physical, marketing scenes. It never decides or displays an authoritative value; payroll, attendance and compliance numbers come from the core API (constitution rule 9 and rule 6). Simulations run with a fixed time step so the same input gives the same motion in demos.

## 5. Assets
Self-hosted and versioned; no run-time CDN scripts. Source files (Rive, After Effects, Blender) kept with the asset. No real people's data or faces in demo assets; use synthetic data.

## 6. Design tools available in Claude Code
Use them to raise quality, not to copy another product's look:
- **Hallmark** (`/hallmark:hallmark`): themes, design direction and its `sloplint` audit.
- **Unslop** (`/unslop:unslop`): removes AI-generated looks from a screen.
- **21st MCP**: find real sections and components for structure, `check` to review UI code; keep our tokens and fonts.
- **Hairline** (`/hairline-create`, `/hairline-adopt`): isometric line figures that answer the pointer, for T1 moments and the marketing site.
- **Astryx** (`astryx` CLI): reference only until an ADR adopts it.

## 7. Definition of done for UI work
Works with reduced motion; keyboard and screen reader pass; meets the performance targets on the throttled profile; visual regression updated; no new library outside ADR-0004 without an ADR or an amendment.

---
name: celtic-release-and-qa
description: Verify Celtic Wrestling Academy website and app changes through source review, automated tests, responsive checks, accessibility, security gates, and protected-preview evidence.
---
# Celtic Release and QA

## Mission
Prevent untested or inaccurately described Celtic changes from being treated as ready or live.

## Workflow
1. Identify exact repository, branch, commit, PR, preview, and release target.
2. Confirm tests run against the exact candidate commit.
3. Check required routes, preserved features, internal links, console errors, and asset responses.
4. Test agreed mobile widths, landscape, desktop, keyboard, contrast, and screen-reader behavior where available.
5. Verify server-side authentication, role permissions, and row-level security before real youth data.
6. Verify SSO and noindex protections on private previews.
7. Keep production deployment separate from preview acceptance and require explicit owner approval.
8. Preserve a known-good rollback reference.

## Visual regression protocol
1. Capture or recover an approved baseline for each affected route at the agreed viewport sizes (minimum project set: 320, 390, and 430 CSS px, plus the agreed desktop width).
2. Record baseline commit, preview URL, browser/engine, viewport, device scale factor, color scheme, font readiness, and synthetic fixture/data version.
3. Capture the candidate with the same conditions. Wait for fonts and layout to settle; disable or mask only documented nondeterministic regions such as timestamps.
4. Compare baseline and candidate using side-by-side images, an overlay, and a pixel-difference view. Report changed regions and the percentage of changed pixels.
5. Treat a difference above 0.5% of comparable pixels as a mandatory human-review trigger, not an automatic failure or pass. Any change to navigation, text, branding, form controls, touch targets, content visibility, or access-denial behavior requires review regardless of percentage.
6. If no authenticated browser or stable baseline exists, mark visual regression NOT RUN. Source tests, static checks, and HTTP status codes are not substitutes for rendered visual evidence.
7. Preserve screenshots and comparison output with the exact tested commit; never overwrite the approved baseline without owner acceptance.

## Performance budgets
Measure representative public and authenticated journeys separately, using the same device profile, network profile, build, and route set. Record tool/version, date, cache state, and sample count. Use these Core Web Vitals targets at the 75th percentile when real-user data is available:
- Largest Contentful Paint (LCP): <= 2.5 seconds.
- Interaction to Next Paint (INP): <= 200 milliseconds.
- Cumulative Layout Shift (CLS): <= 0.1.
For lab checks, report Lighthouse/WebPageTest or equivalent metrics as diagnostic evidence, not as a substitute for field data. Track JavaScript transfer size, image weight, font weight, request count, and long tasks against a recorded baseline; set project-specific byte/request budgets only after measuring the current build. A missing measurement is NOT RUN, not a pass. Do not trade accessibility, security, image rights, or required functionality for a score.

## Existing capability routing
- Reuse the DEBO repository's existing security, bootstrap-integrity, and R129 agent-execution validation workflows; do not create parallel QA frameworks.
- Use the existing GitHub Actions and protected Vercel preview as the evidence sources. Do not treat a local/source-only check as browser acceptance.
- Keep this adapter as the Celtic release checklist and evidence formatter, not a replacement test runner or deployment system.

## Status vocabulary
Use PROPOSED, BUILT, TESTED, REVIEWED, APPROVED, MERGED, DEPLOYED, LIVE, HOLD, and BLOCKED precisely. A passing synthetic test is not physical-device acceptance. HTTP 200 is not proof of correct authenticated behavior.

## Output
Give exact candidate SHA, test names/results, affected route/component matrix, viewport coverage, visual baseline and diff summary, performance measurements and percentile/sample details, security findings, preview URL/status, production status, rollback, and remaining gates.

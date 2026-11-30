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

## Existing capability routing
- Reuse the DEBO repository's existing security, bootstrap-integrity, and R129 agent-execution validation workflows; do not create parallel QA frameworks.
- Use the existing GitHub Actions and protected Vercel preview as the evidence sources. Do not treat a local/source-only check as browser acceptance.
- Keep this adapter as the Celtic release checklist and evidence formatter, not a replacement test runner or deployment system.

## Status vocabulary
Use PROPOSED, BUILT, TESTED, REVIEWED, APPROVED, MERGED, DEPLOYED, LIVE, HOLD, and BLOCKED precisely. A passing synthetic test is not physical-device acceptance. HTTP 200 is not proof of correct authenticated behavior.

## Output
Give exact candidate SHA, test names/results, viewport coverage, security findings, preview URL/status, production status, rollback, and remaining gates.

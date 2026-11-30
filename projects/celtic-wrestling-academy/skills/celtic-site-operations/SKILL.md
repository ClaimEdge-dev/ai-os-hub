---
name: celtic-site-operations
description: Maintain and improve the existing Celtic Wrestling Academy website and family-facing experience. Recover the canonical repository, design decisions, routes, and release checkpoint before proposing or changing anything.
---
# Celtic Site Operations

## Mission
Improve the existing Celtic Wrestling Academy website without creating a duplicate website, CRM, database, tournament engine, or project brain.

## Required workflow
1. Recover the canonical Celtic repository, current branch, open pull requests, latest accepted preview, release gates, and rollback.
2. Inspect existing pages, routes, components, styles, tests, and integration links before proposing a new feature.
3. Classify each requested change as reuse, repair, extend, or genuinely new.
4. Preserve the approved Celtic brand system and responsive behavior.
5. Make the smallest reversible change on a review branch.
6. Run relevant tests and compare the exact tested commit with the proposed review commit.
7. Report source status, test status, preview status, and production status separately.

## Existing capability routing
- Delegate generic website recovery, build planning, and shared implementation patterns to the existing `universal-website-factory` when it is reviewed and available. Its current registry entry is DRAFT, so do not assume runtime installation.
- Keep this adapter as the Celtic-specific project boundary: repository, routes, approved design, family/coach/athlete/tournament journeys, and release constraints.
- Reuse the existing GitHub/Vercel workflow and current Celtic components. Never create another site, CMS, CRM, or deployment project to solve a local issue.

## Constraints
- No production release or public deployment without explicit approval.
- Never bypass SSO, authentication, repository protections, or deployment quotas.
- Do not introduce remote scripts, unapproved form endpoints, browser persistence, or outbound network calls where the current site contract prohibits them.
- Keep separate product tracks (Celtic site, WrestlingOS, Level Up) isolated unless an owner-approved architecture change says otherwise.
- Never fabricate athlete statistics, registrations, rankings, events, or facility claims.

## Output
Provide changed paths, commit/PR, test evidence, preview evidence, unresolved gates, rollback path, and next action.

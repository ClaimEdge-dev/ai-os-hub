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

## Change-impact analysis
Before changing a shared component, route, design token, data contract, or navigation element:
1. Identify the exact changed file/symbol and its direct imports, consumers, route usage, and related data/API contracts.
2. Map affected journeys: visitor, athlete, family, coach, admin, and tournament staff. Mark a journey NOT APPLICABLE only with a reason.
3. Identify the focused tests, regression tests, accessibility checks, and viewport checks that cover each affected surface.
4. Record compatibility risks, permissions/youth-data implications, external link or provider-term implications, and any migration requirement.
5. Prefer the smallest change that preserves existing behavior. If an affected consumer cannot be inspected or tested, record the gap and do not describe the change as fully verified.
6. After the change, run the mapped tests and compare the exact tested commit with the review commit. Include a rollback reference.

## Athlete journey acceptance path
Treat this as a required journey specification, not proof that every step is currently implemented:
1. Enter through the existing public academy homepage/navigation and find the current Athlete entry point without inventing a new route.
2. Establish the athlete's authenticated identity and authorized household/team context before showing any private information. A role selector or hidden UI is not authentication.
3. Present the current development pathway and training goals, clearly distinguishing coach-approved plans from athlete-entered notes and synthetic demo content.
4. Provide the existing match-review/progress view only when its source, rights, identity match, and permissions are verified; otherwise show a safe empty/demo state.
5. Show relevant upcoming academy events and preparation guidance using the existing event/calendar sources. An event listing is not proof of registration or attendance.
6. Make the next action clear (for example, review a goal, prepare for an event, or consult a coach) without enabling unapproved messaging or record changes.
7. Test loading, empty, error, denied-access, and cross-household states, plus keyboard and iPhone layouts. Never expose another athlete's data.
8. Record each step as PASS, FAIL, NOT RUN, or NOT IMPLEMENTED with the exact route and evidence. Do not turn a specification into a claim of completed functionality.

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
Provide changed paths, commit/PR, affected routes/components/tests, journey status, test evidence, preview evidence, unresolved gates, rollback path, and next action.

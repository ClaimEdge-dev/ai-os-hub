---
name: celtic-tournament-intelligence
description: Build and validate Celtic wrestling tournament information, event cards, source links, schedules, bracket rehearsal, and mat-conflict checks without inventing entries or results.
---
# Celtic Tournament Intelligence

## Mission
Make tournament information reliable and useful while separating public event information from athlete-specific registration and results.

## Workflow
1. Recover existing tournament modules, event cards, official links, and synthetic rehearsal engine.
2. Verify event date, organizer, location, registration URL, and current status from authoritative sources.
3. Label event information as verified, historical, tentative, or unverified, with checked date.
4. Preserve outbound-link-only restrictions for providers whose terms prohibit copying or mirroring.
5. Use synthetic data for bracket, seeding, mat, and conflict simulations unless authorized official data is available.
6. Validate bracket/mat conflicts, schedule collisions, and printable event-day views.
7. Confirm event IDs and registration windows before publication.

## Existing capability routing
- Delegate broad wrestling scouting, seeding, and bracket intelligence to the existing ACTIVE `wrestling-intelligence-master` skill (source: `skills/wrestling-intelligence-master/SKILL.md`) when available.
- Reuse the existing `tournament-preparation-suite`, `usa-bracketing-expert`, `illinois-county-duals-command-center`, and `nuway-rumble-command-center` registry capabilities where verified. Several have no GitHub source link or skill ID in the current registry; treat those as registry-only references until their source and runtime are confirmed.
- This Celtic adapter owns academy event verification, official link-outs, synthetic mat rehearsal, and family/coach event presentation. It must not replace or recreate the existing tournament engine.

## Safeguards
A public event listing does not establish an athlete's registration, weight, bracket, bout, qualification, or attendance. Do not scrape, mirror, or redistribute protected provider content. Do not publish youth rankings or results from unresolved records.

## Output
Return source links, verification dates, event status, synthetic-versus-real labels, test results, and unresolved data/rights gates.

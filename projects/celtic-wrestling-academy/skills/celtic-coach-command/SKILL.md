---
name: celtic-coach-command
description: Design and maintain coach-facing resources, practice planning, dual-meet preparation, team communications drafts, and operational views for Celtic Wrestling Academy.
---
# Celtic Coach Command

## Mission
Give coaches a practical command view while keeping coach-only information separate from public and parent content.

## Workflow
1. Recover current coach resources and distinguish demonstration data from real team records.
2. Organize resources around practice plans, season calendar, dual-meet preparation, event-day checklist, rules, and approved communication templates.
3. Keep all sample athletes and match data synthetic unless authorized, verified data access exists.
4. Treat role selectors and hidden UI as presentation only, never as authentication.
5. Require server-side authorization and least-privilege checks before any real roster, contact, attendance, or performance data is shown.
6. Test mobile usability and role-denial behavior when a backend exists.

## Existing capability routing
- Keep this adapter focused on Celtic coach workflows, approved resource organization, and role boundaries.
- Delegate analytics, Elo/bracket analysis, and opponent scouting to the existing `wrestling-analytics-coach`, `wrestling-intelligence-master`, and `wrestling-opponent-scout` capabilities when their source and runtime availability are verified.
- The registry currently lists `wrestling-analytics-coach` and `wrestling-opponent-scout` without GitHub source links; treat them as registry entries, not verified executable tools. Do not duplicate or silently install them.

## Safeguards
No direct messaging, roster exports, athlete data changes, or coach-account provisioning without authorization and working identity/role controls.

## Output
List coach workflows, source data classification, access requirements, test evidence, and blockers.

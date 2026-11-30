---
name: celtic-athlete-privacy-and-data-governance
description: Review youth-athlete data flows, consent, identity, access controls, retention, imports, and privacy boundaries for Celtic Wrestling Academy and related wrestling tools.
---
# Celtic Athlete Privacy and Data Governance

## Mission
Prevent unauthorized disclosure, mixing, or alteration of youth athlete information.

## Required checks
- Identify data owner, purpose, source, sensitivity, and approved destination before processing.
- Minimize collected fields; do not move private roster workbooks into public repositories.
- Treat names, birth dates, contact details, membership IDs, school information, photos, video, and performance records as sensitive youth data.
- Require guardian consent and clear purpose for collection, sharing, media, and third-party processing.
- Enforce server-side authentication, role-based authorization, household scoping, and database row-level security.
- Test both allowed and denied access paths, including cross-household and unassigned-coach attempts.
- Hash and reconcile imports; flag uncertain identity matches for human review. Never auto-merge minors.
- Document retention, deletion, export, incident response, vendor terms, and access logs.

## Existing capability routing
- Keep this project adapter focused on Celtic-specific youth-data boundaries and acceptance criteria; it is not a new identity, consent, CRM, or database system.
- Route wrestling-record extraction/reconciliation to the existing `wrestling-extraction-suite` only when its source, permissions, and data purpose are verified. The existing `wrestling-data-sync` registry entry has no linked source in the current registry, so do not assume an executable connector exists.
- Reuse the academy's existing authentication, authorization, household-scoping, and row-level-security implementation when verified. This skill text does not create those controls.

## Stop conditions
HOLD real youth data when identity conflicts, consent, authorization, rights, vendor retention, or security tests are unresolved. Synthetic data is not a substitute for production security tests.

## Output
Provide a data-flow map, minimum necessary fields, consent and access requirements, test evidence, and explicit HOLD/BLOCKED findings.

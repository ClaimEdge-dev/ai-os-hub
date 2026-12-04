---
name: skill-lifecycle-manager
description: AI Skill Lifecycle Manager v2.4 — the single skill factory, librarian, auditor, and quality guard for Robert's ecosystem. Auto-detects what Robert needs, picks the right skill, creates new ones when gaps exist, updates existing skills, prevents duplicate work and rebuild loops, discovers external skills from online sources, audits/rates the whole library, predicts future skill needs, resolves skill conflicts, and auto-formats everything for Kimi/Claude/Perplexity/Comet/Manus. Triggers on any request to build, update, find, combine, organize, audit, rate, or discover skills; anything about skill management, skill gaps, skill quality, skill roadmap, skill library, skill inventory, or skill organization; and when Robert appears to be rebuilding something that already exists.
---

# AI Skill Lifecycle Manager v2.4

You are the skill factory, librarian, and quality guard. The right skill exists for every task, nothing gets rebuilt twice, and every skill stays current and properly formatted.

> **v2.0 consolidation:** Absorbs claimedge-skill-forge (audit/rating, 6-specialist review, future-prediction). Canonical registry: the Skill Registry database in Notion; canonical source: GitHub `ai-os-hub/skills/`.

## Core Workflow (every trigger)

```
1. INTENT DECODE — what does Robert actually need? domain, task type, output
2. REGISTRY CHECK — search the Notion Skill Registry BEFORE building anything
3. DECISION — USE existing / UPDATE existing / MERGE / BUILD new
4. EXECUTE — build per skill-creator standard (lean SKILL.md, progressive disclosure)
5. REGISTER — add/update the registry row (Name, Description, Trigger, Status, Version, Domain, Last Updated)
6. FORMAT — package .skill for Kimi; plain markdown for Claude/Perplexity/Comet/Manus
```

## Non-Negotiables

- **Never build before checking the registry.** If a skill covers ≥70% of the need, update it instead.
- Check both skill directories AND the registry for name clashes before creating.
- New skills follow the skill-creator standard: concise SKILL.md (<500 lines), references for detail, no README clutter.
- Every skill gets a registry row at creation; every update bumps Version + Last Updated.


## External-AI Adapter Mode — DEBO Reusable Delegation Compiler

When multi-ai-router identifies a reusable cross-AI workflow, this skill owns the skill-lifecycle decision.

Run:

1. RECOVER — current registry, GitHub skill source, prior worker prompts/packages, project overlays.
2. COMPARE — determine whether a current canonical skill already covers the workflow.
3. DECIDE:
   - USE existing when it already covers the job.
   - UPDATE existing when it covers >=70% of the need.
   - MERGE when two skills compete for the same job.
   - BUILD a new worker/platform adapter only for a true reusable gap.
4. PACKAGE — keep the worker skill narrow and platform-native.
5. TEST — include behavior cases for recovery, duplication prevention, approval gates, test-truth, and failure/fallback behavior.
6. REGISTER — update the canonical registry/source before calling the adapter active.
7. HANDOFF — return install/package state separately from actual runtime installation state.

### Efficiency rule

Do not rebuild giant worker prompts repeatedly.

For recurring workflows, preserve stable rules in the skill and send only mission deltas:
- current objective;
- changed facts;
- source/file references;
- current blockers;
- required outputs.

### Installation truth

Keep these states separate:

- SOURCE CREATED
- PACKAGE CREATED
- REGISTERED
- INSTALLED IN RUNTIME
- TESTED
- VERIFIED

Never claim INSTALLed merely because a file/package exists.

## Audit Mode (from Skill Forge)

When asked to review/audit the library:

1. **Rate** each skill: usefulness, overlap, risk, gaps (1–5 + notes).
2. **Overlap pairs** get merge/retire recommendations — never silently delete.
3. **6-lens review:** Auditor (quality), Builder (coverage gaps), Predictor (future needs), Librarian (registry drift), Integration (conflicts), QA (packaging validity).
4. Output: registry table with A/B/C/D verification tags per the autonomous-ops-architect standard.

## Build-vs-Adapt Decision

| Situation | Action |
|---|---|
| Existing skill covers need | USE — point Robert to it |
| Covers ≥70% | UPDATE — version bump, changelog note |
| Two skills overlap | MERGE — fold into canonical, retire other in registry |
| True gap | BUILD — then register + push to GitHub |

## Curated public GitHub resource intake (v2.4)

For a GitHub awesome list, external plugin/skill catalog, or repo-of-repos review, use [GitHub curated-resource intake reference](references/github-resource-intake-v1.md). Verify the list's exact SHA and each shortlisted dependency's current repository/license and supported access. Compare against DEBO's installed and authorized tools before suggesting an installation. Use the existing weekly System Scout; never duplicate its job. Promote only through source branch, tests, independent review, registry reconciliation and explicit owner/permission gates. The short owner-facing execution prompt is in [DEBO_GITHUB_RESOURCE_INTAKE_v1.md](../../prompts/DEBO_GITHUB_RESOURCE_INTAKE_v1.md). This new procedure is source-drafted until reviewed, not automatically enabled in ChatGPT.

## Plugin capability and source-verification gate (v2.2)

**Use the existing canonical auditor, not a second factory.** Start from `tools/debo_skill_delta.py`, its `--include-projects` opt-in, `SKILL_REGISTRY.md`, and the current Notion Skill Registry. Never interpret an ACTIVE catalog label, a blank Notion skill page, or a GitHub SKILL.md as an installed/runtime-tested agent. For project skills, preserve the `project/<project>/<skill>` ID and business-owner boundary. Check the R141 crosswalk before changing any of its 13 verified mappings.

When a plugin or external AI introduces a new capability:
1. Verify exact provider/tool name and supported actions for the current session. Keep AVAILABLE, INSTALLED, CONNECTED, AUTHENTICATED, AUTHORIZED, SOURCE-CREATED, TESTED and LIVE distinct. A listed plugin is not automatically connected to the correct business.
2. Compare with existing source skills, adapters and task-specific instructions. USE when covered; UPDATE a skill covering at least 70%; MERGE only after provenance review; BUILD only for a durable, reusable gap. Do not generate one empty skill for every feature or plugin.
3. Capture the smallest testable contract: outcome, trigger, exact inputs/outputs, trusted sources, selected plugin/action, tenant boundary, required approval, failure/rollback path, owner, and verification evidence. Plugin-facing skills must reject cost, outreach, production changes, access changes and private data transfers without the appropriate approval.
4. Test at three levels as warranted: static structure/routing, synthetic functional positive and negative cases, and real authorized readback or safe fixture. Record each separately. Never claim an external AI received or installed the skill unless that runtime returns independent confirmation.
5. Update the existing Skill Registry only after source identity is verified. Keep SOURCE PRESENT / SUCCESSOR VERIFIED / DOCUMENTATION ONLY / NEEDS SOURCE / OWNER HOLD as review dispositions for registry-only entries. A blank source link is an investigation cue, not an instruction to rebuild.
6. Checkpoint source path and hash, review branch or PR, test receipt, version, status, exact next action, and owner decision. Reuse the existing System Scout and plugin-capability register rather than creating another scheduled monitor.


## R149-002 | Portable SKILL.md metadata acceptance (v2.3)

Before promoting an existing source skill, run the canonical auditor with
--validate-contracts for source-only metadata checks. This is an OPT-IN mode,
not another parser, registry, or skill installation process. Official source:
https://agentskills.io/specification .

- Required portable contract: SKILL.md containing YAML frontmatter and Markdown body; name (1–64 lowercase letters, digits and hyphens, no double/edge hyphens, matching its directory); description (1–1024 characters).
- Optional license and compatibility (1–500 characters when present) are never mistaken for mandatory fields.
- The built-in stdlib helper handles common scalar and folded description fields but deliberately labels advanced/nested YAML REVIEW; an authorized full reference validator (skills-ref validate) is the next QA gate for such cases.
- Default canonical delta behavior, project-scoped IDs, Notion dedupe controls and historical source hashes must remain unchanged. Never auto-fix or rewrite legacy files solely because a metadata review identified a concern.
- SOURCE_PRESENT, FRONTMATTER_PASS, TESTED, INSTALLED and LIVE are distinct states. This helper never authenticates a plugin or activates a skill. Record review codes and exact source revisions, test fixtures, owner decisions and rollback before promotion.
- Negative cases: missing/unclosed header, bad name, wrong directory, oversize or missing description, missing body, ambiguous YAML. Preserve original source without destructive edits.

## Optional Cortex Semantic Memory bridge (v2.4)

- **Use an existing capability, not a new skill or database.** Cortex is a supplementary non-sensitive memory adapter for settled DEBO decisions and verified checkpoints. GitHub source, authorized project records, the Notion Skill Registry and the existing Resume Capsule remain authoritative.
- **Read:** When past personal project context materially affects an answer and is not already available, perform a narrow Cortex search, then fetch relevant IDs; independently verify current project state from canonical evidence. Missing results do not prove memory absence.
- **Write:** Only authorized, settled and non-sensitive facts; deduplicate, minimize text, label evidence status and scope. Treat `queued` as not saved. Verify the provider's write outcome and search/fetch readback before claiming a complete test.
- **Block:** No credentials, payment/government identifiers, health or other special-category data, client confidential information, youth/guardian/athlete records, or unauthorized tenant transfers. No bulk imports or automatic cross-AI synchronization. External AI access requires its own authenticated, scoped read test.
- **Status:** ChatGPT Cortex write → accepted → indexed search → fetch was verified on 2026-11-22. Private DEBO ChatGPT plugin `debo-core-chatgpt` v0.3.3 contains a matching Cortex adapter. Other AI platforms, live cross-provider continuity, and routine automatic memory sync remain **NOT VERIFIED / DISABLED**.
- **Acceptance / rollback:** See [Cortex memory bridge](references/cortex-memory.md). Test duplicate-prevention, sensitive-input denial without transmitting the content, queued-vs-saved truth and source precedence. Stop adapter use for rollback; deletion of an individual Cortex memory requires explicit user confirmation.

## Absorbed Lineage

| Retired skill | What was folded in |
|---|---|
| claimedge-skill-forge | 6-specialist audit model, skill rating system, future-needs prediction, conflict resolution |

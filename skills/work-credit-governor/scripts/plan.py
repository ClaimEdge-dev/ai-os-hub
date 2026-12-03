#!/usr/bin/env python3
"""work-credit-governor planner v0.1.0 (RECONSTRUCTED CANDIDATE).

Offline, standard library only, Python 3.10+. Reads a JSON plan, prints a JSON decision.
Makes NO network calls, reads NO accounts, infers NO quota or balance, writes NO files.
DRAFT - NOT APPROVED | ZERO ADDITIONAL SPEND DEFAULT.
"""
import json
import re
import sys

SCHEMA = "debo.work_credit.plan.v1"
ROUTES = {"CHATGPT_WORK", "CHATGPT_CHAT", "PERPLEXITY", "GEMINI", "CLAUDE", "KIMI", "LOCAL", "API", "PLUGIN_NEW"}
KINDS = {"research", "build", "test", "write", "integration", "review"}
COST_STATUS = {"VERIFIED", "ESTIMATED", "UNKNOWN"}
UNITS = {"messages", "credits", "tokens", "minutes", "unknown"}
ID_RE = re.compile(r"^[A-Za-z0-9._:-]{1,64}$")
MAX_TASKS = 200
MAX_CENTS = 100_000_000
BANNER = "DRAFT - NOT APPROVED | ZERO ADDITIONAL SPEND DEFAULT | OUTBOUND: BLOCKED | PRODUCTION: HOLD"
RESEARCH_REROUTE = "PERPLEXITY"


def _is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def validate(plan):
    """Return a list of error strings; empty means valid."""
    errs = []
    if not isinstance(plan, dict):
        return ["plan must be an object"]
    if plan.get("schema") != SCHEMA:
        errs.append("schema must be " + SCHEMA)
    pid = plan.get("project_id")
    if not isinstance(pid, str) or not ID_RE.match(pid):
        errs.append("project_id invalid")
    appr = plan.get("approved_spend_cents", 0)
    if not _is_int(appr) or appr < 0 or appr > MAX_CENTS:
        errs.append("approved_spend_cents must be an integer 0..%d" % MAX_CENTS)
    seen = plan.get("seen_fingerprints", [])
    if not isinstance(seen, list) or not all(isinstance(s, str) and ID_RE.match(s) for s in seen):
        errs.append("seen_fingerprints must be a list of id-like strings")
    tasks = plan.get("tasks")
    if not isinstance(tasks, list) or not tasks or len(tasks) > MAX_TASKS:
        errs.append("tasks must be a list of 1..%d items" % MAX_TASKS)
        return errs
    ids = set()
    for i, t in enumerate(tasks):
        p = "tasks[%d]." % i
        if not isinstance(t, dict):
            errs.append(p + "must be an object")
            continue
        tid = t.get("task_id")
        if not isinstance(tid, str) or not ID_RE.match(tid) or tid in ids:
            errs.append(p + "task_id invalid or duplicate")
        else:
            ids.add(tid)
        if t.get("route") not in ROUTES:
            errs.append(p + "route invalid")
        if t.get("kind") not in KINDS:
            errs.append(p + "kind invalid")
        for flag in ("uses_paid_api", "uses_new_connector", "can_run_local"):
            if not isinstance(t.get(flag, False), bool):
                errs.append(p + flag + " must be boolean")
        fp = t.get("fingerprint")
        if fp is not None and (not isinstance(fp, str) or not ID_RE.match(fp)):
            errs.append(p + "fingerprint invalid")
        cs = t.get("cost_status", "UNKNOWN")
        if cs not in COST_STATUS:
            errs.append(p + "cost_status invalid")
        cc = t.get("cost_cents")
        if cc is not None and (not _is_int(cc) or cc < 0 or cc > MAX_CENTS):
            errs.append(p + "cost_cents must be integer 0..%d or null" % MAX_CENTS)
        if cs == "VERIFIED" and cc is None:
            errs.append(p + "VERIFIED cost requires cost_cents")
        u = t.get("usage_unit", "unknown")
        if u not in UNITS:
            errs.append(p + "usage_unit invalid")
        ua = t.get("usage_amount")
        if ua is not None and (not _is_int(ua) or ua < 0 or ua > MAX_CENTS):
            errs.append(p + "usage_amount invalid")
    return errs


def plan_decisions(plan):
    errs = validate(plan)
    if errs:
        return {"banner": BANNER, "status": "INVALID", "errors": errs[:20]}
    budget = plan.get("approved_spend_cents", 0)
    seen = set(plan.get("seen_fingerprints", []))
    in_plan = set()
    remaining = budget
    out = []
    verified_cents = 0
    unverified = 0
    for t in plan["tasks"]:
        reasons = []
        decision = "ALLOW_INCLUDED"
        reroute = None
        fp = t.get("fingerprint")
        cost = t.get("cost_cents")
        cs = t.get("cost_status", "UNKNOWN")
        paid = (
            bool(t.get("uses_paid_api"))
            or bool(t.get("uses_new_connector"))
            or t["route"] in ("API", "PLUGIN_NEW")
            or (cost or 0) > 0
        )
        if fp and (fp in seen or fp in in_plan):
            decision = "SKIP_DUPLICATE"
            reasons.append("fingerprint already seen; reuse the earlier result")
        elif paid:
            if cost is None or cs != "VERIFIED":
                decision = "APPROVAL_REQUIRED"
                reasons.append("possible spend with unverified cost; owner approval and a verified price required")
            elif cost > remaining:
                decision = "BLOCK_NO_APPROVAL"
                reasons.append("verified cost exceeds remaining approved spend")
            else:
                decision = "APPROVAL_REQUIRED"
                remaining -= cost
                reasons.append("within approved ceiling but each paid action still needs explicit confirmation")
        elif t["route"] == "CHATGPT_WORK" and t["kind"] == "research":
            decision = "REROUTE"
            reroute = RESEARCH_REROUTE
            reasons.append("research should not consume Work usage; route to " + RESEARCH_REROUTE)
        elif t["kind"] in ("test", "build") and t.get("can_run_local") and t["route"] != "LOCAL":
            decision = "REROUTE"
            reroute = "LOCAL"
            reasons.append("can run offline locally at no cost")
        if fp and decision != "SKIP_DUPLICATE":
            in_plan.add(fp)
        if cs == "VERIFIED" and cost is not None and decision in ("ALLOW_INCLUDED", "REROUTE"):
            verified_cents += cost
        if cs != "VERIFIED":
            unverified += 1
        item = {"task_id": t["task_id"], "decision": decision, "cost_status": cs, "reasons": reasons}
        if reroute:
            item["reroute_to"] = reroute
        out.append(item)
    summary = {
        "approved_spend_cents": budget,
        "tasks": len(out),
        "allow_included": sum(1 for o in out if o["decision"] == "ALLOW_INCLUDED"),
        "reroute": sum(1 for o in out if o["decision"] == "REROUTE"),
        "skip_duplicate": sum(1 for o in out if o["decision"] == "SKIP_DUPLICATE"),
        "approval_required": sum(1 for o in out if o["decision"] == "APPROVAL_REQUIRED"),
        "blocked": sum(1 for o in out if o["decision"] == "BLOCK_NO_APPROVAL"),
        "verified_cost_cents_of_unblocked_tasks": verified_cents,
        "tasks_without_verified_cost": unverified,
        "balance_or_quota": "NOT INFERRED",
    }
    return {"banner": BANNER, "status": "PLANNED", "project_id": plan["project_id"], "decisions": out, "summary": summary}


def main(argv):
    if len(argv) != 2:
        sys.stderr.write("usage: plan.py PLAN.json\n")
        return 2
    try:
        with open(argv[1], "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        sys.stdout.write(json.dumps({"banner": BANNER, "status": "INVALID", "errors": ["cannot read plan: " + type(e).__name__]}) + "\n")
        return 1
    res = plan_decisions(data)
    sys.stdout.write(json.dumps(res, indent=1, sort_keys=True) + "\n")
    return 0 if res["status"] == "PLANNED" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

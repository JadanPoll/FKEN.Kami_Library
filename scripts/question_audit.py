#!/usr/bin/env python3
"""Census question entry types across canonical Kami research domains.

This measures classification coverage and structural integrity, NOT question
quality, passage relevance, experimental success, or demonstrated competence.
Run from anywhere: python3 scripts/question_audit.py [--json] [--strict]
"""
import argparse
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TYPES = (
    "explanation", "execution", "verification", "diagnosis",
    "decomposition", "design", "empirical_investigation", "transfer"
)
SCOPES = ("conceptual", "open_goal", "capability_family", "specified_instance")


def scan():
    reports, problems = [], []
    for path in sorted((ROOT / "Investigations").glob("*/investigation.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        atlas = data.get("curiosity_atlas", {})
        records = data.get("nodes", [])
        legacy = any(n.get("entry") is True for n in records) or "curiosity_atlas" in data
        entries = ([n for n in records if n.get("entry") is True] or atlas.get("entries", [])) if legacy else [n for n in records if n.get("entry") is not False and isinstance(n.get("question"), str)]
        if not entries:
            continue
        domain = path.parent.name
        families = {f["id"] for f in atlas.get("families", [])}
        redirects = {**data.get("redirects", {}), **atlas.get("redirects", {})}
        entry_ids = {q.get("id") for q in entries}
        technical = {n["id"] for n in data.get("nodes", []) + data.get("fieldwork_nodes", [])}
        source_ids = {src["id"] for src in data.get("sources", [])}
        for included in data.get("include_files", []):
            sub = json.loads((path.parent / included).read_text(encoding="utf-8"))
            technical.update(n["id"] for n in sub.get("nodes", []))
            source_ids.update(src["id"] for src in sub.get("sources", []))
            for qid in sub.get("question_ids", []):
                if qid not in entry_ids:
                    problems.append(f"{domain}/{included}: noncanonical family question ID {qid}")
        for old_id, new_id in redirects.items():
            if old_id in technical or new_id not in technical:
                problems.append(f"{domain}: invalid record redirect {old_id!r} -> {new_id!r}")
        for n in data.get("nodes", []):
            missing = set(n.get("target_ids", [])) - technical
            if missing:
                problems.append(f"{domain}/{n['id']}: unresolved linked records: {sorted(missing)}")
        types, scopes, seen = Counter(), Counter(), set()
        criteria = targets = 0
        for q in entries:
            qid = q.get("id")
            if not qid or qid in seen:
                problems.append(f"{domain}: duplicate or missing entry ID: {qid!r}")
            seen.add(qid)
            if q.get("family_id") is not None and q["family_id"] not in families:
                problems.append(f"{domain}/{qid}: unknown question family")
            typ, scope = q.get("question_type"), q.get("task_scope")
            types[typ or "UNTAGGED"] += 1
            scopes[scope or "UNTAGGED"] += 1
            if typ is not None and typ not in TYPES:
                problems.append(f"{domain}/{qid}: unknown question_type: {typ!r}")
            if scope is not None and scope not in SCOPES:
                problems.append(f"{domain}/{qid}: unknown task_scope: {scope!r}")
            secondaries = q.get("secondary_question_types", [])
            if any(t not in TYPES or t == typ for t in secondaries):
                problems.append(f"{domain}/{qid}: invalid secondary_question_types")
            if scope == "capability_family" and q.get("success_criterion"):
                criteria += 1
            if scope == "capability_family" and not q.get("success_criterion"):
                problems.append(f"{domain}/{qid}: capability family missing success_criterion")
            if q.get("target_ids"):
                targets += 1
            for ref in q.get("references", []):
                if ref.get("source_id") not in source_ids:
                    problems.append(f"{domain}/{qid}: unresolved source {ref.get('source_id')!r}")
        reports.append({
            "domain": domain, "entries": len(entries),
            "typed": len(entries) - types["UNTAGGED"],
            "types": dict(types), "scopes": dict(scopes),
            "capability_criteria": criteria,
            "with_technical_targets": targets,
            "separate_question_index_nodes": len(data.get("question_nodes", []))
        })
    total = {
        "entries": sum(x["entries"] for x in reports),
        "typed": sum(x["typed"] for x in reports),
        "types": dict(sum((Counter(x["types"]) for x in reports), Counter())),
        "scopes": dict(sum((Counter(x["scopes"]) for x in reports), Counter())),
        "capability_criteria": sum(x["capability_criteria"] for x in reports),
        "separate_question_index_nodes": sum(x["separate_question_index_nodes"] for x in reports)
    }
    return {"total": total, "domains": reports, "problems": problems}


def markdown(report):
    rows = report["domains"]
    print("# Canonical entry-question coverage")
    print()
    print("| Domain | Tagged / total | Conceptual | Open goal | Capability | Criterion | Linked questions | Separate question-index nodes |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for r in rows:
        s = r["scopes"]
        print(f"| {r['domain']} | {r['typed']}/{r['entries']} | {s.get('conceptual',0)} | {s.get('open_goal',0)} | {s.get('capability_family',0)} | {r['capability_criteria']} | {r['with_technical_targets']} | {r['separate_question_index_nodes']} |")
    print()
    print("| Domain | " + " | ".join(TYPES) + " |")
    print("| --- | " + " | ".join("---:" for _ in TYPES) + " |")
    for r in rows:
        print("| " + r["domain"] + " | " + " | ".join(str(r["types"].get(t, 0)) for t in TYPES) + " |")
    t = report["total"]
    print(f"\nTotals: {t['typed']}/{t['entries']} entries classified, "
          f"{t['capability_criteria']} capability contracts, "
          "ordinary record links checked.")
    print(f"Separate question-index nodes (NOT added to these totals): {t['separate_question_index_nodes']}.")
    print("These are navigation/metadata diagnostics, not evidence of answer quality or verified book passages.")
    if report["problems"]:
        print("\nStructural findings:")
        for p in report["problems"]:
            print("- " + p)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Machine-readable report")
    parser.add_argument("--strict", action="store_true", help="Fail on structural findings")
    args = parser.parse_args()
    result = scan()
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        markdown(result)
    return int(args.strict and bool(result["problems"]))


if __name__ == "__main__":
    raise SystemExit(main())

"""Perisai CLI. Usage:
  python3 -m perisai.cli check "message text" [--json]
  python3 -m perisai.cli eval [--json]
  python3 -m perisai.cli permission --agent NAME --action TEXT --scope TEXT [--expires 60] [--proof ID]
"""
import argparse
import json
import sys

from .core import analyze, check_permission, PermissionRequest, ReceiptChain
from .dataset import as_dicts


def run_eval():
    rows, tp, fp, tn, fn = [], 0, 0, 0, 0
    scam_only = 0
    for d in as_dicts():
        v = analyze(d["text"])
        flagged = v.label in ("CAUTION", "SCAM")
        if d["label"] == "scam" and v.label == "SCAM":
            scam_only += 1
        if d["label"] == "scam" and flagged: tp += 1
        elif d["label"] == "scam": fn += 1
        elif flagged: fp += 1
        else: tn += 1
        rows.append({**d, "score": v.score, "verdict": v.label,
                     "signals": [h.id for h in v.hits]})
    n_scam = tp + fn
    return {
        "dataset": "synthetic, author-written, modelled on documented ID scam patterns (see dataset.py)",
        "n": len(rows), "n_scam": n_scam, "n_safe": tn + fp,
        "flagged_caution_or_scam": {"tp": tp, "fn": fn, "fp": fp, "tn": tn,
            "recall": round(tp / n_scam, 4) if n_scam else None,
            "precision": round(tp / (tp + fp), 4) if tp + fp else None,
            "accuracy": round((tp + tn) / len(rows), 4)},
        "scam_label_only_recall": round(scam_only / n_scam, 4) if n_scam else None,
        "misses": [r for r in rows if r["label"] == "scam" and r["verdict"] == "SAFE"],
        "false_alarms": [r for r in rows if r["label"] == "safe" and r["verdict"] != "SAFE"],
        "rows": rows,
    }


def main(argv=None):
    p = argparse.ArgumentParser(prog="perisai")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("text"); c.add_argument("--json", action="store_true")
    e = sub.add_parser("eval"); e.add_argument("--json", action="store_true")
    pm = sub.add_parser("permission")
    pm.add_argument("--agent", required=True); pm.add_argument("--action", required=True)
    pm.add_argument("--scope", required=True); pm.add_argument("--expires", type=int, default=60)
    pm.add_argument("--proof", default=""); pm.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    if a.cmd == "eval":
        r = run_eval()
        if a.json:
            print(json.dumps(r, indent=2, ensure_ascii=False))
        else:
            f = r["flagged_caution_or_scam"]
            print(f"Perisai eval — {r['n']} synthetic messages ({r['n_scam']} scam / {r['n_safe']} safe)")
            print(f"Flagged (CAUTION+): recall {f['recall']:.1%}  precision {f['precision']:.1%}  accuracy {f['accuracy']:.1%}")
            print(f"SCAM-label-only recall: {r['scam_label_only_recall']:.1%}")
            print(f"Misses: {len(r['misses'])}  False alarms: {len(r['false_alarms'])}")
            for m in r["misses"]: print(f"  MISS {m['id']} score={m['score']} {m['text'][:80]}")
            for m in r["false_alarms"]: print(f"  FALSE-ALARM {m['id']} score={m['score']} {m['text'][:80]}")
        return 0

    if a.cmd == "check":
        v = analyze(a.text)
        chain = ReceiptChain(); receipt = chain.append(a.text, v)
        if a.json:
            print(json.dumps({**v.to_dict(), "receipt": receipt}, indent=2, ensure_ascii=False))
        else:
            print(f"{v.label}  score={v.score}/100")
            for h in v.hits:
                print(f"  [{h.weight:+d}] {h.id}: {h.en}")
            print(f"Advice: {v.advice_en}")
            print(f"Saran:  {v.advice_id}")
            print(f"Receipt: {receipt['hash'][:16]}… (message stored only as sha256)")
        return 0

    if a.cmd == "permission":
        v = check_permission(PermissionRequest(a.agent, a.action, a.scope, a.expires, a.proof))
        if a.json:
            print(json.dumps(v.to_dict(), indent=2, ensure_ascii=False))
        else:
            print(f"{v.label}  score={v.score}/100  agent={a.agent} scope={a.scope!r} expires={a.expires}m")
            for h in v.hits:
                print(f"  [{h.weight:+d}] {h.id}: {h.en}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())

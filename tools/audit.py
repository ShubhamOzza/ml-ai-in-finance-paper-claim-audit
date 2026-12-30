"""Tally paper/claims.csv into reports/results.json, so the README carries no typed count.

    python tools/audit.py
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def build(root: Path = ROOT) -> dict:
    cfg = yaml.safe_load((root / "config.yaml").read_text(encoding="utf-8"))
    with open(root / cfg["claims_file"], encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    bad = [r["id"] for r in rows if r["verdict"] not in cfg["verdicts"]]
    if bad:
        raise ValueError(f"unknown verdict in {bad}")
    counts = Counter(r["verdict"] for r in rows)
    n = len(rows)
    by_verdict = {v: counts.get(v, 0) for v in cfg["verdict_order"]}
    n_supported = sum(by_verdict[v] for v in cfg["supported"])
    google = [r for r in rows if "Google Cloud (2022)" in r["source"]]
    audit_rows = [{"Claim": r["id"], "Section": r["section"], "What the paper said": r["claim"],
                   "Verdict": r["verdict"], "What the source says": r["note"] or "as the paper says"} for r in rows]
    summary_rows = [{"Verdict": v, "Meaning": cfg["verdicts"][v], "Claims": str(by_verdict[v])}
                    for v in cfg["verdict_order"]]
    refs = sorted({(r["source"], r["url"]) for r in rows if r["source"]})
    return {
        "n_claims": n,
        "by_verdict": by_verdict,
        "n_supported": n_supported,
        "share_supported": n_supported / n,
        "n_not_supported": n - n_supported,
        "google": {"n": len(google), "verified": sum(r["verdict"] == "verified" for r in google),
                   "not_found": sum(r["verdict"] == "not found" for r in google)},
        "tables": {
            "audit": {"columns": list(audit_rows[0]), "rows": audit_rows},
            "summary": {"columns": list(summary_rows[0]), "rows": summary_rows},
            "references": {"columns": ["Source", "Link"],
                           "rows": [{"Source": s, "Link": u} for s, u in refs]},
        },
    }


if __name__ == "__main__":
    out = ROOT / "reports" / "results.json"
    out.write_text(json.dumps(build(), indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    print(out.relative_to(ROOT))

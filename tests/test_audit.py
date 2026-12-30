import csv
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit import build  # noqa: E402


def test_every_verdict_is_defined():
    cfg = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8"))
    with open(ROOT / cfg["claims_file"], encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows and all(r["verdict"] in cfg["verdicts"] for r in rows)
    assert len({r["id"] for r in rows}) == len(rows)


def test_claims_with_a_source_have_a_link():
    with open(ROOT / "paper" / "claims.csv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["source"]:
                assert r["url"].startswith("https://"), r["id"]


def test_counts_add_up():
    res = build(ROOT)
    assert sum(res["by_verdict"].values()) == res["n_claims"]


def test_results_and_readme_are_current():
    import json
    stored = json.loads((ROOT / "reports" / "results.json").read_text(encoding="utf-8"))
    assert stored == build(ROOT)
    out = subprocess.run([sys.executable, str(ROOT / "tools" / "render.py"), "--check"], capture_output=True, text=True)
    assert out.returncode == 0, out.stdout

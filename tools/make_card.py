"""Write reports/card.json, the portfolio card, from results.json. The thumbnail is one bar per verdict, so the card
carries no typed number.

    python tools/make_card.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from render import load_context, render_text  # noqa: E402

DESC = ("My Fall 2025 literature review on AI in finance, checked claim by claim a year later: {{results.n_supported}} "
        "of {{results.n_claims}} claims hold as written, and {{results.google.verified}} of the {{results.google.n}} "
        "about Google's finance function.")


def thumb(res: dict) -> str:
    v = res["by_verdict"]
    top = max(v.values())
    parts = []
    for i, (k, n) in enumerate(v.items()):
        h = 112 * n / top
        col = "#257de0" if k == "verified" else "#9c9c9c"
        parts.append(f'<rect x="{30 + i * 56}" y="{146 - h:.1f}" width="36" height="{h:.1f}" rx="3" fill="{col}"/>')
    return ('<svg viewBox="0 0 320 160" preserveAspectRatio="none">'
            '<text x="160" y="16" font-family="IBM Plex Mono,monospace" font-size="8.5" fill="rgba(20,30,20,.45)" '
            'text-anchor="middle">CLAIMS BY VERDICT, VERIFIED IN BLUE</text>' + "".join(parts) + "</svg>")


if __name__ == "__main__":
    ctx = load_context(ROOT)
    card = {"tag": "Course project",
            "title": "Checking My AI-in-Finance Paper Against Its Sources",
            "desc": render_text(DESC, ctx),
            "stack": ["Research", "Source verification", "Python", "AI in finance"],
            "page": "projects/ml-ai-in-finance-paper-claim-audit.html",
            "thumb": thumb(ctx["results"])}
    out = ROOT / "reports" / "card.json"
    out.write_text(json.dumps(card, indent=1, ensure_ascii=False), encoding="utf-8")
    print(out.relative_to(ROOT))

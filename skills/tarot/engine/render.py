#!/usr/bin/env python3
"""Gwelh-di-nees renderer: board-state.json + card art -> board.html (self-contained).

    python3 render.py [--state ../state] [--assets ../assets/cards]
"""
import argparse
import base64
import json
from pathlib import Path


def main():
    root = Path(__file__).parent.parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", default=str(Path.home() / ".gwelh-di-nees"))
    ap.add_argument("--assets", default=str(root / "assets" / "cards"))
    args = ap.parse_args()
    state, assets = Path(args.state), Path(args.assets)

    board = json.loads((state / "board-state.json").read_text())
    insights_path = state / "insights.json"
    insights = json.loads(insights_path.read_text()) if insights_path.exists() else {}

    art = {}
    for img in sorted(assets.glob("*.jpg")):
        b64 = base64.b64encode(img.read_bytes()).decode()
        art[img.stem] = f"data:image/jpeg;base64,{b64}"
    missing = [c["id"] for c in board["cards"] if c["id"] not in art]
    if missing:
        print(f"warning: no art for {', '.join(missing)}")

    template = (Path(__file__).parent / "template.html").read_text()
    html = template.replace("/*__BOARD_STATE__*/", json.dumps(board)) \
                   .replace("/*__CARD_IMAGES__*/", json.dumps(art)) \
                   .replace("/*__INSIGHTS__*/", json.dumps(insights))
    out = state / "board.html"
    out.write_text(html)
    size_mb = out.stat().st_size / 1e6
    print(f"wrote {out} ({size_mb:.1f} MB, {len(art)} cards with art)")


if __name__ == "__main__":
    main()

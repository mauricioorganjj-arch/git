from __future__ import annotations

import csv
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    path = root / "templates" / "post_log.csv"

    if not path.exists():
        print(f"File not found: {path}")
        return

    rows = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)

    if not rows:
        print("No rows to summarize.")
        return

    total_views = sum(int((r.get("views") or "0").strip() or 0) for r in rows)
    total_likes = sum(int((r.get("likes") or "0").strip() or 0) for r in rows)
    total_collects = sum(int((r.get("collects") or "0").strip() or 0) for r in rows)
    total_comments = sum(int((r.get("comments") or "0").strip() or 0) for r in rows)

    print(f"Posts: {len(rows)}")
    print(f"Views: {total_views}")
    print(f"Likes: {total_likes}")
    print(f"Collects: {total_collects}")
    print(f"Comments: {total_comments}")

    best = max(rows, key=lambda r: int((r.get("collects") or "0").strip() or 0))
    print("Top collect post:")
    print(f"- Date: {best.get('date', '')}")
    print(f"- Title: {best.get('title', '')}")
    print(f"- Topic: {best.get('topic', '')}")


if __name__ == "__main__":
    main()

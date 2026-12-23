import json
import sys
from pathlib import Path

import yaml


def assess(entries):
    if not isinstance(entries, list) or not entries:
        raise ValueError("Expected a nonempty list of systems")
    report = {}
    for row in entries:
        if not isinstance(row, dict) or not isinstance(row.get("name"), str):
            raise ValueError("Each system needs a name")
        name = row["name"].strip()
        if not name or name in report:
            raise ValueError("System names must be unique and nonempty")
        tier = row.get("impact")
        if tier not in ("low", "medium", "high"):
            raise ValueError("Choose low, medium or high impact")
        gaps = []
        if not isinstance(row.get("owner"), str) or not row["owner"].strip():
            gaps.append("assign owner")
        if tier != "low" and row.get("human_review") is not True:
            gaps.append("add human review")
        report[name] = {"tier": tier, "gaps": gaps}
    return report


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python app.py REGISTER.yaml")
    print(json.dumps(assess(yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8"))), indent=2))

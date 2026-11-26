#!/usr/bin/env python3
"""Validate the shape and category coverage of the manual behavioural eval suite."""
from pathlib import Path
import json
import sys

REQUIRED = {"id", "title", "user_input", "provided_assets", "expected_routing",
            "expected_behaviour", "must_not"}


def main() -> int:
    base = Path(__file__).resolve().parents[1]
    path = base / "evals" / "cases.json"
    try:
        cases = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot load evaluation cases: {exc}")
        return 1
    if not isinstance(cases, list) or len(cases) != 10:
        print(f"FAIL: expected 10 evaluation cases, found {len(cases) if isinstance(cases, list) else 'non-list'}")
        return 1
    ids = []
    for index, case in enumerate(cases, 1):
        if not isinstance(case, dict):
            print(f"FAIL: case {index} must be an object")
            return 1
        missing = REQUIRED - set(case)
        if missing:
            print(f"FAIL: {case.get('id', index)} missing {sorted(missing)}")
            return 1
        if not all(isinstance(case[field], str) and case[field].strip()
                   for field in ("id", "title", "user_input", "provided_assets")):
            print(f"FAIL: {case.get('id', index)} has empty or non-text identity fields")
            return 1
        for field in ("expected_routing", "expected_behaviour", "must_not"):
            if not isinstance(case[field], list) or not case[field] or not all(
                    isinstance(item, str) and item.strip() for item in case[field]):
                print(f"FAIL: {case['id']} requires a non-empty string list for {field}")
                return 1
        ids.append(case["id"])
    if len(ids) != len(set(ids)):
        print("FAIL: evaluation IDs must be unique")
        return 1

    joined = " ".join(case["title"].lower() + " " + " ".join(case["expected_routing"]).lower()
                      for case in cases)
    categories = {
        "image creation": "image creation", "restoration": "restoration",
        "image editing": "image edit", "video": "video", "motion graphics": "motion graphics",
        "image-to-video": "image-to-video", "video extension": "extension",
        "product fidelity": "product", "brand safety": "brand", "model selection": "model",
    }
    missing_categories = [name for name, token in categories.items() if token not in joined]
    if missing_categories:
        print(f"FAIL: evaluation suite lacks category coverage: {missing_categories}")
        return 1
    print(f"PASS: {len(cases)} behavioural evaluation cases, unique IDs, valid fields and category coverage")
    print("NOTE: This validates the test set structure; run the cases in target agents to evaluate behaviour.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

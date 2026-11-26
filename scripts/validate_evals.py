#!/usr/bin/env python3
"""Validate the shape and category coverage of the manual behavioural eval suite."""
from pathlib import Path
import json
import sys

REQUIRED = {"id", "title", "user_input", "provided_assets", "expected_routing",
            "expected_behaviour", "must_not"}

def main():
    base = Path(__file__).resolve().parents[1]
    path = base / "evals" / "cases.json"
    cases = json.loads(path.read_text(encoding="utf-8"))
    assert len(cases) == 10, f"Expected 10 cases, got {len(cases)}"
    ids = [c["id"] for c in cases]
    assert len(ids) == len(set(ids)), "Evaluation IDs must be unique"
    for c in cases:
        missing = REQUIRED - set(c)
        assert not missing, f"{c.get('id')} missing {sorted(missing)}"
        assert c["expected_behaviour"], f"{c['id']} has no expected behaviour"
        assert c["must_not"], f"{c['id']} has no prohibited behaviour"
    joined = " ".join(c["title"].lower() + " " + " ".join(c["expected_routing"]).lower() for c in cases)
    categories = {
        "image creation": "image" in joined,
        "restoration": "restoration" in joined,
        "image editing": "image edit" in joined,
        "video": "video" in joined,
        "motion graphics": "motion graphics" in joined,
        "image-to-video": "image-to-video" in joined,
        "video extension": "video extension" in joined,
        "product fidelity": "product" in joined,
        "brand safety": "brand" in joined,
        "model selection": "model" in joined,
    }
    missing = [k for k, v in categories.items() if not v]
    assert not missing, f"Coverage gaps: {missing}"
    print(f"PASS: {len(cases)} evaluation cases, unique IDs, valid required fields")
    print("PASS: coverage for " + ", ".join(categories.keys()))
    print("NOTE: Cases are behavioural tests to run against a target AI agent; this script validates suite structure only.")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as e:
        print(f"FAIL: {e}")
        raise

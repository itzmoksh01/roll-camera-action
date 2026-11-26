#!/usr/bin/env python3
"""Build a portable Agent Skill ZIP with exactly one top-level skill folder."""
from __future__ import annotations
import argparse
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "roll-camera-action"
INCLUDE_DIRS = ["agents", "references", "templates", "examples", "evals"]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="3.0.2", help="Skill bundle version.")
    parser.add_argument("--out", type=Path, default=None, help="Output ZIP path.")
    args = parser.parse_args()

    if args.out:
        out = args.out.expanduser().resolve()
    else:
        out = ROOT / "dist" / f"{SKILL_NAME}-skill-v{args.version}.zip"
    out.parent.mkdir(parents=True, exist_ok=True)

    required = [ROOT / "SKILL.md"] + [ROOT / d for d in INCLUDE_DIRS] + [ROOT / "scripts" / "inspect_media.py"]
    missing = [str(p.relative_to(ROOT)) for p in required if not p.exists()]
    if missing:
        parser.error("Missing required skill content: " + ", ".join(missing))

    files = [ROOT / "SKILL.md", ROOT / "scripts" / "inspect_media.py"]
    for d in INCLUDE_DIRS:
        files.extend(p for p in (ROOT / d).rglob("*") if p.is_file())

    # The ZIP has a single top-level folder, as required by the documented
    # OpenAI skill ZIP upload pattern.
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(set(files)):
            arc = Path(SKILL_NAME) / path.relative_to(ROOT)
            zf.write(path, arc.as_posix())

    with zipfile.ZipFile(out, "r") as zf:
        names = zf.namelist()
        roots = {n.split("/", 1)[0] for n in names if "/" in n}
        skill_files = [n for n in names if n.endswith("/SKILL.md")]
        if roots != {SKILL_NAME} or len(skill_files) != 1:
            raise RuntimeError("Bundle must contain one top-level folder and exactly one SKILL.md.")
        if zf.testzip() is not None:
            raise RuntimeError("ZIP integrity check failed.")

    print(f"Created {out} ({out.stat().st_size:,} bytes; {len(files)} files)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

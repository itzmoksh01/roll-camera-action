#!/usr/bin/env python3
"""Dependency-free structural validator for Roll Camera Action skill."""
from pathlib import Path
import re
import sys
import json

def fail(message):
    print(f"FAIL: {message}")
    return False

def main():
    skill_root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]).resolve()
    ok = True
    skill_path = skill_root / "SKILL.md"
    if not skill_path.is_file():
        print(f"FAIL: Missing {skill_path}")
        return 1

    text = skill_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not text.startswith("---\n"):
        ok = fail("SKILL.md must begin with YAML frontmatter") and ok
    else:
        match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        if not match:
            ok = fail("Could not parse YAML frontmatter delimiters") and ok
        else:
            fm = match.group(1)
            keys = re.findall(r"^([A-Za-z0-9_-]+):", fm, re.M)
            if set(keys) != {"name", "description"} or len(keys) != 2:
                ok = fail(f"Frontmatter must contain only name and description; found {keys}") and ok
            name_match = re.search(r"^name:\s*([a-z0-9]+(?:-[a-z0-9]+)*)\s*$", fm, re.M)
            desc_match = re.search(r"^description:\s*(.+)$", fm, re.M)
            if not name_match:
                ok = fail("Skill name missing or not kebab-case") and ok
            elif name_match.group(1) != skill_root.name:
                ok = fail(f"Folder name {skill_root.name!r} must match skill name {name_match.group(1)!r}") and ok
            if not desc_match:
                ok = fail("Description missing or must be single-line for this portable package") and ok
            elif len(desc_match.group(1).strip().strip('"')) > 1024:
                ok = fail("Description exceeds 1024 characters") and ok

    if len(lines) >= 500:
        ok = fail(f"SKILL.md is {len(lines)} lines; target is under 500") and ok
    else:
        print(f"PASS: SKILL.md concise at {len(lines)} lines")

    # All local Markdown links and local HTML image/source paths must resolve.
    for md_file in skill_root.rglob("*.md"):
        md_text = md_file.read_text(encoding="utf-8")
        local_refs = re.findall(r"\]\(([^)]+)\)", md_text)
        local_refs.extend(re.findall(r"<(?:img|source)\b[^>]*?\bsrc=[\"']([^\"']+)[\"']", md_text, re.I))
        for raw_link in local_refs:
            rel = raw_link.split("#", 1)[0]
            if not rel or rel.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            target = (md_file.parent / rel).resolve()
            if not target.exists():
                ok = fail(f"Dangling local link/media in {md_file.relative_to(skill_root)}: {raw_link}") and ok

    expected_refs = [
        "01-intake-routing.md", "02-image-creation.md", "03-image-edit-restoration.md",
        "04-video-cinematography.md", "05-motion-graphics-3d.md", "06-continuity-assets.md",
        "07-model-intelligence-preflight.md", "08-audio-performance.md",
        "09-postproduction-delivery.md", "10-qa-risk-iteration.md",
        "11-rights-brand-localization.md"
    ]
    for f in expected_refs:
        p = skill_root / "references" / f
        if not p.is_file():
            ok = fail(f"Missing reference: {f}") and ok
        elif len(p.read_text(encoding="utf-8").splitlines()) > 100 and not re.search(r"(?im)^## contents", p.read_text(encoding="utf-8")):
            ok = fail(f"Reference over 100 lines needs a contents section: {f}") and ok

    if not (skill_root / "evals" / "evaluation-guide.md").is_file():
        ok = fail("Missing evals/evaluation-guide.md") and ok
    if not (skill_root / "scripts" / "inspect_media.py").is_file():
        ok = fail("Missing scripts/inspect_media.py") and ok

    templates = [
        "creative-brief.md", "image-generation.md", "image-edit-restoration.md",
        "video-block.md", "image-to-video.md", "storyboard.md", "qa-report.md",
        "production-record.md"
    ]
    for f in templates:
        if not (skill_root / "templates" / f).is_file():
            ok = fail(f"Missing template: {f}") and ok

    examples = [
        "photo-restoration.md", "brand-logo-reveal.md", "product-commercial.md",
        "real-location-film.md", "fantasy-cinematic.md"
    ]
    for f in examples:
        if not (skill_root / "examples" / f).is_file():
            ok = fail(f"Missing worked example: {f}") and ok

    agents = skill_root / "agents" / "openai.yaml"
    if not agents.is_file():
        ok = fail("Missing agents/openai.yaml") and ok
    else:
        y = agents.read_text(encoding="utf-8")
        for key in ("display_name:", "short_description:", "default_prompt:"):
            if key not in y:
                ok = fail(f"openai.yaml missing {key}") and ok
        short = re.search(r'short_description:\s*"([^"]+)"', y)
        if not short or not (25 <= len(short.group(1)) <= 64):
            ok = fail("openai.yaml short_description must be 25–64 chars") and ok
        if "$roll-camera-action" not in y:
            ok = fail("default_prompt must explicitly invoke $roll-camera-action") and ok

    # A GitHub repository root may contain README.md and project metadata.
    # The dedicated Agent Skill ZIP is produced by package_skill.py and excludes
    # repository-only files, so its skill folder remains clean.

    evals_path = skill_root / "evals" / "cases.json"
    if not evals_path.is_file():
        ok = fail("Missing evals/cases.json") and ok
    else:
        try:
            cases = json.loads(evals_path.read_text(encoding="utf-8"))
            required = {"id", "title", "user_input", "expected_routing", "expected_behaviour", "must_not"}
            ids = set()
            if len(cases) != 10:
                ok = fail(f"Expected 10 evaluation cases, found {len(cases)}") and ok
            for case in cases:
                if not required.issubset(case):
                    ok = fail(f"Evaluation case missing fields: {case.get('id')}") and ok
                if case.get("id") in ids:
                    ok = fail(f"Duplicate evaluation ID: {case.get('id')}") and ok
                ids.add(case.get("id"))
        except Exception as exc:
            ok = fail(f"Invalid evals/cases.json: {exc}") and ok

    required_dirs = ["references", "templates", "examples", "evals", "scripts", "agents"]
    for d in required_dirs:
        if not (skill_root / d).is_dir():
            ok = fail(f"Missing directory: {d}") and ok

    if ok:
        print("PASS: frontmatter, naming, links, references, templates, metadata, and evaluation suite")
        print("NOTE: This is structural validation, not a live AI or generated-media quality test.")
        return 0
    return 1

if __name__ == "__main__":
    raise SystemExit(main())

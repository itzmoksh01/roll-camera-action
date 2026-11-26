import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSPECT = ROOT / "scripts" / "inspect_media.py"

def png_header(width: int, height: int, color_type: int = 2) -> bytes:
    # Header bytes sufficient for the preflight utility's PNG IHDR read.
    return (
        b"\x89PNG\r\n\x1a\n"
        + (13).to_bytes(4, "big")
        + b"IHDR"
        + width.to_bytes(4, "big")
        + height.to_bytes(4, "big")
        + bytes([8, color_type])
    )

class MediaPreflightTests(unittest.TestCase):
    def run_inspector(self, path, *args):
        proc = subprocess.run(
            [sys.executable, str(INSPECT), str(path), *args],
            text=True, capture_output=True, check=False
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_reads_png_dimensions_and_ratio(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.png"
            p.write_bytes(png_header(1600, 900))
            result = self.run_inspector(p)
            self.assertEqual(result["image"]["width"], 1600)
            self.assertEqual(result["image"]["height"], 900)
            self.assertAlmostEqual(result["image"]["aspect_ratio"], 16/9, places=5)

    def test_warns_when_aspect_exceeds_supplied_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "wide-logo.png"
            p.write_bytes(png_header(1353, 408))
            result = self.run_inspector(p, "--max-aspect", "2.5")
            self.assertEqual(len(result["compatibility_warnings"]), 1)
            self.assertIn("above supplied maximum", result["compatibility_warnings"][0])

    def test_does_not_modify_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "source.png"
            original = png_header(1000, 1000)
            p.write_bytes(original)
            self.run_inspector(p)
            self.assertEqual(p.read_bytes(), original)

if __name__ == "__main__":
    unittest.main()

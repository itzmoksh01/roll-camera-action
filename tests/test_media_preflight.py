import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
INSPECT = ROOT / "scripts" / "inspect_media.py"
sys.path.insert(0, str(ROOT / "scripts"))
import inspect_media  # noqa: E402


def png_header(width: int, height: int, color_type: int = 2) -> bytes:
    return (b"\x89PNG\r\n\x1a\n" + (13).to_bytes(4, "big") + b"IHDR" +
            width.to_bytes(4, "big") + height.to_bytes(4, "big") + bytes([8, color_type]))


def jpeg_header(width: int, height: int) -> bytes:
    # Minimal SOF segment with the precision, height and width fields used by the parser.
    return (b"\xff\xd8\xff\xc0" + (8).to_bytes(2, "big") + b"\x08" +
            height.to_bytes(2, "big") + width.to_bytes(2, "big") + b"\x03")


class MediaPreflightTests(unittest.TestCase):
    def run_inspector(self, path, *args):
        proc = subprocess.run([sys.executable, str(INSPECT), str(path), *args],
                              text=True, capture_output=True, check=False)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_reads_png_dimensions_and_ratio(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.png"
            path.write_bytes(png_header(1600, 900))
            result = self.run_inspector(path)
            self.assertEqual(result["image"]["width"], 1600)
            self.assertEqual(result["image"]["height"], 900)
            self.assertAlmostEqual(result["image"]["aspect_ratio"], 16 / 9, places=5)

    def test_png_palette_may_contain_transparency(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "indexed.png"
            path.write_bytes(png_header(20, 10, color_type=3))
            self.assertTrue(inspect_media.read_image_header(path)["alpha_channel_possible"])

    def test_png_truecolor_may_use_transparency_chunk_without_alpha_samples(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "truecolor.png"
            path.write_bytes(png_header(20, 10, color_type=2))
            metadata = inspect_media.read_image_header(path)
            self.assertTrue(metadata["alpha_channel_possible"])
            self.assertTrue(metadata["transparency_chunk_supported"])
            self.assertFalse(metadata["alpha_channel_in_sample_data"])

    def test_reads_jpeg_dimensions_from_bounded_marker_scan(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.jpg"
            path.write_bytes(jpeg_header(1920, 1080))
            result = inspect_media.read_image_header(path)
            self.assertEqual(result["format"], "JPEG")
            self.assertEqual(result["width"], 1920)
            self.assertAlmostEqual(result["aspect_ratio"], 16 / 9, places=5)

    def test_warns_when_aspect_exceeds_supplied_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "wide-logo.png"
            path.write_bytes(png_header(1353, 408))
            result = self.run_inspector(path, "--max-aspect", "2.5")
            self.assertEqual(len(result["compatibility_warnings"]), 1)
            self.assertIn("above supplied maximum", result["compatibility_warnings"][0])

    def test_does_not_read_entire_unknown_media_into_memory(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "large-video.mp4"
            with path.open("wb") as stream:
                stream.write(b"not-an-image")
                stream.seek(128 * 1024 * 1024 - 1)
                stream.write(b"\0")
            with mock.patch.object(Path, "read_bytes", side_effect=AssertionError("read_bytes must not be used")):
                self.assertIsNone(inspect_media.read_image_header(path))

    def test_rejects_inverted_aspect_limits(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.png"
            path.write_bytes(png_header(100, 100))
            proc = subprocess.run([sys.executable, str(INSPECT), str(path),
                                   "--min-aspect", "2", "--max-aspect", "1"],
                                  text=True, capture_output=True, check=False)
            self.assertEqual(proc.returncode, 2)
            self.assertIn("cannot exceed", proc.stderr)

    def test_does_not_modify_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "source.png"
            original = png_header(1000, 1000)
            path.write_bytes(original)
            self.run_inspector(path)
            self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()

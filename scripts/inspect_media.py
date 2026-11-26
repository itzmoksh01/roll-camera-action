#!/usr/bin/env python3
"""Inspect image/video/audio metadata for AI-generation preflight.

Uses bounded reads for common image headers and optional ffprobe for
video/audio streams. The source file is never modified or loaded wholesale.
"""
from __future__ import annotations
import argparse
import json
import math
import shutil
import struct
import subprocess
from pathlib import Path

JPEG_SOF = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
            0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
JPEG_MAX_HEADER_SCAN = 32 * 1024 * 1024


def _ratio(width: int, height: int):
    return round(width / height, 6) if width > 0 and height > 0 else None


def read_image_header(path: Path):
    """Read only the bytes needed for dimensions; never read the full media."""
    with path.open("rb") as stream:
        header = stream.read(32)

        # PNG: fixed IHDR offsets.
        if header.startswith(b"\x89PNG\r\n\x1a\n") and len(header) >= 26:
            width, height = struct.unpack(">II", header[16:24])
            if not width or not height:
                return {"format": "PNG", "width": width, "height": height,
                        "aspect_ratio": None, "alpha_channel_possible": None,
                        "note": "PNG header contains a zero dimension."}
            color_type = header[25]
            # PNG colour types 0, 2 and 3 can use tRNS transparency; types 4
            # and 6 carry an alpha sample directly. This is capability metadata,
            # not a claim that the file actually contains transparent pixels.
            return {"format": "PNG", "width": width, "height": height,
                    "aspect_ratio": _ratio(width, height),
                    "alpha_channel_possible": color_type in (0, 2, 3, 4, 6),
                    "alpha_channel_in_sample_data": color_type in (4, 6),
                    "transparency_chunk_supported": color_type in (0, 2, 3)}

        # GIF logical screen descriptor.
        if header[:6] in (b"GIF87a", b"GIF89a") and len(header) >= 10:
            width, height = struct.unpack("<HH", header[6:10])
            return {"format": "GIF", "width": width, "height": height,
                    "aspect_ratio": _ratio(width, height),
                    "alpha_channel_possible": True}

        # BMP BITMAPINFOHEADER-compatible dimensions and bits per pixel.
        if header.startswith(b"BM") and len(header) >= 30:
            width = struct.unpack("<i", header[18:22])[0]
            height = abs(struct.unpack("<i", header[22:26])[0])
            bits_per_pixel = struct.unpack("<H", header[28:30])[0]
            return {"format": "BMP", "width": width, "height": height,
                    "aspect_ratio": _ratio(width, height),
                    "alpha_channel_possible": bits_per_pixel == 32}

        # JPEG: walk marker segments using seek(), not read_bytes().
        if header.startswith(b"\xff\xd8"):
            stream.seek(2)
            while stream.tell() < min(path.stat().st_size, JPEG_MAX_HEADER_SCAN):
                byte = stream.read(1)
                if not byte:
                    break
                if byte != b"\xff":
                    continue
                marker_byte = stream.read(1)
                while marker_byte == b"\xff":
                    marker_byte = stream.read(1)
                if not marker_byte:
                    break
                marker = marker_byte[0]
                if marker == 0x00:  # stuffed byte; continue scanning
                    continue
                if marker in (0xD8, 0xD9, 0x01) or 0xD0 <= marker <= 0xD7:
                    continue
                if marker == 0xDA:  # Start of Scan: no SOF appeared in header.
                    break
                length_bytes = stream.read(2)
                if len(length_bytes) != 2:
                    break
                segment_length = struct.unpack(">H", length_bytes)[0]
                if segment_length < 2:
                    break
                if marker in JPEG_SOF:
                    if segment_length < 7:
                        break
                    frame = stream.read(5)
                    if len(frame) != 5:
                        break
                    height, width = struct.unpack(">HH", frame[1:5])
                    return {"format": "JPEG", "width": width, "height": height,
                            "aspect_ratio": _ratio(width, height),
                            "alpha_channel_possible": False}
                stream.seek(segment_length - 2, 1)
            return {"format": "JPEG", "width": None, "height": None,
                    "aspect_ratio": None, "alpha_channel_possible": False,
                    "note": "JPEG dimensions were not found within the bounded header scan."}

    return None


def _float_or_none(value):
    try:
        number = float(value)
        return number if math.isfinite(number) else None
    except (TypeError, ValueError):
        return None


def ffprobe_metadata(path: Path):
    exe = shutil.which("ffprobe")
    if not exe:
        return {"available": False,
                "note": "ffprobe not installed; video/audio metadata not inspected."}
    cmd = [exe, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30, check=True)
        payload = json.loads(proc.stdout)
    except Exception as exc:
        return {"available": True, "error": str(exc)}
    streams = payload.get("streams", [])
    video = next((item for item in streams if item.get("codec_type") == "video"), None)
    audio = next((item for item in streams if item.get("codec_type") == "audio"), None)
    fmt = payload.get("format", {})
    result = {"available": True, "container": fmt.get("format_name"),
              "duration_seconds": _float_or_none(fmt.get("duration"))}
    if video:
        width, height = video.get("width"), video.get("height")
        dar = video.get("display_aspect_ratio")
        display_ratio = None
        if isinstance(dar, str) and ":" in dar:
            left, right = dar.split(":", 1)
            left_num, right_num = _float_or_none(left), _float_or_none(right)
            if left_num is not None and right_num:
                display_ratio = round(left_num / right_num, 6)
        result["video"] = {
            "codec": video.get("codec_name"), "width": width, "height": height,
            "aspect_ratio": display_ratio or _ratio(width or 0, height or 0),
            "pixel_aspect_ratio": video.get("sample_aspect_ratio"),
            "display_aspect_ratio": dar,
            "frame_rate": video.get("avg_frame_rate") or video.get("r_frame_rate"),
            "pixel_format": video.get("pix_fmt")}
    if audio:
        result["audio"] = {"codec": audio.get("codec_name"),
                           "sample_rate": audio.get("sample_rate"),
                           "channels": audio.get("channels")}
    return result


def positive_float(value: str) -> float:
    try:
        number = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a number") from exc
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("must be a finite number greater than zero")
    return number


def main():
    parser = argparse.ArgumentParser(description="Read media metadata without modifying source files.")
    parser.add_argument("file", type=Path)
    parser.add_argument("--min-aspect", type=positive_float,
                        help="Optional model minimum display width/height ratio.")
    parser.add_argument("--max-aspect", type=positive_float,
                        help="Optional model maximum display width/height ratio.")
    parser.add_argument("--max-mb", type=positive_float,
                        help="Optional model file-size limit in decimal MB.")
    args = parser.parse_args()
    if args.min_aspect and args.max_aspect and args.min_aspect > args.max_aspect:
        parser.error("--min-aspect cannot exceed --max-aspect")

    path = args.file.expanduser().resolve()
    if not path.is_file():
        parser.error(f"File does not exist: {path}")
    stat = path.stat()
    result = {"path": str(path), "filename": path.name, "extension": path.suffix.lower(),
              "size_bytes": stat.st_size, "size_mb": round(stat.st_size / 1_000_000, 3)}
    image = read_image_header(path)
    if image is not None:
        result["image"] = image
        ratio = image.get("aspect_ratio")
    else:
        result["media_probe"] = ffprobe_metadata(path)
        ratio = result["media_probe"].get("video", {}).get("aspect_ratio")
    warnings = []
    if ratio is not None:
        if args.min_aspect is not None and ratio < args.min_aspect:
            warnings.append(f"Aspect ratio {ratio} is below supplied minimum {args.min_aspect}.")
        if args.max_aspect is not None and ratio > args.max_aspect:
            warnings.append(f"Aspect ratio {ratio} is above supplied maximum {args.max_aspect}.")
    if args.max_mb is not None and result["size_mb"] > args.max_mb:
        warnings.append(f"File size {result['size_mb']} MB exceeds supplied maximum {args.max_mb} MB.")
    result["compatibility_warnings"] = warnings
    result["source_modified"] = False
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

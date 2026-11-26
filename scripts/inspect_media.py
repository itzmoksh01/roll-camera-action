#!/usr/bin/env python3
"""Inspect image/video/audio metadata for AI-generation preflight.

Uses Python's standard library for common image headers and optional ffprobe
for video/audio streams. It never modifies the input file.
"""
from __future__ import annotations
import argparse
import json
import shutil
import struct
import subprocess
from pathlib import Path

def read_image_header(path: Path):
    data = path.read_bytes()
    size = len(data)
    # PNG
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 26:
        width, height = struct.unpack(">II", data[16:24])
        color_type = data[25]
        return {"format": "PNG", "width": width, "height": height,
                "aspect_ratio": round(width / height, 6) if height else None,
                "alpha_channel_possible": color_type in (4, 6)}
    # GIF
    if data[:6] in (b"GIF87a", b"GIF89a") and len(data) >= 10:
        width, height = struct.unpack("<HH", data[6:10])
        return {"format": "GIF", "width": width, "height": height,
                "aspect_ratio": round(width / height, 6) if height else None,
                "alpha_channel_possible": True}
    # BMP
    if data.startswith(b"BM") and len(data) >= 26:
        width = struct.unpack("<i", data[18:22])[0]
        height = abs(struct.unpack("<i", data[22:26])[0])
        return {"format": "BMP", "width": width, "height": height,
                "aspect_ratio": round(width / height, 6) if height else None,
                "alpha_channel_possible": False}
    # JPEG - walk markers until a Start Of Frame marker is found.
    if data.startswith(b"\xff\xd8"):
        i = 2
        sof = {0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF}
        while i < size - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            while i < size and data[i] == 0xFF:
                i += 1
            if i >= size:
                break
            marker = data[i]
            i += 1
            if marker in (0xD8,0xD9,0x01) or 0xD0 <= marker <= 0xD7:
                continue
            if i + 2 > size:
                break
            length = struct.unpack(">H", data[i:i+2])[0]
            if length < 2 or i + length > size:
                break
            if marker in sof and length >= 7:
                height, width = struct.unpack(">HH", data[i+3:i+7])
                return {"format": "JPEG", "width": width, "height": height,
                        "aspect_ratio": round(width / height, 6) if height else None,
                        "alpha_channel_possible": False}
            i += length
        return {"format": "JPEG", "width": None, "height": None,
                "aspect_ratio": None, "alpha_channel_possible": False,
                "note": "JPEG dimensions could not be read from header."}
    return None

def ffprobe_metadata(path: Path):
    exe = shutil.which("ffprobe")
    if not exe:
        return {"available": False, "note": "ffprobe not installed; video/audio metadata not inspected."}
    cmd = [exe, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30, check=True)
        payload = json.loads(proc.stdout)
    except Exception as exc:
        return {"available": True, "error": str(exc)}
    streams = payload.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    a = next((s for s in streams if s.get("codec_type") == "audio"), None)
    fmt = payload.get("format", {})
    result = {"available": True, "container": fmt.get("format_name"),
              "duration_seconds": float(fmt["duration"]) if fmt.get("duration") else None}
    if v:
        w, h = v.get("width"), v.get("height")
        result["video"] = {
            "codec": v.get("codec_name"), "width": w, "height": h,
            "aspect_ratio": round(w / h, 6) if w and h else None,
            "frame_rate": v.get("avg_frame_rate") or v.get("r_frame_rate"),
            "pixel_format": v.get("pix_fmt")
        }
    if a:
        result["audio"] = {"codec": a.get("codec_name"),
                           "sample_rate": a.get("sample_rate"),
                           "channels": a.get("channels")}
    return result

def main():
    parser = argparse.ArgumentParser(description="Read media metadata without modifying source files.")
    parser.add_argument("file", type=Path)
    parser.add_argument("--min-aspect", type=float, default=None, help="Optional model minimum width/height ratio.")
    parser.add_argument("--max-aspect", type=float, default=None, help="Optional model maximum width/height ratio.")
    parser.add_argument("--max-mb", type=float, default=None, help="Optional model file-size limit in decimal MB.")
    args = parser.parse_args()
    path = args.file.expanduser().resolve()
    if not path.is_file():
        parser.error(f"File does not exist: {path}")
    stat = path.stat()
    result = {"path": str(path), "filename": path.name, "extension": path.suffix.lower(),
              "size_bytes": stat.st_size, "size_mb": round(stat.st_size / 1_000_000, 3)}
    image = read_image_header(path)
    if image:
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

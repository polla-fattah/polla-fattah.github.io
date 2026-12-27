#!/usr/bin/env python3
"""Safely resize and compress oversized JPG/PNG images in img/ (dry-run by default)."""

from __future__ import annotations

import argparse
import io
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent


def optimize_image(path: Path, max_width: int, quality: int, apply: bool) -> tuple[int, int] | None:
    orig_size = path.stat().st_size
    ext = path.suffix.lower()

    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im)
        if im.width > max_width:
            ratio = max_width / im.width
            im = im.resize((max_width, max(1, int(im.height * ratio))), Image.Resampling.LANCZOS)

        buf = io.BytesIO()
        if ext in {".jpg", ".jpeg"}:
            if im.mode not in {"RGB", "L"}:
                im = im.convert("RGB")
            im.save(buf, format="JPEG", quality=quality, optimize=True, progressive=True)
        elif ext == ".png":
            im.save(buf, format="PNG", optimize=True, compress_level=9)
        else:
            return None

    new_bytes = buf.getvalue()
    if len(new_bytes) >= orig_size:
        return None

    if apply:
        path.write_bytes(new_bytes)
    return orig_size, len(new_bytes)


def main() -> int:
    parser = argparse.ArgumentParser(description="Optimize oversized JPG/PNG images under img/.")
    parser.add_argument("--path", default="img", help="Directory to scan relative to repo root (default: img).")
    parser.add_argument("--min-kb", type=int, default=500, help="Only process images larger than this KB (default: 500).")
    parser.add_argument("--max-width", type=int, default=1920, help="Maximum width in pixels (default: 1920).")
    parser.add_argument("--quality", type=int, default=82, help="JPEG quality 1-95 (default: 82).")
    parser.add_argument("--apply", action="store_true", help="Write optimized files in place (omit for dry-run).")
    args = parser.parse_args()

    target_dir = ROOT / args.path
    if not target_dir.exists():
        print(f"Directory not found: {target_dir}")
        return 1

    total_before = 0
    total_after = 0
    changed = 0

    for p in sorted(target_dir.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
            continue
        if p.stat().st_size < args.min_kb * 1024:
            continue
        res = optimize_image(p, args.max_width, args.quality, args.apply)
        if res is None:
            continue
        before, after = res
        total_before += before
        total_after += after
        changed += 1
        rel = p.relative_to(ROOT).as_posix()
        print(f"{before/1024/1024:6.2f} MB -> {after/1024/1024:6.2f} MB  ({100*(before-after)/before:4.1f}% saved)  {rel}")

    mode = "APPLIED" if args.apply else "DRY-RUN"
    saved_mb = (total_before - total_after) / 1024 / 1024
    print(f"\n[{mode}] {changed} images | {total_before/1024/1024:.1f} MB -> {total_after/1024/1024:.1f} MB (saves {saved_mb:.1f} MB)")
    if not args.apply and changed:
        print("Re-run with --apply to write changes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

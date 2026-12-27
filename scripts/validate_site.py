#!/usr/bin/env python3
"""Validate Polla.dev Jekyll content, cross-references, asset links, and image sizes."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parent.parent

FRONT_MATTER_RE = re.compile(r"\A---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|\Z)", re.DOTALL)
ASSET_PATH_RE = re.compile(r"""(?:src|href|background)\s*=\s*["'](/(?:img|assets)/[^"'?#]+)["']|!\[[^\]]*\]\((/(?:img|assets)/[^)?#]+)\)""")

COLLECTIONS = [
    "_students",
    "_researches",
    "_publications",
    "_posts",
    "_books",
    "_lectures",
    "_projects",
    "_awards",
    "_jobs",
    "_educations",
    "_contact",
    "pages",
]


def parse_front_matter(path: Path) -> tuple[dict[str, Any] | None, str, str | None]:
    text = path.read_text(encoding="utf-8", errors="replace")
    m = FRONT_MATTER_RE.match(text)
    if not m:
        return None, text, None
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError as exc:
        return None, text[m.end() :], f"YAML parse error: {exc}"
    if data is None:
        data = {}
    if not isinstance(data, dict):
        return None, text[m.end() :], "Front matter is not a YAML mapping"
    return data, text[m.end() :], None


def clean_id_list(raw: Any, field: str, rel: str, errors: list[str]) -> list[str]:
    if raw is None:
        return []
    if not isinstance(raw, list):
        errors.append(f"{rel}: `{field}` should be a list, got {type(raw).__name__}")
        return []
    result: list[str] = []
    for idx, item in enumerate(raw):
        if item is None or (isinstance(item, str) and not item.strip()):
            errors.append(f"{rel}: `{field}[{idx}]` is empty/null (stray `-` in YAML?)")
        else:
            result.append(str(item).strip())
    return result


def validate_cross_references(errors: list[str], warnings: list[str]) -> None:
    students: dict[str, dict[str, Any]] = {}
    researches: dict[str, dict[str, Any]] = {}
    publications: dict[str, dict[str, Any]] = {}

    # Load students (ID = `name` field or filename stem)
    for p in sorted((ROOT / "_students").glob("*.md")):
        rel = p.relative_to(ROOT).as_posix()
        fm, _, err = parse_front_matter(p)
        if err or fm is None:
            errors.append(f"{rel}: {err or 'missing front matter'}")
            continue
        if fm.get("published") is False:
            continue
        sid = str(fm.get("name") or p.stem).strip()
        students[sid] = {
            "path": rel,
            "research_projects": clean_id_list(fm.get("research_projects"), "research_projects", rel, errors),
            "publications": clean_id_list(fm.get("publications"), "publications", rel, errors),
        }

    # Load researches (ID = filename stem)
    for p in sorted((ROOT / "_researches").glob("*.md")):
        rel = p.relative_to(ROOT).as_posix()
        fm, _, err = parse_front_matter(p)
        if err or fm is None:
            errors.append(f"{rel}: {err or 'missing front matter'}")
            continue
        if fm.get("published") is False:
            continue
        rid = p.stem
        researches[rid] = {
            "path": rel,
            "students": clean_id_list(fm.get("students"), "students", rel, errors),
            "publications": clean_id_list(fm.get("publications"), "publications", rel, errors),
        }

    # Load publications (ID = `name` field or filename stem)
    for p in sorted((ROOT / "_publications").glob("*.md")):
        rel = p.relative_to(ROOT).as_posix()
        fm, _, err = parse_front_matter(p)
        if err or fm is None:
            errors.append(f"{rel}: {err or 'missing front matter'}")
            continue
        if fm.get("published") is False:
            continue
        pid = str(fm.get("name") or p.stem).strip()
        if pid in publications:
            errors.append(f"{rel}: duplicate publication ID `{pid}` (also in {publications[pid]['path']})")
        publications[pid] = {
            "path": rel,
            "students": clean_id_list(fm.get("students"), "students", rel, errors),
            "research_projects": clean_id_list(fm.get("research_projects"), "research_projects", rel, errors),
        }

    # Check Student -> Research & Publication
    for sid, s in students.items():
        for rid in s["research_projects"]:
            if rid not in researches:
                errors.append(f"{s['path']}: unknown research_project ID `{rid}`")
            elif sid not in researches[rid]["students"]:
                warnings.append(f"One-way link: {s['path']} -> research `{rid}` (missing `{sid}` in {researches[rid]['path']})")
        for pid in s["publications"]:
            if pid not in publications:
                errors.append(f"{s['path']}: unknown publication ID `{pid}`")
            elif sid not in publications[pid]["students"]:
                warnings.append(f"One-way link: {s['path']} -> publication `{pid}` (missing `{sid}` in {publications[pid]['path']})")

    # Check Research -> Student & Publication
    for rid, r in researches.items():
        for sid in r["students"]:
            if sid not in students:
                errors.append(f"{r['path']}: unknown student ID `{sid}`")
            elif rid not in students[sid]["research_projects"]:
                warnings.append(f"One-way link: {r['path']} -> student `{sid}` (missing `{rid}` in {students[sid]['path']})")
        for pid in r["publications"]:
            if pid not in publications:
                errors.append(f"{r['path']}: unknown publication ID `{pid}`")
            elif rid not in publications[pid]["research_projects"]:
                warnings.append(f"One-way link: {r['path']} -> publication `{pid}` (missing `{rid}` in {publications[pid]['path']})")

    # Check Publication -> Student & Research
    for pid, pub in publications.items():
        for sid in pub["students"]:
            if sid not in students:
                errors.append(f"{pub['path']}: unknown student ID `{sid}`")
            elif pid not in students[sid]["publications"]:
                warnings.append(f"One-way link: {pub['path']} -> student `{sid}` (missing `{pid}` in {students[sid]['path']})")
        for rid in pub["research_projects"]:
            if rid not in researches:
                errors.append(f"{pub['path']}: unknown research_project ID `{rid}`")
            elif pid not in researches[rid]["publications"]:
                warnings.append(f"One-way link: {pub['path']} -> research `{rid}` (missing `{pid}` in {researches[rid]['path']})")


def validate_assets(errors: list[str]) -> None:
    fm_asset_keys = ("background", "cover", "image", "pdf", "bibtex", "slides")
    for folder in COLLECTIONS:
        base = ROOT / folder
        if not base.exists():
            continue
        for p in sorted(base.rglob("*")):
            if p.suffix.lower() not in {".md", ".html"} or not p.is_file():
                continue
            rel = p.relative_to(ROOT).as_posix()
            fm, body, err = parse_front_matter(p)
            if err:
                errors.append(f"{rel}: {err}")
                continue
            candidates: list[str] = []
            if fm:
                for key in fm_asset_keys:
                    val = fm.get(key)
                    if isinstance(val, str) and val.startswith(("/img/", "/assets/")):
                        candidates.append(val.split("?", 1)[0].split("#", 1)[0])
            for m in ASSET_PATH_RE.finditer(body):
                path_str = m.group(1) or m.group(2)
                if path_str and "{{" not in path_str and "{%" not in path_str:
                    candidates.append(path_str)
            for asset in candidates:
                disk_path = ROOT / unquote(asset.lstrip("/"))
                if not disk_path.exists():
                    errors.append(f"{rel}: missing local asset `{asset}`")


def audit_large_images(max_image_kb: int) -> list[tuple[float, str]]:
    large: list[tuple[float, str]] = []
    img_dir = ROOT / "img"
    if not img_dir.exists():
        return large
    for p in img_dir.rglob("*"):
        if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}:
            kb = p.stat().st_size / 1024
            if kb > max_image_kb:
                large.append((kb, p.relative_to(ROOT).as_posix()))
    large.sort(reverse=True)
    return large


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Polla.dev Jekyll site content and assets.")
    parser.add_argument("--max-image-kb", type=int, default=500, help="Flag images larger than this size in KB (default: 500).")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on warnings too.")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    validate_cross_references(errors, warnings)
    validate_assets(errors)
    large_images = audit_large_images(args.max_image_kb)

    print(f"=== Polla.dev Site Validation ===")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)} | Oversized images (>{args.max_image_kb} KB): {len(large_images)}")

    if errors:
        print("\n[ERRORS]")
        for e in errors:
            print(f"  - {e}")

    if warnings:
        print("\n[WARNINGS - One-way cross-references]")
        for w in warnings:
            print(f"  - {w}")

    if large_images:
        total_mb = sum(kb for kb, _ in large_images) / 1024
        print(f"\n[OVERSIZED IMAGES] ({len(large_images)} files, {total_mb:.1f} MB total — showing top 15)")
        for kb, path in large_images[:15]:
            print(f"  - {kb/1024:6.2f} MB  {path}")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

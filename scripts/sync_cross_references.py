#!/usr/bin/env python3
"""Clean stray empty YAML bullets and synchronize bidirectional cross-references
across _students/, _researches/, and _publications/."""

from __future__ import annotations

import pathlib
import re
from typing import Any

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FM_RE = re.compile(r"\A---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|\Z)", re.DOTALL)


def load_doc(p: pathlib.Path) -> tuple[str, str, str, dict[str, Any]]:
    txt = p.read_text(encoding="utf-8")
    m = FM_RE.match(txt)
    if not m:
        raise ValueError(f"Missing front matter in {p}")
    fm_raw = m.group(1)
    body = txt[m.end() :]
    data = yaml.safe_load(fm_raw) or {}
    return txt, fm_raw, body, data


def clean_stray_bullets() -> int:
    cleaned_count = 0
    for folder in ("_students", "_researches", "_publications"):
        for p in sorted((ROOT / folder).glob("*.md")):
            txt = p.read_text(encoding="utf-8")
            m = FM_RE.match(txt)
            if not m:
                continue
            fm_raw = m.group(1)
            cleaned_fm = re.sub(r"^[ \t]*-[ \t]*(?:#[^\r\n]*)?(?:\r?\n|\Z)", "", fm_raw, flags=re.MULTILINE)
            cleaned_fm = re.sub(
                r"^([a-z_]+):[ \t]*(?:\r?\n(?=[a-z_#])|\Z)",
                r"\1: []\n",
                cleaned_fm,
                flags=re.MULTILINE,
            )
            if cleaned_fm != fm_raw:
                p.write_text(f"---\n{cleaned_fm.strip()}\n---\n{txt[m.end():]}", encoding="utf-8")
                print(f"Cleaned stray YAML bullets in {p.relative_to(ROOT).as_posix()}")
                cleaned_count += 1
    return cleaned_count


def clean_list(raw: Any) -> list[str]:
    if not isinstance(raw, list):
        return []
    out: list[str] = []
    for item in raw:
        if item is not None and str(item).strip():
            val = str(item).strip()
            if val not in out:
                out.append(val)
    return out


def upsert_list_field(p: pathlib.Path, field: str, new_vals: list[str]) -> bool:
    _, fm_raw, body, d = load_doc(p)
    old_vals = clean_list(d.get(field))
    if old_vals == new_vals and isinstance(d.get(field), list) and None not in (d.get(field) or []):
        return False

    fmt_inline = "[" + ", ".join(f'"{v}"' for v in new_vals) + "]"
    pattern_block = re.compile(rf"^{field}:[ \t]*\r?\n(?:[ \t]*-[ \t]*[^\r\n]*\r?\n)+", re.MULTILINE)
    pattern_inline = re.compile(rf"^{field}:[ \t]*\[[^\r\n]*\]([ \t]*#[^\r\n]*)?$", re.MULTILINE)
    pattern_empty = re.compile(rf"^{field}:[ \t]*([ \t]*#[^\r\n]*)?$", re.MULTILINE)

    if pattern_block.search(fm_raw):
        if new_vals:
            lines = "".join(f'  - "{v}"\n' for v in new_vals)
            repl = f"{field}:\n{lines}"
        else:
            repl = f"{field}: []\n"
        fm_new = pattern_block.sub(repl, fm_raw, count=1)
    elif pattern_inline.search(fm_raw):
        fm_new = pattern_inline.sub(lambda m: f"{field}: {fmt_inline}" + (m.group(1) or ""), fm_raw, count=1)
    elif pattern_empty.search(fm_raw):
        fm_new = pattern_empty.sub(lambda m: f"{field}: {fmt_inline}" + (m.group(1) or ""), fm_raw, count=1)
    else:
        fm_new = fm_raw.rstrip() + f"\n{field}: {fmt_inline}"

    p.write_text(f"---\n{fm_new.strip()}\n---\n{body}", encoding="utf-8")
    print(f"Synced `{field}` in {p.relative_to(ROOT).as_posix()} -> {new_vals}")
    return True


def main() -> int:
    clean_stray_bullets()

    students: dict[str, dict[str, Any]] = {}
    researches: dict[str, dict[str, Any]] = {}
    pubs: dict[str, dict[str, Any]] = {}

    for p in sorted((ROOT / "_students").glob("*.md")):
        _, _, _, d = load_doc(p)
        if d.get("published") is False:
            continue
        sid = str(d.get("name") or p.stem).strip()
        students[sid] = {
            "p": p,
            "rp": clean_list(d.get("research_projects")),
            "pub": clean_list(d.get("publications")),
        }

    for p in sorted((ROOT / "_researches").glob("*.md")):
        _, _, _, d = load_doc(p)
        if d.get("published") is False:
            continue
        rid = p.stem
        researches[rid] = {
            "p": p,
            "st": clean_list(d.get("students")),
            "pub": clean_list(d.get("publications")),
        }

    for p in sorted((ROOT / "_publications").glob("*.md")):
        _, _, _, d = load_doc(p)
        if d.get("published") is False:
            continue
        pid = str(d.get("name") or p.stem).strip()
        pubs[pid] = {
            "p": p,
            "st": clean_list(d.get("students")),
            "rp": clean_list(d.get("research_projects")),
        }

    # Symmetrize edges across all 3 collections
    changed = True
    while changed:
        changed = False
        for sid, s in students.items():
            for rid in list(s["rp"]):
                if rid in researches and sid not in researches[rid]["st"]:
                    researches[rid]["st"].append(sid)
                    changed = True
            for pid in list(s["pub"]):
                if pid in pubs and sid not in pubs[pid]["st"]:
                    pubs[pid]["st"].append(sid)
                    changed = True
                # If student belongs to exactly 1 research project and paper has none, link paper -> project
                if pid in pubs and len(s["rp"]) == 1 and not pubs[pid]["rp"]:
                    only_rid = s["rp"][0]
                    if only_rid in researches:
                        pubs[pid]["rp"].append(only_rid)
                        changed = True

        for rid, r in researches.items():
            for sid in list(r["st"]):
                if sid in students and rid not in students[sid]["rp"]:
                    students[sid]["rp"].append(rid)
                    changed = True
            for pid in list(r["pub"]):
                if pid in pubs and rid not in pubs[pid]["rp"]:
                    pubs[pid]["rp"].append(rid)
                    changed = True

        for pid, pub in pubs.items():
            for sid in list(pub["st"]):
                if sid in students and pid not in students[sid]["pub"]:
                    students[sid]["pub"].append(pid)
                    changed = True
            for rid in list(pub["rp"]):
                if rid in researches and pid not in researches[rid]["pub"]:
                    researches[rid]["pub"].append(pid)
                    changed = True

    updates = 0
    for s in students.values():
        updates += int(upsert_list_field(s["p"], "research_projects", s["rp"]))
        updates += int(upsert_list_field(s["p"], "publications", s["pub"]))
    for r in researches.values():
        updates += int(upsert_list_field(r["p"], "students", r["st"]))
        updates += int(upsert_list_field(r["p"], "publications", r["pub"]))
    for pub in pubs.values():
        updates += int(upsert_list_field(pub["p"], "students", pub["st"]))
        updates += int(upsert_list_field(pub["p"], "research_projects", pub["rp"]))

    print(f"Done. Updated {updates} front-matter list field(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

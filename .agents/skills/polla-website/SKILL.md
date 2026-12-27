---
name: polla-website
description: >-
  Maintain, author, validate, and optimize Dr. Polla Fattah's Jekyll personal website
  (polla.dev / polla-fattah.github.io). Use when adding or updating blog posts,
  publications, research projects, students, books, lectures, layouts, SEO files
  (robots.txt, llms.txt), or optimizing images and auditing the live site.
---

# Polla.dev Jekyll Website Maintenance Skill

## Site Architecture
- **Domain:** `https://polla.dev` (configured via `CNAME` and `_config.yml`).
- **Root SEO files:** `robots.txt` and `llms.txt` MUST stay at the repository root (never under `static/`) so Jekyll publishes them at `/robots.txt` and `/llms.txt`.
- **Collections:** `_posts/`, `_publications/`, `_researches/`, `_students/`, `_books/`, `_lectures/`, `_projects/`, `_awards/`, `_jobs/`, `_educations/`, `_contact/`.
- **DRY Partials:**
  - `_includes/entry-hero.html`: shared hero header used across all 9 collection/post layouts.
  - `_includes/related-academic.html`: unified bidirectional academic cross-reference renderer (`student`, `research`, `publication`). Always link collection items via `.url` (never `.permalink`).
- **Top-level pages:** `pages/*.html` (permalinks live under `/academy/...`, `/business/...`, `/about/`, `/contacts/`, `/jobs/`, `/developer/`).

## Authoring Conventions

### 1. Blog Posts (`_posts/`)
- Filename: `YYYY-MM-DD-slug-title.md` with YAML front matter (`layout: post`, `title`, `subtitle`, `date`, `background`, `author`, `categories`, `tags`).
- Images: place in `img/posts/YYYY-MM-DD-slug-title/` and link as `/img/posts/YYYY-MM-DD-slug-title/<image>`.
- Keep new images **under 500 KB** (max width ~1920px, JPEG quality ~82 or WebP). Do **not** commit raw camera photos (>2 MB) or `.mp4` videos into `img/`.

### 2. Academic Cross-References (`_students`, `_researches`, `_publications`)
Always keep relationships **bidirectional** and use IDs (never display names):
- **Student ID:** `name` field (lowercase, no spaces, e.g. `"alaa"`).
- **Research ID:** filename without `.md` (e.g. `"2023-02-10-autism-detection"`).
- **Publication ID:** `name` field (lowercase, hyphenated).
- Never leave stray empty `-` entries in YAML lists.

### 3. Books (`_books/`) & `llms.txt`
- Each book in `_books/` defines `external_url` (e.g. `https://polla.dev/frontend-book/`).
- When adding a new book, also add it to `llms.txt` with its exact `external_url`.

## Validation & Optimization Workflows

### Validate & Sync Content, Cross-References & Asset Links
Synchronize bidirectional academic relationships automatically:
```powershell
python scripts/sync_cross_references.py
```
Run strict validation after any content or structural edit:
```powershell
python scripts/validate_site.py --strict
```
This checks:
- YAML front matter & stray empty list entries
- Bidirectional ID consistency across `_students`, `_researches`, `_publications`
- Missing local `/img/...` and `/assets/...` references
- Oversized images (> 500 KB)

### Optimize Oversized Images
Preview savings first (dry-run by default):
```powershell
python scripts/optimize_images.py --min-kb 500 --max-width 1920 --quality 82
```
Apply in-place once reviewed:
```powershell
python scripts/optimize_images.py --min-kb 500 --max-width 1920 --quality 82 --apply
```

### Local Build & Chrome DevTools Audit
- Fast incremental local preview: `bundle exec jekyll serve --incremental`
- Full production check: `bundle exec jekyll build`
- Use the **Chrome DevTools** plugin (`chrome-devtools`, `a11y-debugging`, `debug-optimize-lcp`) to verify rendered pages, broken images, console errors, and LCP performance.

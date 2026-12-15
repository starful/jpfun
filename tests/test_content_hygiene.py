"""Catch editor/AI working notes and template leftovers before they ship."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "app" / "content"
TEMPLATES = ROOT / "app" / "templates"

# Phrases that describe an edit rather than the place (they leaked into
# summaries shown on the home page and in search snippets).
NOTE_RE = re.compile(
    r"\b(Repositioned|Strengthened title|Enhanced title|Emphasized '|Refined meta|"
    r"for discovery|more discoverable|keywords? in title|reordered meta|"
    r"to address low impressions)\b",
    re.I,
)
FIELD_RE = re.compile(r"^(title|seo_title|summary|description|seo_description):(.*(?:\n  .*)*)", re.M)


def _md_files():
    return sorted(CONTENT.rglob("*.md"))


def test_no_editor_notes_in_frontmatter():
    bad = []
    for path in _md_files():
        head = path.read_text(encoding="utf-8").split("\n---", 2)[0]
        for m in FIELD_RE.finditer(head):
            if NOTE_RE.search(m.group(2)):
                bad.append(f"{path.relative_to(ROOT)}: {m.group(1)}")
    assert not bad, bad


def test_no_template_leftovers():
    bad = [
        str(p.relative_to(ROOT))
        for p in TEMPLATES.rglob("*.html")
        if re.search(r"OK Template|https?://example\.com", p.read_text(encoding="utf-8"))
    ]
    assert not bad, bad


def test_redirect_targets_exist_and_sources_are_gone():
    from app.redirects import ITEM_REDIRECTS

    for src, dst in ITEM_REDIRECTS.items():
        for lang in ("en", "ko"):
            assert not (CONTENT / f"{src}_{lang}.md").exists(), src
            assert (CONTENT / f"{dst}_{lang}.md").exists(), dst

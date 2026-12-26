"""Generate a table of contents from Markdown headings."""
import re

_HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
_ANCHOR = re.compile(r"[^\w\s-]")


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = _ANCHOR.sub("", text)
    return text.replace(" ", "-")


def extract_headings(markdown: str):
    """Yield (level, title) for every ATX heading outside fenced code."""
    in_fence = False
    for line in markdown.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = _HEADING.match(line)
        if m:
            yield len(m.group(1)), m.group(2).strip()


def build_toc(markdown: str) -> str:
    lines = []
    for level, title in extract_headings(markdown):
        indent = "  " * (level - 1)
        lines.append(f"{indent}- [{title}](#{slugify(title)})")
    return "\n".join(lines)

#!/usr/bin/env python3
"""Build the app privacy/support pages: src/<slug>.md -> public/<slug>/index.html.

The sources were copied verbatim from the Notion pages (Dec 2026). They use a small
Markdown subset with inline HTML (<b>, <i>, <code>, <br />), which this converter
covers: headings, paragraphs, - and 1. lists, pipe tables, --- rules and [links](url).
"""
import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "docs"  # GitHub Pages serves main:/docs

# Order on the index page.
APPS = ["vaultly", "wax-sketch", "cliff", "feelings", "carry", "tether-swing"]


def amp(text):
    """Escape bare ampersands, leave entities and inline HTML alone."""
    return re.sub(r"&(?!#?\w+;)", "&amp;", text)


def inline(text):
    text = amp(text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return text


def slugify(text):
    text = re.sub(r"<[^>]+>", "", text).lower()
    text = re.sub(r"^\d+\.\s*", "", text)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def convert(md):
    lines = md.split("\n")
    levels = [len(m.group(1)) for l in lines if (m := re.match(r"(#+) ", l))]
    shift = 2 - min(levels) if levels else 0  # top heading in body becomes <h2>
    out, para, i = [], [], 0

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            flush()
            i += 1
        elif m := re.match(r"(#+) (.*)", line):
            flush()
            level = min(len(m.group(1)) + shift, 6)
            text = inline(m.group(2))
            out.append(f'<h{level} id="{slugify(m.group(2))}">{text}</h{level}>')
            i += 1
        elif line == "---":
            flush()
            out.append("<hr>")
            i += 1
        elif re.match(r"(- |\d+\. )", line):
            flush()
            tag = "ul" if line.startswith("- ") else "ol"
            items = []
            while i < len(lines) and re.match(r"(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i]).strip())
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(t)}</li>" for t in items) + f"</{tag}>")
        elif line.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-+", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            t = "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append('<div class="table"><table>' + t + "</tbody></table></div>")
        else:
            para.append(line)
            i += 1
    flush()
    return "\n".join(out)


def parse(path):
    meta_block, body = path.read_text().split("\n---\n", 1)
    meta = dict(l.split(": ", 1) for l in meta_block.strip().splitlines())
    return meta, body


def page(title, body, description, back=True):
    # Relative paths: the site lives under /apps/ on siempi-ag.github.io.
    root = "../" if back else ""
    nav = f'<a href="{root}">All apps</a>' if back else '<a href="https://siempi.ch">siempi.ch</a>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header><span>Siempi AG</span>{nav}</header>
<main>
<h1>{amp(title)}</h1>
{body}
</main>
<footer>Siempi AG · Gartenstrasse 6, 6300 Zug, Switzerland · <a href="https://siempi.ch">siempi.ch</a></footer>
</body>
</html>
"""


def main():
    OUT.mkdir(exist_ok=True)
    shutil.copy(ROOT / "style.css", OUT / "style.css")
    (OUT / ".nojekyll").write_text("")
    rows = []
    for slug in APPS:
        meta, body = parse(SRC / f"{slug}.md")
        (OUT / slug).mkdir(exist_ok=True)
        desc = f"Privacy policy and support for {meta['app']}, an app by Siempi AG."
        (OUT / slug / "index.html").write_text(page(meta["title"], convert(body), desc))
        rows.append(f'<li><a href="{slug}/">{amp(meta["app"])}</a></li>')
    index = '<p>Privacy policies and support for the apps Siempi AG publishes.</p>\n<ul class="apps">' + "".join(rows) + "</ul>"
    (OUT / "index.html").write_text(page("Siempi apps", index, "Privacy policies and support for Siempi AG's apps.", back=False))
    print(f"built {len(APPS)} pages + index into {OUT}")


if __name__ == "__main__":
    main()

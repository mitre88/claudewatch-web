"""Small Markdown subset used by the site generator. Standard library only.

Front matter: `key: value` lines, or `key:` followed by `- item` lines.
Blocks: ## / ### headings, paragraphs, - and 1. lists, | tables |, ``` fences
(```bash title="Terminal" copy), ::: name Title … ::: containers, raw HTML.
Inline: `code`, **bold**, *emphasis*, [text](url).
"""
import html
import re
import unicodedata


def slugify(text):
    text = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", "", text))
    text = text.encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def front_matter(source):
    _, head, body = source.split("---\n", 2)
    meta, current = {}, None
    for line in head.splitlines():
        if not line.strip():
            continue
        if line.startswith("- ") and current:
            meta[current].append(line[2:].strip())
            continue
        key, _, value = line.partition(":")
        current = key.strip()
        meta[current] = value.strip() or []
    return meta, body.strip("\n")


NOWRAP = ' class="nowrap"'  # short commands stay on one line


def inline(text):
    stash = []

    def keep(markup):
        stash.append(markup)
        return f"\x00{len(stash) - 1}\x00"

    text = re.sub(r"`([^`]+)`", lambda m: keep(f"<code{NOWRAP if len(m[1]) <= 22 else ''}>{html.escape(m[1], quote=False)}</code>"), text)
    text = html.escape(text, quote=False)

    def link(match):
        label, url = match[1], html.escape(html.unescape(match[2]))
        rel = ' rel="noopener"' if url.startswith("http") else ""
        return f"{keep(f'<a href={chr(34)}{url}{chr(34)}{rel}>')}{label}{keep('</a>')}"

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", text)
    text = text.replace("Wi-Fi", '<span class="nowrap">Wi-Fi</span>')
    while "\x00" in text:
        text = re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m[1])], text)
    return text


def _cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def _table(rows):
    head, body = _cells(rows[0]), [_cells(r) for r in rows[2:]]
    out = ['<div class="table-scroll"><table><thead><tr>']
    out += [f'<th scope="col">{inline(c)}</th>' for c in head]
    out.append("</tr></thead><tbody>")
    for row in body:
        out.append(f'<tr><th scope="row">{inline(row[0])}</th>')
        out += [
            f'<td data-label="{html.escape(re.sub(r"[`*]", "", label))}">{inline(c)}</td>'
            for label, c in zip(head[1:], row[1:])
        ]
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def _code(info, lines, labels):
    title = re.search(r'title="([^"]+)"', info)
    copy = re.search(r"\bcopy\b", info)
    code = html.escape("\n".join(lines), quote=False)
    bar = ""
    if title or copy:
        button = (
            f'<button type="button" class="copy-button" data-copy-code hidden '
            f'data-copied-label="{html.escape(labels["copied"])}">{html.escape(labels["copy"])}</button>'
            if copy else ""
        )
        bar = f'<div class="code-bar"><span>{html.escape(title[1]) if title else ""}</span>{button}</div>'
    focus = ' tabindex="0"'  # keyboard users can scroll long commands
    wrap = " data-wrap" if info.startswith("text") and not re.search(r"[├└]", code) else ""
    return f'<div class="code"{wrap}>{bar}<pre{"" if wrap else focus}><code>{code}</code></pre></div>'


def render(body, labels, toc=None):
    toc = [] if toc is None else toc
    lines, out, i = body.split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("```"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            out.append(_code(line[3:], lines[i + 1:j], labels))
            i = j + 1
        elif line.startswith("::: "):
            name, _, title = line[4:].partition(" ")
            j = i + 1
            while lines[j].strip() != ":::":
                j += 1
            inner = render("\n".join(lines[i + 1:j]), labels, [])
            head = f'<p class="box-title">{inline(title)}</p>' if title else ""
            out.append(f'<div class="box box-{name}">{head}{inner}</div>')
            i = j + 1
        elif line.startswith("<"):
            j = i
            while j < len(lines) and lines[j].strip():
                j += 1
            out.append("\n".join(lines[i:j]))
            i = j
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            text = line[level:].strip()
            custom = re.search(r"\s*\{#([\w-]+)\}$", text)
            ident = custom[1] if custom else slugify(text)
            text = text[: custom.start()] if custom else text
            if level == 2:
                toc.append((ident, re.sub(r"<[^>]+>", "", inline(text))))
            out.append(f'<h{level} id="{ident}">{inline(text)}</h{level}>')
            i += 1
        elif line.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            out.append(_table(lines[i:j]))
            i = j
        elif re.match(r"(-|\d+\.) ", line):
            ordered = line[0] != "-"
            items, j = [], i
            while j < len(lines) and (re.match(r"(-|\d+\.) ", lines[j]) or lines[j].startswith("  ")):
                if lines[j].startswith("  "):
                    items[-1] += " " + lines[j].strip()
                else:
                    items.append(lines[j].split(" ", 1)[1])
                j += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(t)}</li>" for t in items) + f"</{tag}>")
            i = j
        else:
            j = i
            while j < len(lines) and lines[j].strip() and not re.match(r"(```|::: |<|#|\||- |\d+\. )", lines[j]):
                j += 1
            out.append(f"<p>{inline(' '.join(x.strip() for x in lines[i:j]))}</p>")
            i = max(j, i + 1)
    return "\n".join(out)


def words(markup):
    return len(re.sub(r"<[^>]+>", " ", markup).split())

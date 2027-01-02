#!/usr/bin/env python3
"""Static checks for published links, resources, RSS, headings, search tags and structured data."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
HOST = "claudemonitor.app"
SITE = f"https://{HOST}"
SKIP = {"tools", "content", ".claude", ".git", ".github", ".playwright-mcp", ".vercel"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
problems = []
PARTNERS = {
    'gtavi.page', 'veracruzdocente.com', 'robotikum.app', 'anatomiaen3d.com',
    'zootomia.com', 'nextechia.dev', 'dronesim.app', 'mirofish.page',
}


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.stack, self.ids, self.links, self.h, self.meta, self.images, self.alternates = [], [], [], [], {}, [], {}
        self.resources = []
        self.canonical = self.title = self.lang = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID:
            self.stack.append(tag)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        if tag in ("a", "area"):
            self.links.extend(a[key] for key in ("href", "data-href-es") if key in a)
        if re.fullmatch("h[1-6]", tag):
            self.h.append(int(tag[1]))
        if tag == "img":
            self.images.append(a)
        if tag == "meta":
            name = a.get("name") or a.get("property")
            self.meta[name] = a.get("content")
            if name == "og:url":
                self.links.append(a.get("content"))
            if name == "twitter:image":
                self.resources.append(a.get("content"))
        if tag == "link":
            href = a.get("href") or ""
            if a.get("rel") == "canonical":
                self.canonical = href
            elif "hreflang" in a:
                self.alternates[a["hreflang"]] = href
            elif a.get("rel") in ("next", "prev"):
                self.links.append(href)
            else:
                self.resources.append(href)
        self.resources.extend(a[key] for key in ("src", "poster") if key in a)
        for key in ("srcset", "imagesrcset"):
            if srcset := a.get(key):
                self.resources.extend(re.findall(r"(?:^|,)\s*(\S+?)(?=,?\s|$)", srcset))

    def handle_data(self, data):
        if self.stack and self.stack[-1] == "title":
            self.title = (self.title or "") + data

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            problems.append(f"unbalanced </{tag}> at {self.getpos()}")


def url_of(file):
    rel = file.relative_to(ROOT).as_posix()
    return "/" + rel.removesuffix("index.html" if file.name == "index.html" else ".html")


def check_link(source, link, *, resource=False):
    if not link or not link.strip():
        problems.append(f"{source}: empty link")
        return
    try:
        dest = urlsplit(urljoin(SITE + source, link.strip()))
    except ValueError:
        problems.append(f"{source}: invalid URL {link}")
        return
    if dest.scheme not in ("http", "https") or dest.hostname not in (HOST, f"www.{HOST}"):
        return
    path = unquote(dest.path) or "/"
    if path.startswith("/_vercel/"):
        return
    relative = Path(path.lstrip("/"))
    file = ROOT / relative
    if not resource:
        if path.endswith(".html"):
            target = pages.get(url_of(file))
        else:
            target = pages.get(path) or pages.get(path + "/")
        if target:
            if dest.fragment and unquote(dest.fragment) not in target[1].ids:
                problems.append(f"{source}: missing anchor {link}")
            return
    if SKIP.intersection(relative.parts) or not file.resolve().is_relative_to(ROOT) or not file.is_file():
        problems.append(f"{source}: broken link {link}")


def check_links(source, page):
    for link in page.links:
        check_link(source, link)
    for resource in page.resources:
        check_link(source, resource, resource=True)


def check_feed(url):
    try:
        channel = ET.parse(ROOT / url.lstrip("/")).find("channel")
    except (OSError, ET.ParseError) as error:
        problems.append(f"{url}: cannot read RSS: {error}")
        return
    if channel is None or channel.find("item") is None:
        problems.append(f"{url}: missing RSS channel or items")
        return
    for atom in channel.findall("{http://www.w3.org/2005/Atom}link"):
        check_link(url, atom.get("href"), resource=True)
    for entry in [channel, *channel.findall("item")]:
        link = entry.findtext("link")
        check_link(url, link)
        guid = entry.find("guid")
        if guid is not None and guid.get("isPermaLink") != "false" and guid.text != link:
            check_link(url, guid.text)
        check_links(url, Page(entry.findtext("description", "")))


def check_page(url, file, page):
    text = file.read_text(encoding="utf-8")

    def say(message):
        problems.append(f"{url}: {message}")

    blocks = re.findall(r'(?s)<section class="partner-sites".*?</section>', text)
    if len(blocks) != 1 + text.count('<template data-partners-lang='):
        say("missing or duplicate partner footer")
    for block in blocks:
        banner = re.search(r'<a class="partner-invitation" href="mailto:.*?</a>', block, re.DOTALL)
        if not banner or not all(f'class="{part}"' in banner[0] for part in ("ad-window", "ad-heading", "ad-copy", "ad-cta")):
            say("missing illustration, message or action in the advertising banner")
        links = [urlsplit(href) for href in Page(block).links]
        if len(links) != 9 or {link.hostname for link in links[:-1] if link.scheme == "https"} != PARTNERS:
            say("expected one link to each partner site")
        elif (links[-1].scheme != "mailto" or links[-1].path != "bedr10_capacitacion@hotmail.com"
              or HOST not in parse_qs(links[-1].query).get("subject", [""])[0]):
            say("missing advertising contact or site name in subject")
    if page.h.count(1) != 1:
        say(f"{page.h.count(1)} h1 headings")
    if url not in ("/support", "/privacy", "/terms") and any(b - a > 1 for a, b in zip(page.h, page.h[1:])):
        say(f"heading level skipped {page.h}")
    if len(page.ids) != len(set(page.ids)):
        say(f"duplicate ids {[i for i in set(page.ids) if page.ids.count(i) > 1]}")
    if page.canonical != SITE + url:
        say(f"canonical is {page.canonical}")
    for kind, value, low, high, seen in (("title", page.title, 15, 70, titles), ("description", page.meta.get("description"), 70, 165, descriptions)):
        if not value or not low <= len(value) <= high:
            say(f"{kind} has {len(value or '')} characters")
        if value in seen:
            say(f"{kind} repeated from {seen[value]}")
        seen[value] = url
    for lang, href in page.alternates.items():
        target = pages.get(href.removeprefix(SITE))
        if not target:
            say(f"alternate {lang} points to a missing page {href}")
        elif lang != "x-default" and SITE + url not in target[1].alternates.values():
            say(f"{href} does not link back")
        elif lang not in ("x-default", target[1].lang):
            say(f"alternate {lang} points to a page in {target[1].lang}")
    for image in page.images:
        if "alt" not in image or "width" not in image:
            say(f"image without alt or size {image.get('src')}")
    check_links(url, page)
    for block in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', text):
        for node in json.loads(block)["@graph"]:
            if node["@type"] == "Article" and (node["headline"] not in re.sub(r"<[^>]+>", "", text) or len(node["headline"]) > 110):
                say("article headline is not on the page")
    image = page.meta.get("og:image")
    if not image or not image.startswith(SITE + "/"):
        say(f"share image missing {image}")
    else:
        check_link(url, image, resource=True)


files = [f for f in ROOT.rglob("*.html") if not SKIP & set(f.relative_to(ROOT).parts)]
pages = {}
for file in files:
    before = len(problems)
    pages[url_of(file)] = (file, Page(file.read_text(encoding="utf-8")))
    problems[before:] = [f"{url_of(file)}: {p}" for p in problems[before:]]

titles, descriptions = {}, {}
for url, (file, page) in pages.items():
    check_page(url, file, page)

for feed in ("/feed.xml", "/es/feed.xml"):
    check_feed(feed)

listed = set(re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text()))
expected = {SITE + url for url in pages}
problems += [f"not in sitemap: {u}" for u in expected - listed] + [f"sitemap lists a missing page: {u}" for u in listed - expected]

for name in ("privacy", "support", "terms", "install.sh", "uninstall.sh", "watch-server.sh"):
    if not any((ROOT / (name + ext)).is_file() for ext in ("", ".html")):
        problems.append(f"existing address lost: /{name}")

print(f"{len(pages)} pages checked")
print("\n".join(problems) or "No problems found")
sys.exit(bool(problems))

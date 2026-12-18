#!/usr/bin/env python3
"""Portfolio check for CRE136 student sites.

Runs after GitHub builds the site and reports, in plain English, anything an
employer would trip over: leftover template text, placeholder images,
broken links, missing alt text and a missing CV.

Usage: python3 check_portfolio.py <built site folder> <repository folder>
Exit code 1 means there is at least one problem to fix before submission.
"""
import os
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urldefrag, urlparse, unquote

SITE, REPO = sys.argv[1], sys.argv[2]

PLACEHOLDER_TEXT = ["TODO:", "Your Name", "YOUR-GITHUB-USERNAME", "Page Title",
                    "Placeholder 1", "sample content that goes here"]
PLACEHOLDER_IMAGES = ["placeholder.png", "placeholder-2.png", "logo-placeholder.png"]
GENERIC_SOCIAL = re.compile(r"^https?://(www\.)?(twitter|x|facebook|instagram)\.com/?$")
SIGN_IN_HOSTS = ("onedrive.live.com", "1drv.ms", "sharepoint.com")

errors, warnings = [], []
found = {}  # problem -> pages it appears on


def add(problem, page):
    found.setdefault(problem, []).append(page)



def read_config_value(key):
    with open(os.path.join(REPO, "_config.yml"), encoding="utf-8") as f:
        for line in f:
            m = re.match(rf"^{key}\s*:\s*(.*)$", line)
            if m:
                value = m.group(1).split(" #")[0].strip().strip('"').strip("'")
                return value
    return ""


BASEURL = read_config_value("baseurl").rstrip("/")
SITE_URL = read_config_value("url").rstrip("/").lower()
SKIP_EXTERNAL = ("fonts.googleapis.com", "cdn.jsdelivr.net", "jekyllrb.com", "mademistakes.com")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.images_without_alt, self.text = [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "img":
            if a.get("src"):
                self.links.append(a["src"])
            if not (a.get("alt") or "").strip():
                self.images_without_alt.append(a.get("src", "?"))
        if tag in ("iframe", "source") and a.get("src"):
            self.links.append(a["src"])

    def handle_data(self, data):
        self.text.append(data)


def page_name(path):
    rel = os.path.relpath(path, SITE).replace(os.sep, "/")
    return "/" + rel.replace("index.html", "")


def local_target_exists(url):
    path = unquote(urlparse(url).path)
    if BASEURL and path.startswith(BASEURL):
        path = path[len(BASEURL):]
    target = os.path.join(SITE, path.lstrip("/"))
    if os.path.isdir(target):
        target = os.path.join(target, "index.html")
    return os.path.exists(target) or os.path.exists(target + ".html")


def check_external(url):
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "Mozilla/5.0 portfolio-check"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return None


# ---- 1. Leftover template files in the repository -------------------------
if os.path.isdir(os.path.join(REPO, "_pages", "reference")):
    errors.append("The template's reference pages are still in your site. Delete the `_pages/reference` folder.")
for name in sorted(os.listdir(os.path.join(REPO, "_projects"))) if os.path.isdir(os.path.join(REPO, "_projects")) else []:
    if name.startswith("example-"):
        errors.append(f"`_projects/{name}` is an example project. Rename it for your own project or delete it.")
if not read_config_value("cv"):
    warnings.append("No CV is set, so there is no Download CV button. Add `cv:` in `_config.yml` (see docs/04-adding-your-cv.md).")

# ---- 2. Every built page ---------------------------------------------------
external = {}
for root, _, files in os.walk(SITE):
    for f in files:
        if not f.endswith(".html"):
            continue
        path = os.path.join(root, f)
        page = page_name(path)
        if page.startswith("/reference/"):
            continue
        parser = PageParser()
        with open(path, encoding="utf-8") as fh:
            parser.feed(fh.read())
        text = " ".join(parser.text)

        for phrase in PLACEHOLDER_TEXT:
            if phrase in text:
                add(f"Template text \"{phrase}\" is still on", page)
        for src in parser.images_without_alt:
            add(f"Image `{os.path.basename(src)}` has no alt text on", page)

        for link in parser.links:
            url, _ = urldefrag(link)
            if not url or url.startswith(("mailto:", "tel:", "javascript:")):
                continue
            if any(img in url for img in PLACEHOLDER_IMAGES):
                add(f"Placeholder image `{os.path.basename(url)}` is still used on", page)
            if GENERIC_SOCIAL.match(url):
                add(f"A link goes to the {urlparse(url).netloc} home page instead of your profile (`{url}`) on", page)
                continue
            if SITE_URL and url.lower().startswith(SITE_URL + "/"):
                url = url[len(SITE_URL):]  # a full link to your own site: check it as a local page
            if url.startswith(("http://", "https://", "//")):
                if any(h in url for h in SKIP_EXTERNAL):
                    continue
                if any(h in url for h in SIGN_IN_HOSTS):
                    warnings.append(f"`{page}` links to OneDrive or SharePoint, which usually asks visitors to sign in: `{url}`. Upload the file to your repository instead.")
                external.setdefault(url, set()).add(page)
            elif not local_target_exists(url):
                add(f"Broken link `{url}` on", page)

for problem, pages in found.items():
    errors.append(problem + " " + ", ".join(f"`{p}`" for p in sorted(set(pages))))

# ---- 3. External links (checked once each) ---------------------------------
for url, pages in sorted(external.items()):
    status = check_external(url if not url.startswith("//") else "https:" + url)
    where = ", ".join(f"`{p}`" for p in sorted(pages))
    if status is None:
        warnings.append(f"Could not reach `{url}` (on {where}). Open it yourself to check it works.")
    elif status in (404, 410):
        errors.append(f"Broken link `{url}` (on {where}) returns 'not found'.")
    elif status >= 400:
        warnings.append(f"`{url}` (on {where}) returned error {status}. Some sites block automatic checks, so open it yourself while signed out.")

# ---- Report -----------------------------------------------------------------
errors = list(dict.fromkeys(errors))
warnings = list(dict.fromkeys(warnings))
lines = ["# Portfolio check", ""]
if not errors and not warnings:
    lines.append("Everything passed. Now ask a classmate to try your site on their phone.")
if errors:
    lines += [f"## Fix before you submit ({len(errors)})", ""] + [f"- {e}" for e in errors] + [""]
if warnings:
    lines += [f"## Check these by hand ({len(warnings)})", ""] + [f"- {w}" for w in warnings] + [""]
report = "\n".join(lines)
print(report)
summary = os.environ.get("GITHUB_STEP_SUMMARY")
if summary:
    with open(summary, "a", encoding="utf-8") as fh:
        fh.write(report + "\n")
sys.exit(1 if errors else 0)

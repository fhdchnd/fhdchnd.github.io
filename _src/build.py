"""Build the static site and the PDF source from content.py.
Usage: python3 _src/build.py   (run from the site root)
Needs: playwright with chromium (for diagrams and the PDF) and a local mermaid.min.js
(set MERMAID_JS, default ../scratch/npm/node_modules/mermaid/dist/mermaid.min.js)."""
import html, json, os, pathlib, re, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
import content as C

SITE = pathlib.Path(__file__).resolve().parent.parent
SRC = SITE / "_src"
OUT_ROOT = SITE.parent  # /workspace/fde-portfolio
MERMAID = pathlib.Path(os.environ.get("MERMAID_JS", OUT_ROOT / "scratch/npm/node_modules/mermaid/dist/mermaid.min.js"))
FONTS = pathlib.Path(os.environ.get("PLEX_DIR", OUT_ROOT / "scratch/npm/node_modules/@fontsource"))

def subst(s):
    return s.replace("REPO_SEARCH", C.REPO_SEARCH).replace("REPO_LOAN", C.REPO_LOAN)

# ---------- diagrams ----------
MCFG = {"startOnLoad": False, "htmlLabels": False, "securityLevel": "strict", "theme": "base",
        "flowchart": {"curve": "basis", "padding": 12, "nodeSpacing": 30, "rankSpacing": 46},
        "themeVariables": {"fontFamily": "IBM Plex Sans, Arial, sans-serif", "fontSize": "15px",
          "primaryColor": "#FFFFFF", "primaryBorderColor": "#14181F", "primaryTextColor": "#14181F",
          "lineColor": "#5B6470", "secondaryColor": "#EAF3F3", "tertiaryColor": "#F3F3EE",
          "clusterBkg": "#F3F3EE", "clusterBorder": "#D8D8D0", "edgeLabelBackground": "#FAFAF7"}}

def render_diagrams():
    from playwright.sync_api import sync_playwright
    outdir = SITE / "static/diagrams"; outdir.mkdir(parents=True, exist_ok=True)
    font = (FONTS / "ibm-plex-sans/files/ibm-plex-sans-latin-400-normal.woff2").as_uri()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.set_content(f'<html><head><style>@font-face{{font-family:"IBM Plex Sans";src:url("{font}")}}</style></head><body><span style="font-family:IBM Plex Sans">x</span></body></html>')
        pg.wait_for_timeout(300)
        pg.add_script_tag(content=MERMAID.read_text())
        pg.evaluate(f"mermaid.initialize({json.dumps(MCFG)})")
        for f in sorted((SRC / "diagrams").glob("*.mmd")):
            svg = pg.evaluate("async ([id,src]) => (await mermaid.render(id, src)).svg", ["dg" + f.stem[:2], f.read_text()])
            assert "foreignObject" not in svg
            (outdir / (f.stem + ".svg")).write_text(svg)
            shutil.copy(f, OUT_ROOT / "diagrams" / f.name)
            (OUT_ROOT / "diagrams" / (f.stem + ".svg")).write_text(svg)
        b.close()

def svg_inline(stem, title):
    s = (SITE / "static/diagrams" / f"{stem}.svg").read_text()
    s = s.replace('role="graphics-document document"', f'role="img" aria-label="{html.escape(title)}"', 1)
    return s

# ---------- pages ----------
NAV = [("Work", "/"), ("About", "/about.html"), ("GTM systems", "/gtm.html"), ("Contact", "/contact.html")]

def page(path, title, body, desc):
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a></li>' for t, h in NAV)
    full = f"{title} | {C.NAME}" if title != C.NAME else f"{C.NAME} | Product and forward deployed engineer"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="color-scheme" content="light dark">
<meta property="og:title" content="{html.escape(full)}">
<meta property="og:description" content="{html.escape(desc)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/static/fonts/ibm-plex-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/static/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
<a class="brand" href="/">{C.NAME}</a>
<nav aria-label="Main"><ul>{nav}</ul></nav>
</div></header>
<main id="main"><div class="wrap">
{body}
</div></main>
<footer class="site"><div class="wrap"><ul>
<li><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></li><li><a href="{C.LINKEDIN}">LinkedIn</a></li><li><a href="{C.GITHUB}">GitHub</a></li><li><a href="{C.RESUME}">Resume (PDF)</a></li>
</ul></div></footer>
</body>
</html>
"""

def case_list():
    items = "".join(f'<li><a class="t" href="/work/{c["slug"]}.html">{c["title"]}</a><p>{c["short"]}</p><p class="status">{c["status_short"]}</p></li>' for c in C.CASES)
    return f'<ul class="cases">{items}</ul>'

def home():
    body = f"""<h1>{C.NAME}</h1>
<p class="muted">{C.ROLE}</p>
{C.LEDE}
{C.INTRO}
<h2>Case studies</h2>
{case_list()}
<h2>Reference code</h2>
<p>Two small public repositories on synthetic data that show the core of the first two case studies running, with tests.</p>
<ul>
<li><a href="{C.REPO_SEARCH}">bilingual-directory-search</a>: search across English, Traditional and Simplified Chinese, plus lead routing to available, reputable businesses.</li>
<li><a href="{C.REPO_LOAN}">loan-tape-recon</a>: a deterministic loan recalculation and reconciliation engine, and a credit memo drafter where every sentence must cite a source, with an eval harness.</li>
</ul>
<h2>How I work</h2>
{C.HOW}"""
    return page("/", C.NAME, body, "Product and forward deployed engineer in Dubai: solutions architecture, AI agents and automation, web products and revenue systems.")

def case_page(i, c):
    facts = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in c["facts"])
    secs = []
    for j, (h, b) in enumerate(c["sections"]):
        secs.append(f"<h2>{h}</h2>\n{subst(b)}")
        if j == 2:
            secs.append(f'<figure>{svg_inline(c["diagram"], "Architecture: " + c["title"])}<figcaption>{c["diagram_caption"]}</figcaption></figure>')
    nxt = C.CASES[(i + 1) % len(C.CASES)]
    body = f"""<h1>{c["title"]}</h1>
<p class="lede">{c["short"]}</p>
<dl class="facts">{facts}</dl>
{"".join(secs)}
<p class="next">Next case study: <a href="/work/{nxt["slug"]}.html">{nxt["title"]}</a></p>"""
    return page(f"/work/{c['slug']}.html", c["title"], body, c["short"])

def about():
    work = "".join(f'<tr><td>{t}{"<br><span class=muted>" + l + "</span>" if l else ""}</td><td class="d">{d}</td></tr>' for t, l, d in C.WORK)
    edu = "".join(f'<tr><td>{t}</td><td class="d">{d}</td></tr>' for t, d in C.EDU)
    body = f"""<h1>About</h1>
<p class="lede">I am an engineer who came up through customer work, not the other way round.</p>
<p>For more than seven years I worked in enterprise revenue roles, managing enterprise, government and SMB accounts across Dubai, EMEA and US markets in media, technology and financial services. The pattern was always the same: the account needed a system nobody had time to build, so I built it. Dashboards on top of the finance system, CRM routing, reporting that stopped being manual.</p>
<p>Since December 2025 I have worked as a freelance product engineer and forward deployed engineer, embedded with client teams: discovery with the people who have the problem, a written scope with the things I will not build, solution and systems architecture, hands-on build and a safe rollout. I work mostly in TypeScript and Python, on Postgres, Cloudflare and AWS, with LLMs where they earn their place and deterministic code where numbers have to be right.</p>
<p>{C.LOCATION}</p>
<h2>How I work</h2>
{C.HOW}
<h2>Experience</h2>
<table class="cv"><tbody>{work}</tbody></table>
<h2>Education</h2>
<table class="cv"><tbody>{edu}</tbody></table>
<h2>Languages</h2>
<p>{C.LANGS}</p>"""
    return page("/about.html", "About", body, "Background, experience and education of Fahad Chandio, product and forward deployed engineer.")

def gtm():
    body = f"<h1>GTM systems</h1>\n{C.GTM}"
    return page("/gtm.html", "GTM systems", body, "AI audit engine, outbound pipelines, ERP and BI work, performance marketing and SEO.")

def contact():
    body = f"""<h1>Contact</h1>
<p class="lede">The fastest way to reach me is email. I reply within a working day.</p>
<ul class="plain">
<li>Email: <a href="mailto:{C.EMAIL}">{C.EMAIL}</a></li>
<li>LinkedIn: <a href="{C.LINKEDIN}">linkedin.com/in/fchandio</a></li>
<li>GitHub: <a href="{C.GITHUB}">github.com/fhdchnd</a></li>
<li>Resume: <a href="{C.RESUME}">PDF</a></li>
</ul>
<p>{C.LOCATION}</p>"""
    return page("/contact.html", "Contact", body, "How to contact Fahad Chandio.")

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#14181F"/><text x="16" y="21.5" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" font-weight="700" fill="#FAFAF7">FC</text></svg>\n'

def build_site():
    (SITE / "static/fonts").mkdir(parents=True, exist_ok=True)
    for fam, w in [("ibm-plex-sans", "400-normal"), ("ibm-plex-sans", "400-italic"), ("ibm-plex-sans", "600-normal"), ("ibm-plex-mono", "400-normal")]:
        shutil.copy(FONTS / fam / "files" / f"{fam}-latin-{w}.woff2", SITE / "static/fonts")
    shutil.copy(FONTS / "ibm-plex-sans/LICENSE", SITE / "static/fonts/OFL-IBM-Plex.txt")
    shutil.copy(SRC / "site.css", SITE / "static/site.css")
    (SITE / "favicon.svg").write_text(FAVICON)
    (SITE / "work").mkdir(exist_ok=True)
    (SITE / "index.html").write_text(home())
    (SITE / "about.html").write_text(about())
    (SITE / "gtm.html").write_text(gtm())
    (SITE / "contact.html").write_text(contact())
    for i, c in enumerate(C.CASES):
        (SITE / "work" / f"{c['slug']}.html").write_text(case_page(i, c))
    (SITE / "404.html").write_text(page("/404", "Not found", '<h1>Page not found</h1><p><a href="/">Back to the case studies</a></p>', "Page not found"))



def export_markdown():
    """Write the case studies as Markdown too (case-studies/*.md), from the same copy."""
    import html as H
    def md(frag):
        s = subst(frag)
        s = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", s)
        s = re.sub(r"</?strong>", "**", s)
        s = re.sub(r"<li>", "- ", s); s = re.sub(r"</li>", "\n", s)
        s = re.sub(r"<ol>", "", s); s = re.sub(r"</?(ul|ol|p)[^>]*>", "\n", s)
        s = re.sub(r"<[^>]+>", "", s)
        return re.sub(r"\n{3,}", "\n\n", H.unescape(s)).strip()
    outdir = OUT_ROOT / "case-studies"; outdir.mkdir(exist_ok=True)
    for f in outdir.glob("*.md"):
        f.unlink()
    for n, c in enumerate(C.CASES, 1):
        lines = [f"# {c['title']}", "", c["short"], ""]
        lines += [f"- **{k}:** {v}" for k, v in c["facts"]] + [""]
        for j, (h, b) in enumerate(c["sections"]):
            lines += [f"## {h}", "", md(b), ""]
            if j == 2:
                lines += [f"Architecture: ../diagrams/{c['diagram']}.svg (source ../diagrams/{c['diagram']}.mmd). {c['diagram_caption']}", ""]
        (outdir / f"0{n}-{c['slug']}.md").write_text("\n".join(lines))
    (OUT_ROOT / "case-studies" / "gtm-systems.md").write_text("# GTM systems\n\n" + md(re.sub(r"<h2>(.*?)</h2>", r"\n## \1\n", C.GTM)) + "\n")


if __name__ == "__main__":
    if "--no-diagrams" not in sys.argv:
        render_diagrams()
    build_site()
    export_markdown()
    print("built", SITE)

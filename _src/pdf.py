"""Build Fahad-Chandio-FDE-Case-Studies.pdf from the same content.py as the site."""
import pathlib, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import content as C
from build import SITE, OUT_ROOT, svg_inline, subst
from playwright.sync_api import sync_playwright

F = (SITE / "static/fonts").as_uri()
CSS = f"""
@font-face{{font-family:Plex;font-weight:400;src:url({F}/ibm-plex-sans-latin-400-normal.woff2)}}
@font-face{{font-family:Plex;font-weight:400;font-style:italic;src:url({F}/ibm-plex-sans-latin-400-italic.woff2)}}
@font-face{{font-family:Plex;font-weight:600;src:url({F}/ibm-plex-sans-latin-600-normal.woff2)}}
@font-face{{font-family:PlexMono;src:url({F}/ibm-plex-mono-latin-400-normal.woff2)}}
@page{{size:1280px 720px;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font:400 15.5px/1.5 Plex,sans-serif;color:#14181F;background:#FAFAF7}}
.pg{{width:1280px;height:720px;padding:56px 72px 64px;position:relative;overflow:hidden;page-break-after:always;background:#FAFAF7}}
.pg:last-child{{page-break-after:auto}}
h1{{font-size:44px;line-height:1.12;font-weight:600;margin:0 0 18px;letter-spacing:-.01em}}
h2{{font-size:27px;line-height:1.2;font-weight:600;margin:0 0 20px;max-width:1000px}}
h3{{font-size:17px;font-weight:600;margin:0 0 8px}}
p,ul,ol{{margin:0 0 11px}} ul,ol{{padding-left:20px}} li{{margin:0 0 6px}}
a{{color:#0F6B6B;text-decoration:none}}
strong{{font-weight:600}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:48px}}
.c3{{display:grid;grid-template-columns:1.25fr 1fr;gap:44px;align-items:start}}
.muted{{color:#5B6470}}
.lede{{font-size:21px;line-height:1.45;max-width:900px}}
.foot{{position:absolute;left:72px;right:72px;bottom:26px;display:flex;justify-content:space-between;font:12.5px PlexMono,monospace;color:#5B6470;border-top:1px solid #E3E3DD;padding-top:10px}}
.facts{{display:grid;grid-template-columns:110px 1fr;gap:4px 16px;border-top:1px solid #E3E3DD;border-bottom:1px solid #E3E3DD;padding:12px 0;margin:0 0 18px}}
.facts dt{{color:#5B6470}} .facts dd{{margin:0}}
.fig{{background:#FFFFFF;border:1px solid #E3E3DD;border-radius:6px;padding:12px;height:470px;display:flex;flex-direction:column;justify-content:center}}
.fig svg{{width:100%;height:100%;max-height:430px}}
.cap{{font-size:13px;color:#5B6470;margin-top:8px}}
.case-n{{font:13px PlexMono,monospace;color:#5B6470;margin-bottom:10px}}
.cover{{display:flex;flex-direction:column;justify-content:center;padding-left:96px}}
.cover .rule{{width:72px;height:3px;background:#0F6B6B;margin:0 0 28px}}
.small{{font-size:14px}}
table{{border-collapse:collapse;width:100%;font-size:14px}} td{{padding:5px 0;border-top:1px solid #E3E3DD;vertical-align:top}} td.d{{text-align:right;color:#5B6470;white-space:nowrap;font:12.5px PlexMono,monospace;padding-left:12px}}
"""

def sec(case, name):
    for h, b in case["sections"]:
        if h == name: return subst(b)
    raise KeyError(name)

def facts(c):
    return '<dl class="facts">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in c["facts"]) + "</dl>"

pages = []
def add(body, label=""):
    pages.append((body, label))

add(f"""<div class="cover" style="height:100%"><div class="rule"></div>
<h1 style="font-size:56px">{C.NAME}</h1>
<p class="lede" style="margin-bottom:26px">{C.ROLE}. Two case studies: how I found out what was needed, what I designed, how it ships, and where it honestly stands.</p>
<p class="muted">{C.EMAIL} &nbsp;·&nbsp; linkedin.com/in/fchandio &nbsp;·&nbsp; github.com/fhdchnd</p></div>""", "cover")

work = "".join(f'<tr><td>{t}</td><td class="d">{d}</td></tr>' for t, l, d in C.WORK[:5])
add(f"""<h2>How I work</h2><div class="cols"><div>{C.LEDE.replace('class="lede"','style="font-size:18px"')}{C.INTRO}{C.HOW}</div>
<div><h3>Experience</h3><table>{work}</table><h3 style="margin-top:18px">Education</h3><p class="small">{C.EDU[0][0]}<br>{C.EDU[1][0]}, {C.EDU[1][1]}</p><p class="small">{C.LANGS}<br>{C.LOCATION}</p></div></div>""")

for n, c in enumerate(C.CASES, 1):
    if n < 3:
        add(f"""<div class="case-n">Case study {n} of {len(C.CASES)}</div><h2>{c["title"]}</h2><div class="cols"><div>{facts(c)}{sec(c,"The problem")}</div><div class="small"><h3>How I found out what was needed</h3>{sec(c,"How I found out what was needed")}</div></div>""")
        if c["diagram"].startswith("01"):
            add(f"""<h2>What I designed</h2><div class="small" style="column-count:2;column-gap:48px">{sec(c,"What I designed")}</div><div class="fig" style="height:300px;padding:8px 40px">{svg_inline(c["diagram"], "Architecture")}</div><p class="cap">{c["diagram_caption"]}</p>""")
            add(f"""<h2>How it ships, risks, and where it stands</h2><div class="cols"><div class="small"><h3>Stack</h3>{sec(c,"Stack")}<h3>How it ships</h3>{sec(c,"How it ships")}<h3>Where it stands</h3>{sec(c,"Where it stands")}</div><div class="small"><h3>Risks and trade-offs</h3>{sec(c,"Risks and trade-offs")}</div></div>""")
            continue
        add(f"""<h2>What I designed</h2><div class="c3"><div class="small">{sec(c,"What I designed")}<h3>Stack</h3>{sec(c,"Stack")}</div><div><div class="fig">{svg_inline(c["diagram"], "Architecture")}</div><p class="cap">{c["diagram_caption"]}</p></div></div>""")
        add(f"""<h2>How it ships, risks, and where it stands</h2><div class="cols"><div class="small"><h3>How it ships</h3>{sec(c,"How it ships")}<h3>Where it stands</h3>{sec(c,"Where it stands")}</div><div class="small"><h3>Risks and trade-offs</h3>{sec(c,"Risks and trade-offs")}</div></div>""")
    else:
        add(f"""<div class="case-n">Case study 3 of 3</div><h2>{c["title"]}</h2><div class="c3"><div>{facts(c)}{sec(c,"The problem")}</div><div><div class="fig" style="height:450px">{svg_inline(c["diagram"], "Architecture")}</div><p class="cap">{c["diagram_caption"]}</p></div></div>""")
        add(f"""<h2>What I built, and how the requirements were found</h2><div class="cols"><div class="small">{sec(c,"What I built")}</div><div class="small">{sec(c,"How the requirements were found")}<h3>Stack</h3>{sec(c,"Stack")}</div></div>""")
        add(f"""<h2>Bugs that only real calls found</h2><div class="cols"><div class="small">{sec(c,"Bugs that only real calls found")}</div><div class="small"><h3>Credits and honesty notes</h3>{sec(c,"Credits and honesty notes")}<h3>Where it stands</h3>{sec(c,"Where it stands")}</div></div>""")

add(f"""<h2>Reference code, and where I started</h2><div class="cols"><div>
<h3>Two public repositories on synthetic data</h3>
<p><strong>bilingual-directory-search.</strong> Search across English, Traditional and Simplified Chinese with category synonyms in all three, plus lead routing that only sends a request to available businesses with reputation from confirmed jobs, labels sponsored results, and spreads leads fairly. Python, standard library only, tested with pytest, with a retrieval eval on a fixed query set.</p>
<p><strong>loan-tape-recon.</strong> A deterministic engine in decimal arithmetic that recomputes interest and balances (per diem, partial payments, returned payments, renewals) and reconciles them against a loan tape with a reason per mismatch. A credit memo drafter where every sentence must cite a source page or an engine figure, with a pluggable model that is mocked by default, and an eval that scores citation coverage and unsupported numbers.</p>
<p class="muted small">{C.GITHUB}</p></div>
<div class="small"><h3>Before the case studies</h3>
<p>A cloud-deployed AI visibility audit engine that generates AEO/SEO reports, outbound data pipelines built from public regulatory and procurement data, an LLM product on free models with a six model fallback chain and a server side rate limiter, and Docker and CI retrofitted onto five existing projects after running their real test suites first.</p>
<p>7+ years of enterprise, government and SMB account work across Dubai, EMEA and US markets, including an ERP front end for quotes and invoicing, Power BI forecasting on NetSuite data, CRM routing automation, and Meta and TikTok campaigns averaging 7x ROAS.</p>
<h3 style="margin-top:22px">Contact</h3><p>{C.EMAIL}<br>linkedin.com/in/fchandio<br>github.com/fhdchnd</p></div></div>""")

def build():
    total = len(pages)
    html = "".join(f'<section class="pg{" cover-pg" if lab=="cover" else ""}">{b}' + ("" if lab == "cover" else f'<div class="foot"><span>{C.NAME}</span><span>{i+1} / {total}</span></div>') + "</section>" for i, (b, lab) in enumerate(pages))
    doc = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>'
    src = OUT_ROOT / "scratch/pdf.html"; src.write_text(doc)
    out = OUT_ROOT / "Fahad-Chandio-FDE-Case-Studies.pdf"
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 720})
        pg.goto(src.as_uri()); pg.wait_for_timeout(500)
        over = pg.evaluate("""() => [...document.querySelectorAll('.pg')].map((s,i)=>{const r=s.getBoundingClientRect();let m=0;s.querySelectorAll('p,li,h2,h3,table,.fig,.cap,dl').forEach(e=>{const b=e.getBoundingClientRect().bottom-r.top;if(b>m)m=b});return [i+1,Math.round(m)]})""")
        bad = [o for o in over if o[1] > 668]
        print("max content bottom per page:", over)
        if bad: print("OVERFLOW pages:", bad)
        pg.pdf(path=str(out), width="1280px", height="720px", print_background=True)
        b.close()
    print(out, total, "pages")

if __name__ == "__main__":
    build()

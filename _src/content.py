"""All site and PDF copy lives here, so the web pages and the PDF never drift apart.
Plain HTML fragments. No em or en dashes anywhere."""

NAME = "Fahad Chandio"
ROLE = "Product Engineer | Forward Deployed Engineer | Solutions Architecture, AI Automation & Revenue Systems"
EMAIL = "fhdchnd@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/fchandio"
GITHUB = "https://github.com/fhdchnd"
RESUME = "/Fahad-Chandio-Resume.pdf"
REPO_SEARCH = "https://github.com/fhdchnd/bilingual-directory-search"
REPO_LOAN = "https://github.com/fhdchnd/loan-tape-recon"

LEDE = """<p class="lede">Product and forward deployed engineer in Dubai. I scope and architect systems with the teams that will run them, then build AI agents, automation, web products and revenue systems on their CRM, ERP and BI data.</p>"""

INTRO = """<p>Behind that sit 7+ years of commercial depth from enterprise revenue roles across Dubai and EMEA: enterprise and government accounts, CRM and ERP workflows, Power BI forecasting, performance marketing and SEO/AEO. I start with the team's real workflow and their data, and I write down what I am not going to build.</p>
<p>The case studies below are real client scopes. Client names, locations and commercial details are left out. Each page says plainly what is scoped, what is built and what is not yet live.</p>"""

HOW = """<ul class="plain">
<li><strong>Find the real job first.</strong> Calls, transcripts, the documents people already use, and the data export. Requirements come from those, not from a feature wish list.</li>
<li><strong>Ship a thin version that someone uses.</strong> Then change it because of what they did with it.</li>
<li><strong>Keep the model on a short leash.</strong> Numbers come from deterministic code. Models draft, retrieve and route, with citations, logs and a human sign-off where it matters.</li>
<li><strong>Say what is verified.</strong> If I have not measured it, I do not claim it.</li>
</ul>"""

CASES = [
 {
  "slug": "bilingual-directory",
  "title": "A bilingual business directory, merchant CRM and AI assistant",
  "short": "Turning a print-era directory into one system: three-language search, owner tools, a sales CRM and an assistant that only answers from verified listings.",
  "status_short": "Scoped and architected, build not started",
  "facts": [("Client", "A Chinese and English local business directory and media company"),
            ("My role", "Solutions architect and lead engineer: discovery, scope, systems architecture, delivery plan"),
            ("Status", "Scoped and architected, with the full scope delivered to the client. The build has not started, so there are no production results yet.")],
  "diagram": "01-directory-platform",
  "diagram_caption": "One API and one database behind the website, the apps, the staff CRM and the assistant.",
  "sections": [
   ("The problem", """<p>The client sells premium listings and advertising to local businesses, in print and online. The website was five or six years old and existed to support the printed directory. The owner wanted three things at once: a modern directory that works in Chinese and English, an internal CRM so sales could stop running merchants and ads from spreadsheets, and an AI assistant that matches a customer's request to a business they can trust.</p>
<p>Under that sat a trust problem. If an assistant recommends a business, why should anyone believe it? The owner's answer was a record of each job that both sides confirm, which then feeds a reputation score.</p>"""),
   ("How I found out what was needed", """<ul>
<li>A long live walkthrough call with the owner. I brought concept screens and drew out the real requirements by asking what was wrong with them.</li>
<li>The owner's own written scope, which listed the website, CRM and assistant work and the stack they had assumed. I mapped every line to a sprint so nothing was dropped quietly.</li>
<li>An audit of the existing site and listing data: what to keep, what to clean, what to migrate.</li>
<li>Search demand and AI answer visibility for Chinese and English local service queries, so the structured data plan follows how people actually ask.</li>
<li>A decision log of ten open questions (hosting, which accounting system to sync, who approves content, app store accounts), each with an owner and a due date.</li>
</ul>
<p>What changed because of the conversation: the owner added a written agreement that both customer and business approve. It became the confirmed job record that reputation depends on. I also split the assistant into a safe first version, answering only from the client's own listings with sponsored results always labelled, and a later widening, because a single wrong answer would cost more trust than the feature earns.</p>"""),
   ("What I designed", """<p>One system, not four. The website, CRM, assistant and mobile apps share one login, one database, one API and one test suite.</p>
<ul>
<li><strong>Directory.</strong> Permanent merchant IDs, locations, categories and plan dates. Owners claim a listing with a code. Competing claims go to a review queue.</li>
<li><strong>Search in three scripts.</strong> Traditional Chinese, Simplified Chinese and English, in both directions. Postgres full text plus vector search for meaning, with a dedicated search engine only if volume needs it.</li>
<li><strong>Answer engine optimization.</strong> LocalBusiness structured data per listing, language alternates, sitemaps, a crawler policy and llms.txt, so assistants cite listings correctly.</li>
<li><strong>Paid tiers and ads.</strong> Card payments, always labelled as sponsored, with views, clicks and inquiries reported.</li>
<li><strong>CRM.</strong> Pipeline by region and rep, leads, renewal and follow-up automations, invoices synced to one accounting system.</li>
<li><strong>Assistant.</strong> Retrieval over the client's own listings, tools for matching, availability and agreements, an AI gateway that can swap model providers, guardrails and a full audit log. Agreements need a human yes on both sides.</li>
</ul>"""),
   ("Stack", """<p>TypeScript throughout: Next.js rendered on the server in three languages, a typed API, Postgres on Supabase with row level security, Expo and React Native for one iOS and Android app, Stripe, transactional email, SMS verification, Sentry and GA4. The client's scope allowed alternatives to the stack they had assumed, so I proposed one language across web, API and apps to cut build and maintenance cost. Only open, standard parts, so another team can take it over.</p>"""),
   ("How it ships", """<p>Six two-week sprints, each ending in a demo on staging against written acceptance criteria, with a written update and a screen recording every week. The website goes live first, in week 4, then owner tools and the CRM, then the assistant, then the apps go to the stores in week 12. Everything runs in the client's own accounts, so ownership transfers cleanly. Migration is rehearsed on a copy before the real run, with redirects for every old URL. Handover includes the source, database, backups and a runbook for deploy, rollback and restore.</p>"""),
   ("Risks and trade-offs", """<ul>
<li><strong>Wrong assistant answers.</strong> Answers only from verified listings, sponsored results labelled, every action logged, and a pilot region before wider data.</li>
<li><strong>Dirty legacy data.</strong> Migration scope is fixed by what the export audit shows. Anything beyond that is scoped separately.</li>
<li><strong>Client input delays.</strong> The schedule starts when data and access arrive, and one named approver answers within a business day.</li>
<li><strong>App store lead time.</strong> The developer account needs a business identifier that can take weeks, so it starts in week 1.</li>
<li><strong>Bilingual quality.</strong> Traditional and Simplified Chinese are not a character swap. Search handles both, and translated content is reviewed by native speakers on the client side.</li>
<li><strong>The trade-off I chose.</strong> A lean, fully tested first version of ads, assistant and content tools, rather than a thin version of everything. What is out of scope is written down.</li>
</ul>"""),
   ("Where it stands", """<p>Scoped and architected, and the client has the full scope. Nothing is built or live yet. When it is, I will measure listing claims, search success on a fixed query set, assistant accuracy on a reviewed sample, and how long sales takes to raise an invoice. None of these has been measured, so this page makes no outcome claims.</p>
<p>To show the core search and routing logic in running code, I built a small public reference version on synthetic data: <a href="REPO_SEARCH">bilingual-directory-search</a>.</p>"""),
  ]
 },
 {
  "slug": "mortgage-servicing",
  "title": "Moving a private lender off its servicing platform, with AI credit memos",
  "short": "Scoped and architected a system that replaces a lender's manual loan servicing workflow: an independent recheck of every loan's interest and balance, plus credit memo drafts where every claim cites its source. Build underway.",
  "status_short": "Scoped and architected, build underway",
  "facts": [("Client", "A small private mortgage lender and administrator"),
            ("My role", "Solutions architect and lead engineer: discovery, scope, systems architecture and build"),
            ("Status", "Scoped and architected. Build underway, starting with the loan-tape reconciliation engine, which is built and tested on synthetic loan data. No client loans have been processed and nothing is live yet.")],
  "diagram": "02-mortgage-pilot",
  "diagram_caption": "Numbers come from the calculation engine. The model only writes prose around figures it is given and documents it can cite.",
  "sections": [
   ("The problem", """<p>The lender runs its book on an off-the-shelf servicing platform and is under contract with it for the rest of its term. Two pains came out of discovery. Interest and balance figures on messy loans, with partial payments, returned payments and renewals, were being corrected by hand. And credit memos were written manually, with no help from the platform at all.</p>
<p>The client was going to keep paying for the old platform until the term ended. So whatever I designed had to run next to it, cost little, and show something the platform does not. Asking for a full replacement first would have been the wrong move.</p>"""),
   ("How I found out what was needed", """<ul>
<li>A discovery conversation with the owner about how the team works day to day and where they override the system.</li>
<li>Public information on the firm and its regulator, to understand licensing and where the data may live. I read the platform vendor's public tiers and terms to see when and how the contract can end. No public price exists, and I did not guess one.</li>
<li>A short, deliberate list of asks: a full data export, ten to fifteen loan files that include the hard cases, one past deal package with the memo template, one admin person for about two hours a week, and the contract renewal date.</li>
<li>What I marked as unverified: the size of the book, the manual override claim (said on a call, not yet confirmed in writing), and which platform tier they are on.</li>
</ul>"""),
   ("What I designed", """<p>The full system covers intake, documents, servicing math, reconciliation and memos. Phase one runs beside the old platform for three weeks and changes nothing until the team decides.</p>
<ol>
<li><strong>Load.</strong> Import the export into a private system in the client's own cloud account and validate every record.</li>
<li><strong>Recheck.</strong> Recompute interest and balance for every loan independently: interest only, per diem, partial payments, returned payments and fees, renewals. Produce a loan by loan mismatch report against the old platform, with a reason for each difference, plus arrears and loans maturing in 30, 60 and 90 days.</li>
<li><strong>Side by side.</strong> For one week the admin records real payments and renewals in both systems, so the comparison runs on live work.</li>
<li><strong>Credit memo draft.</strong> One memo from one past deal package, in the lender's own template, with every statement tied to a source page. A person reviews and edits. The model drafts. It never decides.</li>
<li><strong>Exit plan.</strong> A phased plan to move off the platform when the term allows.</li>
</ol>
<p>The calculation engine is deterministic code with a test suite, not a model. The model only writes prose around figures the engine produced and the documents state. That keeps every number explainable and auditable.</p>"""),
   ("Stack", """<p>AWS in the client's own account and region, with encrypted storage and backups, MFA and least privilege roles. A typed backend on Postgres. A calculation module tested against a golden set of loans, written with decimal arithmetic. An LLM behind a thin gateway for drafting, with retrieval over the deal package and page level citations. Import code built to survive messy spreadsheet exports.</p>"""),
   ("How it ships", """<p>Week 1 setup and import, week 2 the recheck and mismatch report, week 3 the side by side run and the memo demo, then a review call. Staging only: nothing touches the lender's live platform. Data stays in the client's region and belongs to the client. If they stop, the data goes back and my copy is deleted.</p>"""),
   ("Risks and trade-offs", """<ul>
<li><strong>Sensitive financial and personal data.</strong> Encrypted, private network, minimal access, no data used for model training, deletion written into the agreement.</li>
<li><strong>The model inventing facts.</strong> A citation for every claim, a reviewer sign-off, and a measured check of what share of claims trace back to a source.</li>
<li><strong>Export quality.</strong> Field mapping is the likely time sink, so it is the first task, and the loan count is capped up front.</li>
<li><strong>Lock-in on the old platform.</strong> Handled by running beside it. No migration until the term allows.</li>
<li><strong>Regulation.</strong> Mortgage lending is regulated. The memo tool stays out of any approval decision until the lender and its advisers agree how it may be used.</li>
<li><strong>The trade-off I chose.</strong> A small useful first phase instead of a big bang. It looks like less, but the team actually uses the new system and I get real data to size the rest of the build.</li>
</ul>"""),
   ("Where it stands", """<p>Scoped and architected, with the build underway. The first part is the loan-tape reconciliation engine. Its public reference build runs on synthetic loans: it catches 7 of 7 seeded errors with the right reason, including one it routes to a person, backed by 21 automated tests. The cited memo checker passes a good model 3 of 3 and fails a faulty one 3 of 3. See <a href="REPO_LOAN">loan-tape-recon</a>; it runs without any API key.</p>
<p>No client loans have been processed and nothing is live, so there are no client results yet. On the real book I will measure the mismatch count and causes, hours per memo draft against today, and the share of memo claims that trace to a source.</p>"""),
  ]
 },
]

GTM = """<p>Revenue systems I built and run, plus the commercial work behind them. They show the same habits as the case studies: real data, real constraints, honest measurement.</p>
<h2>An AI visibility audit engine</h2>
<p>A cloud-deployed audit system that runs on a schedule. It orchestrates search, page performance and LLM APIs, including Anthropic Claude and Perplexity, to check how a business shows up in search and in AI answers, and generates client-ready AEO/SEO reports that are used as outbound lead magnets.</p>
<h2>Outbound data pipelines</h2>
<p>Cold outreach on purchased lists converts poorly. A better signal is public data that shows a business has the problem right now. I built Python workers on cron that turn regulatory, procurement and business listing data into a scored, prioritized pipeline, enriched through contact and company APIs and fed into cold email across about 100 warmed inboxes. I checked enrichment hit rates on a small sample before spending paid credits on a full run, after an early attempt hit a plan limit with nothing to show.</p>
<h2>Outbound infrastructure</h2>
<p>Multi-inbox cold email on Instantly with warmed domains, sequencing and deliverability management, and Clay enrichment tables that combine LinkedIn, web traffic and tech stack data with AI personalization and ICP scoring.</p>
<h2>An LLM product on a zero budget</h2>
<p>An interactive AI generation product that had to stay online on free models with very different behaviour. I built a six model fallback chain, rejected output that broke format, and found a budget bug where one user turn that fell through three or four models was charged three or four times. A server side rate limiter on a Cloudflare Worker replaced a client side one anyone could bypass. The content safety guard is pattern matching, documented with its real limits and an upgrade path.</p>
<h2>Containers and CI on existing projects</h2>
<p>Docker and GitLab CI applied to five real pipeline projects instead of a toy example. I ran each existing test suite first (38 of 38, 55 of 55, 51 of 51) before wiring it into CI, kept every change on isolated branches, and left a large local model out of the image on purpose, documenting the host requirement instead.</p>
<h2>RevOps, ERP and BI at enterprise scale</h2>
<p>At a media company in Dubai I managed enterprise and government accounts, owned the ERP workflow and automated a front end on top of it so teams turned out quotes and final invoices in far less time, and built Power BI dashboards on NetSuite data, including quarterly sales forecasting, to inform pricing and account priority. I automated CRM hygiene and lead routing with Make, n8n and ClickUp instead of waiting on an engineering backlog.</p>
<h2>Performance marketing and SEO</h2>
<p>Before that I engineered Meta and TikTok campaign systems for US SME accounts in fintech, sports and technology, averaging 7x ROAS, and generated $100K+ in upsell and expansion revenue through performance reporting and renewal planning. Earlier I led SEO, social automation and digital strategy across 15 brands with a team of 5.</p>"""

WORK = [
 ("Freelance Product Engineer / Forward Deployed Engineer, Independent Consulting", "Dubai, UAE", "Dec 2025 to now"),
 ("Media Solutions Manager, The Vantage", "Dubai, UAE", "Nov 2023 to Nov 2025"),
 ("Account Manager, The Social Nerds", "Remote, US accounts", "May 2022 to Aug 2023"),
 ("Senior Account Executive, Crystallite Pakistan", "Karachi, Pakistan", "Mar 2021 to May 2022"),
 ("Account Executive, Adept Tech Solutions", "Karachi, Pakistan", "Aug 2020 to Apr 2021"),
 ("Tech Author, Wccftech and Appuals", "Remote", "Feb 2019 to Jul 2020"),
 ("Customer Success Manager, SquareTrade (Allstate)", "Karachi, Pakistan", "Nov 2017 to Jan 2019"),
]
EDU = [("Bachelor of Media Science, Film Studies, SZABIST", ""), ("CS50: Introduction to Computer Science, Harvard (edX)", "2024")]
LANGS = "English (full professional), Urdu and Sindhi (native)."
LOCATION = "Based in Dubai, UAE, on a UAE Freezone visa, so eligible to work in the UAE with no employer sponsorship. Also open to remote roles."

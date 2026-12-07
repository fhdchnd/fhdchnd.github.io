"""All site and PDF copy lives here, so the web pages and the PDF never drift apart.
Plain HTML fragments. No em or en dashes anywhere."""

NAME = "Fahad Chandio"
ROLE = "Independent AI solutions engineer, working forward deployed"
EMAIL = "fhdchnd@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/fchandio"
GITHUB = "https://github.com/fhdchnd"
RESUME = "/Fahad_Chandio_Resume_AI_Solutions_Engineer.pdf"
REPO_SEARCH = "https://github.com/fhdchnd/bilingual-directory-search"
REPO_LOAN = "https://github.com/fhdchnd/loan-tape-recon"

LEDE = """<p class="lede">I sit with the people who have the problem, work out what they actually need, then design, build and ship the system that fixes it. Discovery, architecture and hands-on code, end to end.</p>"""

INTRO = """<p>Before I built software I spent eight years on the customer side: enterprise, government and SMB accounts across the GCC, Europe and North America. I ran the relationship, the CRM and the reporting, and kept automating the work nobody wanted to own. That is still how I work. I start with the customer's workflow and their data, and I write down what I am not going to build.</p>
<p>The case studies below are real engagements and real builds. Client names and commercial details are left out. Where something is still in discovery or not yet built, the page says so.</p>"""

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
  "status_short": "Discovery done, build not started",
  "facts": [("Client", "A Chinese and English local business directory in North America"),
            ("My role", "Lead engineer and solutions consultant: discovery, scope, architecture, delivery plan"),
            ("Status", "Discovery and full design complete. The build has not started, so there are no production results yet.")],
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
   ("Where it stands", """<p>Discovery and design are done and the client has the full scope. Nothing is built or live yet. When it is, I will measure listing claims, search success on a fixed query set, assistant accuracy on a reviewed sample, and how long sales takes to raise an invoice. None of these has been measured, so this page makes no outcome claims.</p>
<p>To show the core search and routing logic in running code, I built a small public reference version on synthetic data: <a href="REPO_SEARCH">bilingual-directory-search</a>.</p>"""),
  ]
 },
 {
  "slug": "mortgage-servicing",
  "title": "Moving a private lender off its servicing platform, with AI credit memos",
  "short": "A pilot that runs beside a locked-in platform: an independent recheck of every loan's interest and balance, plus credit memo drafts where every claim cites its source.",
  "status_short": "Pilot proposed, not started",
  "facts": [("Client", "A small private mortgage lender and administrator in Canada"),
            ("My role", "Solutions consultant and lead engineer: discovery and pilot design"),
            ("Status", "Pilot proposed to the client. Work has not started and no loans have been processed.")],
  "diagram": "02-mortgage-pilot",
  "diagram_caption": "Numbers come from the calculation engine. The model only writes prose around figures it is given and documents it can cite.",
  "sections": [
   ("The problem", """<p>The lender runs its book on an off-the-shelf servicing platform and is under contract with it for the rest of its term. Two pains came out of discovery. Interest and balance figures on messy loans, with partial payments, returned payments and renewals, were being corrected by hand. And credit memos were written manually, with no help from the platform at all.</p>
<p>The client was going to keep paying for the old platform until the term ended. So whatever I proposed had to run next to it, cost little, and show something the platform does not. Asking for a full replacement first would have been the wrong move.</p>"""),
   ("How I found out what was needed", """<ul>
<li>A discovery conversation with the owner about how the team works day to day and where they override the system.</li>
<li>Public information on the firm and its regulator, to understand licensing and where the data may live. I read the platform vendor's public tiers and terms to see when and how the contract can end. No public price exists, and I did not guess one.</li>
<li>A short, deliberate list of asks: a full data export, ten to fifteen loan files that include the hard cases, one past deal package with the memo template, one admin person for about two hours a week, and the contract renewal date.</li>
<li>What I marked as unverified: the size of the book, the manual override claim (said on a call, not yet confirmed in writing), and which platform tier they are on.</li>
</ul>"""),
   ("What I designed", """<p>A three week pilot that sits beside the existing platform and changes nothing for the team until they decide.</p>
<ol>
<li><strong>Load.</strong> Import the export into a private system hosted in Canada and validate every record.</li>
<li><strong>Recheck.</strong> Recompute interest and balance for every loan independently: interest only, per diem, partial payments, returned payments and fees, renewals. Produce a loan by loan mismatch report against the old platform, with a reason for each difference, plus arrears and loans maturing in 30, 60 and 90 days.</li>
<li><strong>Side by side.</strong> For one week the admin records real payments and renewals in both systems, so the comparison runs on live work.</li>
<li><strong>Credit memo draft.</strong> One memo from one past deal package, in the lender's own template, with every statement tied to a source page. A person reviews and edits. The model drafts. It never decides.</li>
<li><strong>Exit plan.</strong> A phased plan to move off the platform when the term allows.</li>
</ol>
<p>The calculation engine is deterministic code with a test suite, not a model. The model only writes prose around figures the engine produced and the documents state. That keeps every number explainable and auditable.</p>"""),
   ("Stack", """<p>AWS in a Canadian region with encrypted storage and backups, MFA and least privilege roles. A typed backend on Postgres. A calculation module tested against a golden set of loans, written with decimal arithmetic. An LLM behind a thin gateway for drafting, with retrieval over the deal package and page level citations. Import code built to survive messy spreadsheet exports.</p>"""),
   ("How it ships", """<p>Week 1 setup and import, week 2 the recheck and mismatch report, week 3 the side by side run and the memo demo, then a review call. Staging only: nothing touches the lender's live platform. Data stays in Canada and belongs to the client. If they stop, the data goes back and my copy is deleted.</p>"""),
   ("Risks and trade-offs", """<ul>
<li><strong>Sensitive financial and personal data.</strong> Encrypted, private network, minimal access, no data used for model training, deletion written into the agreement.</li>
<li><strong>The model inventing facts.</strong> A citation for every claim, a reviewer sign-off, and a measured check of what share of claims trace back to a source.</li>
<li><strong>Export quality.</strong> Field mapping is the likely time sink, so it is the first task, and the loan count is capped up front.</li>
<li><strong>Lock-in on the old platform.</strong> Handled by running beside it. No migration until the term allows.</li>
<li><strong>Regulation.</strong> Canadian lending is regulated. The memo tool stays out of any approval decision until the lender and its advisers agree how it may be used.</li>
<li><strong>The trade-off I chose.</strong> A small useful pilot instead of a big plan. It looks like less, but the team actually uses the new system and I get real data to size the full build.</li>
</ul>"""),
   ("Where it stands", """<p>Proposed, not started. When it runs I will measure the mismatch count and causes on the real book, hours per memo draft against today, and the share of memo claims that trace to a source. Nothing has been measured yet.</p>
<p>The calculation engine and the cited memo drafter are the parts worth showing in code, so I built a public reference version on synthetic loans: <a href="REPO_LOAN">loan-tape-recon</a>. It runs without any API key.</p>"""),
  ]
 },
 {
  "slug": "power-dialer",
  "title": "A zero-cost power dialer that survives real carrier failures",
  "short": "My own outbound calling platform on Telnyx and Cloudflare: voicemail auto-skip, a local-time aware queue, and a pile of production bugs found with real calls.",
  "status_short": "Built and used for real calls",
  "facts": [("Context", "A self-directed build for an outbound calling operation I ran. No client."),
            ("My role", "Everything: product, architecture, code, deployment, debugging"),
            ("Status", "Version one was live and placed real calls in July 2026. The rebuild moved to Cloudflare D1 in September 2026.")],
  "diagram": "03-sip-dialer",
  "diagram_caption": "The rebuild: one origin on a Cloudflare Worker, signed and idempotent webhooks, and a pure decision core with its own tests.",
  "sections": [
   ("The problem", """<p>I needed a power dialer that cost nothing to run, worked from a laptop or a phone, and did not need a machine left switched on. Commercial dialers were too expensive for one operator or lacked the features: automatic voicemail detection, a queue that respects each lead's local time across thousands of leads, and transcription. It also had to survive carrier level failures, not just work in a demo.</p>"""),
   ("How the requirements were found", """<p>From using it. Almost every requirement that mattered came out of a failure on a real call, and each one became a written rule or a test.</p>
<ul>
<li>Hosting had to be free with no card on file anywhere. Cloud Run needed a billing account and Render required a card on file, so version one ran on Google Apps Script behind a Cloudflare Worker.</li>
<li>Voicemail auto-skip needs a webhook the carrier can call in real time, which ruled out a purely static site.</li>
<li>The managed backend tried during the rebuild kept dropping requests, so the rebuild moved to a Cloudflare Worker with D1 and its own auth on one origin.</li>
</ul>"""),
   ("What I built", """<ul>
<li><strong>Calling.</strong> Telnyx SIP and PSTN with a WebRTC leg to the browser, number rotation under a daily cap, and server side voicemail detection that hangs up before the operator's browser ever rings.</li>
<li><strong>Queue.</strong> A 356 entry area code to time zone map. Leads inside their local calling window move to the front; leads outside it move down but are never dropped, so the queue cannot go idle.</li>
<li><strong>Client.</strong> React and TypeScript with an XState call state machine, usable on desktop and phone, plus a thin desktop wrapper.</li>
<li><strong>Transcription and summaries.</strong> Fired from the recording saved webhook.</li>
<li><strong>Rebuild core.</strong> Business rules in pure TypeScript with no I/O. Webhook decisions (retry storms, transferred legs, attempt counting) live in their own module with 17 tests; the handler only verifies the signature, claims an idempotency key and executes. 73 core tests in total. 5,903 leads migrated with zero rejected rows.</li>
</ul>"""),
   ("Bugs that only real calls found", """<ul>
<li><strong>Every browser leg rejected.</strong> Calls sat on "connecting" with no audio. The carrier's call detail records showed the browser transfer leg rejected in zero seconds on every call, because SIP URI calling was disabled on both credential connections. Fixed through the carrier API.</li>
<li><strong>Transcription silently failing.</strong> The transcription service checked the recording URL with a HEAD request, but the presigned URL was signed for GET only. Fixed by downloading the file and uploading the bytes.</li>
<li><strong>A 15 to 25 second endpoint.</strong> Three stacked causes: a slow spreadsheet read, a sort that recomputed a time zone lookup on every comparison, and a fixed dispatch floor. Now about 2.5 to 3 seconds on a cache hit.</li>
<li><strong>Phones that never rang.</strong> The device was detected correctly but never passed to the call machine, so every answered call was transferred to the desktop identity. One line fix, with a regression test that fails without it.</li>
<li><strong>Silent audio failures.</strong> Microphone and peer connection errors were never listened for. Added handlers that log to an in-app diagnostics panel.</li>
<li><strong>The network, not the code.</strong> Later drops matched the operator's own network losing the signaling socket. The rebuild cannot fix a bad connection, so it fixes the response: a visible connection state and a dial button that refuses to dial into a dead client.</li>
</ul>"""),
   ("Stack", """<p>Version one: React, TypeScript, XState, Tailwind and shadcn/ui on Cloudflare Pages, a Cloudflare Worker translating headers and status codes in front of a Google Apps Script backend, Google Sheets as the store, Telnyx, Vitest. The rebuild: a Cloudflare Worker with D1 and its own auth on one origin, the same client, a pure TypeScript core.</p>"""),
   ("Credits and honesty notes", """<p>The architecture, business rules and debugging are mine. I built it with AI coding assistants, and parts of the rebuild's interface were first scaffolded with an AI app builder. It is built on open source libraries including React, XState, Tailwind CSS, shadcn/ui and the Telnyx WebRTC SDK, each under its own licence. It is not a fork of an existing dialer. The call flow drew on a public power dialer guide, which had no failure or reconnect states; adding those was the main point of the rebuild.</p>"""),
   ("Where it stands", """<p>Version one placed real calls. A few fixes made after that were still waiting on a confirming live call when I last checked them, and I do not claim connect rates or revenue. The code is private for now because it holds operating configuration. I am happy to walk through it on a call.</p>"""),
  ]
 },
]

GTM = """<p>Before the work above I built the revenue side of a small business myself. These systems are where much of my engineering started. They are kept here because they show the same habits: real data, real constraints, honest measurement.</p>
<h2>Outbound data pipelines</h2>
<p>Cold outreach on purchased lists converts poorly. A better signal is public data that shows a business has the problem right now. I built Python workers on cron that turn regulatory, procurement and business listing data into a scored, prioritized pipeline, enriched through contact and company APIs and fed into cold email across about 100 warmed inboxes. I checked enrichment hit rates on a small sample before spending paid credits on a full run, after an early attempt hit a plan limit with nothing to show.</p>
<h2>A voice intake agent</h2>
<p>A conversational voice agent for after-hours calls. Default voice settings sounded robotic and would happily improvise on pricing or scope, which is a real liability on a live customer call. I constrained pricing and scope in the prompt with a no-quote fallback, and tuned pacing and filler words until test calls stopped sounding obviously synthetic.</p>
<h2>An LLM product on a zero budget</h2>
<p>An interactive AI generation product that had to stay online on free models with very different behaviour. I built a six model fallback chain, rejected output that broke format, and found a budget bug where one user turn that fell through three or four models was charged three or four times. A server side rate limiter on a Cloudflare Worker replaced a client side one anyone could bypass. The content safety guard is pattern matching, documented with its real limits and an upgrade path.</p>
<h2>Containers and CI on existing projects</h2>
<p>Docker and GitLab CI applied to five real pipeline projects instead of a toy example. I ran each existing test suite first (38 of 38, 55 of 55, 51 of 51) before wiring it into CI, kept every change on isolated branches, and left a large local model out of the image on purpose, documenting the host requirement instead.</p>
<h2>RevOps at enterprise scale</h2>
<p>At a media company in Dubai I managed enterprise and government accounts, built Power BI dashboards on NetSuite data to inform pricing and account priority, and automated CRM hygiene and lead routing with Make, n8n and ClickUp instead of waiting on an engineering backlog. Earlier I ran a book of more than 60 North American accounts, some on Salesforce.</p>"""

WORK = [
 ("Independent AI solutions engineer and consultant", "Remote", "2025 to now"),
 ("Media Solutions Manager, The Vantage", "Dubai", "Nov 2023 to Nov 2025"),
 ("Account Manager, The Social Nerds", "Remote, US accounts", "May 2022 to Aug 2023"),
 ("Senior Account Executive, Crystallite Pakistan", "Pakistan", "Mar 2021 to May 2022"),
 ("Account Executive, Adept Tech Solutions", "Pakistan", "Aug 2020 to Apr 2021"),
 ("Tech Author, Wccftech and Appuals", "Remote", "Feb 2019 to Jul 2020"),
 ("Customer Success Manager, SquareTrade (Allstate)", "", "Nov 2017 to Jan 2019"),
]
EDU = [("Bachelor of Media Science, SZABIST", ""), ("CS50: Introduction to Computer Science, Harvard", "2024")]
LANGS = "English (professional), Urdu and Sindhi (native), Arabic (conversational)."
LOCATION = "Based in the UAE. Open to roles in Germany, the UK and the Gulf, remote or relocating."

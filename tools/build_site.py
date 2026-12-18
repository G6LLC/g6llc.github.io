#!/usr/bin/env python3
"""Generates the G6 LLC investor-facing pages from the content below. Output is plain static HTML.
Run: python3 tools/build_site.py   (no dependencies)"""
import os, re
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
LOGO='<svg viewBox="0 0 48 48" aria-hidden="true"><polygon points="44,24 34,41.32 14,41.32 4,24 14,6.68 34,6.68" fill="none" stroke="#e1c36e" stroke-width="2.4" stroke-linejoin="round"/><path d="M24 9 A15 15 0 0 1 36 24 A12 12 0 0 1 24 33 A9 9 0 0 1 18 24 A6 6 0 0 1 24 21" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></svg>'
NAV=[("research.html","Research"),("euler-1747.html","Euler 1747"),("verification.html","Technology"),("verification.html#evidence","Evidence"),("invest.html","Investment")]
def head(title,desc,page):
    nav="".join('<a href="%s"%s>%s</a>'%(h,' aria-current="page"' if h.split("#")[0]==page and "#" not in h else "",t) for h,t in NAV)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'%3E%3Cpolygon points='44,24 34,41.32 14,41.32 4,24 14,6.68 34,6.68' fill='%230f1d3a' stroke='%23e1c36e' stroke-width='3'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css"></head><body>
<header class="top"><div class="wrap bar"><a class="brand" href="index.html">{LOGO}<span><b>G<i>6</i> LLC</b><small>Mathematical Intelligence</small></span></a>
<nav class="main" aria-label="Primary">{nav}<a class="cta" href="invest.html#contact">Contact</a></nav></div></header>
'''
FOOT='''<footer><div class="wrap"><div class="cols">
<div><h4>Research</h4><ul><li><a href="euler-1747.html">Euler 1747</a></li><li><a href="phat-lean-slu.html">PHAT LƎ∀N SLU</a></li><li><a href="ai-discovery.html">Mathematical discovery with AI</a></li><li><a href="collatz-nodal.html">Collatz and nodal geometry</a></li><li><a href="heat-observation.html">Heat, observation, information loss</a></li><li><a href="ai4-me.html">AI4 + ME</a></li><li><a href="cadastro.html">CADASTRO / CADASTRONAUT</a></li></ul></div>
<div><h4>Technology and evidence</h4><ul><li><a href="verification.html">Verification infrastructure</a></li><li><a href="verification.html#evidence">Evidence ledger</a></li><li><a href="profile.html">Company profile (previous homepage)</a></li></ul></div>
<div><h4>Company</h4><ul><li>G6 LLC, Newark, New Jersey</li><li><a href="invest.html">Investment programme</a></li><li><a href="invest.html#contact">Strategic investor contact</a></li><li><a href="https://orcid.org/0009-0000-6496-2186">ORCID</a></li></ul></div></div>
<p>Nothing on this site is an offer to sell or a solicitation to buy any security, and no terms, valuation, revenue, customer or commitment is stated or implied. Mathematical and verification statements carry their own status labels; a status of CHECKED refers only to the stated layer. Kernel acceptance by a proof assistant is not independent replay and is not mathematical peer review. Research described here is G6 LLC work product; unpublished work is not described.</p>
<p>&copy; 2026 G6 LLC.</p></div></footer>
<script src="assets/site.js"></script></body></html>
'''
REVDATE="2026-12-18"
REVSRC={"euler-1747.html":"Euler certification record: CI run 47867017691, commit 46c6cae (Lean v4.35.0); replay package of 2026-12-08.",
"verification.html":"Preservation register commit {REG}; research-track CI run {CI}, commit 19d9232 (Lean v4.32.0).",
"phat-lean-slu.html":"Preservation register commit {REG}; CI run {CI}.",
"collatz-nodal.html":"Preservation register commit {REG}; CI run {CI}; heat certificates from a separate review not yet integrated.",
"heat-observation.html":"Preservation register commit {REG}; certificate packages from a separate review not yet integrated.",
"ai-discovery.html":"Preservation register commit {REG}.",
"ai4-me.html":"Public purpose statement only.","cadastro.html":"Public statement of scope only.",
"research.html":"Aggregates of the pages linked below.","index.html":"Aggregates of the pages linked from here.","invest.html":"Proposal text; no financial data."}
def siterev():
    try:
        import subprocess;return subprocess.check_output(["git","-C",ROOT,"rev-parse","--short","HEAD"],text=True).strip()
    except Exception: return "unversioned"
def revblock(fn):
    if fn not in REVSRC: return ""
    import json as _j
    _F=_j.load(open(os.path.join(ROOT,"tools","facts.json")))
    b=REVSRC[fn].replace("{REG}",'<span data-rev="register">%s</span>'%_F["register_commit"]).replace("{CI}",'<span data-rev="ci_run">%s</span>'%_F["facts"]["ci_run"])
    return '<section class="s" style="padding:28px 0"><div class="wrap"><p class="mono" style="font-size:12px;color:#586074;max-width:none">Evidence revision <b data-rev="date">%s</b> &middot; page built on site revision <span data-rev="site">%s</span> &middot; basis: %s Counts on this page were measured at the cited register revision and are checked by tools/check_freshness.py.</p></div></section>'%(REVDATE,siterev(),b)
def page(fn,title,desc,body):
    foot=FOOT
    if fn=="index.html":  # preserves the Fo (Wajo) assistant that the previous main homepage carried; remove the script tag to disable
        foot=foot.replace('<p>&copy; 2026 G6 LLC.</p>','<p>Chat assistant: this page offers an optional AI assistant (Fo, provided by Wajo, wajo.ai). It loads only from wajo.ai; messages you type into it are processed by Wajo. It does not give legal, financial or investment advice and cannot make commitments for G6 LLC. Email g6llc@proton.me for anything binding.</p><p>&copy; 2026 G6 LLC.</p>').replace('<script src="assets/site.js"></script>','<script src="assets/site.js"></script>\n<!-- Fo (Wajo) website assistant. Remove this one tag to disable. -->\n<script defer src="https://wajo.ai/widget/loader.js" data-wajo-widget="704535fd-7780-47ab-9de0-0712de658474"></script>')
    open(os.path.join(ROOT,fn),"w",encoding="utf-8").write(head(title,desc,fn)+body+revblock(fn)+foot)

def hero(eyebrow,h1,lede,btns="",small=True,crumb=None):
    c='<div class="crumbs"><a href="index.html">G6</a> / '+crumb+'</div>' if crumb else ''
    return f'<section class="hero{" sm" if small else ""}"><div class="wrap"><div>{c}<div class="eyebrow">{eyebrow}</div><h1>{h1}</h1><p class="lede">{lede}</p><div class="btns">{btns}</div></div></div></section>'
def chip(kind,t): return f'<span class="chip {kind}">{t}</span>'
def sec(inner,cls=""): return f'<section class="s {cls}"><div class="wrap">{inner}</div></section>'
OK,WARN,OPEN,INFO="ok","warn","open","info"
# ---------------------------------------------------------------- HOME
home_hero='''<section class="hero"><div class="wrap"><div>
<div class="eyebrow">G6 LLC &middot; Newark, New Jersey</div>
<h1>Mathematical Intelligence <em>Infrastructure</em></h1>
<p class="lede">We develop mathematics with AI and build the tools that make the next discovery easier to derive, preserve, reproduce and verify.</p>
<div class="btns"><a class="btn p" href="euler-1747.html">See the flagship result</a><a class="btn g" href="invest.html">Investment programme</a></div></div>
<svg id="heroVis" class="vis" role="img" aria-label="Original figure: the directed residue graph on the integers modulo 81, edges x to x/2 and x to (3x+1)/2"></svg></div></section>'''
home=home_hero+sec('''
<div class="kick">Results first</div><h2>One machine-checked result, with every layer of evidence labelled</h2>
<p>Euler's 1747 conjecture has a published classical proof (a preprint by Howe, Huffman, Kohlmeyer and Kruer). G6 developed a machine-checked proof of it in Lean 4, a chain of 89 modules led by Pablo Grossi, and the Lean kernel accepted it in continuous integration. We say exactly what that does and does not establish, and we show the receipts.</p>
<div class="stats">
<div class="stat"><b><span data-fact="euler_modules">89</span></b><span>modules in the Euler 1747 Lean chain, kernel-accepted in CI run 10</span></div>
<div class="stat"><b><span data-fact="lean_theorems_clean">59</span> / <span data-fact="lean_theorems_clean">59</span></b><span>theorem declarations axiom-clean in the latest research-track CI (6 modules, Lean 4.32.0)</span></div>
<div class="stat"><b><span data-fact="slu_records">152</span></b><span>structured claim records, each with five separate status fields</span></div>
<div class="stat"><b><span data-fact="manifest_failures">0</span></b><span>failures in the last integrity check of <span data-fact="manifest_entries">743</span> hash-registered files</span></div></div>
<div class="note">A third-party replay has been reported; its frozen report and correspondence to the current source revision remain to be established. Audit of the external Ramanujan&ndash;Petersson Lean development and independent mathematical review of Euler 1747 remain <b>outstanding</b>. The first milestone of our investment programme is to commission them.</div>
<div class="btns" style="margin-top:20px"><a class="btn d" href="euler-1747.html">Open the Euler 1747 exhibit</a></div>''')+sec('''
<div class="kick">What we do</div><h2>Derive. Preserve. Verify.</h2>
<div class="grid">
<div class="card"><h3>Derive</h3><p>Mathematics developed with AI under a fixed discipline: hand-derive first, write the formal statement, state plainly that it is untested, then let the compiler decide.</p></div>
<div class="card"><h3>Preserve</h3><p>A research corpus held as structured, hash-registered records, so a claim can be traced to its source, its dependencies and its failures.</p></div>
<div class="card"><h3>Verify</h3><p>Lean 4 kernels, axiom gates, adversarial controls and archived receipts, with kernel acceptance, mathematical correspondence and independent review recorded as separate facts.</p></div></div>''',"alt")+sec('''
<div class="kick">Research portfolio</div><h2>Seven connected programmes, one method</h2>
<div class="grid">
<a class="card" href="euler-1747.html"><h3>Euler 1747</h3><p>Flagship. A 1747 conjecture, a Lean formalization, and the evidence trail.</p><span class="more">Open exhibit &rarr;</span></a>
<a class="card" href="phat-lean-slu.html"><h3>PHAT LƎ∀N SLU</h3><p>Translating a research corpus into auditable, structured claim records.</p><span class="more">Open &rarr;</span></a>
<a class="card" href="ai-discovery.html"><h3>Mathematical discovery with AI</h3><p>The method, and the errors it has actually caught.</p><span class="more">Open &rarr;</span></a>
<a class="card" href="collatz-nodal.html"><h3>Collatz and nodal geometry</h3><p>A finite obstruction theorem, formalized, with an interactive residue graph.</p><span class="more">Open &rarr;</span></a>
<a class="card" href="heat-observation.html"><h3>Heat, observation and information loss</h3><p>How a diffusing field forgets, and what stays observable.</p><span class="more">Open &rarr;</span></a>
<a class="card" href="ai4-me.html"><h3>AI4 + ME</h3><p>General-purpose intelligence platform and its personal edition.</p><span class="more">Open &rarr;</span></a>
<a class="card" href="cadastro.html"><h3>CADASTRO / CADASTRONAUT</h3><p>Separate development programme, outside the immediate use of proceeds.</p><span class="more">Open &rarr;</span></a></div>''')+sec('''
<div class="kick">Investment programme</div><h2>A $500,000 initial capitalization, tied to two measurable milestones</h2>
<p>First, commission independent external reconstruction and mathematical review of Euler 1747. Second, show that the same infrastructure delivers a second substantial mathematical formalization. We state no revenue, customers or valuation, because there are none to report.</p>
<div class="btns"><a class="btn p" href="invest.html">Read the proposition</a><a class="btn g" style="color:#fff;border-color:rgba(255,255,255,.3)" href="invest.html#contact">Contact for strategic investors</a></div>''',"dark")
page("index.html","G6 LLC | Mathematical Intelligence Infrastructure","G6 develops mathematics with AI and builds the tools that make the next discovery easier to derive, preserve, reproduce and verify.",home)
# ---------------------------------------------------------------- EULER
RUN="https://github.com/TOTOGT/DM3-lab/actions/runs/47867017691"
SRC="https://hexagonmath.org/pdf/2611.00370v1"
eh=hero("Flagship exhibit","Euler 1747: a conjecture, a proof, and a machine-checked chain","Every number of the form 4k + 2 is the sum of two numbers whose prime factors are all of the form 4k + 1. Euler asked this in 1747. We developed a machine-checked proof of Euler's 1747 conjecture in Lean 4 and recorded every layer of what that does and does not show.",'<a class="btn p" href="#demo">Try the numbers</a><a class="btn g" href="#status">Evidence by layer</a><a class="btn g" href="#credit">Credit and scope</a>',crumb="Euler 1747")
euler=eh+sec('''
<div class="kick">The question</div><h2>Euler's conjecture in plain language</h2>
<div class="two"><div>
<p>Call a positive whole number <b>good</b> if every prime that divides it leaves remainder 1 when divided by 4. So 1, 5, 13, 17, 25, 29 and 65 are good; 3, 7, 11 and 2 are not.</p>
<p>Take any even number that is not a multiple of 4: 2, 6, 10, 14, 18 and so on. Euler's conjecture says it can always be split into two good numbers. For example 14 = 1 + 13 and 30 = 5 + 25.</p>
<p>Checking it by computer for many cases is easy. Showing that it holds for <b>every</b> such number is a theorem about all integers, and that is what the published preprint proves and what our Lean chain encodes.</p></div>
<div class="note" style="margin:0"><b>Why it matters to us.</b> It is a long-standing, precisely stated problem whose proof combines finite computation with deep analytic input (a Ramanujan&ndash;Petersson bound). That mix is exactly where a rigorous formalization pipeline and an honest evidence ledger are most valuable.</div></div>''')+sec('''
<div class="kick" id="demo">Interactive numerical demonstration</div><h2>Test the statement yourself</h2>
<p>These are exact integer computations that run in your browser. They illustrate the statement; they do not prove it.</p>
<div class="demo" id="eulerDemo">
<div class="row"><div><label for="eN">n (2 mod 4, up to 20000)</label><br><input id="eN" type="number" value="2026" min="2" max="20000" step="4"></div><button class="btn d" id="eGo" style="cursor:pointer;background:none">Decompose</button></div>
<div id="eMsg" class="mono"></div><div id="ePairs" class="pairs"></div></div>
<div class="demo"><h3>Number of decompositions, every n = 2 mod 4 up to 6000</h3><canvas id="eChart" style="width:100%;height:260px" role="img" aria-label="Scatter chart of the number of decompositions for each n"></canvas><p id="eMin" class="mono" style="margin-top:8px"></p></div>''',"alt")+sec('''
<div class="kick">The formalization</div><h2>An 89-module Lean 4 dependency chain</h2>
<div class="two"><div>
<p>The Lean development builds, module by module, from Hurwitz-quaternion algebra and theta-series counting, through spectral transport and a finite-range certificate, to a single final theorem. Each module has a per-module receipt.</p>
<p>The final statement is <span class="mono">F8Final.euler_1747_unconditional</span>: for every natural n with n % 4 = 2, there exist a and b, both <span class="mono">EulerGood</span>, with a + b = n. In CI the kernel also accepted assertions that this predicate equals the intended one, and rejected two deliberately wrong variants.</p>
<p>The chain depends on external Lean libraries, including a Ramanujan&ndash;Petersson development, which we did not author and have not audited. That dependency is listed as an open item below.</p></div>
<div><div id="depMap"></div><p class="mono" style="font-size:12px;margin-top:6px">Modules listed in the build order: <span id="depCounts"></span>. Original figure, drawn from our build-order file.</p></div></div>''')+f'''
<section class="s alt" id="status"><div class="wrap"><div class="kick">Evidence by layer</div><h2>What is checked, and what is not</h2>
<p>Each row is a different claim. A green row never upgrades a red row.</p>
<table class="ev"><thead><tr><th>Layer</th><th>Status</th><th>Evidence</th></tr></thead><tbody>
<tr><td>Kernel acceptance in CI</td><td>{chip(OK,"CHECKED")}</td><td>GitHub Actions <a href="{RUN}">run 10</a>, commit 46c6cae, 40m27s. Gate output "F8VERIFY GATE PASS"; dependency chain classified complete; zero unauthorized axioms.</td></tr>
<tr><td>Receipt integrity</td><td>{chip(OK,"CHECKED")}</td><td>Four archived receipt zips; each SHA-256 equals the digest GitHub reports; zip tests pass. Manifest and a verify script are kept with the package.</td></tr>
<tr><td>Statement fidelity</td><td>{chip(OK,"READ + CHECKED")}</td><td>Final theorem read against the published theorem; kernel assertions that our <span class="mono">EulerGood</span> equals the intended set passed in CI.</td></tr>
<tr><td>Adversarial controls</td><td>{chip(OK,"CHECKED")}</td><td>Wrong residue class and an extra hypothesis are rejected by type mismatch; an unauthorized axiom is rejected by the gate, which also fails on six deliberately doctored outputs.</td></tr>
<tr><td>Independent source-level replay</td><td>{chip(WARN,"REPORTED, NOT YET ESTABLISHED")}</td><td>A third-party replay has been reported. Its frozen report and correspondence to the current source revision remain to be established. Independent mathematical review remains outstanding.</td></tr>
<tr><td>External dependency audit</td><td>{chip(OPEN,"OUTSTANDING")}</td><td>The Ramanujan&ndash;Petersson and Stacks Lean libraries pinned in the build have not been audited by G6.</td></tr>
<tr><td>External mathematical review</td><td>{chip(OPEN,"OUTSTANDING")}</td><td>The published proof is, by our own records, an unrefereed, AI-assisted preprint. No independent specialist review has taken place.</td></tr></tbody></table>
<div class="note red"><b>What this does not say.</b> It does not say Euler's conjecture is settled to the standard of a refereed theorem. It says a specific Lean chain was accepted by the Lean kernel in CI, with the controls above, and that three further layers are not yet done.</div></div></section>
<section class="s" id="credit"><div class="wrap"><div class="kick">Credit and scope</div><h2>Whose work is whose</h2>
<div class="grid"><div class="card"><h3>Original mathematical proof</h3><p>Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer established Euler's 1747 conjecture in their 2026 preprint <a href="{SRC}">"Euler's 1747 conjecture"</a> (identifier 2611.00370v1 at Hexagon). G6 gives them full credit for the original result.</p></div>
<div class="card"><h3>F8: the machine-checked proof</h3><p>Pablo Grossi, research lead, developed F8 through G6 LLC and dm&sup3;-lab: an AI-assisted proof in Lean 4 spanning 89 modules and culminating in <code>F8Final.euler_1747_unconditional</code>. It includes the intermediate theorems, the dependency integration and the machine-checkable certificates, together with the certification harness (gates, controls, receipts) and the evidence ledger. G6 claims authorship of its own F8 development. How far its mathematical constructions differ from the preprint's has not yet been established; a documented comparison is in preparation.</p></div>
<div class="card"><h3>Not G6's</h3><p>Lean, Mathlib and the pinned external Ramanujan&ndash;Petersson and Stacks developments, which belong to their authors.</p></div></div>
<h3 style="margin-top:36px">Independent replay: separate from everything above</h3>
<p>Replay means a party other than G6 rebuilds the pinned toolchain, compiles the 89 modules from source and compares receipts. We keep a package for this (pins, manifest, verify script). A third-party replay has been reported; its frozen report and correspondence to the current source revision remain to be established, and independent mathematical review remains outstanding. Commissioning a documented reconstruction and review is milestone one of the <a href="invest.html">investment programme</a>.</p>
<div class="btns"><a class="btn d" href="{RUN}">Compiler evidence (CI run 10)</a><a class="btn d" href="{SRC}">Source theorem</a><a class="btn d" href="verification.html">How our evidence works</a></div></div></section>'''
page("euler-1747.html","Euler 1747 | G6 LLC","Euler's 1747 conjecture: a machine-checked proof in Lean 4, with an interactive demonstration and every layer of evidence labelled.",euler)
# ---------------------------------------------------------------- RESEARCH HUB
progs=[("euler-1747.html","Euler 1747","Flagship. A machine-checked Lean 4 proof of a 1747 conjecture.","Kernel-accepted in CI; independent review outstanding"),
("phat-lean-slu.html","PHAT LƎ∀N SLU","Translating a research corpus into structured, auditable claim records.","In production; 152 records"),
("ai-discovery.html","Mathematical discovery with AI","The working method and the failure modes it has caught.","Method documented"),
("collatz-nodal.html","Collatz and nodal geometry","A finite obstruction on residue graphs, formalized; no convergence claim.","Lean receipt for the obstruction; open research"),
("heat-observation.html","Heat, observation and information loss","How diffusing fields forget, and when sign structure stabilizes.","Numerical study; exact certificates pending review"),
("ai4-me.html","AI4 + ME","General-purpose intelligence platform and its personal edition.","Public purpose statement only"),
("cadastro.html","CADASTRO / CADASTRONAUT","Separate development programme, outside the immediate use of proceeds.","Outside the immediate use of proceeds")]
cards="".join(f'<a class="card" href="{h}"><h3>{t}</h3><p>{d}</p><p class="mono" style="font-size:12px;color:#586074;margin-top:6px">{s}</p><span class="more">Open &rarr;</span></a>' for h,t,d,s in progs)
page("research.html","Research portfolio | G6 LLC","G6 research programmes: Euler 1747, PHAT, AI-assisted mathematical discovery, nodal geometry, heat and information loss, AI4+ME and CADASTRO.",
 hero("Research","One method, seven programmes","Each programme produces something reusable: a verified result, a record format, a procedure or a tool. They share one rule: compiling is not the same as proving what the name promises.",crumb="Research")+sec(f'<div class="grid">{cards}</div><div class="note">Only publicly available evidence appears on these pages. Unpublished work is not described.</div>'))
# ---------------------------------------------------------------- PHAT
phat=hero("Programme","PHAT LƎ∀N SLU","A translation layer that turns a research corpus into structured claim records, each carrying five independent status fields, so that a claim cannot quietly borrow credit from a different kind of evidence.",crumb="PHAT LƎ∀N SLU")+sec('''
<div class="kick">The record</div><h2>Five fields that never merge</h2>
<table class="ev"><thead><tr><th>Field</th><th>Question it answers</th><th>Example values</th></tr></thead><tbody>
<tr><td>source_fidelity</td><td>Was the source read, or recalled?</td><td>EXACT_FROM_SOURCE, SOURCE_UNREAD, UNVERIFIED_RECALL</td></tr>
<tr><td>mathematical_validity</td><td>Is the mathematics right, and how was that established?</td><td>PROVED_INFORMAL_CHECKED, CONJECTURE_OPEN, UNDETERMINED</td></tr>
<tr><td>formal_verification</td><td>Has a proof assistant accepted it, and is there a receipt?</td><td>NONE, DRAFT_UNTESTED, KERNEL_ACCEPTED_AXIOM_CLEAN</td></tr>
<tr><td>assumption_integrity</td><td>Does it rest on anything undeclared?</td><td>CLEAN, UNDECLARED_ASSUMPTION</td></tr>
<tr><td>reconstruction_integrity</td><td>Can the source be rebuilt from what is stored?</td><td>NOT_STORED</td></tr></tbody></table>
<p style="margin-top:16px">A sixth field, <span class="mono">failure_class</span>, records why a claim failed or could not be completed. Corrections are appended; the original text is never overwritten.</p>
<div class="note"><b>A concrete guard.</b> The value KERNEL_ACCEPTED_AXIOM_CLEAN can only be written when the record carries a CI receipt (run id, commit, axiom set). Our checker rejects it otherwise. <span data-fact="kernel_records">59</span> declarations currently carry such receipts, and every one of them still lists correspondence review and independent review as NOT_DONE.</div>''')+sec('''
<div class="kick">Measured today</div><h2>Current ledger</h2>
<div class="stats"><div class="stat"><b><span data-fact="slu_records">152</span></b><span>structured records across <span data-fact="slu_files">18</span> files</span></div><div class="stat"><b><span data-fact="kernel_records">59</span></b><span>records with a Lean kernel receipt</span></div><div class="stat"><b>0</b><span>schema errors, 0 unresolved dependencies at last run</span></div><div class="stat"><b>6</b><span>CI-verified Lean modules in this track</span></div></div>
<p style="margin-top:20px">Next: translating the wider corpus, formalizing the remaining statement-only definitions, and manually reviewing statement against name for every kernel-accepted theorem.</p>''',"alt")
page("phat-lean-slu.html","PHAT LƎ∀N SLU | G6 LLC","Structured claim records with five independent status fields: source fidelity, mathematical validity, formal verification, assumption integrity and reconstruction integrity.",phat)
# ---------------------------------------------------------------- AI DISCOVERY
ai=hero("Programme","Mathematical discovery with AI","AI drafts quickly and is wrong in specific, repeatable ways. Our method is built around those ways, and the ledger records the errors it has caught.",crumb="Mathematical discovery with AI")+sec('''
<div class="kick">The method</div><h2>Five steps, in this order</h2>
<div class="grid"><div class="card"><h3>1. Derive by hand</h3><p>The mathematics is worked out independently first, before any formal text exists.</p></div>
<div class="card"><h3>2. Formalize, labelled untested</h3><p>The Lean is written and marked UNTESTED until a real kernel has run it.</p></div>
<div class="card"><h3>3. Let the compiler decide</h3><p>Errors are fixed against what the compiler actually says, not against guesses.</p></div>
<div class="card"><h3>4. Read what it says</h3><p>A theorem that compiles is read for what it states, not what its name promises.</p></div>
<div class="card"><h3>5. Independent review</h3><p>A separate reviewer checks the mathematics, evidence and positioning. Failures are preserved.</p></div></div>''')+sec('''
<div class="kick">What the method has caught</div><h2>Real failures, kept on the record</h2>
<table class="ev"><thead><tr><th>Failure</th><th>What happened</th></tr></thead><tbody>
<tr><td>Theorems that compile but say nothing</td><td>Statements of the form "there exists a shape such that True", "1 = 1", and a Reeb-orbit theorem that actually proved a fact about an unrelated scalar potential. All were accepted by Lean and all were disconnected from their names.</td></tr>
<tr><td>A vacuously satisfiable lemma</td><td>A branch-stability lemma could be satisfied by n = 0 for any map. It was rewritten to require n &gt; 0 with real witnesses.</td></tr>
<tr><td>An unconditional claim without its assumption</td><td>Earlier Euler milestones were explicitly conditional on a spectral hypothesis; the public wording was held at "conditional" until the later chain removed it.</td></tr>
<tr><td>A numerical artifact</td><td>A non-decaying constant mode (about 1e-17) produced fake late sign changes in a heat-flow study. It was found, projected out, and the first-run log was preserved and marked do-not-cite.</td></tr>
<tr><td>A misleading true statement</td><td>"The zero set is empty on the sampling grid" was true and misleading, because zeros occur between samples. It was superseded by a dated correction, not edited.</td></tr>
<tr><td>CI-only errors</td><td>Several Lean errors appeared only under the pinned Mathlib. The pin was matched to a working environment and each error fixed against compiler output.</td></tr></tbody></table>''',"alt")+sec('<div class="btns"><a class="btn d" href="verification.html">See the verification infrastructure</a><a class="btn d" href="phat-lean-slu.html">See the record format</a></div>')
page("ai-discovery.html","Mathematical discovery with AI | G6 LLC","A disciplined method for AI-assisted mathematics: hand derivation, labelled formalization, compiler verdicts and preserved failures.",ai)
# ---------------------------------------------------------------- COLLATZ / NODAL
cz=hero("Programme","Collatz and nodal geometry","We study the survivor structure of Collatz-type parity words through a graph on the residues modulo 3<sup>a</sup>. One finite obstruction is already formalized. No convergence claim follows from it.",crumb="Collatz and nodal geometry")+sec('''
<div class="kick">Interactive figure</div><h2>The residue graph, modulus 9, 27 or 81</h2>
<p>Vertices are residues modulo 3<sup>a</sup>. Directed edges go from x to x/2 and from x to (3x+1)/2 (division by 2 means multiplication by the inverse of 2 modulo 3<sup>a</sup>). This figure is exact.</p>
<div class="demo" id="resExplorer"><div class="row"><div><label for="rxM">Modulus</label><br><select id="rxM"><option>9</option><option>27</option><option selected>81</option></select></div><div><label for="rxMode">Highlight</label><br><select id="rxMode"><option value="cls" selected>Forced-zero class</option><option value="none">Multiples of 3 only</option></select></div></div>
<div class="two"><svg id="rxSvg" class="fig" style="width:100%;max-width:480px" role="img" aria-label="Residue graph"></svg><p id="rxInfo" style="font-size:15px"></p></div></div>''')+sec('''
<div class="kick">The obstruction</div><h2>No single eigenfunction can carry the survival bias</h2>
<p>The survival-bias field u vanishes on every multiple of 3. On the symmetrised graph, any such field satisfies (Lu)(0) = &minus;&frac12; u(2<sup>&minus;1</sup>). An eigenfunction would therefore have to vanish at 2<sup>&minus;1</sup> and, more generally, on the whole class y &equiv; 2<sup>&minus;1</sup> mod 9. Exact rational computation shows u(2<sup>&minus;1</sup>) is nonzero in all eight cases tested (a = 1 to 4, word lengths 200 and 460).</p>
<table class="ev"><thead><tr><th>Piece</th><th>Status</th><th>Evidence</th></tr></thead><tbody>
<tr><td>The finite obstruction lemma and its instances for moduli 3, 9, 27, 81</td><td>'''+chip(OK,"KERNEL-ACCEPTED, AXIOM-CLEAN")+'''</td><td>Lean 4.32.0 CI receipt; correspondence review and independent review not yet done.</td></tr>
<tr><td>That u(0) = 0 and u(2<sup>&minus;1</sup>) &ne; 0 for the real field</td><td>'''+chip(WARN,"EXACT ARITHMETIC, NOT IN LEAN")+'''</td><td>Exact-fraction audit script; not formalized.</td></tr>
<tr><td>The directed transfer operator</td><td>'''+chip(OPEN,"OPEN")+'''</td><td>The argument says nothing about the directed operator.</td></tr>
<tr><td>Any statement about Collatz convergence</td><td>'''+chip(OPEN,"NOT CLAIMED")+'''</td><td>None follows from this work.</td></tr></tbody></table>''',"alt")
page("collatz-nodal.html","Collatz and nodal geometry | G6 LLC","A formalized finite obstruction on residue graphs modulo powers of 3, with an interactive figure. No Collatz convergence claim.",cz)
# ---------------------------------------------------------------- HEAT
ht=hero("Programme","Heat, observation and information loss","Run heat flow on the residue graph and a field forgets its detail: energy decays and the sign pattern settles. The interesting question is when, and which vertices keep changing their mind.",crumb="Heat, observation and information loss")+sec('''
<div class="kick">Interactive figure</div><h2>Diffusion on the symmetrised residue graph</h2>
<p><b>Illustrative.</b> This runs the heat equation u' = &minus;Lu on the graph with a pseudo-random starting field of zero mean. It is not the survival-bias field from the research, and it uses a simple explicit time step. Gold lines are multiples of 3.</p>
<div class="demo" id="heatDemo"><div class="row"><div><label for="hM">Modulus</label><br><select id="hM"><option>9</option><option selected>27</option><option>81</option></select></div><button class="btn d" id="hPlay" style="cursor:pointer;background:none">Play</button><button class="btn d" id="hReset" style="cursor:pointer;background:none">Reset</button></div>
<div class="two"><svg id="hSvg" class="fig" style="width:100%;max-width:440px" role="img" aria-label="Residue graph coloured by field value"></svg><div><canvas id="hCanvas" style="width:100%;height:180px" role="img" aria-label="Field values over time"></canvas><p id="hInfo" class="mono" style="margin-top:8px"></p></div></div></div>''')+sec('''
<div class="kick">Findings so far</div><h2>What is measured, and how far it can be trusted</h2>
<table class="ev"><thead><tr><th>Finding</th><th>Status</th><th>Basis</th></tr></thead><tbody>
<tr><td>Spectral-gap eigenvalue is simple with nonzero projection (about 0.677, 0.366, 0.187, 0.132 for a = 1 to 4)</td><td>'''+chip(WARN,"FLOATING POINT")+'''</td><td>Our computation. Exact certificates exist from a separate review and are not yet integrated.</td></tr>
<tr><td>Vertices with a sign change: 1, 4, 20, 58 for moduli 3, 9, 27, 81</td><td>'''+chip(WARN,"NUMERICAL + REPORTED EXACT")+'''</td><td>Dense-grid float check by us; exact counts reported by a separate reviewer, not yet read by us.</td></tr>
<tr><td>Positive region at modulus 81 goes 1 &rarr; 7 &rarr; 1</td><td>'''+chip(WARN,"NUMERICAL")+'''</td><td>Sampling study.</td></tr>
<tr><td>Once t exceeds a computable time, a vertex's sign is fixed</td><td>'''+chip(INFO,"BOUND DERIVED, LOOSE")+'''</td><td>The bound overestimates stabilization times because the gap shrinks.</td></tr>
<tr><td>Eight vertices keep changing sign at both word lengths</td><td>'''+chip(OPEN,"UNEXPLAINED")+'''</td><td>Under audit: whether it persists under refinement and whether spectral interference explains it.</td></tr></tbody></table>''',"alt")
page("heat-observation.html","Heat, observation and information loss | G6 LLC","Heat flow on residue graphs: how a field forgets, when sign structure stabilizes, and which findings are certified.",ht)
# ---------------------------------------------------------------- AI4+ME, CADASTRO (placeholders; no invented content)
def simple(fn,title,crumb,lede,inner):
    page(fn,title+" | G6 LLC",lede,hero("Programme",title,lede,crumb=crumb)+sec(inner)+sec('<div class="btns"><a class="btn d" href="research.html">Back to the portfolio</a><a class="btn d" href="verification.html">Verification infrastructure</a></div>'))
simple("ai4-me.html","AI4 + ME","AI4 + ME","AI4 is a general-purpose intelligence platform. AI4 + ME applies it to one person's own personal and professional affairs.","""
<div class="kick">What it is</div><h2>One conversational core, specialised by industry packs</h2>
<p>AI4 is designed around a single shared conversational agent core. Domain rules and tools are supplied by separate packs, so the same core can serve an individual (AI4 + ME) and a professional vertical such as immigration (AI4 Immigration). Further verticals are planned and none is claimed as delivered here.</p>
<div class="note"><b>Scope of this page.</b> It describes the programme at the level of its public purpose only. Architecture, prompts, data handling and any prototype internals are unpublished and are not described. No users, customers or revenue are claimed.</div>
<h3>Link to G6's verification work</h3><p>The reusable idea shared with the mathematical programmes is review: an answer is accompanied by what was checked and what was not, using the same status vocabulary as the evidence ledger.</p>""")
simple("cadastro.html","CADASTRO / CADASTRONAUT","CADASTRO","A separate development programme, outside the immediate use of proceeds of the proposal on this site.","""
<div class="note red"><b>Outside the immediate use of proceeds.</b> CADASTRO is a separate development programme. It is not a milestone of, and not funded by, the $500,000 proposal on this site, and no rights or terms in it are offered here. Unpublished intellectual property related to it is protected and is not described.</div>
<p>Where it intersects with G6's research is the shared interest in how information can be preserved, recovered and verified. That shared interest is a research question, not a product claim.</p>""")

# ---------------------------------------------------------------- VERIFICATION
ver=hero("Technology and evidence","Verification infrastructure","How G6 preserves mathematical knowledge, traces dependencies, detects errors and produces reproducible evidence. Every number on this page was measured, and its status is stated.",crumb="Technology")+sec('''
<div class="kick">Capabilities</div><h2>Four things the research forced us to build</h2>
<div class="grid">
<div class="card"><h3>Preservation</h3><p>Hash-registered files, an append-only ledger, and a rule that history is never overwritten: corrections are added beside the original.</p></div>
<div class="card"><h3>Dependency tracing</h3><p>Every record names what it depends on. External classical results are classified as cited, not verified. Unresolved dependencies fail the checker.</p></div>
<div class="card"><h3>Error detection</h3><p>A Lean axiom gate that rejects sorry, custom axioms and native_decide; adversarial controls; and a parser that is itself regression-tested.</p></div>
<div class="card"><h3>Reproducible evidence</h3><p>Pinned toolchains, per-run receipts, archived artifacts with digests, and a verify script that anyone can run.</p></div></div>''')+f'''
<section class="s alt" id="evidence"><div class="wrap"><div class="kick">Evidence ledger</div><h2>Measurements, with status</h2>
<table class="ev"><thead><tr><th>Measurement</th><th>Value</th><th>Status</th><th>Source</th></tr></thead><tbody>
<tr><td>Euler 1747 Lean chain</td><td>89 modules; CI run 10 in 40m27s</td><td>{chip(OK,"CHECKED")}</td><td><a href="{RUN}">CI run</a></td></tr>
<tr><td>Research-track Lean modules</td><td>6 modules compiled; <span data-fact="lean_theorems_clean">59</span> theorem declarations, all depending only on propext, Classical.choice, Quot.sound</td><td>{chip(OK,"CHECKED")}</td><td>Lean 4.32.0 CI run, 5m43s; artifact digest e84fbc09&hellip;</td></tr>
<tr><td>Statement-only definitions</td><td><span data-fact="lean_statement_only">11</span>, counted separately and not claimed as proved</td><td>{chip(INFO,"CLASSIFIED")}</td><td>Same run</td></tr>
<tr><td>Source violations</td><td>0 (no sorry, admit, axiom, unsafe, native_decide)</td><td>{chip(OK,"CHECKED")}</td><td>Same run</td></tr>
<tr><td>Hash-registered files</td><td><span data-fact="manifest_entries">743</span>, <span data-fact="manifest_failures">0</span> failures at last check</td><td>{chip(OK,"CHECKED")}</td><td>Integrity workflow</td></tr>
<tr><td>Structured claim records</td><td><span data-fact="slu_records">152</span>, schema errors 0, unresolved dependencies 0</td><td>{chip(OK,"CHECKED")}</td><td>Record checker</td></tr>
<tr><td>Correspondence of each theorem statement to its name</td><td>Not yet reviewed for the 59</td><td>{chip(OPEN,"OUTSTANDING")}</td><td>Manual review queue</td></tr>
<tr><td>Third-party replay</td><td>Reported; frozen report and source-revision correspondence to be established</td><td>{chip(WARN,"REPORTED")}</td><td>Milestone 1</td></tr>
<tr><td>Independent mathematical review</td><td>None yet</td><td>{chip(OPEN,"OUTSTANDING")}</td><td>Milestone 1</td></tr></tbody></table>
<div class="note">Three different statements are kept apart everywhere: the kernel accepted the file; the statement matches what its name says; someone independent has reviewed it. Only the first is a machine fact.</div>
<p>Private repository contents are not exposed here. Figures above are aggregates and public run identifiers.</p></div></section>'''
page("verification.html","Verification infrastructure | G6 LLC","How G6 preserves mathematical knowledge, traces dependencies, detects errors and produces reproducible, inspectable evidence.",ver)
# ---------------------------------------------------------------- INVEST
inv=hero("Investment programme","A $500,000 initial capitalization, two measurable milestones","The thesis: G6 can turn mathematical discovery into a repeatable technological capability, with Euler 1747 as its first flagship demonstration.",'<a class="btn p" href="#contact">Contact for strategic investors</a><a class="btn g" href="verification.html#evidence">Inspect the evidence</a>',crumb="Investment")+sec('''
<div class="kick">Milestones</div><h2>What the capital is for</h2>
<div class="grid">
<div class="card"><h3>Milestone 1</h3><p><b>Independent external reconstruction and mathematical review of Euler 1747.</b> A third party rebuilds the pinned toolchain, compiles the 89-module chain from source, and compares receipts; specialists review the mathematics and audit the external Lean dependencies. Success is measurable: a written replay report and a written review, whatever they conclude.</p></div>
<div class="card"><h3>Milestone 2</h3><p><b>A second substantial mathematical formalization on the same infrastructure.</b> It demonstrates that the pipeline (derive, record, verify, evidence) is repeatable and not a one-off. Success is measurable: a second kernel-accepted chain with the same status ledger, and a plain account of what it cost.</p></div></div>
<div class="note red">We are not claiming revenue, customers, valuation or any commitment. None exist to report. This page is not an offer of securities.</div>''')+sec('''
<div class="kick">Reusable technology</div><h2>What each programme leaves behind</h2>
<table class="ev"><thead><tr><th>Programme</th><th>Reusable component</th><th>Possible future licensing direction</th></tr></thead><tbody>
<tr><td>Euler 1747</td><td>Certification harness: pinned builds, axiom gates, adversarial controls, receipts</td><td>Verification-as-a-service for formalizations; evidence packages</td></tr>
<tr><td>PHAT LƎ∀N SLU</td><td>Five-field claim record and its checker</td><td>Corpus translation and audit tooling</td></tr>
<tr><td>AI-assisted discovery</td><td>The method and its failure catalogue</td><td>Review and training material for AI-assisted research groups</td></tr>
<tr><td>Collatz, nodal, heat</td><td>Exact-arithmetic audit patterns; numerical-artifact controls</td><td>Research collaboration</td></tr></tbody></table>
<p style="margin-top:14px">Licensing directions are possibilities for discussion, not plans with customers or terms.</p>''',"alt")+sec('''
<div class="kick" id="contact">Contact</div><h2>Strategic investors and research partners</h2>
<p>We would like to hear from investors and partners who want to examine the mathematics and the evidence before anything else. Please write to the address below. Nothing here sends a message on your behalf.</p>
<p class="mono" style="font-size:16px"><a href="mailto:g6llc@proton.me">g6llc@proton.me</a></p>
<p>G6 LLC, Newark, New Jersey.</p>''',"dark")
page("invest.html","Investment programme | G6 LLC","A proposed $500,000 initial capitalization around two measurable milestones: independent review of Euler 1747 and a second formalization.",inv)
print("pages built")

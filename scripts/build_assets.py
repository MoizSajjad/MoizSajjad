"""Draws the profile's static SVGs (banner, link buttons, project cards, stack strip)
in a dark and a light version.  Run:  python scripts/build_assets.py
Everything is plain SVG + CSS/SMIL animation, so it renders inside GitHub's README."""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

THEMES = {  # charcoal and gold, matching the portfolio site and LinkedIn banner ("pink" is the accent slot)
    "dark": dict(bg="#111316", card="#181b20", line="#2a2e35", wire="#3d424b", ink="#f2ece0",
                 soft="#bdb6a8", faint="#959083", pink="#d4a85a", chip="#1f2329", dots="#2a2e35"),
    "light": dict(bg="#f6f1e7", card="#ffffff", line="#e2d8c4", wire="#cbbd9f", ink="#16181c",
                  soft="#4d4a44", faint="#6b665c", pink="#94661c", chip="#f3ecdf", dots="#e2d8c4"),
}
FONT = "'Segoe UI',-apple-system,BlinkMacSystemFont,Inter,Helvetica,Arial,sans-serif"


def tw(text, size, weight=400):
    """Rough text width for the system font stack (good enough for layout)."""
    k = 0.56 if weight < 600 else 0.6
    return len(text) * size * k


def save(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------- banner
ROTATING = [
    "AI support agents with human handoff",
    "document automation used in production",
    "RAG and multi-agent systems",
    "machine learning in production",
]


def banner(t):
    c = THEMES[t]
    n = len(ROTATING)
    cyc = 3.2 * n
    lines = "".join(
        f'<text class="rot" x="0" y="0" style="animation-delay:{i*3.2}s">{escape(s)}</text>'
        for i, s in enumerate(ROTATING))
    nodes = [("Request", "chat · form · call", 690, 76), ("Agent", "LLM · tools", 813, 206),
             ("Retrieval", "RAG · vectors", 936, 76), ("Production", "client systems", 1058, 206)]
    wires, packets, boxes = [], [], []
    for i in range(3):
        (_, _, x1, y1), (_, _, x2, y2) = nodes[i], nodes[i + 1]
        ax, ay, bx, by = x1 + 65, y1 + 31, x2 + 65, y2 + 31
        my = (ay + by) / 2
        wires.append(f'<path id="w{i}" class="wire" d="M{ax} {ay} C{ax} {my} {bx} {my} {bx} {by}"/>')
        for j, col in enumerate((c["pink"], c["ink"])):
            packets.append(
                f'<circle r="5.5" fill="{col}"><animateMotion dur="2.4s" begin="{i*0.8 + j*1.2}s" '
                f'repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keyPoints="0;1" '
                f'keySplines=".45 0 .55 1"><mpath href="#w{i}"/></animateMotion></circle>')
    for i, (a, b, x, y) in enumerate(nodes):
        boxes.append(
            f'<g transform="translate({x} {y})"><rect class="box glow" style="animation-delay:{i*0.8}s" '
            f'width="130" height="62" rx="12"/><text x="14" y="27" class="lab">{a}</text>'
            f'<text x="14" y="47" class="sub">{b}</text></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="Muhammad Moiz Sajjad, AI engineer">
<style>
text{{font-family:{FONT}}}
.name{{font-size:52px;font-weight:600;fill:{c["ink"]};letter-spacing:-1px}}
.pre{{font-size:26px;fill:{c["soft"]}}}
.rot{{font-size:26px;font-weight:600;fill:{c["pink"]};opacity:0;animation:rot {cyc}s infinite}}
@keyframes rot{{0%{{opacity:0;transform:translateY(10px)}}3%,22%{{opacity:1;transform:none}}25%,100%{{opacity:0;transform:translateY(-10px)}}}}
.meta{{font-size:18px;fill:{c["soft"]}}}
.pill{{fill:{c["card"]};stroke:{c["line"]}}}
.ring{{fill:none;stroke:#19c37d;stroke-width:2;transform-origin:72px 54px;animation:ring 2.4s ease-out infinite}}
@keyframes ring{{0%{{transform:scale(.6);opacity:1}}100%{{transform:scale(2.2);opacity:0}}}}
.lab{{font-size:17px;font-weight:600;fill:{c["ink"]}}}
.sub{{font-size:14px;fill:{c["faint"]}}}
.box{{fill:{c["card"]};stroke:{c["wire"]};stroke-width:1.2}}
.glow{{animation:glow 3.2s ease-in-out infinite}}
@keyframes glow{{0%,100%{{stroke:{c["wire"]}}}30%{{stroke:{c["pink"]}}}}}
.wire{{fill:none;stroke:{c["wire"]};stroke-width:2;stroke-dasharray:4 6;animation:flow 1.2s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-20}}}}
.grid{{animation:drift 30s linear infinite}}
@keyframes drift{{to{{transform:translate(-40px,-40px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.rot:first-of-type{{opacity:1}}}}
</style>
<defs>
<clipPath id="clip"><rect width="1200" height="340" rx="24"/></clipPath>
<pattern id="dots" width="40" height="40" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.4" fill="{c["dots"]}"/></pattern>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{c["bg"]}"/><stop offset=".45" stop-color="{c["bg"]}" stop-opacity=".85"/><stop offset="1" stop-color="{c["bg"]}" stop-opacity="0"/></linearGradient>
</defs>
<g clip-path="url(#clip)">
<rect width="1200" height="340" fill="{c["bg"]}"/>
<rect class="grid" x="0" y="0" width="1280" height="420" fill="url(#dots)"/>
<rect width="760" height="340" fill="url(#fade)"/>
<rect class="pill" x="56" y="34" width="344" height="38" rx="19"/>
<circle cx="72" cy="54" r="4.5" fill="#19c37d"/><circle class="ring" cx="72" cy="54" r="4.5"/>
<text x="88" y="59.5" class="meta" style="fill:{c["ink"]}">Open to remote and on-site roles</text>
<text x="54" y="146" class="name">Muhammad Moiz Sajjad</text>
<text x="56" y="200" class="pre">I build</text>
<g transform="translate(160 200)">{lines}</g>
<text x="56" y="292" class="meta">AI engineer at Aridian Technologies · Rawalpindi, Pakistan</text>
{"".join(wires)}{"".join(packets)}{"".join(boxes)}
</g>
</svg>'''


# ---------------------------------------------------------------- link buttons
ICONS = {
    "Portfolio": '<circle cx="0" cy="0" r="8" fill="none" stroke="{s}" stroke-width="1.6"/><ellipse cx="0" cy="0" rx="3.6" ry="8" fill="none" stroke="{s}" stroke-width="1.4"/><path d="M-8 0H8" stroke="{s}" stroke-width="1.4"/>',
    "LinkedIn": '<rect x="-8" y="-8" width="16" height="16" rx="3.5" fill="{s}"/><text x="0" y="4.6" text-anchor="middle" font-size="11" font-weight="700" fill="{b}" font-family="Arial,sans-serif">in</text>',
    "Email": '<rect x="-8.5" y="-6" width="17" height="12" rx="2" fill="none" stroke="{s}" stroke-width="1.6"/><path d="M-8 -5L0 1L8 -5" fill="none" stroke="{s}" stroke-width="1.6"/>',
}


def button(t, label, primary=False):
    c = THEMES[t]
    w = int(tw(label, 15, 600) + 70)
    bg, fg = (c["pink"], "#111316" if t == "dark" else "#ffffff") if primary else (c["card"], c["ink"])
    icon = ICONS[label].format(s=fg, b=bg)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 46" width="{w}" height="46" role="img" aria-label="{label}">
<style>.t{{font:600 15px {FONT};fill:{fg}}}.sh{{animation:sh 4s ease-in-out infinite}}@keyframes sh{{0%,70%{{transform:translateX(-80px)}}100%{{transform:translateX({w+80}px)}}}}@media (prefers-reduced-motion:reduce){{.sh{{display:none}}}}</style>
<defs><clipPath id="c"><rect x="1" y="1" width="{w-2}" height="44" rx="22"/></clipPath><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{.28 if primary else .5}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<rect x="1" y="1" width="{w-2}" height="44" rx="22" fill="{bg}" stroke="{c["pink"] if primary else c["line"]}" stroke-width="1.2"/>
<g clip-path="url(#c)"><rect class="sh" x="0" y="0" width="60" height="46" fill="url(#g)"/></g>
<g transform="translate(28 23)">{icon}</g>
<text x="48" y="28.5" class="t">{label}</text>
</svg>'''


# ---------------------------------------------------------------- project cards
PROJECTS = [
    dict(slug="support", title="AI support platform", tag="Client production · AI customer support",
         desc=["AI agent answers first, hands the chat to a live", "agent, and turns hard issues into tickets."],
         metric="~58%", mlabel="fewer background requests",
         flow=["Customer", "AI agent", "Live agent", "Engineer"],
         chips=["LangChain", "Pinecone", "Flask", "SSE", "AWS"]),
    dict(slug="proposals", title="Proposal generator", tag="Client production · Document automation",
         desc=["A 19-field intake form becomes a branded,", "multi-page Google Docs proposal."],
         metric="500+", mlabel="proposals, each under 14 s",
         flow=["Form", "n8n", "Photo", "Google Doc"],
         chips=["n8n", "JavaScript", "Google APIs"]),
    dict(slug="forecasting", title="Forecasting system", tag="Client production · Machine learning",
         desc=["Built and deployed a forecasting model for", "a client's monitoring product."],
         metric="Live", mlabel="in client production",
         flow=["Data", "Model", "Forecast"],
         chips=["Python", "Deep learning"]),
    dict(slug="leads", title="Lead qualification assistant", tag="Client project · Team of 2",
         desc=["Built the AI pipeline that qualifies leads,", "and the dashboard where staff review them."],
         metric="2", mlabel="person team",
         flow=["Leads", "AI", "Review"],
         chips=["TypeScript", "AI agents"]),
    dict(slug="study", title="Study assistant", tag="Client project · In progress",
         desc=["Building AI agents that help students work", "through exam questions."],
         metric="Now", mlabel="in progress",
         flow=["Question", "Agents", "Answer"],
         chips=["Python", "AI agents"]),
    dict(slug="voice", title="Voice booking agent", tag="Client work · Voice AI",
         desc=["Phone calls stream to the OpenAI Realtime API,", "which books through calendar and CRM tools."],
         metric="~95%", mlabel="intent accuracy in testing",
         flow=["Call", "Twilio", "Realtime", "Calendar"],
         chips=["Twilio", "OpenAI", "FastAPI", "n8n"]),
]


def card(t, p, idx):
    c = THEMES[t]
    W, H = 600, 300
    chips, x = [], 28
    for ch in p["chips"]:
        w = tw(ch, 14) + 24
        chips.append(f'<rect x="{x:.0f}" y="250" width="{w:.0f}" height="30" rx="15" fill="{c["chip"]}"/>'
                     f'<text x="{x + w/2:.0f}" y="270" text-anchor="middle" class="chip">{escape(ch)}</text>')
        x += w + 7
    # flow strip
    fx0, fx1, fy = 28, 350, 214
    step = (fx1 - fx0) / (len(p["flow"]) - 1)
    pts = [fx0 + i * step for i in range(len(p["flow"]))]
    flow = [f'<path id="f{idx}" d="M{fx0} {fy}H{fx1}" class="track"/>']
    for i, (px, lab) in enumerate(zip(pts, p["flow"])):
        anchor = "start" if i == 0 else ("end" if i == len(pts) - 1 else "middle")
        flow.append(f'<circle cx="{px:.0f}" cy="{fy}" r="6" class="node" style="animation-delay:{i*0.9}s"/>'
                    f'<text x="{px:.0f}" y="{fy - 14}" text-anchor="{anchor}" class="fl">{escape(lab)}</text>')
    flow.append(f'<circle r="4" fill="{c["pink"]}"><animateMotion dur="3.6s" repeatCount="indefinite" '
                f'calcMode="spline" keyTimes="0;1" keyPoints="0;1" keySplines=".4 0 .6 1"><mpath href="#f{idx}"/></animateMotion></circle>')
    desc = "".join(f'<text x="28" y="{116 + i*25}" class="d">{escape(l)}</text>' for i, l in enumerate(p["desc"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(p["title"])}: {escape(p["metric"])} {escape(p["mlabel"])}">
<style>
text{{font-family:{FONT}}}
.tag{{font-size:15px;fill:{c["soft"]}}}
.h{{font-size:28px;font-weight:600;fill:{c["ink"]}}}
.d{{font-size:17.5px;fill:{c["soft"]}}}
.m{{font-size:46px;font-weight:700;fill:{c["pink"]};letter-spacing:-1px}}
.ml{{font-size:14px;fill:{c["soft"]}}}
.chip{{font-size:14px;fill:{c["ink"]}}}
.fl{{font-size:13.5px;fill:{c["faint"]}}}
.track{{stroke:{c["line"]};stroke-width:2;fill:none;stroke-dasharray:3 5}}
.node{{fill:{c["card"]};stroke:{c["wire"]};stroke-width:2;animation:nd 3.6s ease-in-out infinite}}
@keyframes nd{{0%,100%{{stroke:{c["wire"]}}}15%{{stroke:{c["pink"]};fill:{c["pink"]}}}30%{{stroke:{c["wire"]};fill:{c["card"]}}}}}
.in{{animation:in .9s cubic-bezier(.2,.7,.2,1) both}}
@keyframes in{{from{{opacity:0;transform:translateY(12px)}}}}
.bar{{transform-origin:28px 0;animation:bar 1.1s .2s cubic-bezier(.2,.7,.2,1) both}}
@keyframes bar{{from{{transform:scaleX(0)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="{c["card"] if t == "dark" else "#fffdf8"}" stroke="{c["line"]}" stroke-width="1.2"/>
<rect class="bar" x="28" y="0" width="64" height="3" rx="1.5" fill="{c["pink"]}"/>
<text x="28" y="42" class="tag">{escape(p["tag"])}</text>
<text x="28" y="80" class="h">{escape(p["title"])}</text>
{desc}
{"".join(flow)}
<g class="in" style="animation-delay:.3s"><text x="{W-28}" y="222" text-anchor="end" class="m">{escape(p["metric"])}</text>
<text x="{W-28}" y="244" text-anchor="end" class="ml">{escape(p["mlabel"])}</text></g>
{"".join(chips)}
</svg>'''


# ---------------------------------------------------------------- stack marquee
STACK = [
    ["Python", "TypeScript", "LangChain", "OpenAI", "Claude", "Gemini", "n8n", "RAG", "AI agents", "Pinecone", "PyTorch", "FastAPI"],
    ["Flask", "Next.js", "React", "Tailwind CSS", "PostgreSQL", "Supabase", "Redis", "Docker", "AWS", "Twilio", "WebSockets", "SSE"],
]


def stack(t):
    c = THEMES[t]
    W, H = 1200, 150
    rows = []
    for r, items in enumerate(STACK):
        x, chips = 0, []
        for it in items:
            w = tw(it, 18, 500) + 38
            chips.append(f'<rect x="{x:.0f}" y="0" width="{w:.0f}" height="48" rx="24" class="c{r}"/>'
                         f'<text x="{x + w/2:.0f}" y="30.5" text-anchor="middle" class="t{r}">{escape(it)}</text>')
            x += w + 12
        seg = x
        body = "".join(chips)
        rows.append(f'<g transform="translate(0 {16 + r*62})"><g class="m{r}">{body}<g transform="translate({seg:.0f} 0)">{body}</g></g></g>')
        rows.append(f'<style>.m{r}{{animation:mv{r} {seg/38:.1f}s linear infinite{" reverse" if r else ""}}}@keyframes mv{r}{{to{{transform:translateX(-{seg:.0f}px)}}}}</style>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Tools: {escape(", ".join(STACK[0] + STACK[1]))}">
<style>
text{{font-family:{FONT};font-size:18px;font-weight:500}}
.c0{{fill:{c["card"] if t == "dark" else "#ffffff"};stroke:{c["line"]}}}.t0{{fill:{c["ink"]}}}
.c1{{fill:{c["chip"]};stroke:{c["line"]}}}.t1{{fill:{c["soft"]}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs><linearGradient id="e" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="k"><rect width="{W}" height="{H}" fill="url(#e)"/></mask></defs>
<g mask="url(#k)">{"".join(rows)}</g>
</svg>'''


# ---------------------------------------------------------------- "now" panel
NOW = [
    ("Building now", ["AI agents and automation", "for client products"]),
    ("Recently shipped", ["Live human handoff and", "ticketing for an AI support desk"]),
    ("Looking for", ["AI and forward deployed", "engineer roles, remote or on-site"]),
]


def now_panel(t):
    c = THEMES[t]
    W, H = 1200, 184
    cols = []
    for i, (head, lines) in enumerate(NOW):
        x = 28 + i * 392
        body = "".join(f'<text x="{x}" y="{108 + j*28}" class="b">{escape(l)}</text>' for j, l in enumerate(lines))
        dot = (f'<circle cx="{x + 5}" cy="59" r="5" fill="{c["pink"]}"/><circle class="ring" cx="{x + 5}" cy="59" r="5" '
               f'style="transform-origin:{x + 5}px 59px"/>') if i == 0 else f'<circle cx="{x + 5}" cy="59" r="5" fill="none" stroke="{c["wire"]}" stroke-width="2"/>'
        sep = f'<path d="M{x - 22} 36V150" stroke="{c["line"]}"/>' if i else ""
        cols.append(f'<g class="in" style="animation-delay:{i*0.15}s">{sep}{dot}<text x="{x + 20}" y="64" class="h">{head}</text>{body}</g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Building now: AI agents and automation for client products. Recently shipped: live human handoff for an AI support desk. Looking for: AI engineer and forward deployed roles.">
<style>
text{{font-family:{FONT}}}
.h{{font-size:17px;font-weight:600;fill:{c["soft"]};letter-spacing:.2px}}
.b{{font-size:20px;fill:{c["ink"]}}}
.ring{{fill:none;stroke:{c["pink"]};stroke-width:2;animation:ring 2.2s ease-out infinite}}
@keyframes ring{{0%{{transform:scale(.8);opacity:1}}100%{{transform:scale(2.6);opacity:0}}}}
.in{{animation:in .8s cubic-bezier(.2,.7,.2,1) both}}@keyframes in{{from{{opacity:0;transform:translateY(10px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="{c["card"] if t == "dark" else "#fffdf8"}" stroke="{c["line"]}" stroke-width="1.2"/>
{"".join(cols)}
</svg>'''


if __name__ == "__main__":
    for t in THEMES:
        save(f"banner-{t}.svg", banner(t))
        save(f"btn-portfolio-{t}.svg", button(t, "Portfolio", primary=True))
        save(f"btn-linkedin-{t}.svg", button(t, "LinkedIn"))
        save(f"btn-email-{t}.svg", button(t, "Email"))
        for i, p in enumerate(PROJECTS):
            save(f"card-{p['slug']}-{t}.svg", card(t, p, i))
        save(f"stack-{t}.svg", stack(t))
        save(f"now-{t}.svg", now_panel(t))
    print("wrote", len(list(OUT.glob("*.svg"))), "svgs to", OUT)

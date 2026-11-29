#!/usr/bin/env python3
"""Build the profile README's SVG assets in light and dark variants.

Run from the repository root:  python3 scripts/build_assets.py
Standard library only. Edit the content below, re-run, commit the output.
"""
import base64
import json
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
# Brand logos vendored from Simple Icons (CC0); see scripts/icons.json.
ICONS = json.loads((Path(__file__).resolve().parent / "icons.json").read_text(encoding="utf-8"))["icons"]
# Outline symbols for items that have no logo (24 x 24, stroked).
GLYPHS = {
    "shield": "M12 3l7 3v5c0 4.5-3 8.5-7 10-4-1.5-7-5.5-7-10V6z M9 12l2 2 4-4",
    "card": "M3 6.5h18v11H3z M3 10.5h18 M6.5 14.5h4",
    "check": "M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18z M8 12.5l2.7 2.7L16.5 9.5",
    "gear": "M12 9a3 3 0 1 0 0 6a3 3 0 1 0 0-6z M12 2.5v3 M12 18.5v3 M2.5 12h3 M18.5 12h3 M5.3 5.3l2.1 2.1 M16.6 16.6l2.1 2.1 M5.3 18.7l2.1-2.1 M16.6 7.4l2.1-2.1",
    "mail": "M3 5.5h18v13H3z M3.5 6l8.5 7 8.5-7",
    "globe": "M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18z M3 12h18 M12 3c-3 3-3 15 0 18 M12 3c3 3 3 15 0 18",
    "phone": "M6.5 3h4l1.5 4.5-2.5 1.5a11 11 0 0 0 5.5 5.5l1.5-2.5L21 13.5v4a2 2 0 0 1-2 2A16.5 16.5 0 0 1 4.5 5a2 2 0 0 1 2-2z",
}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
BRAND = "#005da6"  # Lebanese Blue, shared with the portfolio

# Each theme is chosen for its page: GitHub's dark (#0d1117) and light (#ffffff) backgrounds.
THEMES = {
    "dark": dict(
        page="#0d1117", panel="#111927", inset="#0c131e", stroke="#223047", grid="#18233a", text="#eef3fa",
        muted="#97a6ba", faint="#617089", accent="#6cb2f0", accent2="#ff5a6a", ok="#3fb950", warn="#e0a93e",
        blue="#6cb2f0", red="#ff5a6a", green="#3fb950", amber="#e0a93e", violet="#a78bfa", teal="#2dd4bf", cyan="#38bdf8",
        kw="#ff7b93", str="#86dcb0", key="#9cc8f5", code="#c9d4e3",
    ),
    "light": dict(
        page="#ffffff", panel="#ffffff", inset="#f5f8fc", stroke="#d9e1eb", grid="#e9eef5", text="#0b1220",
        muted="#566273", faint="#8a95a6", accent="#005da6", accent2="#d7263d", ok="#15803d", warn="#a16207",
        blue="#005da6", red="#d7263d", green="#15803d", amber="#a16207", violet="#7c3aed", teal="#0f766e", cyan="#0369a1",
        kw="#c0283f", str="#0f7a4f", key="#005da6", code="#334155",
    ),
}

# --- content -----------------------------------------------------------------

NAME = "Alex Murimi Kamau"
ROLE = "Full-stack engineer and technical owner of production platforms"
SUMMARY = (
    "I design, build and run the platforms businesses depend on, from the first "
    "requirements conversation to the Linux server and every release after it."
)
# The header's right-hand column: (label, value)
FACTS = [
    ("Based in", "Nairobi, Kenya · UTC+3"),
    ("Currently", "Technical owner of four client platforms"),
    ("Building", "BusinessOS · maintaining MuhOS"),
    ("Open to", "Remote full-stack and backend roles"),
]
# How I work: (title, explanation, colour)
PRINCIPLES = [
    ("Requirements first", "Architecture follows the problem. A content site and a multi-tenant ledger don't want the same design.", "blue"),
    ("Modular monolith first", "Services get extracted only when a domain proves it must scale or release on its own.", "blue"),
    ("Scale in measured steps", "Edge and Redis caching, indexes for real queries, queued slow work, stateless app servers. Scale out where load tests point.", "blue"),
    ("Every change through CI/CD", "Lint, static analysis, dependency audits, unit, E2E and load tests gate each deploy. Releases are scripted and repeatable.", "blue"),
    ("Contain failure", "A slow PDF render or a dead webhook must never fail an unrelated checkout. Retries, backoff and an outbox.", "blue"),
    ("Money paths are idempotent", "Payments are confirmed only by signed provider callbacks, and recording one is always safe to retry.", "red"),
    ("Security is architecture", "Access control, MFA, row-level security and audit trails are designed into the first schema.", "red"),
    ("Measure, then optimise", "Find the real bottleneck with production-sized data, then fix that one thing. Query budgets fail the build.", "blue"),
    ("Built to be operated", "Health checks, correlated logs, verified backups and tested restores ship with the feature.", "blue"),
]
# The stack, by layer: (layer, tools, colour)
STACK = [
    ("FRONTEND", [("React", "react"), ("Next.js", "nextdotjs"), ("TypeScript", "typescript"), ("Tailwind CSS", "tailwindcss"), ("Livewire", "livewire"), ("Alpine.js", "alpinedotjs")], "blue"),
    ("BACKEND", [("Laravel", "laravel"), ("PHP", "php"), ("Node.js", "nodedotjs"), ("Python", "python"), ("Django", "django"), ("FastAPI", "fastapi"), ("Flask", "flask")], "blue"),
    ("DATA", [("PostgreSQL", "postgresql"), ("MySQL", "mysql"), ("MongoDB", "mongodb"), ("Redis", "redis"), ("SQLite", "sqlite"), ("Algolia", "algolia")], "blue"),
    ("INFRASTRUCTURE", [("Linux", "linux"), ("Docker", "docker"), ("nginx", "nginx"), ("Cloudflare", "cloudflare"), ("Vercel", "vercel"), ("GitHub Actions", "githubactions")], "blue"),
    ("SECURITY", [("JWT", "jsonwebtokens"), ("RBAC", "shield"), ("TOTP MFA", "shield"), ("Row-level security", "shield"), ("Audit trails", "shield")], "red"),
    ("PAYMENTS & TESTING", [("Paystack", "card"), ("M-Pesa", "card"), ("PHPUnit", "check"), ("Playwright", "check"), ("k6", "k6")], "blue"),
    ("SYSTEMS", [("Qt 6 / QML", "qt"), ("Hyprland", "hyprland"), ("Fedora RPM", "fedora"), ("systemd", "gear")], "blue"),
]
# Project cards, two per row. (slug, status colour, status, title, description, stack)
GROUPS = {
    "business": [
        ("euroafrique", "green", "In production", "EuroAfrique Corporate Skills",
         "Corporate training platform: applications, M-Pesa and card payments confirmed by signed callbacks, automated enrolment documents, and releases through staging.",
         "Laravel · MySQL · Redis · M-Pesa"),
        ("afriasia", "green", "In production", "AfriAsia Career Development Center",
         "Executive-training platform: 17,000+ courses in 16 cities, booking by city and date, Paystack in USD and KES, and releases built in CI through a staging site.",
         "Laravel · Livewire · MySQL · GitHub Actions"),
        ("chania", "green", "In production", "Chania Publishers LMS",
         "Learning management system for an educational publisher. Access only on verified payment, video streamed through an access-checked endpoint.",
         "PHP · MySQL · JavaScript · Linux"),
        ("chania-finance", "green", "In production", "Chania Finance Consultancy",
         "Finance-training platform built for catalogue scale: full-text search, calendar booking by venue, organisation invoicing, and queued jobs on shared hosting.",
         "Laravel · Livewire · MySQL · DomPDF"),
    ],
    "products": [
        ("businessos", "amber", "In development", "BusinessOS",
         "Multi-tenant operating system for SMEs: ledger, payroll, an offline point of sale with M-Pesa and more on one data model. Load-tested at 10,000 tenants.",
         "Laravel · Next.js · PostgreSQL · Docker"),
        ("utdrs", "green", "Live", "UTDRS",
         "Threat detection and response: six detectors, cases and playbooks, Microsoft 365 connectors, SSO and SCIM. Top 5, Mozilla Responsible Computing Challenge.",
         "Python · FastAPI · React · Redis Streams"),
        ("secure-file-sharing", "amber", "In development", "Secure File Sharing",
         "Encrypted file sharing for teams: resumable uploads sealed chunk by chunk with AES-256-GCM, quarantined until ClamAV clears them.",
         "Node.js · MongoDB · S3 · ClamAV"),
        ("muhos", "green", "Released · open source", "MuhOS",
         "macOS-style desktop for Fedora on Hyprland, shipped as RPMs with a GDM session, a one-command installer and updates. Idle shell CPU cut ~9× in a VM.",
         "QML · Qt 6 · Quickshell · systemd"),
    ],
}

# The eyebrow above each card's title.
CATEGORY = {
    "euroafrique": "Client platform", "afriasia": "Client platform", "chania": "Client platform",
    "chania-finance": "Client platform", "businessos": "Product", "utdrs": "Security product",
    "secure-file-sharing": "Product", "muhos": "Open source",
}

# Screenshots for the cards (scripts/shots, cropped from the live sites), embedded in the SVGs.
SHOTS = {
    "euroafrique": "euroafriquecorporateskills.com",
    "afriasia": "www.afriasiacareercenter.com",
    "chania": "chaniapublishers.com",
    "chania-finance": "chaniafinanceconsultancy.com",
    "utdrs": "utdrs-capstone-project.vercel.app",
    "muhos": "MuhOS on Fedora",
}
# For projects with nothing public to screenshot: what the system does, as four steps.
FLOWS = {
    "businessos": ["Tenant\nrequest", "Row-level\nsecurity", "Idempotent\nwrite", "Outbox +\nwebhooks"],
    "secure-file-sharing": ["Chunked\nupload", "AES-256-GCM\nat rest", "ClamAV\nquarantine", "Verified\ndownload"],
}

# (when, role, where, kind) — newest first; kind is "now", "past" or "study"
JOURNEY = [
    ("Aug 2025 → now", "Full-Stack Developer & Technical Owner",
     "EuroAfrique · Chania Publishers · AfriAsia Career Development Center · Chania Finance Consultancy", "now"),
    ("May – Aug 2025", "Freelance Web Development Tutor", "Self-employed", "past"),
    ("Aug 2024 – Feb 2025", "Network Technician", "Gicatech Enterprise Solutions", "past"),
    ("May – Aug 2024", "Software Development Intern", "Secunets Technologies", "past"),
    ("2021 – 2025", "BSc Computer Science, Second Class Honours (Upper)", "Kisii University", "study"),
]


# --- helpers -----------------------------------------------------------------


def svg(width, height, label, style, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{escape(label)}">\n'
        f"<style>{style}\n"
        "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
        f"</style>\n{body}\n</svg>\n"
    )


def base_style(t):
    return (
        f".s{{font-family:{SANS}}}.m{{font-family:{MONO}}}"
        f".t{{fill:{t['text']}}}.mu{{fill:{t['muted']}}}.fa{{fill:{t['faint']}}}.ac{{fill:{t['accent']}}}"
    )


def panel(t, x, y, w, h, rx=12):
    return f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="{t["panel"]}" stroke="{t["stroke"]}"/>'


# --- header ------------------------------------------------------------------


def hero(t):
    """Name, role and a sentence on the left; a few plain facts on the right. No background,
    so it sits on the page like the rest of the README."""
    w, h = 1200, 236
    summary = "".join(
        f'<text class="s mu" x="0" y="{150 + k * 26}" font-size="17.5">{escape(line)}</text>'
        for k, line in enumerate(textwrap.wrap(SUMMARY, 76))
    )
    fx = 820
    facts = "".join(
        f'<text class="s fa" x="{fx + 32}" y="{36 + k * 46}" font-size="13">{escape(label)}</text>'
        f'<text class="s t" x="{fx + 32}" y="{56 + k * 46}" font-size="15.5">{escape(value)}</text>'
        for k, (label, value) in enumerate(FACTS)
    )
    body = f"""<text class="s t" x="-2" y="62" font-size="50" font-weight="650" letter-spacing="-1.2">{escape(NAME)}</text>
<text class="s" x="0" y="102" font-size="20" fill="{t['accent']}" font-weight="500">{escape(ROLE)}</text>
{summary}
<line x1="{fx}" x2="{fx}" y1="18" y2="{18 + len(FACTS) * 46 - 8}" stroke="{t['stroke']}"/>
{facts}
<line x1="0" x2="{w}" y1="{h - 1}" y2="{h - 1}" stroke="{t['stroke']}"/>"""
    label = f"{NAME}. {ROLE}. {SUMMARY} " + " ".join(f"{a}: {b}." for a, b in FACTS)
    return svg(w, h, label, base_style(t), body)


# --- project cards -----------------------------------------------------------


def card(t, slug, colour, status, title, description, stack):
    """A project card: the product (a screenshot, or its flow when there is nothing public
    to show), the title, one status line, a short description and the stack."""
    w, h = 600, 488
    vx, vy, vw, vh = 16, 16, w - 32, 252
    shot = SHOTS.get(slug)
    if shot:
        data = base64.b64encode((OUT.parent / "scripts" / "shots" / f"{slug}.webp").read_bytes()).decode()
        visual = (
            f'<clipPath id="v-{slug}"><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="8"/></clipPath>'
            f'<g clip-path="url(#v-{slug})"><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="{t["inset"]}"/>'
            f'<image x="{vx}" y="{vy}" width="{vw}" height="{vh}" preserveAspectRatio="xMidYMin slice" href="data:image/webp;base64,{data}"/></g>'
            f'<rect x="{vx + 0.5}" y="{vy + 0.5}" width="{vw - 1}" height="{vh - 1}" rx="8" fill="none" stroke="{t["stroke"]}"/>'
        )
    else:
        steps = FLOWS[slug]
        nw, gap = 118, 18
        x0 = vx + (vw - (len(steps) * nw + (len(steps) - 1) * gap)) / 2
        y0, nh = vy + vh / 2 - 46, 72
        nodes = ""
        for k, step in enumerate(steps):
            x = x0 + k * (nw + gap)
            nodes += f'<rect x="{x:.1f}" y="{y0}" width="{nw}" height="{nh}" rx="8" fill="{t["panel"]}" stroke="{t["stroke"]}"/>'
            for m_, part in enumerate(step.split("\n")):
                nodes += f'<text class="s t" x="{x + nw / 2:.1f}" y="{y0 + 32 + m_ * 18}" font-size="14" text-anchor="middle">{escape(part)}</text>'
            if k < len(steps) - 1:
                ax = x + nw + 3
                nodes += f'<path d="M{ax:.1f},{y0 + nh / 2} h{gap - 6} m-4,-4 l4,4 l-4,4" fill="none" stroke="{t["faint"]}" stroke-width="1.3"/>'
        visual = (
            f'<rect x="{vx + 0.5}" y="{vy + 0.5}" width="{vw - 1}" height="{vh - 1}" rx="8" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
            + nodes
            + f'<text class="s fa" x="{vx + vw / 2}" y="{vy + vh - 30}" font-size="13" text-anchor="middle">Private repository: how a request moves through it</text>'
        )
    top = vy + vh
    lines = "".join(
        f'<text class="s mu" x="24" y="{top + 100 + k * 22}" font-size="15">{escape(line)}</text>'
        for k, line in enumerate(textwrap.wrap(description, 68)[:3])
    )
    body = f"""{panel(t, 0, 0, w, h)}
{visual}
<text class="s t" x="24" y="{top + 42}" font-size="21" font-weight="600" letter-spacing="-.2">{escape(title)}</text>
<circle cx="29" cy="{top + 63}" r="4" fill="{t[colour]}"/>
<text class="s mu" x="40" y="{top + 68}" font-size="14">{escape(status)}  ·  {escape(CATEGORY[slug])}</text>
{lines}
<line x1="24" x2="{w - 24}" y1="{h - 50}" y2="{h - 50}" stroke="{t['stroke']}"/>
<text class="s fa" x="24" y="{h - 22}" font-size="14">{escape(stack)}</text>"""
    return svg(w, h, f"{title} ({status}, {CATEGORY[slug]}). {description} Built with {stack}.", base_style(t), body)


# --- how I work, the stack and experience --------------------------------------


def principles(t):
    """Three columns of short rules, each under a thin line. No boxes."""
    w, cols, gap = 1200, 3, 40
    cw = (w - gap * (cols - 1)) / cols
    rowh = 150
    rows = (len(PRINCIPLES) + cols - 1) // cols
    h = rows * rowh - 24
    body = ""
    for i, (title, text, _) in enumerate(PRINCIPLES):
        x, y = (i % cols) * (cw + gap), (i // cols) * rowh
        lines = "".join(
            f'<text class="s mu" x="{x:.1f}" y="{y + 64 + j * 22}" font-size="15">{escape(line)}</text>'
            for j, line in enumerate(textwrap.wrap(text, 47)[:3])
        )
        body += (
            f'<line x1="{x:.1f}" x2="{x + cw:.1f}" y1="{y + 0.5}" y2="{y + 0.5}" stroke="{t["stroke"]}"/>'
            f'<text class="s t" x="{x:.1f}" y="{y + 34}" font-size="17" font-weight="600">{escape(title)}</text>'
            + lines
        )
    label = "How I work. " + " ".join(f"{a}: {b}" for a, b, _ in PRINCIPLES)
    return svg(w, h, label, base_style(t), body)


def luminance(hex_colour):
    def channel(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hex_colour.lstrip("#")[k:k + 2], 16) for k in (0, 2, 4))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def logo_colour(t, hex_colour):
    """Brand colour, unless it would vanish against the page (then the text colour)."""
    a, b = luminance(hex_colour), luminance(t["page"])
    contrast = (max(a, b) + 0.05) / (min(a, b) + 0.05)
    return f"#{hex_colour}" if contrast >= 2.2 else t["text"]


def stack(t):
    """One row per layer: the layer's name, then each tool with its logo. No chips."""
    w, row = 1200, 52
    h = len(STACK) * row
    body = ""
    for i, (layer, tools, _) in enumerate(STACK):
        y = i * row
        if i:
            body += f'<line x1="0" x2="{w}" y1="{y + 0.5}" y2="{y + 0.5}" stroke="{t["stroke"]}"/>'
        body += f'<text class="s mu" x="0" y="{y + 32}" font-size="14.5">{escape(layer.capitalize())}</text>'
        cx = 210
        for name, icon in tools:
            iy = y + 17
            if icon in ICONS:
                mark = f'<g transform="translate({cx:.1f},{iy}) scale(.75)"><path d="{ICONS[icon]["path"]}" fill="{logo_colour(t, ICONS[icon]["hex"])}"/></g>'
            else:
                mark = (
                    f'<g transform="translate({cx:.1f},{iy}) scale(.75)" fill="none" stroke="{t["faint"]}" '
                    f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{GLYPHS[icon]}"/></g>'
                )
            body += mark + f'<text class="s t" x="{cx + 26:.1f}" y="{y + 32}" font-size="15">{escape(name)}</text>'
            cx += 26 + len(name) * 7.6 + 34
    label = "Stack by layer. " + " ".join(f"{a.capitalize()}: {', '.join(n for n, _ in b)}." for a, b, _ in STACK)
    return svg(w, h, label, base_style(t), body)


def journey(t):
    """Dates on the left, role and organisation on the right, a thin line between entries."""
    w, row = 1200, 74
    h = len(JOURNEY) * row
    body = ""
    for i, (when, role, where, kind) in enumerate(JOURNEY):
        y = i * row
        if i:
            body += f'<line x1="0" x2="{w}" y1="{y + 0.5}" y2="{y + 0.5}" stroke="{t["stroke"]}"/>'
        body += (
            f'<text class="s {"t" if kind == "now" else "mu"}" x="0" y="{y + 32}" font-size="14.5">{escape(when.replace("now", "present"))}</text>'
            f'<text class="s t" x="210" y="{y + 32}" font-size="16.5" font-weight="600">{escape(role)}</text>'
            f'<text class="s mu" x="210" y="{y + 56}" font-size="14.5">{escape(where)}</text>'
        )
    label = "Experience. " + " ".join(f"{when}: {role}, {where}." for when, role, where, _ in JOURNEY)
    return svg(w, h, label, base_style(t), body)


# --- architecture ------------------------------------------------------------

# (x, y, width, height, title, subtitle lines)
BOXES = {
    "client": (24, 56, 160, 92, "Client", "browser · mobile"),
    "edge": (232, 56, 190, 92, "Cloudflare", "edge caching"),
    "nginx": (470, 56, 170, 92, "nginx", "reverse proxy · TLS"),
    "app": (688, 56, 230, 92, "Application", "React · Next.js · Node.js\nLaravel · Django · FastAPI"),
    "pg": (966, 56, 210, 92, "Database", "PostgreSQL · MySQL\nMongoDB"),
    "pay": (232, 250, 190, 92, "Paystack · M-Pesa", "verified callbacks"),
    "redis": (688, 250, 230, 92, "Redis", "cache · sessions · queues"),
    "work": (966, 250, 210, 92, "Queue workers", "idempotent jobs"),
    "docs": (688, 432, 230, 92, "Documents", "PDF · DOCX, off-request"),
    "hooks": (966, 432, 210, 92, "Signed webhooks", "outbound · retried"),
}
# (path, has arrowhead)
LINKS = [
    ("M184,102 H232", True), ("M422,102 H470", True), ("M640,102 H688", True), ("M918,102 H966", True),
    ("M327,250 V148", True),
    ("M803,148 V250", True),
    ("M1071,148 V250", True),
    ("M918,296 H966", True),
    ("M1071,342 V432", True),
    ("M1010,342 V388 H803 V432", True),
]
# (path, duration s, head start s, colour key)
PACKETS = [
    ("M184,102 H966", 4.2, 0, "accent"), ("M184,102 H966", 4.2, 2.1, "accent"),
    ("M327,250 V148", 2.6, 0.6, "accent2"),
    ("M803,148 V250", 2.2, 1.0, "accent"),
    ("M1071,148 V250 M1071,342 V432", 3.4, 0.3, "accent2"),
    ("M918,296 H966", 1.8, 1.4, "accent"),
    ("M1010,342 V388 H803 V432", 3.0, 1.8, "accent2"),
]
BANDS = [
    ("Security", "JWT · TOTP 2FA · RBAC · row-level security · audit log"),
    ("Delivery", "CI gates: lint · audits · tests · Playwright · k6"),
    ("Operations", "health checks · correlated logs · tested restores"),
]


def architecture(t):
    w, h = 1200, 540
    style = base_style(t) + (
        "@keyframes flow{to{stroke-dashoffset:-20}}"
        f".l{{fill:none;stroke:{t['muted']};stroke-width:1.6;stroke-dasharray:4 6;animation:flow 1.2s linear infinite}}"
    )
    links = "".join(
        f'<path class="l" d="{d}"{" marker-end=\'url(#a)\'" if arrow else ""}/>' for d, arrow in LINKS
    ).replace("'", '"')
    packets = "".join(
        f'<circle r="4.5" fill="{t[c]}"><animateMotion dur="{dur}s" begin="-{delay}s" repeatCount="indefinite" path="{d}"/></circle>'
        for d, dur, delay, c in PACKETS
    )
    boxes = ""
    for x, y, bw, bh, title, sub in BOXES.values():
        lines = sub.split("\n")
        top = y + (42 if len(lines) == 1 else 33)
        boxes += (
            f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="12" fill="{t["panel"]}" stroke="{t["stroke"]}"/>'
            f'<text class="s t" x="{x + bw / 2}" y="{top}" font-size="18" font-weight="600" text-anchor="middle">{escape(title)}</text>'
        )
        for i, line in enumerate(lines):
            boxes += (
                f'<text class="s mu" x="{x + bw / 2}" y="{top + 24 + i * 20}" font-size="14.5" text-anchor="middle">{escape(line)}</text>'
            )
    bands = "".join(
        f'<text class="s t" x="48" y="{452 + i * 28}" font-size="15" font-weight="600">{escape(k)}</text>'
        f'<text class="s mu" x="150" y="{452 + i * 28}" font-size="14.5">{escape(v)}</text>'
        for i, (k, v) in enumerate(BANDS)
    )
    body = f"""<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1,1 L9,5 L1,9" fill="none" stroke="{t['muted']}" stroke-width="1.6"/></marker></defs>
<text class="m mu" x="24" y="34" font-size="12.5" letter-spacing="1.4">REQUEST PATH</text>
<text class="m mu" x="24" y="228" font-size="12.5" letter-spacing="1.4">BEHIND THE REQUEST</text>
<text class="m mu" x="1090" y="204" font-size="12.5">outbox</text>
{links}
{packets}
{boxes}
<rect x="24" y="388" width="616" height="136" rx="12" fill="none" stroke="{t['stroke']}" stroke-dasharray="3 5"/>
<text class="m mu" x="48" y="420" font-size="12.5" letter-spacing="1.4">ON EVERY LAYER</text>
{bands}"""
    label = (
        "How the platforms are put together: client, Cloudflare, nginx, the application (React, Next.js, Node.js, "
        "Laravel, Django, FastAPI) and the database on the request path; Redis, queue workers, documents, signed webhooks and payment "
        "callbacks behind it; security, delivery and operations on every layer."
    )
    return svg(w, h, label, style, body)



if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    count = 0
    for theme, tokens in THEMES.items():
        for name, build in (("hero", hero), ("architecture", architecture), ("principles", principles),
                            ("stack", stack), ("journey", journey)):
            (OUT / f"{name}-{theme}.svg").write_text(build(tokens), encoding="utf-8")
            count += 1
        for projects in GROUPS.values():
            for slug, *spec in projects:
                (OUT / f"card-{slug}-{theme}.svg").write_text(card(tokens, slug, *spec), encoding="utf-8")
                count += 1
    print(f"wrote {count} files to {OUT.relative_to(OUT.parent)}/")

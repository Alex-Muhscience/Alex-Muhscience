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
STATUS = "Open to remote roles · Nairobi, Kenya · UTC+3"
ROLE = "Full-stack engineer & technical owner"
SUMMARY = (
    "I design, build and run the platforms businesses depend on, from the first "
    "requirements conversation to the Linux server and every release after it."
)
FOCUS = ["Payments", "Multi-tenancy", "Security", "Linux & CI/CD"]
# The header's code window: one list of (kind, text) tokens per line.
CODE = [
    [("kw", "const "), ("t", "alex"), ("p", " = {")],
    [("p", "  "), ("key", "role"), ("p", ": "), ("str", '"Full-stack engineer"'), ("p", ",")],
    [("p", "  "), ("key", "owns"), ("p", ": "), ("str", '"platforms, end to end"'), ("p", ",")],
    [("p", "  "), ("key", "stack"), ("p", ": ["), ("str", '"Laravel"'), ("p", ", "), ("str", '"Next.js"'), ("p", ", "), ("str", '"Python"'), ("p", "],")],
    [("p", "  "), ("key", "ops"), ("p", ": ["), ("str", '"Linux"'), ("p", ", "), ("str", '"Docker"'), ("p", ", "), ("str", '"CI/CD"'), ("p", "],")],
    [("p", "  "), ("key", "values"), ("p", ": ["), ("str", '"reliability"'), ("p", ", "), ("str", '"security"'), ("p", "],")],
    [("p", "  "), ("key", "building"), ("p", ": "), ("str", '"BusinessOS"'), ("p", ",")],
    [("p", "};")],
]
# Section headers: (slug, title, subtitle)
SECTIONS = [
    ("activity", "GitHub activity", "Rebuilt twice a day from live GitHub data"),
    ("work", "Featured work", "Platforms I run for businesses, and my own products"),
    ("experience", "Experience", "Where I've built and run software"),
    ("stack", "Stack", "The tools I reach for, by layer"),
    ("principles", "How I work", "The rules my platforms are built on"),
]
# Link buttons: (slug, label, primary, icon). Primary is solid brand blue; the rest follow the theme.
BUTTONS = [
    ("portfolio", "Portfolio", True,
     '<circle cx="9" cy="9" r="7.2"/><ellipse cx="9" cy="9" rx="3.1" ry="7.2"/><path d="M1.8,9 H16.2"/>'),
    ("linkedin", "LinkedIn", False,
     '<rect x="1.5" y="1.5" width="15" height="15" rx="3"/><path d="M5.6,8 V13 M5.6,5.2 V5.3 M8.8,13 V8 M8.8,10.4 C8.8,7.4 12.6,7.4 12.6,10.4 V13"/>'),
    ("resume", "Résumé", False,
     '<path d="M4,1.5 H11 L14.5,5 V16.5 H4 Z M11,1.5 V5 H14.5 M6.5,9 H12 M6.5,12 H12"/>'),
    ("email", "Email", False,
     '<rect x="1.5" y="3.5" width="15" height="11" rx="2"/><path d="M2,4.5 L9,10 L16,4.5"/>'),
    ("whatsapp", "WhatsApp", False,
     '<path d="M3.4,13.6 A7.2,7.2 0 1 1 5.6,15.4 L1.9,16.3 Z"/><path d="M6.7,6.3 C6.7,9.2 8.9,11.4 11.7,11.4"/>'),
]
CONTACTS = [
    ("mail", "alex.kamau.2558@gmail.com"),
    ("globe", "portfolio-alex-m-kamau.vercel.app"),
    ("phone", "+254 746 254 055 · WhatsApp"),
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
CLOSING = (
    "Let's build something that lasts",
    "Open to full-stack and backend engineering roles, technical partnerships and product work where reliability matters.",
    "alex.kamau.2558@gmail.com",
)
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
        f".ok{{fill:{t['ok']}}}.warn{{fill:{t['warn']}}}"
    )


def text_width(s, size, mono=False):
    """A close-enough width for laying out pills and chips."""
    return len(s) * size * (0.61 if mono else 0.6)


def glyph(t, name, x, y, size=18, colour=None, width=1.8):
    return (
        f'<g transform="translate({x},{y}) scale({size / 24:.4f})" fill="none" stroke="{colour or t["muted"]}" '
        f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"><path d="{GLYPHS[name]}"/></g>'
    )


def backdrop(t, w, h, key, rx=20, glow=(0.82, -0.15)):
    """A panel with a fine grid that fades out, a soft brand-blue light and a faint scarlet one."""
    gx, gy = glow
    return f"""<defs>
<pattern id="grid-{key}" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28,0 H0 V28" fill="none" stroke="{t['grid']}"/></pattern>
<radialGradient id="fade-{key}" gradientUnits="userSpaceOnUse" cx="{w * gx}" cy="{h * 0.2}" r="{w * 0.6}"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
<mask id="mask-{key}"><rect width="{w}" height="{h}" fill="url(#fade-{key})"/></mask>
<radialGradient id="glow-{key}" gradientUnits="userSpaceOnUse" cx="{w * gx}" cy="{h * gy}" r="{w * 0.5}"><stop offset="0" stop-color="{t['accent']}" stop-opacity=".24"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
<radialGradient id="warm-{key}" gradientUnits="userSpaceOnUse" cx="0" cy="{h}" r="{w * 0.4}"><stop offset="0" stop-color="{t['accent2']}" stop-opacity=".12"/><stop offset="1" stop-color="{t['accent2']}" stop-opacity="0"/></radialGradient>
<linearGradient id="ink-{key}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
<clipPath id="clip-{key}"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
</defs>
<g clip-path="url(#clip-{key})">
<rect width="{w}" height="{h}" fill="{t['panel']}"/>
<rect width="{w}" height="{h}" fill="url(#grid-{key})" mask="url(#mask-{key})"/>
<rect width="{w}" height="{h}" fill="url(#glow-{key})"/>
<rect width="{w}" height="{h}" fill="url(#warm-{key})"/>
<rect width="{w}" height="3" fill="url(#ink-{key})"/>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="none" stroke="{t['stroke']}"/>"""


def pill(t, x, y, label, colour, size=13, pulse=False, anchor="start"):
    """A status pill: a tinted capsule, a dot in the status colour, the label in text ink."""
    w = text_width(label, size) + 38
    if anchor == "end":
        x -= w
    h = size + 15
    dot = f'<circle{" class=\'pulse\'" if pulse else ""} cx="{x + 15}" cy="{y + h / 2}" r="4" fill="{colour}"/>'.replace("'", '"')
    return (
        f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{colour}" fill-opacity=".1" stroke="{colour}" stroke-opacity=".45"/>'
        + dot
        + f'<text class="s t" x="{x + 27:.1f}" y="{y + h / 2 + size * 0.36:.1f}" font-size="{size}" font-weight="500">{escape(label)}</text>'
    )


PULSE = "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}}.pulse{animation:pulse 2.4s ease-in-out infinite}"


# --- header ------------------------------------------------------------------


def hero(t):
    w, h = 1200, 420
    style = base_style(t) + PULSE + (
        "@keyframes rise{from{opacity:0;transform:translateY(6px)}}"
        ".ln{animation:rise .5s ease-out both}"
        "@keyframes blink{50%{opacity:0}}.cur{animation:blink 1.1s steps(1) infinite}"
    )
    summary = "".join(
        f'<text class="s mu" x="60" y="{252 + k * 27}" font-size="18">{escape(line)}</text>'
        for k, line in enumerate(textwrap.wrap(SUMMARY, 62))
    )
    chips, cx = "", 60
    for label in FOCUS:
        cw = text_width(label, 14) + 28
        chips += (
            f'<rect x="{cx:.1f}" y="340" width="{cw:.1f}" height="32" rx="8" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
            f'<text class="s t" x="{cx + 14:.1f}" y="361" font-size="14" font-weight="500">{escape(label)}</text>'
        )
        cx += cw + 10

    # The code window on the right.
    wx, wy, ww, wh = 690, 56, 454, 312
    colours = {"kw": t["kw"], "str": t["str"], "key": t["key"], "p": t["code"], "t": t["text"]}
    code = ""
    for i, tokens in enumerate(CODE):
        spans = "".join(f'<tspan fill="{colours[k]}">{escape(v)}</tspan>' for k, v in tokens)
        y = wy + 78 + i * 28
        code += (
            f'<g class="ln" style="animation-delay:{0.15 + i * 0.09:.2f}s">'
            f'<text class="m fa" x="{wx + 22}" y="{y}" font-size="13" text-anchor="end" dx="12">{i + 1}</text>'
            f'<text class="m" x="{wx + 48}" y="{y}" font-size="14" xml:space="preserve">{spans}</text></g>'
        )
    last_y = wy + 78 + (len(CODE) - 1) * 28
    window = (
        f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="14" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
        f'<path d="M{wx},{wy + 38} H{wx + ww}" stroke="{t["stroke"]}"/>'
        + "".join(f'<circle cx="{wx + 22 + k * 16}" cy="{wy + 19}" r="5" fill="{c}"/>' for k, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
        + f'<text class="m mu" x="{wx + ww / 2}" y="{wy + 24}" font-size="12.5" text-anchor="middle">alex.ts</text>'
        + code
        + f'<rect class="cur" x="{wx + 48 + 2 * 8.55:.1f}" y="{last_y - 13}" width="8" height="17" fill="{t["accent"]}"/>'
    )
    body = f"""{backdrop(t, w, h, "hero")}
{pill(t, 60, 52, STATUS, t["ok"], pulse=True)}
<text class="s t" x="57" y="160" font-size="60" font-weight="750" letter-spacing="-1.8">{escape(NAME)}</text>
<text class="s" x="60" y="207" font-size="24" font-weight="600" fill="url(#ink-hero)">{escape(ROLE)}</text>
{summary}
{chips}
{window}"""
    return svg(w, h, f"{NAME}: {ROLE}. {SUMMARY} {STATUS}.", style, body)


# --- buttons, section headers and footer --------------------------------------


def button(t, label, primary, icon):
    w, h = round(text_width(label, 15)) + 64, 42
    fill, stroke, ink, mark = (BRAND, BRAND, "#ffffff", "#ffffff") if primary else (t["panel"], t["stroke"], t["text"], t["accent"])
    body = (
        f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
        f'<g transform="translate(18,12)" fill="none" stroke="{mark}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
        f'<text x="46" y="26.5" font-family="{SANS}" font-size="15" font-weight="600" fill="{ink}">{escape(label)}</text>'
    )
    return svg(w, h, label, "", body)


def section(t, number, title, subtitle):
    w, h = 1200, 92
    body = (
        f'<defs><linearGradient id="rule" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["accent"]}"/>'
        f'<stop offset=".35" stop-color="{t["stroke"]}"/><stop offset="1" stop-color="{t["stroke"]}" stop-opacity="0"/></linearGradient></defs>'
        f'<text class="m ac" x="2" y="30" font-size="13" font-weight="700" letter-spacing="2">{number:02d}</text>'
        f'<text class="m fa" x="30" y="30" font-size="13" letter-spacing="2">/ {escape(title.upper())}</text>'
        f'<text class="s t" x="0" y="70" font-size="32" font-weight="700" letter-spacing="-.8">{escape(title)}</text>'
        f'<text class="s mu" x="{w}" y="68" font-size="15.5" text-anchor="end">{escape(subtitle)}</text>'
        f'<rect x="0" y="{h - 2}" width="{w}" height="1.5" fill="url(#rule)"/>'
    )
    return svg(w, h, f"{title}. {subtitle}.", base_style(t), body)


def footer(t):
    w, h = 1200, 280
    title, pitch, _ = CLOSING
    lines = "".join(
        f'<text class="s mu" x="60" y="{168 + k * 26}" font-size="17.5">{escape(line)}</text>'
        for k, line in enumerate(textwrap.wrap(pitch, 62)[:2])
    )
    contacts = ""
    for k, (icon, value) in enumerate(CONTACTS):
        y = 92 + k * 52
        contacts += (
            f'<rect x="772" y="{y}" width="372" height="42" rx="10" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
            + glyph(t, icon, 788, y + 12, 18, t["accent"])
            + f'<text class="m t" x="818" y="{y + 26}" font-size="14">{escape(value)}</text>'
        )
    body = f"""{backdrop(t, w, h, "foot", glow=(0.15, -0.2))}
{pill(t, 60, 52, "Available for new work", t["ok"], pulse=True)}
<text class="s t" x="58" y="134" font-size="40" font-weight="750" letter-spacing="-1.2">{escape(title)}<tspan fill="{t['accent2']}">.</tspan></text>
{lines}
<text class="m mu" x="60" y="244" font-size="13.5" letter-spacing=".5">Click to email  →</text>
<text class="m fa" x="772" y="76" font-size="12.5" letter-spacing="2">GET IN TOUCH</text>
{contacts}"""
    return svg(w, h, f"{title}. {pitch} " + " · ".join(v for _, v in CONTACTS), base_style(t) + PULSE, body)


# --- project cards -----------------------------------------------------------


def card(t, slug, colour, status, title, description, stack):
    """A project card: the product itself (a screenshot in a browser frame, or its flow when there
    is nothing public to show), then category and status, the title, a description and the stack."""
    w, h = 600, 524
    vx, vy, vw, vh = 14, 14, w - 28, 270
    shot = SHOTS.get(slug)
    if shot:
        data = base64.b64encode((OUT.parent / "scripts" / "shots" / f"{slug}.webp").read_bytes()).decode()
        bar = 30
        visual = (
            f'<clipPath id="v-{slug}"><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="10"/></clipPath>'
            f'<g clip-path="url(#v-{slug})">'
            f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" fill="{t["inset"]}"/>'
            f'<rect x="{vx}" y="{vy}" width="{vw}" height="{bar}" fill="{t["inset"]}"/>'
            f'<image x="{vx}" y="{vy + bar}" width="{vw}" height="{vh - bar}" preserveAspectRatio="xMidYMin slice" href="data:image/webp;base64,{data}"/>'
            f'</g>'
            f'<rect x="{vx + 0.5}" y="{vy + 0.5}" width="{vw - 1}" height="{vh - 1}" rx="10" fill="none" stroke="{t["stroke"]}"/>'
            f'<line x1="{vx}" x2="{vx + vw}" y1="{vy + bar}" y2="{vy + bar}" stroke="{t["stroke"]}"/>'
            + "".join(f'<circle cx="{vx + 17 + k * 13}" cy="{vy + bar / 2}" r="4" fill="{t["stroke"]}"/>' for k in range(3))
            + f'<rect x="{vx + 70}" y="{vy + 7}" width="{vw - 140}" height="16" rx="8" fill="{t["panel"]}" stroke="{t["stroke"]}"/>'
            + f'<text class="m mu" x="{vx + vw / 2}" y="{vy + bar / 2 + 4}" font-size="11.5" text-anchor="middle">{escape(shot)}</text>'
        )
    else:
        steps = FLOWS[slug]
        nw, gap = 118, 18
        x0 = vx + (vw - (len(steps) * nw + (len(steps) - 1) * gap)) / 2
        y0, nh = vy + vh / 2 - 44, 76
        nodes = ""
        for k, step in enumerate(steps):
            x = x0 + k * (nw + gap)
            last = k == len(steps) - 1
            nodes += (
                f'<rect x="{x:.1f}" y="{y0}" width="{nw}" height="{nh}" rx="10" fill="{t["panel"]}" '
                f'stroke="{t["accent"] if last else t["stroke"]}" stroke-width="{1.6 if last else 1}"/>'
                f'<text class="m ac" x="{x + 12:.1f}" y="{y0 + 18}" font-size="10.5" letter-spacing="1">{k + 1:02d}</text>'
            )
            for m_, part in enumerate(step.split("\n")):
                nodes += f'<text class="s t" x="{x + nw / 2:.1f}" y="{y0 + 42 + m_ * 18}" font-size="14" font-weight="{600 if last else 500}" text-anchor="middle">{escape(part)}</text>'
            if not last:
                ax = x + nw + 3
                nodes += f'<path d="M{ax:.1f},{y0 + nh / 2} h{gap - 6} m-4,-4 l4,4 l-4,4" fill="none" stroke="{t["muted"]}" stroke-width="1.4"/>'
        visual = (
            f'<defs><pattern id="d-{slug}" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{t["stroke"]}"/></pattern></defs>'
            f'<rect x="{vx + 0.5}" y="{vy + 0.5}" width="{vw - 1}" height="{vh - 1}" rx="10" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
            f'<rect x="{vx + 1}" y="{vy + 1}" width="{vw - 2}" height="{vh - 2}" rx="10" fill="url(#d-{slug})"/>'
            + nodes
            + f'<text class="m mu" x="{vx + vw / 2}" y="{vy + vh - 24}" font-size="12" text-anchor="middle">private repository · how it works, step by step</text>'
        )
    eyebrow = (
        f'<text class="m ac" x="28" y="{vy + vh + 40}" font-size="12.5" font-weight="700" letter-spacing="1.6">{escape(CATEGORY[slug].upper())}</text>'
        + pill(t, w - 28, vy + vh + 22, status, t[colour], size=12.5, anchor="end")
    )
    lines = "".join(
        f'<text class="s mu" x="28" y="{vy + vh + 112 + k * 23}" font-size="15.5">{escape(line)}</text>'
        for k, line in enumerate(textwrap.wrap(description, 64)[:3])
    )
    chips, cx = "", 28
    for item in stack.split(" · "):
        cw = text_width(item, 12.5, mono=True) + 22
        chips += (
            f'<rect x="{cx:.1f}" y="{h - 52}" width="{cw:.1f}" height="28" rx="7" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
            f'<text class="m t" x="{cx + 11:.1f}" y="{h - 33.5}" font-size="12.5">{escape(item)}</text>'
        )
        cx += cw + 8
    body = f"""<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="{t['panel']}" stroke="{t['stroke']}" stroke-width="1.5"/>
{visual}
{eyebrow}
<text class="s t" x="28" y="{vy + vh + 78}" font-size="25" font-weight="700" letter-spacing="-.4">{escape(title)}</text>
<text class="s mu" x="{w - 28}" y="{vy + vh + 78}" font-size="22" text-anchor="end">↗</text>
{lines}
{chips}"""
    return svg(w, h, f"{title} ({CATEGORY[slug]}, {status}). {description} Built with {stack}.", base_style(t), body)


# --- how I work and the stack -------------------------------------------------


def principles(t):
    w, cols, tw, th, gap = 1200, 3, 389, 184, 16.5
    rows = (len(PRINCIPLES) + cols - 1) // cols
    h = round(rows * th + (rows - 1) * gap)
    body = ""
    for i, (title, text, colour) in enumerate(PRINCIPLES):
        x, y, c = (i % cols) * (tw + gap), (i // cols) * (th + gap), t[colour]
        lines = "".join(
            f'<text class="s mu" x="{x + 26:.1f}" y="{y + 108 + j * 22:.1f}" font-size="15">{escape(line)}</text>'
            for j, line in enumerate(textwrap.wrap(text, 44)[:3])
        )
        body += (
            f'<rect x="{x + 0.75:.1f}" y="{y + 0.75:.1f}" width="{tw - 1.5}" height="{th - 1.5}" rx="14" fill="{t["panel"]}" stroke="{t["stroke"]}" stroke-width="1.5"/>'
            f'<rect x="{x + 26:.1f}" y="{y + 24:.1f}" width="38" height="26" rx="7" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".45"/>'
            f'<text class="m" x="{x + 45:.1f}" y="{y + 42:.1f}" font-size="12.5" font-weight="700" text-anchor="middle" fill="{c}">{i + 1:02d}</text>'
            f'<text class="s t" x="{x + 26:.1f}" y="{y + 80:.1f}" font-size="19" font-weight="700" letter-spacing="-.3">{escape(title)}</text>'
            + lines
        )
    label = "How I work. " + " ".join(f"{a}: {b}" for a, b, _ in PRINCIPLES)
    return svg(w, h, label, base_style(t), body)


def chip_mark(t, icon, ix, iy):
    if icon in ICONS:
        return (
            f'<g transform="translate({ix:.1f},{iy}) scale(.75)">'
            f'<path d="{ICONS[icon]["path"]}" fill="{logo_colour(t, ICONS[icon]["hex"])}"/></g>'
        )
    return glyph(t, icon, ix, iy)


def stack(t):
    w, cols, gap, pad = 1200, 2, 16, 22
    pw = (w - gap) / cols
    # Lay out each layer's chips, wrapping inside its panel.
    panels = []
    for layer, tools, colour in STACK:
        width = w if len(panels) == len(STACK) - 1 and len(STACK) % cols else pw
        rows, row, cx = [], [], pad
        for name, icon in tools:
            cw = text_width(name, 14.5) + 50
            if cx + cw > width - pad and row:
                rows.append(row)
                row, cx = [], pad
            row.append((name, icon, cx, cw))
            cx += cw + 8
        rows.append(row)
        panels.append((layer, colour, width, rows))
    body, y = "", 0
    for start in range(0, len(panels), cols):
        line = panels[start:start + cols]
        ph = 62 + max(len(r) for *_, r in line) * 46 + 12
        x = 0
        for layer, colour, width, rows in line:
            c = t[colour]
            body += (
                f'<rect x="{x + 0.75:.1f}" y="{y + 0.75}" width="{width - 1.5:.1f}" height="{ph - 1.5}" rx="14" fill="{t["panel"]}" stroke="{t["stroke"]}" stroke-width="1.5"/>'
                f'<circle cx="{x + pad + 4}" cy="{y + 30}" r="4" fill="{c}"/>'
                f'<text class="m t" x="{x + pad + 16}" y="{y + 35}" font-size="13" font-weight="700" letter-spacing="1.6">{escape(layer)}</text>'
            )
            for r, row in enumerate(rows):
                cy = y + 56 + r * 46
                for name, icon, cx, cw in row:
                    body += (
                        f'<rect x="{x + cx:.1f}" y="{cy}" width="{cw:.1f}" height="36" rx="9" fill="{t["inset"]}" stroke="{t["stroke"]}"/>'
                        + chip_mark(t, icon, x + cx + 13, cy + 9)
                        + f'<text class="s t" x="{x + cx + 40:.1f}" y="{cy + 23}" font-size="14.5" font-weight="500">{escape(name)}</text>'
                    )
            x += width + gap
        y += ph + gap
    h = y - gap
    label = "Stack by layer. " + " ".join(f"{a.title()}: {', '.join(n for n, _ in b)}." for a, b, _ in STACK)
    return svg(w, h, label, base_style(t), body)


# --- experience --------------------------------------------------------------


def journey(t):
    w, row, gap = 1200, 92, 12
    h = len(JOURNEY) * (row + gap) - gap
    rail = 196
    style = base_style(t) + (
        "@keyframes ring{0%{r:6px;opacity:.7}100%{r:16px;opacity:0}}"
        ".g{animation:ring 2.4s ease-out infinite}"
    )
    body = f'<path d="M{rail},{row / 2} V{h - row / 2}" stroke="{t["stroke"]}" stroke-width="2"/>'
    tags = {"now": ("Current", t["ok"]), "study": ("Education", t["violet"]), "past": None}
    for i, (when, role, where, kind) in enumerate(JOURNEY):
        y = i * (row + gap)
        mid = y + row / 2
        now = kind == "now"
        if now:
            mark = (
                f'<circle class="g" cx="{rail}" cy="{mid}" r="6" fill="{t["accent"]}"/>'
                f'<circle cx="{rail}" cy="{mid}" r="6" fill="{t["accent"]}"/>'
            )
        elif kind == "study":
            mark = f'<rect x="{rail - 6}" y="{mid - 6}" width="12" height="12" rx="2" transform="rotate(45 {rail} {mid})" fill="{t["panel"]}" stroke="{t["muted"]}" stroke-width="2"/>'
        else:
            mark = f'<circle cx="{rail}" cy="{mid}" r="5.5" fill="{t["panel"]}" stroke="{t["muted"]}" stroke-width="2"/>'
        bx = rail + 30
        body += (
            f'<text class="m {"ac" if now else "mu"}" x="{rail - 30}" y="{mid + 5}" font-size="13.5" font-weight="{700 if now else 400}" text-anchor="end">{escape(when)}</text>'
            f'<rect x="{bx}" y="{y + 0.75}" width="{w - bx - 0.75}" height="{row - 1.5}" rx="14" fill="{t["panel"]}" '
            f'stroke="{t["accent"] if now else t["stroke"]}" stroke-opacity="{0.7 if now else 1}" stroke-width="1.5"/>'
            + mark
            + f'<text class="s t" x="{bx + 26}" y="{y + 38}" font-size="18.5" font-weight="650">{escape(role)}</text>'
            + f'<text class="s mu" x="{bx + 26}" y="{y + 64}" font-size="14.5">{escape(where)}</text>'
        )
        if tags[kind]:
            label, colour = tags[kind]
            body += pill(t, w - 22, y + 30, label, colour, size=12.5, pulse=now, anchor="end")
    label = "Experience. " + " ".join(f"{when}: {role}, {where}." for when, role, where, _ in JOURNEY)
    return svg(w, h, label, style + PULSE, body)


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


def luminance(hex_colour):
    def channel(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hex_colour.lstrip("#")[k:k + 2], 16) for k in (0, 2, 4))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def logo_colour(t, hex_colour):
    """Brand colour, unless it would vanish against the card (then the text colour)."""
    a, b = luminance(hex_colour), luminance(t["panel"])
    contrast = (max(a, b) + 0.05) / (min(a, b) + 0.05)
    return f"#{hex_colour}" if contrast >= 2.2 else t["text"]




if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    written = []
    for theme, tokens in THEMES.items():
        builds = [(f"{name}-{theme}.svg", build, ()) for name, build in (
            ("hero", hero), ("architecture", architecture), ("principles", principles),
            ("stack", stack), ("journey", journey), ("footer", footer))]
        builds += [(f"button-{slug}-{theme}.svg", button, spec) for slug, *spec in BUTTONS]
        builds += [(f"section-{slug}-{theme}.svg", section, (n + 1, title, sub)) for n, (slug, title, sub) in enumerate(SECTIONS)]
        builds += [(f"card-{slug}-{theme}.svg", card, (slug, *spec)) for projects in GROUPS.values() for slug, *spec in projects]
        for filename, build, args in builds:
            (OUT / filename).write_text(build(tokens, *args), encoding="utf-8")
            written.append(filename)
    print(f"wrote {len(written)} files to {OUT.relative_to(OUT.parent)}/")

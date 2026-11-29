#!/usr/bin/env python3
"""Generates the static Truquill Tech LLC website into the repository root.

Edit the COMPANY block or page content below, then run:  python3 build.py
"""
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

COMPANY = {
    "name": "Truquill Tech",
    "legal": "TRUQUILL TECH LLC",
    "legal_short": "Truquill Tech LLC",
    "state": "Missouri",
    "address": "117 S Lexington St, Ste 100, Harrisonville, MO 64701-2444",
    "email": "hello@truquill.com",
    "hours": "Monday to Friday, 9 AM to 5 PM Central Time",
    "hours_short": "Mon–Fri, 9 AM–5 PM CT",
    "founder": "Raihan Alam",
    "founder_title": "Founder & CEO",
    "domain": "https://truquill.com",
    "updated": "November 28, 2026",
}
C = COMPANY
MAIL = f"mailto:{C['email']}?subject=Project%20inquiry"
CALL = "book.html"

# ---------------------------------------------------------------- icons
LI_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>'
X_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.9 1.15h3.68l-8.04 9.19L24 22.85h-7.4l-5.8-7.58-6.63 7.58H.48l8.6-9.83L0 1.15h7.59l5.24 6.93 6.07-6.93zm-1.29 19.5h2.04L6.48 3.24H4.3l13.31 17.41z"/></svg>'
SOCIAL = {"linkedin_person": "https://www.linkedin.com/in/imraihanalam/", "x_person": "https://x.com/imraihanalam", "linkedin_company": "https://www.linkedin.com/company/truquill/"}

ICON = {
    "code": '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    "rocket": '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/>',
    "layout": '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/>',
    "card": '<rect width="20" height="14" x="2" y="5" rx="2"/><path d="M2 10h20"/>',
    "server": '<rect width="20" height="8" x="2" y="2" rx="2"/><rect width="20" height="8" x="2" y="14" rx="2"/><path d="M6 6h.01"/><path d="M6 18h.01"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "ghost": '<path d="M9 10h.01"/><path d="M15 10h.01"/><path d="M12 2a8 8 0 0 0-8 8v12l3-3 2.5 2.5L12 19l2.5 2.5L17 19l3 3V10a8 8 0 0 0-8-8z"/>',
    "shuffle": '<path d="M2 18h1.4c1.3 0 2.5-.6 3.3-1.7l6.1-8.6c.7-1.1 2-1.7 3.3-1.7H22"/><path d="m18 2 4 4-4 4"/><path d="M2 6h1.9c1.5 0 2.9.9 3.6 2.2"/><path d="M22 18h-5.9c-1.3 0-2.6-.7-3.3-1.8l-.5-.8"/><path d="m18 14 4 4-4 4"/>',
    "lock": '<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "alert": '<circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
    "doc": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 13h4"/><path d="M10 17h4"/>',
    "key": '<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/>',
    "layers": '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
    "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
    "box": '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "pin": '<path d="M20 10c0 4.99-5.54 10.19-7.4 11.8a1 1 0 0 1-1.2 0C9.54 20.19 4 14.99 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "up": '<path d="m18 15-6-6-6 6"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    "sparkle": '<path d="M9.94 14.06 8 20l-1.94-5.94L0 12l6.06-1.94L8 4l1.94 6.06L16 12z" transform="translate(4 0) scale(.85)"/><path d="M20 3v4"/><path d="M22 5h-4"/><path d="M4 17v2"/><path d="M5 18H3"/>',
    "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/><path d="M8 14h.01"/><path d="M12 14h.01"/><path d="M16 14h.01"/><path d="M8 18h.01"/><path d="M12 18h.01"/>',
    "eye": '<path d="M2.06 12.35a1 1 0 0 1 0-.7 10.75 10.75 0 0 1 19.88 0 1 1 0 0 1 0 .7 10.75 10.75 0 0 1-19.88 0"/><circle cx="12" cy="12" r="3"/>',
    "menu": '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
}


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


LOGO_MARK = """<svg viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="tqg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14b8a6"/><stop offset="1" stop-color="#0a5d6b"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="url(#tqg)"/><path d="M47 13C33 15 22 25 18 41l-3 9 3 1 4-8c10-1 18-6 22-14l-7 1 6-5c1-3 2-7 2-12z" fill="#fff"/><path d="M41 21 21 45" stroke="#0e7c74" stroke-width="2.6" stroke-linecap="round"/></svg>"""

NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("services.html", "Services"),
    ("pricing.html", "Pricing"),
    ("faq.html", "FAQ"),
    ("contact.html", "Contact"),
]

LEGAL = [
    ("privacy.html", "Privacy Policy"),
    ("terms.html", "Terms of Service"),
    ("refund.html", "Refund and Cancellation Policy"),
    ("cookies.html", "Cookie Policy"),
    ("disclaimer.html", "Disclaimer"),
    ("acceptable-use.html", "Acceptable Use Policy"),
]


def header(active):
    items = "".join(
        f'<li><a href="{h}"{" class=\"active\"" if h == active else ""}>{t}</a></li>' for h, t in NAV
    )
    return f"""<header class="site-header"><div class="container"><nav class="nav-shell" aria-label="Main">
<a class="logo" href="index.html" aria-label="Truquill Tech home">{LOGO_MARK}<span>truquill</span></a>
<ul class="nav-links" id="nav-links">{items}</ul>
<div class="nav-actions">
<button class="icon-btn" id="theme-toggle" type="button" aria-label="Toggle dark mode">{icon("moon", "theme-light-icon")}{icon("sun", "theme-dark-icon")}</button>
<a class="btn btn-primary btn-sm nav-cta" href="book.html">Book a Consultation {icon("arrow")}</a>
<button class="icon-btn menu-btn" id="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">{icon("menu")}</button>
</div></nav></div></header>"""


def footer():
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    legal = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in LEGAL)
    return f"""<footer class="site-footer"><div class="container">
<div class="footer-grid">
<div>
<a class="logo" href="index.html">{LOGO_MARK}<span>truquill</span></a>
<p class="muted small" style="margin:12px 0 0">SaaS and web software, designed, built and supported.</p>
<span class="status"><span class="dot"></span>Now booking new projects</span>
<div class="social-row" style="margin:0 0 18px"><a class="social" href="{SOCIAL['linkedin_company']}" target="_blank" rel="noopener">{LI_SVG}Truquill on LinkedIn</a></div>
<div class="footer-contact"><small>Contact &amp; support</small>
<a href="mailto:{C['email']}"><strong>{C['email']}</strong></a>
<div class="muted small" style="margin-top:6px">Support hours: {C['hours_short']}<br>Response time: within 1 business day</div></div>
</div>
<div class="footer-col"><h4>Navigation</h4><ul>{nav}</ul></div>
<div class="footer-col"><h4>Legal</h4><ul>{legal}</ul></div>
</div>
<div class="footer-bottom"><span><strong>{C['legal_short']}</strong> · {C['address']}</span><span>© <span data-year>2026</span> {C['legal_short']}. All rights reserved.</span></div>
</div></footer>
<button class="icon-btn to-top" id="to-top" type="button" aria-label="Back to top">{icon("up")}</button>"""


def clean_url(filename):
    """index.html -> /, about.html -> /about/"""
    return "/" if filename == "index.html" else "/" + filename[:-5] + "/"


def clean_links(html):
    """Rewrite relative page and asset links to clean absolute URLs."""
    html = re.sub(r'(href|src)="assets/', r'\1="/assets/', html)
    return re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"',
                  lambda m: f'href="{clean_url(m.group(1) + ".html")}{m.group(2) or ""}"', html)


def redirect_stub(filename):
    """Keep old .html links working by forwarding them to the clean URL."""
    target = clean_url(filename)
    with open(os.path.join(OUT, filename), "w", encoding="utf-8") as f:
        f.write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Redirecting</title>'
                f'<link rel="canonical" href="{C["domain"]}{target}"><meta name="robots" content="noindex">'
                f'<meta http-equiv="refresh" content="0; url={target}"><script>location.replace("{target}"+location.hash)</script>'
                f'</head><body><a href="{target}">Continue</a></body></html>\n')


def page(filename, title, description, body, active=None):
    full_title = f"{title} | {C['name']}" if filename != "index.html" else f"{C['name']} | SaaS and Web Software Development"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{C['domain']}{clean_url(filename)}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}</script>
</head>
<body>
<div class="scroll-progress" id="scroll-progress" aria-hidden="true"></div>
{header(active or filename)}
<main>
{body}
</main>
{footer()}
<script src="assets/main.js"></script>
</body>
</html>
"""
    html = clean_links(html)
    if filename in ("index.html", "404.html"):
        path = os.path.join(OUT, filename)
    else:
        os.makedirs(os.path.join(OUT, filename[:-5]), exist_ok=True)
        path = os.path.join(OUT, filename[:-5], "index.html")
        redirect_stub(filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)


def page_head(eyebrow, title, intro=None, updated=None):
    u = f'<p class="muted small" style="margin:0">Last updated: {updated}</p>' if updated else ""
    i = f'<p class="lead" style="margin:0">{intro}</p>' if intro else ""
    return f'<section class="page-head"><div class="narrow"><span class="eyebrow">{eyebrow}</span><h1>{title}</h1>{u}{i}</div></section>'


def cta_box(title, text, primary=("Book a Free Discovery Call", CALL), secondary=None, foot=None):
    sec = f'<a class="btn btn-ghost" href="{secondary[1]}">{secondary[0]}</a>' if secondary else ""
    ft = f'<p class="muted small" style="margin:18px 0 0">{foot}</p>' if foot else ""
    return f"""<div class="cta-box"><h2>{title}</h2><p class="muted">{text}</p>
<a class="btn btn-primary" href="{primary[1]}">{primary[0]} {icon("arrow")}</a>{sec}{ft}</div>"""


def faq(items):
    return '<div class="faq">' + "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(items)
    ) + "</div>"


# ---------------------------------------------------------------- shared content
SERVICES = [
    ("rocket", "SaaS MVP Development",
     "Turn an idea into a working first version with user accounts, core features and subscription billing, ready for real customers."),
    ("code", "Custom Web Applications",
     "Dashboards, portals and internal tools built around how your business actually works, not around a template."),
    ("layout", "Business Websites",
     "Fast, clean, mobile-friendly websites with the pages, policies and contact details a real business needs."),
    ("card", "Payments & Integrations",
     "Stripe subscriptions, secure login, email delivery and third-party APIs added to new or existing applications."),
    ("box", "Digital Software Products",
     "Ready-made software templates, scripts and tools you can buy once, download and use right away."),
    ("wrench", "Hosting & Maintenance",
     "Hosting setup, monitoring, security updates, bug fixes and small improvements after launch, on a simple monthly plan."),
]

PACKAGES = [
    # name, covers, price, timeline
    ("Business Website", "Up to 5 pages, mobile-friendly design, contact details, legal pages, basic SEO and deployment", "$890", "2 to 3 weeks"),
    ("Payments &amp; Integrations Add-On", "Stripe billing, login, email or a third-party API added to an existing application", "$650", "1 to 2 weeks"),
    ("SaaS MVP", "Core features, user accounts, subscription billing, admin area and production deployment", "$2,900", "5 to 8 weeks"),
    ("Custom Web Application", "Larger applications with multiple user roles, dashboards, integrations and reporting", "$4,800", "8 to 12 weeks"),
    ("Digital Software Products", "Ready-made templates, scripts and tools. One-time purchase with instant download", "$39", "Instant download"),
    ("Care Plan", "Monitoring, updates, bug fixes and up to 4 hours of small changes each month", "$179 per month", "Cancel anytime"),
    ("Larger or Ongoing Projects", "Multi-phase builds or a dedicated monthly development retainer", "Custom quote", "Per project"),
]

HOME_FAQ = [
    ("What exactly does Truquill Tech do?",
     f"{C['legal_short']} designs, builds and maintains software: SaaS products, custom web applications and business websites. We also sell ready-made digital software products and operate our own SaaS products."),
    ("How long does a project take?",
     "A business website usually takes 1 to 3 weeks. A SaaS MVP takes 4 to 8 weeks, and larger applications 6 to 12 weeks. Your written quote includes the timeline."),
    ("How much does it cost?",
     "Projects start at $890 for a business website and $2,900 for a SaaS MVP. See the Pricing page for all packages. Every project is quoted in writing before you pay."),
    ("How do I pay?",
     "We send invoices in USD that you pay securely by card or bank payment through Stripe. Monthly plans are billed automatically through Stripe."),
    ("Who owns the code?",
     "You do. Once the project is paid in full, the source code and project files we created for you are yours."),
]


# ---------------------------------------------------------------- pages
def build_home():
    problems = [
        ("ghost", "Developers disappear after launch, and nobody is left to fix problems."),
        ("shuffle", "Scope and price keep changing halfway through the project."),
        ("doc", "The code is so messy that nobody else can work on it."),
        ("lock", "Logins, payments and security turn out to be harder than expected."),
        ("server", "No one is responsible for hosting, backups and updates."),
    ]
    prob_html = "".join(f'<div class="card problem-card"><div class="icon">{icon(i)}</div><p>{t}</p></div>' for i, t in problems)
    svc_html = "".join(f'<div class="card"><div class="icon">{icon(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in SERVICES)
    steps = [
        ("Discovery call", "A free 30-minute call to understand your idea, users and goals."),
        ("Written scope and quote", "You get the features, timeline and fixed price in writing before paying anything."),
        ("Build with weekly updates", "We build in small steps and show you working progress every week."),
        ("Launch and support", "We deploy to production, hand over the code and stay available for support."),
    ]
    steps_html = "".join(
        f'<div class="step"><div class="step-num">{n}</div><div class="card"><h3>{t}</h3><p>{d}</p></div></div>'
        for n, (t, d) in enumerate(steps, 1))
    why = [
        ("doc", "Fixed written quotes", "Scope, timeline and price are agreed in writing before work begins."),
        ("key", "You own the code", "After final payment, the source code we wrote for you is yours."),
        ("layers", "Modern, maintainable stack", "Clean, documented code that any good developer can pick up later."),
        ("chat", "Weekly progress updates", "You always know what has been done and what is next."),
        ("shield", "Security basics included", "HTTPS, secure authentication and backups are part of every build."),
        ("box", "We run our own SaaS", "We build and operate our own software products, so we know production."),
    ]
    why_html = "".join(f'<div class="card"><div class="icon">{icon(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in why)
    preview = [PACKAGES[0], PACKAGES[2], PACKAGES[3]]
    best = ["Small businesses that need a credible online presence.",
            "Founders who want to launch and test a product idea.",
            "Businesses that need software built around their workflow."]
    price_html = "".join(
        f'<div class="card price-card"><h3>{n}</h3><p class="best">{b}</p><p>{c}.</p>'
        f'<div class="price" style="margin-top:18px"><small>Starting from (USD)</small><strong>{p}</strong>'
        f'<div class="muted small">{t}</div></div></div>'
        for (n, c, p, t), b in zip(preview, best))
    body = f"""
<nav class="section-dots" aria-label="Page sections"><a href="#top" data-label="Home" aria-label="Home"></a><a href="#problems" data-label="The problem" aria-label="The problem"></a><a href="#services" data-label="What we build" aria-label="What we build"></a><a href="#process" data-label="How it works" aria-label="How it works"></a><a href="#why" data-label="Why Truquill" aria-label="Why Truquill"></a><a href="#pricing" data-label="Pricing" aria-label="Pricing"></a><a href="#faq" data-label="FAQ" aria-label="FAQ"></a><a href="#get-started" data-label="Get started" aria-label="Get started"></a></nav>
<section class="hero" id="top"><div class="container">
<span class="pill pill-hero">{icon("sparkle")}SaaS and web software for founders and businesses</span>
<h1>Software products,<br><span class="grad">built to ship and built to last.</span></h1>
<p class="lead">{C['legal_short']} designs, builds and maintains SaaS applications, web apps and business websites for founders and small businesses. Clear scope, fixed written quotes and support after launch.</p>
<div class="hero-actions"><a class="btn btn-primary btn-lg" href="book.html">{icon("calendar")}Book a Consultation</a><a class="btn btn-ghost btn-lg" href="services.html">{icon("eye")}See What We Build</a></div>
<p class="hero-note">Written quote before any payment · Secure payments through Stripe · Support after launch</p>
</div></section>

<section id="problems" class="section-soft"><div class="container">
<div class="section-head"><h2>Why software projects <span class="hl">go wrong</span></h2><p>If you have tried to get software built before, some of this may sound familiar.</p></div>
<div class="grid g2" style="max-width:860px;margin:0 auto">{prob_html}</div>
<div class="callout">The idea is rarely the problem. The build process is. That is what we fix.</div>
</div></section>

<section id="services"><div class="container">
<div class="section-head"><h2>What we <span class="hl">build</span></h2><p>From a first version to a product that runs every day, we cover the whole software life cycle.</p></div>
<div class="grid g3">{svc_html}</div>
<div class="center mt-32"><a class="btn btn-primary" href="services.html">Explore Services {icon("arrow")}</a></div>
</div></section>

<section id="process" class="section-soft"><div class="container">
<div class="section-head"><h2>How a Truquill <span class="hl">project runs</span></h2></div>
<div class="steps">{steps_html}</div>
<div class="center mt-32"><a class="btn btn-primary" href="{CALL}">Book a Free Discovery Call {icon("arrow")}</a></div>
</div></section>

<section id="why"><div class="container">
<div class="section-head"><h2>Why work with <span class="hl">Truquill</span></h2><p>Practical software, honest communication and code you own.</p></div>
<div class="grid g3">{why_html}</div>
<div class="audience">
<div class="card"><h3>For founders</h3><p>Launch a focused first version, get real users and improve it based on feedback, without hiring a full team.</p></div>
<div class="card"><h3>For small businesses</h3><p>Replace spreadsheets and manual work with simple tools built for your team, plus a website that earns trust.</p></div>
</div>
</div></section>

<section id="pricing" class="section-soft"><div class="container">
<div class="section-head"><h2>Fixed prices, <span class="hl">paid in three steps</span></h2><p>Every project is quoted in writing in USD and paid 40% / 40% / 20%, so you only pay more after you see progress.</p></div>
<div class="grid g3">{price_html}</div>
<div class="center mt-32"><a class="btn btn-ghost" href="pricing.html">View Full Pricing</a> <a class="btn btn-primary" href="contact.html">Start a Project {icon("arrow")}</a></div>
</div></section>

<section id="faq"><div class="narrow">
<div class="section-head"><h2>Before you <span class="hl">hire us</span></h2></div>
{faq(HOME_FAQ)}
<div class="center mt-32"><a class="btn btn-ghost" href="faq.html">View All FAQs</a></div>
</div></section>

<section id="get-started" class="section-soft"><div class="container cta-split">
<div><span class="pill pill-brand">{icon("sparkle")}Free 30-minute discovery call</span><h2>Have a software idea? Let us scope it.</h2>
<p class="muted">Tell us what you want to build. We will reply within one business day and, after a short call, send a written scope and fixed quote.</p>
<ul><li>No obligation</li><li>Written quote after the call</li><li>Your idea stays confidential</li></ul></div>
<div class="card cta-card"><div class="icon icon-lg">{icon("calendar")}</div><h3>Free Discovery Session</h3><p>30 minutes by video call · No obligation</p><p class="small" style="margin-top:8px">Pick a preferred day and time, and we will confirm by email within one business day.</p>
<a class="btn btn-primary" style="margin-top:18px;width:100%" href="{CALL}">Book My Consultation {icon("arrow")}</a>
<p class="small" style="margin-top:12px">Or write to <a href="mailto:{C['email']}">{C['email']}</a></p></div>
</div></section>"""
    page("index.html", "Home",
         "Truquill Tech LLC designs, builds and maintains SaaS applications, custom web apps and business websites. Fixed written quotes and support after launch.",
         body)


def build_about():
    how = [
        ("Fixed price, no surprises", "Every project has a written scope and a fixed price. Changes are quoted before they happen."),
        ("Working software early", "You see a clickable preview within the first weeks, not only at the end."),
        ("Built to hand over", "Clean code, short documentation and full access, so you are never locked in."),
        ("A long-term partner", "Our Care Plan keeps your software updated, secure and improving after launch."),
    ]
    how_html = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in how)
    rows = [
        ("Legal name", C["legal"]),
        ("Registered in", f"{C['state']}, USA"),
        ("Business address", C["address"]),
        ("Email", f'<a href="mailto:{C["email"]}">{C["email"]}</a>'),
        ("Support hours", C["hours"]),
        ("What we sell", "Software development services (websites, web applications and SaaS products), ready-made digital software products, and subscriptions to our own SaaS products"),
        ("How we are paid", "Invoices and subscriptions paid through Stripe"),
    ]
    rows_html = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in rows)
    initials = "".join(w[0] for w in C["founder"].split()[:2])
    body = f"""{page_head("About", "About Truquill Tech")}
<section class="page-body"><div class="narrow prose">
<p class="lead">{C['legal_short']} is a {C['state']} software company. We design, build and maintain SaaS applications, custom web applications and business websites for founders and small businesses. We also sell ready-made digital software products and build and operate our own SaaS products.</p>
<p>We started Truquill because good software ideas often fail in the build, not in the idea. Projects run over budget, scope keeps changing and nobody is left to support the product after launch. We focus on a clear written plan, clean code and dependable support.</p>
<h2>How we work</h2>
<div class="grid g2">{how_html}</div>
<h2>Who runs Truquill</h2>
<div class="card founder"><img class="avatar-img" src="assets/raihan-alam.jpg" alt="{C['founder']}, {C['founder_title']} of {C['legal_short']}" width="120" height="150"><div>
<h3>{C['founder']}</h3><p class="role">{C['founder_title']}</p>
<p>{C['founder'].split()[0]} leads Truquill's product design and engineering, building SaaS applications from first prototype to production, including the company's own software products.</p>
<div class="social-row"><a class="social" href="{SOCIAL['linkedin_person']}" target="_blank" rel="noopener">{LI_SVG}Connect on LinkedIn</a><a class="social" href="{SOCIAL['x_person']}" target="_blank" rel="noopener">{X_SVG}Follow on X</a></div></div></div>
<h2>Company details</h2>
<div class="table-wrap"><table class="details">{rows_html}</table></div>
<p class="muted small" style="margin-top:12px">Our team works remotely.</p>
<div style="margin-top:44px">{cta_box("Let's see if Truquill fits your project", "Book a free 30-minute discovery call. No obligation, written quote after.", foot='Read our <a href="terms.html">Terms of Service</a> and <a href="privacy.html">Privacy Policy</a>.')}</div>
</div></section>"""
    page("about.html", "About",
         f"About {C['legal_short']}, a {C['state']} software company that builds SaaS products, web applications and business websites.",
         body)


def build_services():
    details = {
        "SaaS MVP Development": ["User sign-up, login and password reset", "Your core product features", "Stripe subscription billing", "Simple admin area", "Production deployment with SSL"],
        "Custom Web Applications": ["Multiple user roles and permissions", "Dashboards and reports", "Data import and export", "Integrations with tools you already use", "Documentation and handover"],
        "Business Websites": ["Up to 5 pages, mobile-friendly design", "Company details and contact page", "Privacy, terms and refund policy pages", "Basic SEO setup", "Hosting, domain and SSL setup"],
        "Payments & Integrations": ["Stripe one-time and subscription payments", "Secure authentication", "Transactional email setup", "Third-party API connections", "Webhooks and error handling"],
        "Digital Software Products": ["Ready-made templates, scripts and tools", "One-time purchase, no subscription", "Download link delivered by email after payment", "Setup instructions included", "Free bug-fix updates for the version you bought"],
        "Hosting & Maintenance": ["Hosting, domain, DNS and SSL setup", "Uptime monitoring", "Security and dependency updates", "Bug fixes", "Up to 4 hours of small changes per month", "Email support during business hours"],
    }
    price_for = {
        "SaaS MVP Development": "From $2,900", "Custom Web Applications": "From $4,800",
        "Business Websites": "From $890", "Payments & Integrations": "From $650",
        "Digital Software Products": "From $39", "Hosting & Maintenance": "Care Plan, $179 per month",
    }
    cards = ""
    for i, t, d in SERVICES:
        lis = "".join(f"<li>{x}</li>" for x in details[t])
        cards += (f'<div class="card price-card"><div class="icon">{icon(i)}</div><h3>{t.replace("&", "&amp;")}</h3><p class="best">{d}</p>'
                  f'<ul>{lis}</ul><div class="price"><small>Pricing</small><strong style="font-size:1.15rem">{price_for[t]}</strong></div></div>')
    body = f"""{page_head("Services", "What we build", "We design, build and support software for founders and small businesses. Every project starts with a written scope and fixed quote.")}
<section class="page-body"><div class="container">
<div class="grid g3">{cards}</div>
<div class="narrow" style="margin-top:56px">
<h2 class="center">What we do not do</h2>
<p class="muted center">To keep quality high, we do not offer paid advertising management, social media marketing, or hardware and IT support. We focus on software.</p>
<div style="margin-top:36px">{cta_box("Not sure what you need?", "Describe your idea and we will recommend the simplest way to build it.", primary=("Start a Project", "contact.html"), secondary=("View Pricing", "pricing.html"))}</div>
</div></div></section>"""
    page("services.html", "Services",
         "SaaS MVP development, custom web applications, business websites, payments and integrations, hosting and maintenance by Truquill Tech LLC.",
         body)


def build_pricing():
    rows = "".join(
        f"<tr><td><strong>{n}</strong></td><td>{c}</td><td><strong>{p}</strong></td><td class='hide-sm'>{t}</td></tr>"
        for n, c, p, t in PACKAGES)
    billing = [
        ("Discovery call", "The 30-minute discovery call is free and carries no obligation."),
        ("Written scope and quote", "You receive the features, timeline and fixed price in writing."),
        ("Approval and first payment", "Once you approve, we invoice 40% to start. The next 40% is due when you approve the working preview, and the final 20% at launch."),
        ("Preview and launch payments", "You only pay the next part after you have seen and approved working software."),
        ("Care Plan", "Billed monthly in advance through Stripe. Cancel anytime; it stops at the end of the current month."),
    ]
    billing_html = "".join(
        f'<div class="step"><div class="step-num">{n}</div><div class="card"><h3>{t}</h3><p>{d}</p></div></div>'
        for n, (t, d) in enumerate(billing, 1))
    qs = [
        ("Are there hidden fees?", "No. Your written quote lists the full fee. The only extra costs are third-party services you choose, such as hosting or domain fees, which you pay directly to the provider."),
        ("Can I pay in instalments?", "Larger projects can be split into milestones. Each milestone is invoiced separately."),
        ("What if I need something that is not listed?", "Contact us. We will scope it and quote it in writing."),
        ("Can I get a refund?", 'Yes, within the limits in our <a href="refund.html">Refund and Cancellation Policy</a>.'),
    ]
    body = f"""{page_head("Pricing", "Pricing", "Every Truquill project is scoped in writing and quoted in USD. You pay in three parts: 40% to start, 40% after you approve a working preview, and 20% at launch. The prices below are starting points; your final quote depends on scope and is always confirmed in writing before you pay.")}
<section class="page-body"><div class="narrow prose">
<h2>All packages</h2>
<div class="table-wrap"><table><thead><tr><th>Package</th><th>What it covers</th><th>Starting from (USD)</th><th class="hide-sm">Typical timeline</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>What affects your quote</h2>
<ul><li>The number of features, pages and user roles.</li><li>Integrations with payment providers or other software.</li><li>The amount of design work, data migration and testing needed.</li><li>Third-party costs, such as hosting, domains or paid APIs. These are paid by you directly to the provider and are not part of our fee.</li></ul>
<h2>How payment works</h2>
<div class="steps" style="margin:0">{billing_html}</div>
<h2>Payment methods</h2>
<p>All invoices are in USD and are paid by credit card, debit card or bank payment through Stripe. Payments are processed by Stripe, and {C['legal_short']} does not see or store your full card details. You receive a receipt for every payment at the email address on the invoice.</p>
<h2>Common pricing questions</h2>
{faq(qs)}
<div style="margin-top:44px">{cta_box("Get a fixed quote for your project", "Book a free 30-minute discovery call. No obligation, written quote after.", foot='See our <a href="refund.html">Refund and Cancellation Policy</a> and <a href="terms.html">Terms of Service</a>.')}</div>
</div></section>"""
    page("pricing.html", "Pricing",
         "Truquill Tech LLC pricing: business websites from $890, SaaS MVPs from $2,900, custom web applications from $4,800 and Care Plans from $179 per month.",
         body)


def build_faq():
    qs = HOME_FAQ[:1] + [
        ("Do you work with non-technical founders?", "Yes. Many of our clients are not developers. We explain decisions in plain language and recommend the simplest approach that works."),
    ] + HOME_FAQ[1:] + [
        ("What technology do you use?", "We use modern, widely supported web technologies and choose the stack based on your project, so that other developers can maintain it in the future."),
        ("How do you handle my idea and data?", f'We keep your project details confidential and only use your data to deliver our services. We are happy to sign a simple NDA. See our <a href="privacy.html">Privacy Policy</a>.'),
        ("Can I cancel or get a refund?", 'Yes, within the limits in our <a href="refund.html">Refund and Cancellation Policy</a>. For example, you can cancel within 10 days of your first payment for a full refund if work has not started.'),
        ("Do you guarantee results?", "We guarantee that we deliver what is in the written scope. We do not guarantee business results such as revenue or user numbers, because these depend on many factors outside our control."),
        ("How do I receive a digital product?", "After payment through Stripe, you receive an email with your receipt and download link. If anything goes wrong, email us and we will help within 1 business day."),
        ("Do you offer support after launch?", "Yes. You can choose a monthly Maintenance & Support Plan, or contact us for one-off fixes and improvements."),
        ("How quickly will you reply?", f"We reply to all messages within 1 business day. Our support hours are {C['hours']}."),
    ]
    body = f"""{page_head("Frequently asked questions", "Answers before you start", f'Everything you need to know about working with Truquill. Cannot find an answer? <a href="contact.html">Contact us</a> and we will reply within 1 business day.')}
<section class="page-body"><div class="narrow">
{faq(qs)}
<div style="margin-top:44px">{cta_box("Still have questions?", "Book a free 30-minute discovery call or send us a message. We reply within 1 business day.", secondary=("Send a Message", "mailto:" + C["email"]))}</div>
<div class="back-row"><a class="btn btn-ghost btn-sm" href="index.html">← Back to home</a><span class="tag">Truquill FAQ</span></div>
</div></section>"""
    page("faq.html", "FAQ", "Answers to common questions about working with Truquill Tech LLC: timelines, pricing, payments, code ownership, refunds and support.", body)


def build_book():
    opts = lambda xs: "".join(f"<option>{x}</option>" for x in xs)
    body = f"""{page_head("Book a consultation", "Book your free consultation", "A free 30-minute video call to talk through your idea. No obligation, and a written quote afterwards if we are a good fit.")}
<section class="page-body"><div class="container book-grid">
<form class="card book-form" id="book-form" novalidate data-email="{C['email']}">
<div class="form-row">
<label>Full name *<input name="name" required autocomplete="name"></label>
<label>Email address *<input name="email" type="email" required autocomplete="email"></label>
</div>
<div class="form-row">
<label>Company or project name<input name="company" autocomplete="organization"></label>
<label>What do you need? *<select name="service" required><option value="">Choose one</option>{opts(["Business website", "SaaS MVP", "Custom web application", "Payments & integrations", "Digital software product", "Hosting & maintenance", "Not sure yet"])}</select></label>
</div>
<div class="form-row">
<label>Estimated budget<select name="budget"><option value="">Prefer not to say</option>{opts(["Under $1,000", "$1,000 to $3,000", "$3,000 to $7,500", "$7,500+"])}</select></label>
<label>Preferred date<input name="date" type="date"></label>
</div>
<div class="form-row">
<label>Preferred time<select name="time"><option value="">Any time</option>{opts(["Morning", "Afternoon", "Evening"])}</select></label>
<label>Your time zone<input name="tz" id="tz-field" placeholder="e.g. America/Chicago"></label>
</div>
<label>Tell us about your project *<textarea name="message" rows="5" required placeholder="What do you want to build, who will use it, and any deadline?"></textarea></label>
<p class="form-error" id="form-error" role="alert" hidden>Please fill in the required fields marked with *.</p>
<button class="btn btn-primary" type="submit" style="width:100%">Book My Consultation {icon("arrow")}</button>
<p class="muted small" style="margin:14px 0 0">When you press the button, your email app opens with this request ready to send to <a href="mailto:{C['email']}">{C['email']}</a>. This form does not store your information on our website. See our <a href="privacy.html">Privacy Policy</a>.</p>
<div class="form-done" id="form-done" hidden>
<div class="done-head">{icon("calendar")}<h2>You are almost scheduled!</h2></div>
<p class="muted center">Your email app has opened with your request. Press <strong>Send</strong> to confirm, and we will reply with a calendar invitation within 1 business day.</p>
<div class="done-card"><h3>Free Discovery Session</h3>
<p>{icon("box")}<strong>{C['legal_short']}</strong></p>
<p>{icon("calendar")}<strong id="done-when">-</strong></p>
<p>{icon("clock")}<strong id="done-tz">-</strong></p>
<p>{icon("chat")}<strong>Video call · 30 minutes</strong></p></div>
<details class="small"><summary>Email app did not open?</summary><p>Copy this message and send it to <a href="mailto:{C['email']}">{C['email']}</a>.</p>
<textarea id="form-copy" rows="8" readonly></textarea>
<button class="btn btn-ghost btn-sm" type="button" id="copy-btn">Copy message</button></details>
</div>
</form>
<aside>
<div class="card cta-card"><div class="icon icon-lg">{icon("calendar")}</div><h3>Free Discovery Session</h3><p>30 minutes by video call · No obligation</p></div>
<div class="card" style="margin-top:18px"><h3>What happens next</h3>
<ol class="muted" style="padding-left:18px;margin:10px 0 0;font-size:.94rem"><li>We reply within 1 business day to confirm a time.</li><li>We meet on a video call and talk through your idea.</li><li>You receive a written scope and fixed quote. No obligation to proceed.</li></ol></div>
<p class="muted small" style="margin-top:18px">Support hours: {C['hours']}.</p>
</aside>
</div></section>"""
    page("book.html", "Book a Consultation", f"Book a free 30-minute consultation with {C['legal_short']} to discuss your website, SaaS or web application project.", body, active="")


def build_contact():
    body = f"""{page_head("Contact", "Let's talk about your project", "Tell us what you want to build. We reply to every message within 1 business day.")}
<section class="page-body"><div class="narrow">
<div class="grid g2">
<div class="card"><div class="icon">{icon("mail")}</div><h3>Email</h3><p><a href="mailto:{C['email']}">{C['email']}</a><br>For new projects, support and billing questions.</p></div>
<div class="card"><div class="icon">{icon("clock")}</div><h3>Support hours</h3><p>{C['hours']}.<br>Response time: within 1 business day.</p></div>
<div class="card"><div class="icon">{icon("pin")}</div><h3>Business address</h3><p>{C['legal']}<br>{C['address']}</p></div>
<div class="card"><div class="icon">{icon("shield")}</div><h3>Secure payments</h3><p>All payments are processed by Stripe. We never ask for card details by email.</p></div>
</div>
<div class="card" style="margin-top:28px"><h3>Starting a new project?</h3><p>To help us reply with useful next steps, include:</p>
<ul class="muted" style="margin:12px 0 18px;font-size:.94rem"><li>A short description of your idea or the problem to solve</li><li>Who will use the software</li><li>Any deadline or budget range</li><li>Links to examples you like, if any</li></ul>
<a class="btn btn-primary" href="{MAIL}">Email Us About Your Project {icon("arrow")}</a></div>
<p class="muted small" style="margin-top:22px">By contacting us, you agree that we may reply by email about your inquiry. See our <a href="privacy.html">Privacy Policy</a>. Our team works remotely.</p>
</div></section>"""
    page("contact.html", "Contact", f"Contact {C['legal_short']} at {C['email']}. Support hours {C['hours_short']}. We reply within 1 business day.", body)


# ---------------------------------------------------------------- legal
def legal_page(filename, title, intro, sections, nav_title=None):
    secs = ""
    for h, content in sections:
        secs += f"<h2>{h}</h2>{content}"
    others = "".join(f'<a href="{h}">{t.replace(" Policy", "") if t not in ("Privacy Policy", "Cookie Policy") else t}</a>'
                     for h, t in LEGAL if h != filename)
    body = f"""{page_head("Legal", title, updated=C['updated'])}
<section class="page-body"><div class="narrow prose">
<p class="lead">{intro}</p>
{secs}
<div class="legal-foot"><span class="eyebrow">Other legal documents</span><div class="legal-links">{others}</div></div>
<div class="back-row"><a class="btn btn-ghost btn-sm" href="index.html">← Back to home</a><span class="tag">Truquill Legal</span></div>
<div class="contact-box"><a class="logo" href="index.html">{LOGO_MARK}<span>truquill</span></a>
<p>Questions about this policy? Contact us at <a href="mailto:{C['email']}">{C['email']}</a>.</p>
<p>{C['legal_short']}, registered in {C['state']}, USA.<br>{C['address']}</p></div>
</div></section>"""
    page(filename, title, f"{title} of {C['legal_short']}.", body, active="")


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def p(*paras):
    return "".join(f"<p>{x}</p>" for x in paras)


def build_legal():
    L = C["legal_short"]
    E = f'<a href="mailto:{C["email"]}">{C["email"]}</a>'

    legal_page("privacy.html", "Privacy Policy",
        f"This Privacy Policy explains how {L} (\"Truquill\", \"we\", \"us\") collects, uses and protects information when you use our website, our services and our software products.",
        [
            ("Information we collect", p(
                "Information you give us: your name, email address, business name, project details and anything else you include when you contact us, request a quote, book a consultation or become a client. Our consultation form does not store anything on our website or servers: it opens your own email app with your message ready, and we receive only the email you choose to send.",
                "Account and billing information: if you subscribe to one of our software products or pay an invoice, we receive your name, email, billing address and payment status. Card details are entered directly with our payment processor, Stripe, and we do not see or store full card numbers.",
                "Technical information: our servers automatically record basic technical data such as IP address, browser type and pages requested, for security and to keep our services running.")),
            ("How we use your information", "<p>We use your information to:</p>" + ul(
                "Reply to your inquiries and schedule calls.",
                "Provide, operate and support our services and software products.",
                "Send invoices, receipts and service-related messages.",
                "Prevent fraud, abuse and security incidents.",
                "Comply with legal, tax and accounting obligations.")),
            ("Client project data", p(
                "When we build or maintain software for you, we may have access to data stored in your systems. We use that data only to perform the work you requested, keep it confidential and do not sell it. Details can be set out in your written agreement.")),
            ("Sharing your information", p(
                "We do not sell your personal information. We share it only with service providers that help us run our business, such as hosting, email and payment providers (including Stripe), under appropriate confidentiality and data-protection terms, or when required by law.")),
            ("Data retention", p(
                "We keep personal information only as long as needed to provide our services and meet legal, tax and accounting requirements. You may ask us to delete your personal information, subject to those requirements.")),
            ("Your rights", p(
                f"You may request access to, correction of or deletion of your personal information, and you may opt out of non-essential emails at any time. To make a request, email {E}. Depending on where you live, you may have additional rights under local law.")),
            ("Security", p(
                "We use reasonable technical and organizational measures to protect your information, including encrypted connections (HTTPS). No system is completely secure, and we cannot guarantee absolute security.")),
            ("Children", p("Our services are intended for businesses and adults. We do not knowingly collect personal information from children under 13.")),
            ("Changes to this policy", p("We may update this policy from time to time. The \"Last updated\" date above shows when it was last changed.")),
            ("Contact", p(f"For privacy questions or requests, email {E}.")),
        ])

    legal_page("terms.html", "Terms of Service",
        f"These Terms of Service govern your use of the {L} website, services and software products. By using our website, engaging our services or subscribing to our products, you agree to these terms.",
        [
            ("Services", p(
                f"{L} provides software development services, including SaaS and web application development, business websites, integrations, hosting setup and maintenance, and sells ready-made digital software products. The specific services, scope, timeline and price for each project are set out in a written quote or agreement. If a written agreement conflicts with these terms, the written agreement applies.")),
            ("Software products and subscriptions", p(
                "We also offer our own software products on a subscription basis. Subscriptions renew automatically at the end of each billing period until cancelled. You can cancel at any time, and access continues until the end of the paid period. Product-specific terms shown at sign-up also apply.")),
            ("Digital software products", p(
                "Ready-made digital products, such as templates, scripts and tools, are sold for a one-time fee and delivered by download. Your purchase gives you a non-exclusive, non-transferable license to use the product for your own projects or your clients' projects. You may not resell, redistribute or share the product files themselves.")),
            ("Billing and payments", p(
                "Prices are in USD. Project work is invoiced under a written quote, and work begins after the first payment is made. Subscriptions and monthly plans are billed in advance. Payments are processed by Stripe; we do not store your full card details. Late or failed payments may result in paused work or suspended access.")),
            ("Ownership of work", p(
                "Once a project is paid in full, you own the custom code and deliverables we created specifically for you. We keep ownership of our pre-existing tools, libraries and know-how, and grant you a permanent license to use any of them included in your deliverables. Third-party and open-source components remain subject to their own licenses.")),
            ("Your responsibilities", p(
                "You are responsible for the accuracy of the information and materials you provide, for having the rights to any content you give us, and for using the software we deliver lawfully, in line with our Acceptable Use Policy.")),
            ("Results", p(
                f"We deliver the work described in the written scope. {L} does not guarantee business outcomes such as revenue, traffic or user numbers.")),
            ("Third-party services", p(
                "Our work may rely on third-party services such as hosting providers, payment processors and APIs. We are not responsible for their availability, pricing or changes. Third-party names and trademarks belong to their owners, and their use does not imply endorsement.")),
            ("Limitation of liability", p(
                f"To the maximum extent permitted by law, {L} is not liable for indirect, incidental or consequential damages, or for lost profits or data, arising from your use of our services or products. Our total liability for any claim is limited to the fees you paid us for the service or subscription giving rise to the claim in the 12 months before the claim.")),
            ("Termination", p(
                "Either party may end a project as described in our Refund and Cancellation Policy. We may suspend or terminate access to our products for non-payment or violation of these terms.")),
            ("Governing law", p(f"These terms are governed by the laws of the State of {C['state']}, USA, without regard to conflict-of-law rules.")),
            ("Changes to these terms", p("We may update these terms from time to time. Continued use of our website, services or products after changes means you accept the updated terms.")),
            ("Contact", p(f"Questions about these terms? Email {E}.")),
        ])

    legal_page("refund.html", "Refund and Cancellation Policy",
        f"This policy explains how cancellations and refunds work for {L} services and software subscriptions. If your written agreement states different terms for your project, the agreement applies.",
        [
            ("1. Deposits and project work", ul(
                "Projects are paid 40% to start, 40% at preview approval and 20% at launch. The first payment covers planning, setup and reserved capacity.",
                "<strong>Before work starts:</strong> you can cancel within 10 days of your first payment and receive a full refund, provided no work has begun.",
                "<strong>After work starts:</strong> you can cancel at any time by written notice. You pay for work completed up to the date of cancellation, and any unused part of your payments is refunded.",
                "<strong>After delivery:</strong> once a milestone or the final project has been delivered and accepted, fees for it are non-refundable.")),
            ("2. If something is not right", p(
                "If a delivered item does not match the written scope, tell us within 21 days of delivery. We will fix it at no extra cost. If we cannot fix it, we will refund the fee for that item.")),
            ("3. Care Plan", ul(
                "The Care Plan is billed monthly in advance.",
                "You can cancel anytime by email. The plan stops at the end of the current month and you are not billed again.",
                "The current month is not refunded, and the service continues until it ends.")),
            ("4. Software subscriptions", ul(
                "You can cancel a subscription to our software products at any time from your account or by emailing us. Access continues until the end of the current paid period.",
                "If you are not satisfied, you may request a full refund within 7 days of your first payment.",
                "Renewal payments and partial billing periods are not refunded, except where required by law.")),
            ("5. Digital software products", ul(
                "Because digital products are delivered instantly and cannot be returned, purchases are generally non-refundable once downloaded.",
                "If a product does not work as described and we cannot fix it within a reasonable time, or you were charged twice, email us within 14 days of purchase and we will issue a full refund.",
                "If you have not yet downloaded the product, you can request a full refund within 7 days of purchase.")),
            ("6. What is not refundable", ul(
                "Third-party costs paid on your behalf, such as hosting, domains, software licenses or paid APIs.",
                "Work already completed and delivered.",
                "Results that were not stated in the written scope. We do not guarantee revenue or user numbers.")),
            ("7. How to request a cancellation or refund", p(
                f"Email {E} from the address on your account or agreement, with your name or business name, invoice number and the reason. We reply within 1 business day and confirm the decision in writing within 5 business days.")),
            ("8. How refunds are paid", p(
                "Approved refunds are returned to the original payment method through Stripe within 5 to 10 business days. Your bank may take additional time to show it.")),
            ("9. Disputes and chargebacks", p(
                f"If you have a billing concern, please contact us first at {E} so we can resolve it quickly. We keep written scopes, invoices and delivery records for every project and will provide them to the payment processor if a payment is disputed.")),
        ])

    legal_page("cookies.html", "Cookie Policy",
        f"This Cookie Policy explains how {L} uses cookies and similar technologies on this website.",
        [
            ("What are cookies", p("Cookies are small text files stored on your device when you visit a website. Similar technologies, such as browser local storage, work in a similar way.")),
            ("How we use them", "<p>This website uses only what is needed for it to work:</p>" + ul(
                "Browser local storage to remember your theme preference (light or dark mode).",
                "Server logs that record basic technical data for security and reliability.") +
                p("We do not use advertising or cross-site tracking cookies on this website. If we add analytics in the future, we will update this policy.")),
            ("Our software products", p("Our software products may use essential cookies to keep you signed in and secure your account. These are required for the products to work.")),
            ("Managing cookies", p("You can control or delete cookies and local storage through your browser settings. Disabling them may affect some features, such as remembering your theme preference or staying signed in.")),
            ("Contact", p(f"Questions about cookies? Email {E}.")),
        ])

    legal_page("disclaimer.html", "Disclaimer",
        f"The information and services provided by {L} are offered with the following understandings.",
        [
            ("Results disclaimer", p(
                f"Results vary by business and depend on many factors. {L} does not guarantee specific revenue, traffic, user numbers or other business outcomes. We guarantee a clear plan, careful work, honest communication and delivery of the agreed written scope.")),
            ("Trademark disclaimer", p(
                f"{L} is an independent company. Third-party names and logos, including Stripe and any platforms or technologies we mention, belong to their respective owners, and their mention does not imply affiliation or endorsement.")),
            ("General information", p(
                "Information on this website is provided for general informational purposes and does not constitute legal, financial or other professional advice. Your use of our services is governed by our Terms of Service and your written agreement.")),
            ("External links", p("This website may link to third-party websites. We are not responsible for their content or practices.")),
        ])

    legal_page("acceptable-use.html", "Acceptable Use Policy",
        f"This Acceptable Use Policy describes the permitted and prohibited uses of the software, systems and services provided by {L}, including our own software products.",
        [
            ("Permitted use", p("You may use our services and the software we deliver or provide for lawful business and personal purposes consistent with your agreement and all applicable laws.")),
            ("Prohibited use", "<p>You agree not to use our services or software to:</p>" + ul(
                "Send spam or unsolicited messages, or contact people without their consent.",
                "Violate any law or the rights of others, including intellectual property and privacy rights.",
                "Distribute malware or engage in fraud, phishing or deceptive practices.",
                "Attempt to gain unauthorized access to, disrupt or overload any system or data.",
                "Store or share illegal, abusive or harmful content.",
                "Resell, sublicense or share access to our software products without authorization.")),
            ("Your responsibility", p("You are responsible for activity under your accounts and for complying with the terms of any third-party services connected to your software, such as payment providers.")),
            ("Enforcement", p("We may suspend or terminate access to our services or products if they are used in violation of this policy or applicable law. Serious or repeated violations may result in termination of your agreement without refund.")),
            ("Reporting abuse", p(f"To report a violation, email {E}.")),
        ])


def build_extras():
    with open(os.path.join(OUT, "assets", "favicon.svg"), "w") as f:
        f.write(LOGO_MARK.replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"'))
    logo_full = LOGO_MARK.replace('<svg viewBox="0 0 64 64" aria-hidden="true">',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 64">').replace(
        "</svg>", '<text x="78" y="45" font-family="Segoe UI, Helvetica, Arial, sans-serif" font-size="40" font-weight="800" letter-spacing="-1.2" fill="#0b1b24">truquill</text></svg>')
    with open(os.path.join(OUT, "assets", "logo.svg"), "w") as f:
        f.write(logo_full)
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {C['domain']}/sitemap.xml\n")
    pages = [h for h, _ in NAV] + ["book.html"] + [h for h, _ in LEGAL]
    urls = "".join(f"<url><loc>{C['domain']}{clean_url(h)}</loc></url>" for h in pages)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    page("404.html", "Page not found", "Page not found.",
         f'{page_head("404", "Page not found", "The page you are looking for does not exist or has moved.")}<section class="page-body"><div class="narrow"><a class="btn btn-primary" href="index.html">← Back to home</a></div></section>',
         active="")


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    build_home(); build_about(); build_services(); build_pricing()
    build_faq(); build_contact(); build_book(); build_legal(); build_extras()
    print("Built site into", os.path.abspath(OUT))

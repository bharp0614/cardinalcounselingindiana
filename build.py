#!/usr/bin/env python3
"""
Cardinal Counseling - static site generator.

Run:  python3 build.py
Writes plain .html files into this folder. No dependencies, no build tooling.
Everything a human needs to change lives in the SITE dict below.
"""
import os, html, datetime

HERE = os.path.dirname(os.path.abspath(__file__))

# ===========================================================================
#  SITE CONFIGURATION  -- edit these values, re-run build.py
# ===========================================================================
SITE = {
    "name":       "Cardinal Counseling",
    "gbp_name":   "Cardinal Counseling Indiana",
    "legal_name": "Cardinal Counseling Services LLC",
    "tagline":    "Counseling Services in Indiana",
    "domain":     "https://cardinalcounselingindiana.com",
    "phone":      "(317) 961-2738",   # website. GBP lists (317) 759-0648 - RECONCILE, see README
    "phone_gbp":  "(317) 759-0648",
    "phone_href": "+13179612738",
    "email":      "lilian@cardinalcounselingindiana.com",
    "street":     "5747 N Post Rd",
    "city":       "Indianapolis",
    "state":      "IN",
    "zip":        "46216",   # Google Maps says 46216. The old site's link text said 46204 - see README.
    "hours":      "Monday - Friday, 9:00 AM - 5:00 PM",   # TODO: confirm exact daily hours
    "form_action": "",   # TODO: paste your form endpoint (see README). Empty = mailto fallback.

    # Real destinations pulled from the live-site crawl
    "booking_url": "https://care.headway.co/providers/lilian-smith?utm_source=pem&utm_medium=direct_link&utm_campaign=55602",
    "portal_url":  "https://login.headway.co/",
    "psych_today": "https://www.psychologytoday.com/us/therapists/cardinal-counseling-services-llc-indianapolis-in/963674",
    "maps_url":    "https://maps.app.goo.gl/xe44i9pnmFWoCDc67",
}

SOCIALS = [
    ("Instagram", "https://www.instagram.com/card_counseling/"),
    ("Pinterest", "https://www.pinterest.com/Cardinal_Counseling/"),
    ("LinkedIn",  "https://www.linkedin.com/in/liliansmith-cardinalcounselingllc"),
    ("YouTube",   "https://www.youtube.com/@LilianSmith-CardinalCounseling"),
]

# Solo practice. Everything below is verified from the Google Business Profile.
CLINICIAN = {
    "name":        "Lilian Smith, LCSW",
    "role":        "Licensed Clinical Social Worker  |  Founder",
    "experience":  "28+ years",
    "bio": [
        "Cardinal Counseling is led by Lilian Smith, a Licensed Clinical Social Worker with more "
        "than 28 years of experience supporting teens, adults, and seniors across Indiana.",
        "Her practice is virtual by design, which means care that fits around work, school, "
        "caregiving, and the drive time that keeps so many people from starting therapy at all. "
        "Sessions are private, secure, and scheduled at times that actually work for your life.",
        "Lilian specializes in anxiety, depression, grief, and trauma, and offers faith-based "
        "counseling for clients who want their beliefs to be part of the work. For those who "
        "do not, that is equally welcome.",
    ],
}

# Old WordPress URLs -> new pages. Used to generate _redirects so inbound links
# (Psychology Today, Google Business Profile, directories) keep working.
LEGACY_URLS = [
    ("/services/",       "/services.html"),
    ("/contact/",        "/contact.html"),
    ("/insurance-fees/", "/rates-insurance.html"),
]

SITE["address_full"] = f'{SITE["street"]}, {SITE["city"]}, {SITE["state"]} {SITE["zip"]}'
SITE["maps_query"]   = SITE["address_full"].replace(" ", "+").replace(",", "%2C")

NAV = [
    ("about.html",              "About"),
    ("services.html",           "Services"),
    ("get-started.html",        "Get Started"),
    ("rates-insurance.html",    "Rates"),
    ("faq.html",                "FAQ"),
    ("blog.html",               "Blog"),
    ("contact.html",            "Contact"),
]

SERVICE_PAGES = [
    ("individual-therapy.html",  "Individual Therapy"),
    ("couples-counseling.html",  "Couples Counseling"),
    ("family-therapy.html",      "Family Therapy"),
]

# ===========================================================================
#  ICONS  (inline SVG, feather-style)
# ===========================================================================
def icon(name, cls=""):
    p = {
        "heart":  '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21.2l7.8-7.7 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
        "users":  '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
        "home":   '<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
        "video":  '<path d="M23 7l-7 5 7 5V7z"/><rect x="1" y="5" width="15" height="14" rx="2"/>',
        "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
        "sun":    '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
        "leaf":   '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10z"/><path d="M2 21c0-3 1.85-5.36 5.08-6"/>',
        "phone":  '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .3 1.9.6 2.8a2 2 0 0 1-.4 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.5 2.8.6a2 2 0 0 1 1.8 2z"/>',
        "mail":   '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
        "pin":    '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
        "clock":  '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
        "check":  '<path d="M20 6 9 17l-5-5"/>',
        "card":   '<rect x="1" y="4" width="22" height="16" rx="2"/><path d="M1 10h22"/>',
        "book":   '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
        "chat":   '<path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8v.5z"/>',
    }[name]
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>')

# ===========================================================================
#  BUILDING BLOCKS
# ===========================================================================
def esc(t):
    return html.escape(t, quote=False)

def header(current):
    parts = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == current else ''
        parts.append(f'<li><a href="{href}"{cur}>{esc(label)}</a></li>')
    items = "".join(parts)
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">
      <svg class="brand__mark" viewBox="0 0 40 40" aria-hidden="true">
        <circle cx="20" cy="20" r="20" fill="#2E4A44"/>
        <text x="19" y="28.5" text-anchor="middle" font-family="Lora, Georgia, serif"
              font-size="23" font-weight="600" fill="#FBF9F5">C</text>
        <circle cx="29.5" cy="11.5" r="3.6" fill="#A8443E"/>
      </svg>
      <span>
        <span class="brand__name">{esc(SITE['name'])}</span>
        <span class="brand__sub">Indiana</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="Toggle navigation menu"><span></span></button>
    <nav class="nav" id="primary-nav" aria-label="Primary">
      <ul class="nav__list">{items}</ul>
      <a class="nav__portal" href="{SITE['portal_url']}" target="_blank" rel="noopener">Client Portal</a>
      <a class="btn btn--primary" href="#BOOK#">Book a Consultation</a>
    </nav>
  </div>
</header>"""

def footer():
    svc = "".join(f'<li><a href="{h}">{esc(l)}</a></li>' for h, l in SERVICE_PAGES)
    social_links = "".join(
        f'<li><a href="{url}" target="_blank" rel="noopener">{esc(label)}</a></li>'
        for label, url in SOCIALS)
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <span class="brand__name">{esc(SITE['name'])}</span>
        <p>Virtual, trauma-informed therapy for teens, adults, and seniors across Indiana. Led by Lilian Smith, LCSW.</p>
        <div class="crisis">
          <strong>In crisis right now?</strong>
          Call or text <a href="tel:988">988</a> for the Suicide &amp; Crisis Lifeline, or call 911.
          This website is not monitored for emergencies.
        </div>
      </div>
      <div>
        <h4>Services</h4>
        <ul>{svc}<li><a href="services.html">All Services</a></li></ul>
      </div>
      <div>
        <h4>Practice</h4>
        <ul>
          <li><a href="about.html">About Us</a></li>
          <li><a href="get-started.html">Getting Started</a></li>
          <li><a href="rates-insurance.html">Rates &amp; Insurance</a></li>
          <li><a href="faq.html">FAQ</a></li>
          <li><a href="blog.html">Blog</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:{SITE['phone_href']}">{esc(SITE['phone'])}</a></li>
          <li><a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a></li>
          <li><a href="{SITE['maps_url']}" target="_blank" rel="noopener">{esc(SITE['street'])}<br>{esc(SITE['city'])}, {SITE['state']} {SITE['zip']}</a></li>
          <li>{esc(SITE['hours'])}</li>
        </ul>
        <h4 style="margin-top:1.8em">Follow</h4>
        <ul class="footer-social">{social_links}
          <li><a href="{SITE['psych_today']}" target="_blank" rel="noopener">Psychology Today</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span data-year>2026</span> {esc(SITE['name'])}. All rights reserved.</span>
      <span><a href="privacy-policy.html">Privacy Policy</a> &nbsp;&middot;&nbsp; <a href="contact.html">Contact</a></span>
    </div>
  </div>
</footer>"""

def page(slug, title, description, body, jsonld=""):
    """Wrap body content in the full HTML document shell and write it to disk."""
    canonical = f'{SITE["domain"]}/{"" if slug == "index.html" else slug}'
    ld = f'\n<script type="application/ld+json">{jsonld}</script>' if jsonld else ""
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | {esc(SITE['name'])}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE['name'])}">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(description, quote=True)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE['domain']}/assets/img/session-individual.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2E4A44">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Ccircle cx='20' cy='20' r='20' fill='%232E4A44'/%3E%3Ctext x='19' y='28.5' text-anchor='middle' font-family='Georgia,serif' font-size='23' font-weight='600' fill='%23FBF9F5'%3EC%3C/text%3E%3Ccircle cx='29.5' cy='11.5' r='3.6' fill='%23A8443E'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,500;0,600;1,400;1,500&family=Poppins:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">{ld}
</head>
<body>
{header(slug)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""
    doc = doc.replace('href="#BOOK#"',
                      f'href="{SITE["booking_url"]}" target="_blank" rel="noopener"')
    with open(os.path.join(HERE, slug), "w", encoding="utf-8") as f:
        f.write(doc)
    return slug

# --- Reusable section helpers ---------------------------------------------
def hero(eyebrow, h1, para, img, alt, buttons):
    return f"""<section class="hero">
  <div class="hero__media"><img src="assets/img/{img}" alt="{html.escape(alt, quote=True)}" fetchpriority="high" width="1024" height="683"></div>
  <div class="wrap"><div class="hero__inner">
    <p class="eyebrow">{esc(eyebrow)}</p>
    <h1>{esc(h1)}</h1>
    <p>{esc(para)}</p>
    <div class="btn-row">{buttons}</div>
  </div></div>
</section>"""

def page_head(eyebrow, h1, para):
    return f"""<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">{esc(eyebrow)}</p>
    <h1>{esc(h1)}</h1>
    <p class="lede">{esc(para)}</p>
  </div>
</section>"""

def split(img, alt, eyebrow, h2, paras, reverse=False, extra=""):
    body = "".join(f"<p>{esc(p)}</p>" for p in paras)
    eb = f'<p class="eyebrow">{esc(eyebrow)}</p>' if eyebrow else ""
    rev = " split--reverse" if reverse else ""
    return f"""<div class="split{rev}">
  <div class="split__media"><img src="assets/img/{img}" alt="{html.escape(alt, quote=True)}" loading="lazy" width="1024" height="683"></div>
  <div class="split__body">{eb}<h2>{esc(h2)}</h2>{body}{extra}</div>
</div>"""

def cards(items, cols=3, hover=True):
    out = []
    for it in items:
        ic = f'<div class="card__icon">{icon(it["icon"])}</div>' if it.get("icon") else ""
        link = f'<a class="card__link" href="{it["href"]}">{esc(it.get("link_text","Learn more"))}</a>' if it.get("href") else ""
        cls = "card card--hover" if hover else "card"
        out.append(f'<div class="{cls}">{ic}<h3>{esc(it["title"])}</h3><p>{esc(it["body"])}</p>{link}</div>')
    return f'<div class="grid grid--{cols}">{"".join(out)}</div>'

def steps(items):
    out = []
    for i, it in enumerate(items, 1):
        out.append(f'<div class="card step"><div class="step__num">{i}</div>'
                   f'<h3>{esc(it["title"])}</h3><p>{esc(it["body"])}</p></div>')
    return f'<div class="grid grid--{min(len(items),4)}">{"".join(out)}</div>'

def faq_block(items):
    out = []
    for q, a in items:
        out.append(f'<details><summary>{esc(q)}</summary><div class="faq__body"><p>{esc(a)}</p></div></details>')
    return f'<div class="faq">{"".join(out)}</div>'

def faq_jsonld(items):
    import json
    return json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]
    }, ensure_ascii=False)

def quotes(items):
    out = []
    for text, who in items:
        out.append(f'<div class="quote"><p>{esc(text)}</p><cite>{esc(who)}</cite></div>')
    return f'<div class="grid grid--{min(len(items),3)}">{"".join(out)}</div>'

def cta(h2, para, primary=("#BOOK#", "Schedule an Appointment"), secondary=None):
    sec = f'<a class="btn btn--ghost" href="{secondary[0]}">{esc(secondary[1])}</a>' if secondary else ""
    return f"""<section class="cta">
  <div class="wrap">
    <h2>{esc(h2)}</h2>
    <p>{esc(para)}</p>
    <div class="btn-row"><a class="btn btn--primary" href="{primary[0]}">{esc(primary[1])}</a>{sec}</div>
  </div>
</section>"""

def section(inner, mod="", tight=False):
    cls = "section" + (" section--tight" if tight else "") + (f" section--{mod}" if mod else "")
    return f'<section class="{cls}"><div class="wrap">{inner}</div></section>'

def head_block(eyebrow, h2, para="", center=True):
    c = ' class="center narrow"' if center else ""
    eb = f'<p class="eyebrow">{esc(eyebrow)}</p>' if eyebrow else ""
    p = f'<p class="lede">{esc(para)}</p>' if para else ""
    wrapper = f'<div{c} style="margin-inline:auto;margin-bottom:52px">' if center else '<div style="margin-bottom:44px;max-width:70ch">'
    return f'{wrapper}{eb}<h2>{esc(h2)}</h2>{p}</div>'

# ===========================================================================
#  SHARED CONTENT
# ===========================================================================

# No testimonials appear anywhere on this site. The practice currently has zero
# published reviews, so any quote here would be fabricated. If real, consented client
# feedback is collected later, add it — until then the trust_block() below carries the
# credibility using verifiable facts instead.

SERVICE_CARDS = [
    {"icon": "heart", "title": "Individual Therapy",
     "body": "One-on-one support at your own pace. A place to explore personal challenges, build self-awareness, "
             "and work through anxiety, depression, grief, or life transitions.",
     "href": "individual-therapy.html", "link_text": "Explore individual therapy"},
    {"icon": "users", "title": "Couples Counseling",
     "body": "Improve communication, rebuild trust, and navigate change together. Personalized strategies for "
             "your relationship, grounded in a trauma-informed approach.",
     "href": "couples-counseling.html", "link_text": "Explore couples counseling"},
    {"icon": "home", "title": "Family Therapy",
     "body": "A safe space where every member is heard. Resolve conflict, strengthen relationships, and create "
             "healthier patterns as a family unit.",
     "href": "family-therapy.html", "link_text": "Explore family therapy"},
]

SPECIALTY_CARDS = [
    {"icon": "leaf", "title": "Grief Counseling",
     "body": "A compassionate space to process loss, name difficult emotions, and build new coping strategies "
             "with support at every step."},
    {"icon": "shield", "title": "Trauma Recovery",
     "body": "Trauma-informed sessions that move at your pace, helping you regain a sense of control, rebuild "
             "resilience, and look toward a hopeful future."},
    {"icon": "sun", "title": "Faith-Based Therapy",
     "body": "For clients who want it, counseling that integrates your spiritual beliefs and values into the "
             "healing process. Always optional, never assumed."},
]

WHY_US = [
    {"icon": "shield", "title": "Trauma-informed",
     "body": "We understand how trauma shapes the nervous system and the story you tell about yourself. Safety and "
             "pacing come first, always."},
    {"icon": "sun", "title": "Strengths-based",
     "body": "We start from what is already working in your life and build on it, rather than treating you as a list "
             "of problems to be fixed."},
    {"icon": "heart", "title": "Faith-aware, never forced",
     "body": "Faith can be part of your counseling if you want it to be. If not, that is welcome here too. You set "
             "the terms."},
    {"icon": "video", "title": "Virtual across Indiana",
     "body": "Every session happens securely by video, so care reaches you whether you are in Indianapolis, a small "
             "town, or somewhere without a therapist for fifty miles."},
]

def clinician_block():
    """Solo-practice bio block. Replaces the multi-person team grid."""
    bio = "".join(f"<p>{esc(x)}</p>" for x in CLINICIAN["bio"])
    return f'''<div class="split">
  <div class="split__media">
    <img src="assets/img/session-support.webp" alt="A counseling session in progress"
         loading="lazy" width="1024" height="683">
    <!-- TODO: swap in a real headshot of Lilian Smith -->
  </div>
  <div class="split__body">
    <p class="eyebrow">Meet Your Therapist</p>
    <h2>{esc(CLINICIAN["name"])}</h2>
    <p class="person__role">{esc(CLINICIAN["role"])}</p>
    {bio}
    <div class="btn-row">
      <a class="btn btn--primary" href="#BOOK#">Book a Session</a>
      <a class="btn btn--outline" href="{SITE["psych_today"]}" target="_blank" rel="noopener">Psychology Today Profile</a>
    </div>
  </div>
</div>'''


def trust_block():
    """Honest credibility markers. Used where invented testimonials used to sit."""
    return cards([
        {"icon": "shield", "title": "28+ Years of Experience",
         "body": "Lilian Smith is a Licensed Clinical Social Worker who has spent nearly three "
                 "decades helping people through anxiety, grief, trauma, and depression."},
        {"icon": "video", "title": "Fully Virtual, Statewide",
         "body": "Sessions happen securely by video from anywhere in Indiana. No commute, no "
                 "waiting room, no rearranging your whole day around one appointment."},
        {"icon": "users", "title": "Teens, Adults, and Seniors",
         "body": "Care is adapted to where you are in life, whether that is a teenager under "
                 "pressure, an adult in transition, or a senior facing loss and change."},
        {"icon": "card", "title": "Insurance Through Headway",
         "body": "Scheduling and billing run through Headway, which verifies your benefits up "
                 "front so you know your cost before the first session."},
    ], 4, hover=False)


GENERAL_FAQ = [
    ("How do I schedule an appointment?",
     "You can reach us by phone, by email, or through the contact form on this site. We aim to respond to every "
     "inquiry within one business day and will confirm your appointment promptly."),
    ("What happens in the first session?",
     "Your first session is mostly about getting to know each other. We will talk about what brings you to "
     "counseling, a little about your background, and any goals you have in mind. There is nothing you have to "
     "share before you are ready."),
    ("How long is a session, and how often will we meet?",
     "Sessions typically run 50 minutes. Many clients start with weekly appointments and adjust the frequency as "
     "they progress. We will find a rhythm that fits your needs and your schedule."),
    ("Is what I say confidential?",
     "Yes. Confidentiality is a core principle of counseling. What you share stays private, with a few narrow legal "
     "exceptions, such as a risk of serious harm to yourself or someone else. We go over those limits together in "
     "your first session so there are no surprises."),
    ("What issues do you work with?",
     "We support people navigating grief, anxiety, trauma, depression, relationship difficulties, and major life "
     "transitions. If we are not the right fit for what you are facing, we will help you find someone who is."),
    ("Do you accept insurance?",
     "We work with a number of insurance plans. Coverage varies, so it is best to confirm your mental health "
     "benefits with your provider. We are glad to help you understand your options and can provide documentation "
     "for reimbursement."),
    ("What if I feel nervous about starting?",
     "That is completely normal, and very common. This is a judgment-free space, and you set the pace. You do not "
     "need to have the right words or know where to begin."),
    ("Can I bring someone with me?",
     "Yes. If having a trusted person with you helps you feel more comfortable, they are welcome to join. Just let "
     "us know ahead of time so we can plan for it."),
    ("What if my therapist is not the right fit?",
     "Fit matters more than almost anything else in therapy. If you would prefer to work with someone else, tell "
     "us, and we will help make that transition respectfully. It is not something you need to apologize for."),
    ("What is your cancellation policy?",
     "Please give us at least 24 hours' notice when you need to cancel. That allows us to offer the time to another "
     "client who may need it. Life happens, so if you miss a session, reach out and we will find a new time."),
]

# ===========================================================================
#  PAGES
# ===========================================================================
def build_home():
    body = hero(
        "Your Path to Healing",
        "Virtual therapy across Indiana, from wherever you are",
        "Cardinal Counseling offers secure online therapy for teens, adults, and seniors anywhere in Indiana. "
        "Led by Lilian Smith, LCSW, with more than 28 years of experience helping people through anxiety, "
        "depression, grief, and trauma.",
        "session-individual.webp",
        "A client in conversation with a counselor during a therapy session",
        '<a class="btn btn--primary" href="#BOOK#">Schedule Now</a>'
        '<a class="btn btn--ghost" href="services.html">Explore Services</a>',
    )

    body += section(
        head_block("Specialized Counseling", "Support built around your life, not a template",
                   "Care for anxiety, depression, grief, and trauma, with faith-based counseling available for "
                   "clients who want it. Every session is virtual, private, and scheduled around your life.")
        + cards(SERVICE_CARDS, 3)
    )

    body += section(
        split("connection.webp",
              "Two women sitting together outdoors, smiling in conversation",
              "Why Cardinal Counseling",
              "Care that meets you where you are",
              ["Choosing a counselor is a real decision, and it is worth taking seriously. We are trauma-informed "
               "and strengths-based, which means we pay close attention to safety and pacing, and we build on what "
               "is already working in your life.",
               "Whether you are navigating grief, anxiety, or a personal transition, our team walks alongside you at "
               "a pace that belongs to you."],
              extra='<div class="btn-row"><a class="btn btn--outline" href="about.html">More About Our Practice</a></div>'),
        mod="sand"
    )

    body += section(head_block("Our Approach", "What you can expect from us") + cards(WHY_US, 4, hover=False))

    body += section(
        head_block("Why Cardinal", "What you can count on")
        + trust_block(), mod="cream"
    )

    body += cta("Take the first step toward healing",
                "Whether you are dealing with anxiety, grief, depression, or a major life transition, our team is "
                "ready to listen. Let us work together to find your path forward.",
                secondary=("get-started.html", "See How It Works"))

    body += section(
        head_block("Resources", "Latest insights and resources",
                   "Practical articles on managing anxiety, healing from trauma, and nurturing relationships, "
                   "written to support you between sessions.")
        + cards([
            {"icon": "book", "title": "Understanding Anxiety",
             "body": "What anxiety actually does in the body, and a handful of grounding techniques you can use "
                     "the moment it starts to rise.", "href": "blog.html", "link_text": "Read the blog"},
            {"icon": "leaf", "title": "Grief Has No Timeline",
             "body": "Why grief does not move in tidy stages, and how to make room for it without putting your "
                     "life on hold.", "href": "blog.html", "link_text": "Read the blog"},
            {"icon": "chat", "title": "Talking So You Are Heard",
             "body": "Small, specific changes to how you raise hard topics with a partner or family member.",
             "href": "blog.html", "link_text": "Read the blog"},
        ], 3)
    )

    ld = ('{"@context":"https://schema.org","@type":"MedicalBusiness","name":"' + SITE["name"] + '",'
          '"description":"Virtual trauma-informed therapy for teens, adults, and seniors across Indiana, led by Lilian Smith, LCSW.",'
          '"url":"' + SITE["domain"] + '","telephone":"' + SITE["phone"] + '",'
          '"email":"' + SITE["email"] + '","priceRange":"$$",'
          '"address":{"@type":"PostalAddress","streetAddress":"' + SITE["street"] + '",'
          '"addressLocality":"' + SITE["city"] + '","addressRegion":"' + SITE["state"] + '",'
          '"postalCode":"' + SITE["zip"] + '","addressCountry":"US"},'
          '"areaServed":{"@type":"State","name":"Indiana"},'
          '"medicalSpecialty":"Psychiatric",'
          '"founder":{"@type":"Person","name":"Lilian Smith","honorificSuffix":"LCSW"},'
          '"availableService":{"@type":"Service","serviceType":"Telehealth counseling"},'
          '"sameAs":[' + ','.join('"'+u+'"' for _, u in SOCIALS) + ']}')

    return page("index.html", "Virtual Therapy Across Indiana",
                "Online therapy for teens, adults, and seniors anywhere in Indiana. Anxiety, depression, grief, "
                "trauma, and faith-based counseling with Lilian Smith, LCSW. 28+ years of experience.", body, ld)


def build_about():
    body = page_head("About Our Practice", "Your path to healing begins here",
                     "Every journey is different. We offer a space where you can find the support and guidance you "
                     "need to navigate what life has put in front of you.")

    body += section(
        split("session-support.webp", "A counselor listening attentively while taking notes",
              "Our Mission", "Compassionate, trauma-informed care for every person who walks in",
              ["Our mission is to support individuals from all walks of life in a safe and understanding "
               "environment. We believe healing happens in relationship, at a pace the client sets.",
               "For clients who want it, we integrate faith into counseling as part of a holistic approach to "
               "growth. For those who do not, that is equally welcome. The choice is always yours."])
    )

    body += section(head_block("Why Choose Us", "What makes our approach different") + cards(WHY_US, 4, hover=False), mod="sand")

    body += section(
        clinician_block()
    )

    body += section(
        split("faith-based.webp", "Hands raised toward a cross at sunrise",
              "Healing Through Connection", "A journey of growth and commitment to care",
              ["Our practice began with a simple vision: to provide real, compassionate support for people "
               "navigating the hardest parts of life. Over the years we have grown, but that starting point has "
               "not changed.",
               "Each milestone since has strengthened our commitment to helping individuals, couples, and families "
               "find the support they deserve, close to home."],
              reverse=True),
        mod="cream"
    )

    body += section(head_block("Why Cardinal", "What you can count on") + trust_block())

    body += cta("Ready to talk to someone?",
                "Reaching out is often the hardest part. We will make the rest as straightforward as we can.")

    return page("about.html", "About Our Practice",
                "Meet the trauma-informed, strengths-based counseling team at Cardinal Counseling in Indianapolis, "
                "Indiana. Learn about our mission, approach, and clinicians.", body)


def build_services():
    body = page_head("Our Services", "Welcome to your safe space",
                     "Whether you are navigating grief, anxiety, or a season of transition, we are here to help you "
                     "feel heard and understood. Explore how our strengths-based, trauma-informed approach can help.")

    body += section(head_block("Core Services", "Counseling for individuals, couples, and families") + cards(SERVICE_CARDS, 3))

    body += section(
        split("session-individual.webp", "A client speaking with a therapist in a bright office",
              "Individual Therapy", "A supportive space that belongs to you",
              ["Individual therapy is tailored to you. It is a place to explore personal challenges, build "
               "self-awareness, and work toward healing in one-on-one sessions that respect your pace.",
               "Our approach emphasizes empathy and non-judgment. By combining trauma-informed and faith-aware "
               "practice, we create a continuum of care that builds trust over time."],
              extra='<div class="btn-row"><a class="btn btn--outline" href="individual-therapy.html">Individual Therapy</a></div>'),
        mod="sand"
    )

    body += section(
        split("connection.webp", "Two people in warm conversation",
              "Couples Counseling", "Understanding relationship dynamics",
              ["We focus on improving communication and rebuilding trust, with strategies shaped around your "
               "particular circumstances rather than a generic script.",
               "Dedicated sessions help couples manage transitions like parenthood, career change, or loss, "
               "building coping skills and adaptability so partners can support each other through the ups and "
               "the downs."],
              reverse=True,
              extra='<div class="btn-row"><a class="btn btn--outline" href="couples-counseling.html">Couples Counseling</a></div>')
    )

    body += section(
        split("grief-comfort.webp", "A hand resting supportively on an older person's shoulder",
              "Family Therapy", "A space where everyone gets to be heard",
              ["Family therapy improves communication, resolves conflict, and strengthens relationships. Working "
               "together, families can rebuild trust and create healthier patterns.",
               "Through guided conversation, family members learn to share feelings openly, which tends to lead to "
               "deeper understanding among everyone in the room."],
              extra='<div class="btn-row"><a class="btn btn--outline" href="family-therapy.html">Family Therapy</a></div>'),
        mod="sand"
    )

    body += section(head_block("Specialized Support", "Focused areas of care") + cards(SPECIALTY_CARDS, 3))

    body += cta("Take the first step toward healing",
                "Not sure which service fits? Reach out and we will help you figure it out, with no pressure "
                "to commit.")

    return page("services.html", "Counseling Services",
                "Individual therapy, couples counseling, family therapy, grief counseling, trauma recovery, and "
                "faith-based therapy at Cardinal Counseling in Indiana.", body)


def build_individual():
    faqs = [
        ("What happens in the first session?",
         "We will talk through your concerns and what brought you to therapy. It is a chance to get to know each "
         "other and set some early goals together, in a space where nothing is required of you."),
        ("How do I know if counseling is right for me?",
         "If you are feeling overwhelmed, anxious, or uncertain about your situation, counseling can help. It is a "
         "supportive space to explore what you are feeling and gain some clarity."),
        ("Is my information private?",
         "Your privacy matters. Sessions are confidential and your information is protected. There are narrow legal "
         "limits to confidentiality, which we will walk through in your first session."),
        ("What if I cannot afford therapy right now?",
         "We know therapy is an investment. Please reach out to talk through flexible payment options or sliding "
         "scale availability. We would rather have the conversation than have you go without support."),
        ("How often would we meet?",
         "It depends on what you need. Many people start weekly and adjust as they progress. We will decide together "
         "and revisit it as things change."),
        ("Can I bring someone with me?",
         "Yes. If a trusted person helps you feel safer or more comfortable, they are welcome to come along."),
    ]
    body = hero("Healing Through Understanding", "Compassionate counseling tailored to you",
                "Together we will navigate life's challenges, explore what matters to you, and build a path forward. "
                "The first step is often the hardest, and you do not have to take it alone.",
                "session-individual.webp", "A person in an individual therapy session",
                '<a class="btn btn--primary" href="contact.html">Get Started</a>'
                '<a class="btn btn--ghost" href="rates-insurance.html">Rates &amp; Insurance</a>')

    body += section(
        split("session-support.webp", "A therapist listening to a client",
              "Therapy With Heart", "Your story is the starting point",
              ["Every person carries a unique history. In therapy, your experiences are taken seriously, and "
               "together we work through grief, anxiety, depression, or transition at a pace you control.",
               "Individual therapy helps you explore personal challenges, deepen self-awareness, and find language "
               "for things that have been hard to name. There is no script and no rush."])
    )

    body += section(head_block("Common Focus Areas", "What we work on together") + cards([
        {"icon": "leaf", "title": "Anxiety &amp; Overwhelm",
         "body": "Practical tools for managing anxious thinking, plus space to understand where it comes from and "
                 "what keeps it going."},
        {"icon": "heart", "title": "Grief &amp; Loss",
         "body": "Support for processing loss on your own timeline, without pressure to move on before you are ready."},
        {"icon": "shield", "title": "Trauma &amp; Its Aftermath",
         "body": "Trauma-informed work focused on safety, stability, and gradually restoring your sense of control."},
        {"icon": "sun", "title": "Depression &amp; Low Mood",
         "body": "Gentle, structured support to help you re-engage with the parts of life that have felt out of reach."},
        {"icon": "users", "title": "Life Transitions",
         "body": "Career change, becoming a parent, divorce, an empty nest, or a move. Change is hard even when it "
                 "is good."},
        {"icon": "chat", "title": "Self-Worth &amp; Identity",
         "body": "Space to examine the stories you tell about yourself and decide which ones are actually true."},
    ], 3), mod="sand")

    body += section(clinician_block())

    body += section(head_block("Why Cardinal", "What you can count on") + trust_block(), mod="cream")

    body += section(head_block("Questions", "Frequently asked questions",
                               "Your questions matter to us. Here are the ones we hear most often.")
                    + faq_block(faqs)
                    + '<div class="center" style="margin-top:40px"><p>Still unsure about something?</p>'
                      '<div class="btn-row"><a class="btn btn--outline" href="contact.html">Reach Out</a></div></div>')

    body += cta("Take the first step toward healing",
                "Your journey to better mental health starts with a single step. Whatever you are carrying, you are "
                "not carrying it alone.")

    return page("individual-therapy.html", "Individual Therapy",
                "One-on-one counseling in Indiana for anxiety, depression, grief, trauma, and life transitions. "
                "Trauma-informed individual therapy at your own pace.", body, faq_jsonld(faqs))


def build_couples():
    faqs = [
        ("How long is a session?",
         "Sessions typically last about 50 minutes, which gives room for a real discussion without anyone feeling "
         "rushed. We can adjust timing based on what you both need."),
        ("Is what we discuss confidential?",
         "Yes. What you share in sessions stays between us, with a few narrow legal exceptions. That confidentiality "
         "is what makes honest conversation possible."),
        ("What happens in our first session?",
         "The first session is a chance to share your story and talk about what you each hope counseling will do. "
         "It is also a chance to see whether this feels like the right fit."),
        ("How often should we meet?",
         "Many couples find weekly sessions helpful, especially at the start. We will talk about what works for your "
         "situation and your schedules."),
        ("What if we disagree during a session?",
         "Disagreement is part of the process, not a sign that it is failing. We will work through those moments "
         "together, focused on understanding each other's perspective and finding common ground."),
        ("What if only one of us wants to come?",
         "That is more common than you would think, and it is still worth starting. Individual work can shift a "
         "relationship, and your partner may join later if they choose to."),
    ]
    body = hero("Support for Every Step", "Find comfort and healing here, together",
                "Counseling that helps couples communicate honestly, rebuild trust, and move through change side by "
                "side rather than against each other.",
                "connection.webp", "Two people sitting together in conversation",
                '<a class="btn btn--primary" href="#BOOK#">Schedule Now</a>'
                '<a class="btn btn--ghost" href="faq.html">Common Questions</a>')

    body += section(
        split("session-individual.webp", "A couple speaking with a counselor",
              "Strengthening Your Connection", "Understanding what is really going on between you",
              ["Our counseling focuses on improving communication and rebuilding trust, using strategies matched to "
               "your circumstances rather than a one-size-fits-all model.",
               "With a trauma-informed approach, we create a space where both partners can explore feelings and "
               "experiences without one person becoming the problem to be solved."])
    )

    body += section(head_block("Benefits", "Discover the benefits of couples counseling") + cards([
        {"icon": "chat", "title": "Communication That Lands",
         "body": "Learn how to raise hard topics in a way your partner can actually hear, and how to listen without "
                 "immediately defending."},
        {"icon": "shield", "title": "Rebuilding Trust",
         "body": "Structured, paced work for couples recovering from a breach of trust, focused on repair rather "
                 "than relitigating the past."},
        {"icon": "users", "title": "Navigating Life Changes",
         "body": "Parenthood, job changes, relocation, illness. We build coping skills and adaptability so you can "
                 "support each other through transition."},
        {"icon": "heart", "title": "Emotional Intimacy",
         "body": "Move past logistics and roommate mode. We help couples rebuild closeness and mutual understanding."},
        {"icon": "sun", "title": "Building on Strengths",
         "body": "Strengths-based therapy that names what is already working in your relationship and deliberately "
                 "builds on it."},
        {"icon": "leaf", "title": "Conflict Without Damage",
         "body": "Disagreement is inevitable. We work on having it in a way that does not leave lasting damage "
                 "behind."},
    ], 3), mod="sand")

    body += section(head_block("Why Cardinal", "What you can count on")
                    + trust_block(), mod="cream")

    body += section(head_block("Common Questions", "Understanding couples counseling") + faq_block(faqs))

    body += cta("Take the first step together",
                "Scheduling is simple, and starting does not commit you to anything beyond a conversation. Let us "
                "find the path that is right for the two of you.")

    return page("couples-counseling.html", "Couples Counseling",
                "Couples counseling in Indiana focused on communication, rebuilding trust, and navigating life "
                "transitions together. Trauma-informed care for partners.", body, faq_jsonld(faqs))


def build_family():
    faqs = [
        ("What should we expect from the first session?",
         "Choosing family therapy is a significant step. In the first session you will have the chance to discuss "
         "your concerns in a safe environment, and your therapist will guide the conversation so no one has to "
         "carry it alone."),
        ("How do family sessions actually work?",
         "Sessions are structured but flexible, so each family member has room to speak. Together we identify goals, "
         "explore the sticking points, and develop practical strategies for communicating better."),
        ("Is family therapy only for families in crisis?",
         "Not at all. It helps with open conflict, but it is equally useful for families adjusting to change or "
         "simply wanting to strengthen their relationships. It is a place to reconnect."),
        ("What if we want different things from therapy?",
         "That is common, and it is workable. We can address those differing perspectives directly and find common "
         "ground while still respecting each person's individual needs."),
        ("How can we prepare for our sessions?",
         "Give some thought beforehand to the specific challenges you want to raise, or the goals you have in mind. "
         "A little reflection tends to make the time together far more useful."),
        ("Do all family members have to attend every session?",
         "No. Attendance can flex depending on what we are working on. Some sessions involve everyone, others focus "
         "on a smaller group or an individual."),
    ]
    body = hero("Find Peace Here", "Supporting your family's journey to healing",
                "A safe space where every member of the family gets to explore their thoughts and feelings, and where "
                "the goal is understanding rather than winning.",
                "grief-comfort.webp", "A supportive hand resting on a family member's shoulder",
                '<a class="btn btn--primary" href="contact.html">Get Started</a>'
                '<a class="btn btn--ghost" href="services.html">All Services</a>')

    body += section(
        split("session-support.webp", "A family therapy session in progress",
              "Healing Together", "How family therapy can help",
              ["Family therapy offers a space where everyone is heard. It improves communication, resolves conflict, "
               "and strengthens relationships that may have gotten stuck in old patterns.",
               "Working together, families rebuild trust and start to understand each other again. Through guided "
               "conversation, members learn to share feelings openly, which tends to change the dynamic at home."])
    )

    body += section(head_block("Benefits", "The positive impact of family therapy") + cards([
        {"icon": "chat", "title": "Better Communication",
         "body": "Practical tools for talking through hard subjects without the conversation escalating or shutting "
                 "down entirely."},
        {"icon": "heart", "title": "Empathy and Respect",
         "body": "A compassionate approach that helps family members hear each other's experience rather than just "
                 "their own."},
        {"icon": "shield", "title": "Resolving Conflict",
         "body": "Structured support for working through recurring arguments and finding resolutions that hold."},
        {"icon": "home", "title": "Navigating Transition",
         "body": "Support during divorce, loss, blending families, a new diagnosis, or a child leaving home."},
        {"icon": "users", "title": "Stronger Connections",
         "body": "Rebuild the bonds that daily stress has worn down, and create new patterns that actually last."},
        {"icon": "sun", "title": "Tailored to Your Family",
         "body": "Sessions are shaped around your family's needs in a trauma-informed, faith-aware space."},
    ], 3), mod="sand")

    body += section(clinician_block())

    body += section(head_block("Why Cardinal", "What you can count on")
                    + trust_block(), mod="cream")

    body += section(head_block("Common Questions", "Answers about family therapy") + faq_block(faqs))

    body += cta("Ready to take the next step?",
                "If your family is feeling stuck, overwhelmed, or just not talking the way you used to, reaching out "
                "can be the most important thing you do this month.")

    return page("family-therapy.html", "Family Therapy",
                "Family therapy in Indiana to improve communication, resolve conflict, and strengthen relationships. "
                "A safe space where every family member is heard.", body, faq_jsonld(faqs))


def build_get_started():
    body = page_head("Getting Started", "Welcome to our safe space",
                     "Starting counseling can feel like a big unknown. Here is exactly what the process looks like, "
                     "so there are fewer surprises and less to worry about.")

    body += section(head_block("How It Works", "Four steps, start to finish",
                               "Most people are in their first session within a week or two of reaching out.")
                    + steps([
        {"title": "Reach out", "body": "Call, email, or send the contact form. Tell us as much or as little as you "
                                       "want. There is no intake interrogation at this stage."},
        {"title": "Free consultation", "body": "We will talk briefly about what you are looking for and answer your "
                                               "questions, so you can decide whether we are the right fit before "
                                               "committing to anything."},
        {"title": "Get matched", "body": "We pair you with the clinician best suited to what you are working on and "
                                         "find a time that fits your schedule, including evenings on Thursdays."},
        {"title": "Your first session", "body": "Fifty minutes to talk through what brought you here and set some "
                                                "early goals together. You set the pace throughout."},
    ]))

    body += section(
        split("telehealth-session.webp", "A counselor meeting with a client over a video call",
              "Online Counseling", "In person, or from wherever you are",
              ["Meet us at the Indianapolis office, or connect by secure video from anywhere in Indiana. Telehealth "
               "sessions run the same length and follow the same structure as in-person appointments.",
               "All you need is a private space and a reliable connection. We will send a secure link before your "
               "appointment, with no account or app to set up."],
              reverse=True),
        mod="sand"
    )

    body += section(head_block("Between Sessions", "Secure messaging and support") + cards([
        {"icon": "chat", "title": "Secure Messaging",
         "body": "Reach your clinician between appointments for scheduling and brief check-ins through a private, "
                 "encrypted channel. Not monitored for emergencies."},
        {"icon": "clock", "title": "Flexible Scheduling",
         "body": "Weekday appointments from 9 AM to 6 PM, with evening slots on Thursdays for people who cannot "
                 "step away during the workday."},
        {"icon": "card", "title": "Clear, Upfront Fees",
         "body": "You will know the cost before your first session. No surprise billing, and we will help you "
                 "understand what your insurance covers."},
    ], 3))

    body += section(
        '<div class="notice"><strong>If you are in crisis, do not wait for an appointment.</strong> '
        'Call or text <a href="tel:988">988</a> to reach the Suicide &amp; Crisis Lifeline, available 24 hours a day, '
        'or call 911. This website and our messaging system are not monitored for emergencies.</div>',
        tight=True
    )

    body += cta("Schedule your appointment today",
                "Your journey toward healing starts here. We are here to listen and help you find the right path "
                "forward.",
                secondary=("rates-insurance.html", "See Rates & Insurance"))

    return page("get-started.html", "Getting Started",
                "What to expect when starting counseling at Cardinal Counseling: free consultation, matching with a "
                "clinician, first session, telehealth options, and scheduling.", body)


def build_rates():
    faqs = [
        ("How much does a session cost?",
         "Contact us for current session rates. We will give you a clear number before your first appointment, and "
         "there is no surprise billing afterward."),
        ("Do you offer a sliding scale?",
         "We hold a limited number of reduced-fee slots for clients experiencing financial hardship. Availability "
         "changes, so please ask. We would rather have the conversation than have you go without care."),
        ("What payment methods do you accept?",
         "We accept major credit and debit cards, HSA and FSA cards, and payment through your insurance provider "
         "where applicable. We will go over your options when you schedule."),
        ("Which insurance plans do you accept?",
         "Cardinal Counseling is in network with Aetna, Anthem, Cigna, and Optum. Private pay is also available. "
         "Benefits are verified through Headway before your first session."),
        ("How do I check my insurance coverage?",
         "Call the member services number on the back of your insurance card and ask about your outpatient mental "
         "health benefits, including your copay, deductible, and whether you need a referral. We are glad to help "
         "you make sense of the answer."),
        ("What if you are out of network with my plan?",
         "Many plans reimburse a portion of out-of-network care. We can provide a superbill, an itemized receipt, "
         "that you submit to your insurer for reimbursement."),
        ("What is your cancellation policy?",
         "We ask for at least 24 hours' notice so the time can be offered to another client. Late cancellations and "
         "missed appointments may be billed at the full session rate."),
    ]
    body = page_head("Rates &amp; Insurance", "Embrace your journey to wellness",
                     "We believe cost should be as transparent as possible, and never the reason someone puts off "
                     "getting help. Here is how payment and insurance work at our practice.")

    body += section(head_block("Payment", "Our payment options") + cards([
        {"icon": "card", "title": "Private Pay",
         "body": "Pay directly by credit card, debit card, HSA, or FSA. Private pay keeps your care entirely between "
                 "you and your clinician, with no diagnosis reported to an insurer."},
        {"icon": "shield", "title": "Insurance",
         "body": "We are in network with Aetna, Anthem, Cigna, and Optum. Benefits are verified through Headway "
                 "before your first session, so you know your cost up front."},
        {"icon": "heart", "title": "Sliding Scale",
         "body": "A limited number of reduced-fee appointments are available for clients experiencing financial "
                 "hardship. Ask us about current availability."},
    ], 3))

    body += section(
        '<div class="split"><div class="split__body">'
        '<p class="eyebrow">Insurance Providers</p>'
        '<h2>Checking your coverage</h2>'
        '<p>Your mental health coverage matters to us, and we accept a variety of plans to make care more '
        'accessible. Because networks change, the fastest way to confirm your benefits is to call the number on '
        'the back of your insurance card and ask about outpatient mental health coverage.</p>'
        '<p>If you are unsure about your insurance details or what any of it means, reach out. We do this every '
        'day and are glad to walk you through it.</p>'
        '<div class="btn-row"><a class="btn btn--primary" href="contact.html">Ask About Your Coverage</a></div>'
        '</div><div class="split__body">'
        '<div class="notice"><strong>Before your first session, ask your insurer:</strong>'
        '<ul style="margin:.8em 0 0;padding-left:1.1em">'
        '<li>Do I have outpatient mental health benefits?</li>'
        '<li>What is my copay per session?</li>'
        '<li>Have I met my deductible this year?</li>'
        '<li>Do I need a referral from my primary care doctor?</li>'
        '<li>Is telehealth covered at the same rate?</li>'
        '</ul></div></div></div>',
        mod="sand"
    )

    body += section(head_block("Common Questions", "Answers about cost and coverage") + faq_block(faqs))

    body += cta("Take the first step toward healing",
                "Whether you are facing grief, anxiety, or simply need someone to talk to, we are here. Take a moment "
                "for yourself today.")

    return page("rates-insurance.html", "Insurance &amp; Fees",
                "Cardinal Counseling accepts Aetna, Anthem, Cigna, and Optum, plus private pay. Benefits verified "
                "through Headway before your first session.", body, faq_jsonld(faqs))


def build_faq():
    extra = [
        ("What is individual therapy?",
         "Individual therapy focuses on personal growth and self-discovery. It is a private space to explore your "
         "thoughts and feelings and work through challenges one-on-one, whether that is anxiety, depression, or a "
         "period of transition."),
        ("What is couples therapy?",
         "Couples therapy works on the dynamic between partners. Through dialogue guided by a therapist, couples "
         "address misunderstandings, improve communication, and work toward repair."),
        ("What is family therapy?",
         "Family therapy involves working together as a unit to improve communication and resolve conflict. It is "
         "often helpful during transitions such as divorce, loss, or blending households."),
        ("What are your therapists' qualifications?",
         "All of our clinicians have significant training and experience in mental health counseling, and we "
         "prioritize ongoing education and supervision so the care you receive stays current."),
        ("How long does therapy usually last?",
         "It varies. Some clients find relief within a handful of sessions, others benefit from longer-term work. "
         "Your therapist will build a plan with you and revisit it as things change."),
        ("Do you offer online sessions?",
         "Yes. Secure telehealth appointments are available to clients located anywhere in Indiana, and follow the "
         "same structure and length as in-person sessions."),
    ]
    all_faqs = GENERAL_FAQ + extra
    body = page_head("Frequently Asked Questions", "Your questions, answered",
                     "Answers to the questions we hear most about counseling, confidentiality, scheduling, and cost. "
                     "If you do not see yours here, just ask.")

    body += section(faq_block(all_faqs))

    body += section(
        '<div class="center narrow" style="margin-inline:auto">'
        '<h2>Still have questions?</h2>'
        '<p class="lede">If you did not find what you were looking for, reach out directly. We are happy to talk '
        'it through, and asking costs nothing.</p>'
        '<div class="btn-row"><a class="btn btn--primary" href="contact.html">Contact Us</a>'
        '<a class="btn btn--outline" href="get-started.html">See How It Works</a></div></div>',
        mod="sand"
    )

    body += cta("Ready to take the next step?",
                "If you are ready to explore counseling, we invite you to schedule an appointment. We can work "
                "toward understanding and healing together.")

    return page("faq.html", "Frequently Asked Questions",
                "Answers about counseling sessions, confidentiality, insurance, scheduling, and what to expect at "
                "Cardinal Counseling in Indiana.", body, faq_jsonld(all_faqs))


def build_blog():
    posts = [
        ("Understanding Anxiety and What Helps",
         "Anxiety is not a character flaw, and it is not something you can simply decide to stop. A look at what is "
         "happening in the body and a few grounding techniques that work in the moment.", "Anxiety"),
        ("Grief Does Not Move in Stages",
         "The idea that grief proceeds through five tidy stages has been widely misunderstood. What the research "
         "actually suggests, and how to make room for loss without putting your life on hold.", "Grief"),
        ("Talking So Your Partner Can Hear You",
         "Small, specific changes to how you raise a hard topic can change how it lands. Practical language for "
         "difficult conversations at home.", "Relationships"),
        ("What Trauma-Informed Care Actually Means",
         "The phrase gets used a lot. Here is what it means in practice, and what it should look like when you are "
         "sitting in the room.", "Trauma"),
        ("Building a Self-Care Practice That Sticks",
         "Why most self-care advice fails, and how to build small routines that survive a hard week.", "Wellness"),
        ("When to Consider Family Therapy",
         "Signs that the pattern at home is bigger than any one person, and what a first family session looks like.",
         "Family"),
    ]
    body = page_head("Blog &amp; Resources", "Discover your path to healing",
                     "Articles offering insight, support, and practical tools for your mental health journey, written "
                     "by our clinicians.")

    cards_html = "".join(
        f'<div class="card card--hover"><p class="person__role">{esc(tag)}</p>'
        f'<h3>{esc(title)}</h3><p>{esc(summary)}</p>'
        f'<span class="card__link" style="color:var(--muted)">Coming soon</span></div>'
        for title, summary, tag in posts
    )
    body += section(head_block("Featured", "Explore our articles",
                               "Carefully selected pieces covering coping strategies, self-care, relationships, and "
                               "recovery.")
                    + f'<div class="grid grid--3">{cards_html}</div>')

    body += section(
        '<div class="center narrow" style="margin-inline:auto">'
        '<p class="eyebrow">Newsletter</p><h2>Stay connected with us</h2>'
        '<p class="lede">Join our community and receive occasional updates, tips, and resources to support your '
        'mental well-being. No spam, and you can unsubscribe at any time.</p>'
        '</div>'
        '<div class="form" style="max-width:560px;margin:36px auto 0">'
        '<!-- TODO: point action= at your newsletter provider (Mailchimp, Buttondown, ConvertKit, etc.) -->'
        '<form action="#" method="post">'
        '<div class="field"><label for="nl-name">Your name</label>'
        '<input type="text" id="nl-name" name="name" autocomplete="name"></div>'
        '<div class="field"><label for="nl-email">Your email <span class="req">*</span></label>'
        '<input type="email" id="nl-email" name="email" required autocomplete="email"></div>'
        '<button class="btn btn--primary" type="submit">Sign Up</button>'
        '<p class="field-hint">We will never share your address. Unsubscribe anytime.</p>'
        '</form></div>',
        mod="sand"
    )

    body += cta("Prefer to talk to someone directly?",
                "Reading helps, but it is not the same as being heard. We are here when you are ready.")

    return page("blog.html", "Blog &amp; Resources",
                "Articles and resources on anxiety, grief, trauma, relationships, and self-care from the clinicians "
                "at Cardinal Counseling.", body)


def build_contact():
    faqs = [
        ("What is the best way to reach you?",
         "You can reach us by phone, by email, or through the contact form on this page. We aim to respond to every "
         "inquiry within one business day."),
        ("What are your office hours?",
         "Our office is open Monday through Friday from 9 AM to 6 PM. We also offer evening appointments on "
         "Thursdays for clients who cannot step away during the workday."),
        ("How do I schedule an appointment?",
         "Use the form on this page, or call the office during business hours. We will get back to you to confirm a "
         "time that works."),
        ("What if I need to cancel?",
         "Please give us at least 24 hours' notice so we can offer the time to someone else who needs it."),
        ("Do you accept insurance?",
         "We accept several insurance plans. Contact the office for details about coverage and payment options, or "
         "see our rates and insurance page."),
    ]
    action = SITE["form_action"] or f'mailto:{SITE["email"]}'
    method = "post" if SITE["form_action"] else "post"
    enctype = '' if SITE["form_action"] else ' enctype="text/plain"'

    form = f'''<div class="form">
  <h3 style="margin-top:0">Send us a message</h3>
  <p class="field-hint" style="margin-bottom:24px">We respond to most messages within one business day.</p>
  <!-- TODO: set SITE["form_action"] in build.py to your form endpoint, then re-run build.py.
       See README.md for free options (Cloudflare Pages Functions, Formspree, Basin, Web3Forms). -->
  <form action="{action}" method="{method}"{enctype}>
    <div class="field">
      <label for="c-name">Your name <span class="req">*</span></label>
      <input type="text" id="c-name" name="name" required autocomplete="name">
    </div>
    <div class="field">
      <label for="c-email">Email address <span class="req">*</span></label>
      <input type="email" id="c-email" name="email" required autocomplete="email">
    </div>
    <div class="field">
      <label for="c-phone">Phone number</label>
      <input type="tel" id="c-phone" name="phone" autocomplete="tel">
    </div>
    <div class="field">
      <label for="c-service">What are you interested in?</label>
      <select id="c-service" name="service">
        <option>Not sure yet</option>
        <option>Individual therapy</option>
        <option>Couples counseling</option>
        <option>Family therapy</option>
        <option>Grief counseling</option>
        <option>Trauma recovery</option>
        <option>Faith-based therapy</option>
        <option>Question about rates or insurance</option>
      </select>
    </div>
    <div class="field">
      <label for="c-message">How can we help? <span class="req">*</span></label>
      <textarea id="c-message" name="message" required></textarea>
      <p class="field-hint">Please do not include sensitive medical details in this form.</p>
    </div>
    <button class="btn btn--primary" type="submit">Send Message</button>
  </form>
</div>'''

    info = f'''<div>
  <p class="eyebrow">Here to Help</p>
  <h2>Get in touch</h2>
  <p class="lede">We are here to listen and support you. Whether you are dealing with anxiety, grief, or a life
  transition, our team is ready to help you take the next step.</p>
  <ul class="info-list" style="margin-top:34px">
    <li>{icon("phone")}<div><strong>Phone</strong><a href="tel:{SITE['phone_href']}">{esc(SITE['phone'])}</a></div></li>
    <li>{icon("mail")}<div><strong>Email</strong><a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a></div></li>
    <li>{icon("pin")}<div><strong>Office</strong><a href="https://www.google.com/maps/search/?api=1&amp;query={SITE['maps_query']}" target="_blank" rel="noopener">{esc(SITE['street'])}<br>{esc(SITE['city'])}, {SITE['state']} {SITE['zip']}</a></div></li>
    <li>{icon("clock")}<div><strong>Hours</strong>{esc(SITE['hours'])}</div></li>
  </ul>
  <div class="btn-row">
    <a class="btn btn--outline" href="https://www.google.com/maps/search/?api=1&amp;query={SITE['maps_query']}" target="_blank" rel="noopener">Get Directions</a>
  </div>
  <div class="notice" style="margin-top:30px">
    <strong>If this is an emergency, please do not use this form.</strong>
    Call or text <a href="tel:988">988</a> for the Suicide &amp; Crisis Lifeline, or call 911.
    Messages sent here are not monitored around the clock.
  </div>
</div>'''

    body = page_head("Contact", "Let's connect today",
                     "Whether you are dealing with anxiety, grief, or a season of transition, our team is ready to "
                     "listen. Reaching out is the first step, and it does not commit you to anything.")

    body += section(f'<div class="contact-grid">{info}{form}</div>')

    body += section(
        '<div class="center narrow" style="margin-inline:auto;margin-bottom:36px">'
        '<p class="eyebrow">Visit Us</p><h2>Find our office</h2></div>'
        f'<div style="border-radius:var(--radius-lg);overflow:hidden;box-shadow:var(--shadow-md);border:1px solid var(--line)">'
        f'<iframe title="Map showing the location of {esc(SITE["name"])}" '
        f'src="https://www.google.com/maps?q={SITE["maps_query"]}&amp;output=embed" '
        f'width="100%" height="420" style="border:0;display:block" loading="lazy" '
        f'referrerpolicy="no-referrer-when-downgrade"></iframe></div>',
        mod="sand"
    )

    body += section(head_block("Common Questions", "Questions about reaching us") + faq_block(faqs))

    body += cta("Ready to find your path forward?",
                "We understand that seeking support can feel overwhelming. Whenever you are ready, we are here.",
                primary=(f'tel:{SITE["phone_href"]}', f'Call {SITE["phone"]}'))

    return page("contact.html", "Contact Us",
                f"Contact Cardinal Counseling in {SITE['city']}, Indiana. Call {SITE['phone']}, email us, or send a "
                "message to schedule a counseling appointment.", body, faq_jsonld(faqs))


def build_privacy():
    updated = datetime.date.today().strftime("%B %d, %Y")
    body = page_head("Privacy Policy", "Understanding our commitment to your privacy",
                     "How we collect, use, and protect your information, in plain language.")

    body += section(f'''<div class="prose">
<div class="notice" style="margin-bottom:36px">
<strong>Template notice.</strong> This policy is a starting point, not legal advice. A counseling practice handling
protected health information has obligations under HIPAA and applicable Indiana law that go beyond what a website
privacy policy covers, including a separate Notice of Privacy Practices. Have this reviewed by a qualified attorney
before publishing.
</div>

<p style="color:var(--muted);font-size:.92rem"><em>Last updated: {updated}</em></p>

<p>At {esc(SITE['name'])}, we prioritize your privacy and understand how vital it is to create a safe space for your
healing journey. This policy outlines how we collect, use, and protect your information, so you can focus on what
actually matters, which is your well-being.</p>

<h2>Information we collect</h2>
<p>We collect personal information you choose to give us, such as your name, contact details, and any background you
share when you get in touch or become a client. We also collect limited non-personal data about how visitors use this
website, which helps us improve it.</p>
<ul>
  <li><strong>Information you provide directly:</strong> name, email address, phone number, and the content of any
      message you send us through this site.</li>
  <li><strong>Clinical records:</strong> if you become a client, we maintain treatment records as required by law and
      professional standards. These are protected health information and are handled separately from this website.</li>
  <li><strong>Website usage data:</strong> basic, aggregated information such as pages visited and general location,
      used only to understand how the site is performing.</li>
</ul>

<h2>How we use your information</h2>
<p>We use the information you give us to respond to your inquiries, schedule and provide counseling services, handle
billing and insurance where applicable, and meet our legal and professional obligations. We do not sell your personal
information, and we do not share it for advertising purposes.</p>

<h2>Confidentiality of counseling services</h2>
<p>What you share in session is confidential and protected by law. There are narrow exceptions where disclosure is
legally required, including a serious risk of harm to yourself or another person, suspected abuse or neglect of a
child or dependent adult, or a valid court order. Your clinician will review these limits with you at the start of
treatment.</p>

<h2>How we protect your information</h2>
<p>We use administrative, technical, and physical safeguards to protect personal information from unauthorized access,
including secure systems for scheduling, telehealth, and record keeping. No method of transmission over the internet
is completely secure, so please avoid sending sensitive clinical details through the website contact form or by
ordinary email.</p>

<h2>Your rights</h2>
<p>You have the right to access the information we hold about you, to request corrections to inaccurate information,
and to request deletion where the law permits it. Clinical records are subject to retention requirements that may
limit deletion. To make a request, contact us using the details below and we will walk you through the process.</p>

<h2>Cookies and analytics</h2>
<p>This website uses minimal cookies necessary for it to function. If analytics are enabled, they are configured to
collect aggregated, non-identifying information only. You can block or delete cookies through your browser settings
at any time.</p>

<h2>Third-party services</h2>
<p>We use a small number of third-party providers, such as a website host, a scheduling system, and a telehealth
platform. Each is selected with privacy in mind, and providers handling protected health information do so under a
business associate agreement. This site may link to other websites, which have their own privacy practices.</p>

<h2>Children's privacy</h2>
<p>This website is not directed to children under 13, and we do not knowingly collect information from them through
it. When we provide counseling to a minor client, we obtain consent from a parent or legal guardian as required by
law.</p>

<h2>Changes to this policy</h2>
<p>We may update this policy from time to time. When we do, we will revise the date at the top of this page. We
encourage you to review it periodically.</p>

<h2>Contact us</h2>
<p>If you have any questions about this policy or about how your information is handled, please reach out.</p>
<ul>
  <li>Phone: <a href="tel:{SITE['phone_href']}">{esc(SITE['phone'])}</a></li>
  <li>Email: <a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a></li>
  <li>Mail: {esc(SITE['street'])}, {esc(SITE['city'])}, {SITE['state']} {SITE['zip']}</li>
</ul>
</div>''')

    return page("privacy-policy.html", "Privacy Policy",
                "How Cardinal Counseling collects, uses, and protects your personal information, and your rights "
                "regarding that information.", body)


def build_404():
    body = ('<section class="section center"><div class="wrap narrow" style="margin-inline:auto">'
            '<p class="eyebrow">404</p>'
            '<h1>We could not find that page</h1>'
            '<p class="lede" style="margin-inline:auto">The page you are looking for may have moved or no longer '
            'exists. Let us help you find your way back.</p>'
            '<div class="btn-row"><a class="btn btn--primary" href="index.html">Return Home</a>'
            '<a class="btn btn--outline" href="contact.html">Contact Us</a></div>'
            '</div></section>')
    return page("404.html", "Page Not Found", "The page you are looking for could not be found.", body)


# ===========================================================================
#  EXTRA FILES
# ===========================================================================
def build_extras(pages):
    today = datetime.date.today().isoformat()
    urls = "".join(
        f'  <url><loc>{SITE["domain"]}/{"" if p == "index.html" else p}</loc>'
        f'<lastmod>{today}</lastmod>'
        f'<priority>{"1.0" if p == "index.html" else "0.8"}</priority></url>\n'
        for p in pages if p != "404.html"
    )
    with open(os.path.join(HERE, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')

    with open(os.path.join(HERE, "_redirects"), "w") as f:
        f.write("# Old WordPress URLs -> new pages (301). Keeps inbound links working.\n")
        for old_u, new_u in LEGACY_URLS:
            f.write(f"{old_u:<22} {new_u:<26} 301\n")
        f.write("\n# Extension-less URLs, so /about works as well as /about.html\n")
        for pg in pages:
            if pg in ("index.html", "404.html"): continue
            f.write(f"/{pg[:-5]:<21} /{pg:<25} 301\n")

    with open(os.path.join(HERE, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE['domain']}/sitemap.xml\n")

    # _headers is hand-maintained (it carries the review-mode noindex toggle).
    # Only write it if it does not already exist, so rebuilds never clobber it.
    hp = os.path.join(HERE, "_headers")
    if not os.path.exists(hp):
        with open(hp, "w") as f:
            f.write("""/*
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()

/assets/*
  Cache-Control: public, max-age=31536000, immutable
""")


if __name__ == "__main__":
    built = [
        build_home(), build_about(), build_services(),
        build_individual(), build_couples(), build_family(),
        build_get_started(), build_rates(), build_faq(),
        build_blog(), build_contact(), build_privacy(), build_404(),
    ]
    build_extras(built)
    print(f"Built {len(built)} pages:")
    for p in built:
        print(f"  {p}")
    print("Plus: sitemap.xml, robots.txt, _headers")

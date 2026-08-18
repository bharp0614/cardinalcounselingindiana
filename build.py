#!/usr/bin/env python3
"""
Cardinal Counseling - static site generator.
Run: python3 build.py     (no dependencies)
All editable content lives in this file. Change it, re-run, redeploy.
"""
import os, html, datetime, json

HERE = os.path.dirname(os.path.abspath(__file__))

SITE = {
    "name":       "Cardinal Counseling",
    "legal_name": "Cardinal Counseling Services LLC",
    "domain":     "https://cardinalcounselingindiana.com",
    # Google Voice business line, confirmed via Google Business Profile.
    # Do NOT publish (317) 961-2738 here - that is Lilian's personal number.
    "phone":      "(317) 759-0648",
    "phone_href": "+13177590648",
    "email":      "lilian@cardinalcounselingindiana.com",
    "street":     "5747 N Post Rd",
    "city":       "Indianapolis",
    "state":      "IN",
    "zip":        "46216",
    "hours":      "Monday - Friday, 9:00 AM - 5:00 PM",   # TODO: confirm
    "booking_url": "https://care.headway.co/providers/lilian-smith?utm_source=pem&utm_medium=direct_link&utm_campaign=55602",
    "portal_url":  "https://login.headway.co/",
    "psych_today": "https://www.psychologytoday.com/us/therapists/cardinal-counseling-services-llc-indianapolis-in/963674",
    "maps_url":    "https://maps.app.goo.gl/xe44i9pnmFWoCDc67",
    # Google Analytics 4. Set to "" to remove tracking from every page.
    "ga_id":       "G-LNN7QHDSZ1",
}
SITE["address_full"] = f'{SITE["street"]}, {SITE["city"]}, {SITE["state"]} {SITE["zip"]}'

CLINICIAN = {"name": "Lilian Smith, MSW, LCSW", "short": "Lilian Smith, LCSW"}

NAV = [
    ("index.html",          "Home"),
    ("services.html",       "Services"),
    ("contact.html",        "Contact"),
    ("insurance-fees.html", "Insurance &amp; Fees"),
    ("blog.html",           "Blog"),
]

SOCIALS = [
    ("Instagram", "https://www.instagram.com/card_counseling/"),
    ("Pinterest", "https://www.pinterest.com/Cardinal_Counseling/"),
    ("LinkedIn",  "https://www.linkedin.com/in/liliansmith-cardinalcounselingllc"),
    ("YouTube",   "https://www.youtube.com/@LilianSmith-CardinalCounseling"),
]

LEGACY_URLS = [
    ("/services/",       "/services.html"),
    ("/contact/",        "/contact.html"),
    ("/insurance-fees/", "/insurance-fees.html"),
]

def esc(t): return html.escape(str(t), quote=False)

# --- icons ----------------------------------------------------------------
def icon(name):
    p = {
      "leaf":  '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6"/>',
      "sun":   '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
      "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21.2l7.8-7.7 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
      "shield":'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
      "user":  '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
      "cross": '<path d="M10 2h4v6h6v4h-6v10h-4V12H4V8h6z"/>',
      "video": '<path d="M23 7l-7 5 7 5V7z"/><rect x="1" y="5" width="15" height="14" rx="2"/>',
      "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .3 1.9.6 2.8a2 2 0 0 1-.4 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.5 2.8.6a2 2 0 0 1 1.8 2z"/>',
      "mail":  '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
      "pin":   '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
      "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
      "check": '<path d="M20 6 9 17l-5-5"/>',
      "card":  '<rect x="1" y="4" width="22" height="16" rx="2"/><path d="M1 10h22"/>',
      "chat":  '<path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7A8.4 8.4 0 0 1 4 11.5a8.5 8.5 0 0 1 8.5-8.5h.5a8.5 8.5 0 0 1 8 8z"/>',
    }[name]
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>')

# --- logo (SVG recreation; swap for the real asset when available) --------
def logo(dark=False):
    """PLACEHOLDER wordmark. Swap for the real Cardinal Counseling logo:
       save it as assets/img/logo.svg (or .png) and replace the body of this
       function with:  return '<img src="assets/img/logo.svg" alt="Cardinal Counseling">'
    """
    cls = "logo logo--dark" if dark else "logo"
    return (f'<span class="{cls}" role="img" aria-label="Cardinal Counseling">'
            f'<span class="logo__script">Cardinal</span>'
            f'<span class="logo__sub">Counseling</span></span>')


# --- shell ----------------------------------------------------------------
def header(current):
    parts = []
    for h, l in NAV:
        cur = ' aria-current="page"' if h == current else ''
        parts.append(f'<li><a href="{h}"{cur}>{l}</a></li>')
    items = "".join(parts)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="{esc(SITE['name'])} home">{logo()}</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav"
            aria-label="Toggle navigation menu"><span></span></button>
    <nav class="nav" id="primary-nav" aria-label="Primary">
      <ul class="nav__list">{items}</ul>
      <a class="btn btn--outline btn--sm" href="#BOOK#">Schedule Now</a>
      <a class="btn btn--forest btn--sm" href="{SITE['portal_url']}" target="_blank" rel="noopener">Client Portal</a>
    </nav>
  </div>
</header>'''

def footer():
    soc = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(l)}</a></li>' for l, u in SOCIALS)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        {logo(dark=True)}
        <p>Virtual counseling for teens, adults, and seniors across Indiana with {esc(CLINICIAN["short"])}.</p>
        <div class="crisis"><strong>In crisis right now?</strong>
          Call or text <a href="tel:988">988</a> for the Suicide &amp; Crisis Lifeline, or call 911.
          This website is not monitored for emergencies.</div>
      </div>
      <div><h4>Explore</h4><ul>
        <li><a href="index.html">Home</a></li>
        <li><a href="services.html">Services</a></li>
        <li><a href="insurance-fees.html">Insurance &amp; Fees</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="blog.html">Blog</a></li>
      </ul></div>
      <div><h4>Connect</h4><ul>{soc}
        <li><a href="{SITE['psych_today']}" target="_blank" rel="noopener">Psychology Today</a></li>
      </ul></div>
      <div><h4>Contact</h4><ul>
        <li><a href="tel:{SITE['phone_href']}">{esc(SITE['phone'])}</a></li>
        <li><a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a></li>
        <li><a href="{SITE['maps_url']}" target="_blank" rel="noopener">{esc(SITE['street'])}<br>{esc(SITE['city'])}, {SITE['state']} {SITE['zip']}</a></li>
        <li>{esc(SITE['hours'])}</li>
      </ul></div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span data-year>2026</span> {esc(SITE['legal_name'])}. All rights reserved.</span>
      <span><a href="privacy-policy.html">Privacy Policy</a></span>
    </div>
  </div>
</footer>'''

def page(slug, title, description, body, jsonld=""):
    canonical = f'{SITE["domain"]}/{"" if slug == "index.html" else slug}'
    ld = f'\n<script type="application/ld+json">{jsonld}</script>' if jsonld else ""
    ga = ""
    if SITE.get("ga_id"):
        ga = f"""
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={SITE['ga_id']}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{SITE['ga_id']}');
</script>"""
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {esc(SITE['name'])}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE['name'])}">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(description, quote=True)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE['domain']}/assets/img/session-individual.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2F3E37">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' fill='%232F3E37'/%3E%3Cpath d='M13 25c-2-3-1-7 2-8.6 2.8-1.6 6.4-.6 8 2 1.6 2.6 1 6-1.4 7.8-2 1.4-4.8 1.4-6.8 0z' fill='%23fff'/%3E%3Cpath d='M27 20c2 1 3.6 2.4 5 4' stroke='%23fff' stroke-width='1.4' fill='none'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Parisienne&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">{ga}{ld}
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
'''
    doc = doc.replace('href="#BOOK#"', f'href="{SITE["booking_url"]}" target="_blank" rel="noopener"')
    with open(os.path.join(HERE, slug), "w", encoding="utf-8") as f:
        f.write(doc)
    return slug

# --- section helpers ------------------------------------------------------
def section(inner, mod=""):
    return f'<section class="section{" section--"+mod if mod else ""}"><div class="wrap">{inner}</div></section>'

def head_block(h2, para="", eyebrow=""):
    eb = f'<p class="eyebrow">{esc(eyebrow)}</p>' if eyebrow else ""
    p  = f'<p class="lede">{esc(para)}</p>' if para else ""
    return f'<div class="center" style="margin-bottom:46px">{eb}<h2>{h2}</h2>{p}</div>'

def split(img, alt, h2, paras, subpoints=(), reverse=False, buttons=""):
    body = "".join(f"<p>{esc(x)}</p>" for x in paras)
    subs = "".join(f'<div class="subpoint"><h4>{esc(t)}</h4><p>{esc(d)}</p></div>' for t, d in subpoints)
    return f'''<div class="split{" split--reverse" if reverse else ""}">
  <div class="split__media"><img src="assets/img/{img}" alt="{html.escape(alt, quote=True)}" loading="lazy" width="1024" height="683"></div>
  <div class="split__body"><h2>{h2}</h2>{body}{subs}{buttons}</div>
</div>'''

def band(h2, para, img=None, btn=("#BOOK#", "Schedule Now")):
    b = f'<div class="btn-row"><a class="btn btn--amber" href="{btn[0]}">{esc(btn[1])}</a></div>' if btn else ""
    inner = f'<div class="wrap band__inner"><h2>{h2}</h2><p>{esc(para)}</p>{b}</div>'
    if img:
        return (f'<section class="band"><div class="band__media">'
                f'<img src="assets/img/{img}" alt="" loading="lazy"></div>{inner}</section>')
    return f'<section class="band band--flat">{inner}</section>'

def faq_block(items, two_col=False):
    out = "".join(f'<details><summary>{esc(q)}</summary><div class="faq__body"><p>{esc(a)}</p></div></details>'
                  for q, a in items)
    if two_col:
        half = (len(items) + 1) // 2
        a = "".join(f'<details><summary>{esc(q)}</summary><div class="faq__body"><p>{esc(x)}</p></div></details>'
                    for q, x in items[:half])
        b = "".join(f'<details><summary>{esc(q)}</summary><div class="faq__body"><p>{esc(x)}</p></div></details>'
                    for q, x in items[half:])
        return f'<div class="faq faq-grid"><div>{a}</div><div>{b}</div></div>'
    return f'<div class="faq">{out}</div>'

def faq_jsonld(items):
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]},
        ensure_ascii=False)

# ===========================================================================
#  CONTENT
# ===========================================================================
SERVICES = [
    ("leaf",  "Anxiety &amp; Stress Support", "anxiety",
     "Practical tools for anxious thinking, plus space to understand where it comes from and what keeps it going."),
    ("sun",   "Depression Counseling", "depression",
     "Gentle, structured support to help you re-engage with the parts of life that have felt out of reach."),
    ("heart", "Grief Counseling", "grief",
     "A compassionate space to process loss on your own timeline, without pressure to move on before you are ready."),
    ("shield","Trauma Recovery", "trauma",
     "Trauma-informed sessions that move at your pace, helping you regain a sense of control and rebuild resilience."),
    ("user",  "Individual Therapy", "individual",
     "One-on-one support for personal challenges, self-awareness, and the work of becoming more yourself."),
    ("cross", "Faith-Based Counseling", "faith",
     "Counseling that integrates your spiritual beliefs and values, for clients who want faith to be part of the work."),
]

INSURANCE = [
    ("Aetna", "Aetna, Aetna Medicare Advantage, Ambetter"),
    ("Anthem / Blue Cross Blue Shield", "Anthem BCBS, Elevance Health, and affiliated Indiana plans"),
    ("Cigna", "Cigna and Cigna behavioral health plans"),
    ("Optum / UnitedHealthcare", "Optum, UnitedHealthcare, UMR, and UHC Student Resources"),
    ("Humana Medicare Advantage", "Humana Medicare Advantage plans"),
    ("Additional networks", "Quest Behavioral Health, Ascension Smart Health, Carelon Behavioral Health"),
    ("Medicaid", "Select Indiana Medicaid plans - please ask about your specific plan"),
]

PRIVATE_PAY = [
    ("Cash Pay", "Straightforward self-pay rates. Ask about current session fees when you reach out."),
    ("Sliding Fee Scale", "A limited number of reduced-fee slots for clients experiencing financial hardship."),
    ("FSA &amp; HSA Cards", "Flexible spending and health savings cards are accepted."),
]

FAQS_GENERAL = [
    ("How do I know if therapy is right for me?",
     "If you are feeling overwhelmed, anxious, stuck, or just not like yourself, therapy can help. It is a "
     "supportive space to work through what you are carrying and gain some clarity. You do not need a crisis "
     "to justify starting."),
    ("What can I expect during my first session?",
     "Mostly getting to know each other. We will talk about what brought you here, a little about your "
     "background, and what you would like to be different. There is nothing you have to share before you are ready."),
    ("How long are sessions, and how often will we meet?",
     "Sessions run about 50 minutes. Many people start weekly and adjust as they progress. We will find a "
     "rhythm that fits your life."),
    ("Are our sessions confidential?",
     "Yes. What you share stays private, with a few narrow legal exceptions such as a risk of serious harm to "
     "yourself or someone else. We go over those limits together at the start so there are no surprises."),
    ("Do you offer in-person sessions?",
     "Cardinal Counseling is a virtual practice. All sessions happen securely by video, which means care "
     "reaches you anywhere in Indiana without a commute or a waiting room."),
    ("What if I feel nervous about starting?",
     "That is completely normal and very common. This is a judgment-free space, and you set the pace. You do "
     "not need the right words or a clear place to begin."),
    ("Can I bring a support person with me?",
     "Yes. If having a trusted person present helps you feel more comfortable, they are welcome to join. Just "
     "let us know ahead of time."),
    ("What if we are not the right fit?",
     "Fit matters more than almost anything else in therapy. If you would prefer to work with someone else, "
     "say so, and we will help you find a better match. It is not something you need to apologize for."),
]

FAQS_MONEY = [
    ("Which insurance plans do you accept?",
     "Cardinal Counseling is in network with Aetna, Anthem BCBS, Cigna, Optum and UnitedHealthcare, Humana "
     "Medicare Advantage, and several additional behavioral health networks. Private pay is also welcome."),
    ("How do I check my coverage?",
     "Benefits are verified through Headway before your first session, so you know your cost up front. You can "
     "also call the member services number on your insurance card and ask about outpatient mental health coverage."),
    ("What if you are out of network with my plan?",
     "Many plans reimburse a portion of out-of-network care. We can provide a superbill, an itemized receipt, "
     "that you submit to your insurer for reimbursement."),
    ("Do you offer a sliding scale?",
     "Yes, a limited number of reduced-fee appointments are available for clients experiencing financial "
     "hardship. Please ask about current availability."),
    ("What payment methods do you accept?",
     "Credit and debit cards, plus FSA and HSA cards. Billing runs through Headway when you are using insurance."),
    ("What is your cancellation policy?",
     "Please give at least 24 hours' notice so the time can be offered to another client. Late cancellations "
     "and missed appointments may be billed at the full session rate."),
]

FAQS_CONTACT = [
    ("How can I contact you?",
     "Call or text the office, send an email, or book directly through Headway using any Schedule Now button "
     "on this site. We aim to respond to every inquiry within one business day."),
    ("What are your hours?",
     "Monday through Friday, 9:00 AM to 5:00 PM."),
    ("How do I schedule an appointment?",
     "Use any Schedule Now button on this site. It takes you to our Headway booking page, where you can see "
     "real availability and pick a time yourself. You are also welcome to call the office."),
    ("Do you offer a free consultation?",
     "Yes. A free 15-minute consultation is available so you can ask questions and see whether this feels "
     "like the right fit before committing to a full session."),
    ("What areas do you serve?",
     "All of Indiana. Because the practice is fully virtual, you can be anywhere in the state."),
    ("Why is there no contact form on this site?",
     "A standard web form is not a HIPAA-compliant way to transmit health information. Scheduling and secure "
     "messaging run through Headway instead, which is built for protected health information."),
    ("What if I need help right away?",
     "If you are in crisis, call or text 988 for the Suicide and Crisis Lifeline, or call 911. This site is "
     "not monitored for emergencies."),
]

def clinician_about(compact=False):
    photo = ('<div class="about__photo"><div class="about__ph">'
             'Headshot of<br>Lilian Smith, MSW, LCSW<br><br>'
             '<em>Add assets/img/lilian-smith.webp<br>and update build.py</em></div></div>'
             '<!-- TODO: replace with <img src="assets/img/lilian-smith.webp" alt="Lilian Smith, MSW, LCSW"> -->')
    bio = f'''<div>
      <h2>About {esc(CLINICIAN["name"])}</h2>
      <p>Lilian Smith is a Licensed Clinical Social Worker and the founder of Cardinal Counseling Services in
      Indiana, providing virtual counseling to teens, adults, and seniors across the state.</p>
      <p>With more than 28 years of experience, Lilian has spent nearly three decades helping people work
      through <strong>anxiety, depression, grief, trauma,</strong> and the transitions that reshape a life.
      Her approach is compassionate, trauma-informed, and strengths-based, built on the belief that people
      already carry more resilience than they give themselves credit for.</p>
      <p>Faith-based counseling is available for clients who want their beliefs to be part of the work. For
      those who do not, that is equally welcome. You set the terms.</p>
      <div class="btn-row">
        <a class="btn btn--forest" href="#BOOK#">Schedule a Free Consultation</a>
        <a class="btn btn--outline" href="{SITE["psych_today"]}" target="_blank" rel="noopener">Psychology Today</a>
      </div>
    </div>'''
    return f'<div class="split">{photo}{bio}</div>'

# ===========================================================================
#  PAGES
# ===========================================================================
def build_home():
    body = f'''<section class="hero">
  <div class="hero__media">
    <img src="assets/img/hero-room.webp" alt="" fetchpriority="high" width="1280" height="720">
    <!-- TODO: swap in the real living-room hero photo at assets/img/hero-room.webp -->
  </div>
  <div class="wrap">
    <div class="hero__card">
      <p class="eyebrow">Virtual Counseling for Teens &amp; Adults</p>
      <h1>Compassionate Online Therapy You Can Trust</h1>
      <p>At Cardinal Counseling, {esc(CLINICIAN["short"])}, provides virtual counseling in Indiana that is
      compassionate and personalized to your unique needs.</p>
      <div class="btn-row"><a class="btn btn--forest" href="#BOOK#">Schedule Now</a></div>
    </div>
  </div>
</section>'''

    cards = "".join(
        f'<div class="card"><div class="card__icon">{icon(ic)}</div><h3>{t}</h3><p>{esc(d)}</p>'
        f'<a class="btn btn--outline btn--sm" href="services.html#{anchor}">Learn More</a></div>'
        for ic, t, anchor, d in SERVICES)
    body += section(head_block("Virtual Counseling in Indiana",
                    "Focused support for what you are actually facing, delivered securely by video anywhere "
                    "in the state.") + f'<div class="grid grid--3">{cards}</div>')

    body += band("Start Your Healing Journey",
                 "Wherever you are in Indiana, support is a video call away. Sessions are private, flexible, "
                 "and built around your life rather than the other way around.",
                 img="nature-calm.webp")

    body += section(clinician_about(), mod="shell")

    body += f'''<section class="section section--sagelt"><div class="wrap">
  <div class="split">
    <div class="split__media"><img src="assets/img/connection.webp"
      alt="Two women sitting together in conversation" loading="lazy" width="800" height="600"></div>
    <div>
      <h2>Virtual Counseling in Indiana</h2>
      <p>Offering secure, HIPAA-conscious online counseling across Indiana. Whether you are working through
      anxiety, moving through grief, or looking for support that respects your faith, care is available
      without the drive.</p>
      <ul class="info-list" style="margin-top:22px">
        <li>{icon("phone")}<div><strong>Phone</strong><a href="tel:{SITE['phone_href']}">{esc(SITE['phone'])}</a></div></li>
        <li>{icon("mail")}<div><strong>Email</strong><a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a></div></li>
        <li>{icon("pin")}<div><strong>Office</strong><a href="{SITE['maps_url']}" target="_blank" rel="noopener">{esc(SITE['address_full'])}</a></div></li>
      </ul>
      <div class="btn-row"><a class="btn btn--forest" href="contact.html">Contact Us</a></div>
    </div>
  </div>
</div></section>'''

    ld = json.dumps({
        "@context": "https://schema.org", "@type": "MedicalBusiness",
        "name": SITE["legal_name"], "alternateName": SITE["name"],
        "description": "Virtual trauma-informed counseling for teens, adults, and seniors across Indiana.",
        "url": SITE["domain"], "telephone": SITE["phone"], "email": SITE["email"], "priceRange": "$$",
        "address": {"@type": "PostalAddress", "streetAddress": SITE["street"], "addressLocality": SITE["city"],
                    "addressRegion": SITE["state"], "postalCode": SITE["zip"], "addressCountry": "US"},
        "areaServed": {"@type": "State", "name": "Indiana"},
        "founder": {"@type": "Person", "name": "Lilian Smith", "honorificSuffix": "LCSW"},
        "availableService": {"@type": "Service", "serviceType": "Telehealth counseling"},
        "sameAs": [u for _, u in SOCIALS] + [SITE["psych_today"]],
    }, ensure_ascii=False)

    return page("index.html", "Virtual Counseling in Indiana",
        "Compassionate online therapy for teens, adults, and seniors across Indiana with Lilian Smith, LCSW. "
        "Anxiety, depression, grief, trauma, and faith-based counseling.", body, ld)


def build_services():
    body = f'''<section class="banner">
  <div class="banner__media"><img src="assets/img/session-support.webp" alt="" width="1024" height="683"></div>
  <div class="wrap"><div class="banner__inner">
    <h1>Therapy &amp; Counseling You Can Trust</h1>
    <p>Comprehensive counseling services in Indiana, delivered securely online. Every session is shaped
    around what you are working through, at a pace you set.</p>
    <div class="btn-row"><a class="btn btn--amber" href="#BOOK#">Schedule Now</a></div>
  </div></div>
</section>'''

    def svc(anchor, img, alt, title, paras, subs, rev):
        btns = ('<div class="btn-row"><a class="btn btn--forest" href="#BOOK#">Schedule Now</a>'
                '<a class="btn btn--outline" href="contact.html">Ask a Question</a></div>')
        return (f'<div id="{anchor}" style="scroll-margin-top:110px">'
                + split(img, alt, title, paras, subs, reverse=rev, buttons=btns) + '</div>')

    blocks = [
      svc("individual", "session-individual.webp", "A client in an individual therapy session",
          "Individual Therapy",
          ["Individual therapy is a space that belongs entirely to you. It is where you can look at what is "
           "hard without managing anyone else's reaction to it."],
          [("Compassionate, Personalized Support", "Sessions are built around your history and your goals, not a protocol."),
           ("Your Healing Journey", "We move at a pace you control, and revisit the plan as things change.")], False),
      svc("anxiety", "telehealth-session.webp", "A counselor meeting a client by video",
          "Anxiety &amp; Stress Support",
          ["Anxiety is not a character flaw, and it is not something you can decide to stop. We work on both "
           "sides of it: what calms the body now, and what keeps the pattern running underneath."],
          [("Practical Tools for Daily Calm", "Grounding and regulation techniques you can use the moment anxiety rises."),
           ("Find Balance Again", "Space to understand the roots, so relief lasts longer than the session.")], True),
      svc("grief", "grief-comfort.webp", "A supportive hand on a person's shoulder",
          "Grief Counseling",
          ["Grief does not move in tidy stages, and it does not run on anyone else's schedule. This is a place "
           "to put it down for a while and be met without being hurried."],
          [("Support Through Transitions", "For loss of a person, a role, a relationship, or a future you expected."),
           ("Hope After Loss", "Room to carry what happened while still building a life around it.")], False),
      svc("trauma", "session-support.webp", "A therapist listening to a client",
          "Trauma Recovery",
          ["Trauma-informed care means safety and pacing come first. Nothing is pushed, and nothing has to be "
           "revisited before you are ready for it."],
          [("A Trauma-Informed Approach", "We work with your nervous system rather than against it."),
           ("Resilience for the Future", "Rebuilding a sense of control, stability, and choice.")], True),
      svc("faith", "faith-based.webp", "Hands raised toward a cross at sunrise",
          "Faith-Based Counseling",
          ["For clients who want it, counseling can integrate your spiritual beliefs and values into the work. "
           "For those who do not, that is equally welcome here."],
          [("Guided by Your Faith", "Care that respects your convictions rather than working around them."),
           ("Hope and Renewal", "Support that strengthens both emotional and spiritual wellbeing.")], False),
      svc("depression", "connection.webp", "Two people in warm conversation",
          "Depression Support",
          ["Depression narrows life down until the things that used to matter feel out of reach. The work is "
           "gradual, structured, and aimed at widening that back out."],
          [("Tools for Coping and Healing", "Small, achievable steps that rebuild momentum without overwhelm."),
           ("Rediscover Your Joy", "Reconnecting with the parts of your life that have gone quiet.")], True),
    ]
    body += section("".join(blocks))
    body += band("Take the First Step Toward Healing",
                 "You do not have to have it figured out before you reach out. A free 15-minute consultation "
                 "is a low-pressure place to start.", btn=("#BOOK#", "Schedule Now"))
    return page("services.html", "Counseling Services in Indiana",
        "Online counseling in Indiana for anxiety, depression, grief, trauma, and faith-based support. "
        "Individual therapy with Lilian Smith, LCSW.", body)


def build_insurance():
    body = f'''<section class="banner">
  <div class="banner__media"><img src="assets/img/grief-comfort.webp" alt="" width="1024" height="683"></div>
  <div class="wrap"><div class="banner__inner">
    <h1>Embrace Your Journey to Wellness</h1>
    <p>Cost should never be the reason someone puts off getting help. Here is exactly how insurance and
    payment work at Cardinal Counseling.</p>
  </div></div>
</section>'''

    carriers = "".join(f'<li>{icon("check")}<div><strong>{c}</strong><br>{esc(d)}</div></li>'
                       for c, d in INSURANCE)
    private = "".join(f'<li>{icon("check")}<div><strong>{t}</strong><br>{esc(d)}</div></li>'
                      for t, d in PRIVATE_PAY)

    body += f'''<section class="section"><div class="wrap"><div class="split">
  <div>
    <h2>Insurance for Counseling Services in Indiana</h2>
    <p>We partner with <strong>Headway</strong> to verify your benefits and handle billing. Cardinal
    Counseling is in network with:</p>
    <ul class="carriers">{carriers}</ul>
    <p class="field-hint">Networks change. Confirm your specific plan when you reach out and we will check
    it for you.</p>
    <h2 style="margin-top:1.6em">Private Pay</h2>
    <ul class="carriers">{private}</ul>
  </div>
  <div>
    <div class="split__media" style="margin-bottom:26px"><img src="assets/img/telehealth-session.webp"
      alt="A counselor reviewing coverage options with a client" loading="lazy" width="1024" height="683"></div>
    <div class="notice">
      <strong>Not sure if your plan is covered?</strong>
      <p style="margin-top:.6em">Send us a message with your insurer and member ID, and we will verify your
      benefits before you commit to anything.</p>
      <div class="btn-row"><a class="btn btn--forest" href="contact.html">Check My Coverage</a></div>
    </div>
  </div>
</div></div></section>'''

    body += section(f'''<div class="grid grid--2">
  <div><h3>Making Care Affordable &amp; Simple</h3>
    <p>We work with most major insurance plans, including Aetna, Anthem, Cigna, UnitedHealthcare, and more.
    If you are unsure about coverage, we will help you work through it.</p></div>
  <div><h3>Simple Payments</h3>
    <p>Billing runs through Headway, so you can manage your appointments and payment in one place without
    chasing paperwork after the fact.</p></div>
</div>''', mod="shell")

    body += band("Begin Your Next Chapter with Confidence",
                 "Your journey toward mental wellness starts here. Whether you are managing grief, anxiety, "
                 "or just looking for support, we are here to help.", btn=("#BOOK#", "Schedule Now"))

    body += section(head_block("Your Questions, Answered",
                    "Everything you need to know before beginning your counseling journey.")
                    + faq_block(FAQS_MONEY, two_col=True))

    return page("insurance-fees.html", "Insurance &amp; Fees",
        "Cardinal Counseling accepts Aetna, Anthem, Cigna, Optum and UnitedHealthcare, Humana Medicare "
        "Advantage, and more, plus private pay, sliding scale, and FSA/HSA.", body, faq_jsonld(FAQS_MONEY))


def build_contact():
    """No web form by design. A standard contact form is not a HIPAA-compliant
    channel for protected health information, so every path routes to Headway,
    phone, or email instead."""
    book = f'''<div class="form" style="background:var(--sage-lt);border-color:transparent">
  <h3 style="margin-top:0">Book Directly Through Headway</h3>
  <p>Scheduling, intake paperwork, and billing all run through <strong>Headway</strong>, our secure,
  HIPAA-compliant platform. You can see real availability and book yourself in, without waiting on a
  callback.</p>
  <ul class="carriers" style="margin:22px 0">
    <li>{icon("check")}<div>Pick a time that actually works for you</div></li>
    <li>{icon("check")}<div>Insurance benefits verified before your first session</div></li>
    <li>{icon("check")}<div>Free 15-minute consultation available</div></li>
    <li>{icon("check")}<div>Secure and private, start to finish</div></li>
  </ul>
  <div class="btn-row" style="margin-top:0">
    <a class="btn btn--forest" href="#BOOK#" style="width:100%">Schedule Now</a>
  </div>
  <p class="field-hint" style="margin-top:14px;text-align:center">
    Already a client? <a href="{SITE["portal_url"]}" target="_blank" rel="noopener">Sign in to the Client Portal</a>
  </p>
</div>'''

    info = f'''<div>
  <h2>Here to Help</h2>
  <p class="lede">Whether you are dealing with anxiety, grief, or a season of transition, reaching out is the
  first step, and it does not commit you to anything.</p>
  <ul class="info-list" style="margin-top:30px">
    <li>{icon("phone")}<div><strong>Call or Text</strong><a href="tel:{SITE['phone_href']}">{esc(SITE['phone'])}</a></div></li>
    <li>{icon("mail")}<div><strong>Email</strong><a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a></div></li>
    <li>{icon("pin")}<div><strong>Indianapolis Office</strong><a href="{SITE['maps_url']}" target="_blank" rel="noopener">{esc(SITE['street'])}<br>{esc(SITE['city'])}, {SITE['state']} {SITE['zip']}</a></div></li>
    <li>{icon("clock")}<div><strong>Hours</strong>{esc(SITE['hours'])}</div></li>
    <li>{icon("video")}<div><strong>Serving</strong>All of Indiana, by secure video</div></li>
  </ul>
  <div class="notice" style="margin-top:26px">
    <strong>Please do not send medical details by email.</strong>
    <p style="margin-top:.5em">Email is not a secure channel for protected health information. For anything
    clinical, use the Headway portal or bring it to your session.</p>
  </div>
  <div class="notice" style="margin-top:16px;border-left-color:var(--cardinal)">
    <strong>In an emergency, do not wait for a reply.</strong>
    <p style="margin-top:.5em">Call or text <a href="tel:988">988</a> for the Suicide &amp; Crisis Lifeline,
    or call 911. This website is not monitored for emergencies.</p>
  </div>
</div>'''

    body = '''<section class="banner">
  <div class="banner__media"><img src="assets/img/session-individual.webp" alt="" width="1024" height="683"></div>
  <div class="wrap"><div class="banner__inner"><h1>Let\'s Connect Today</h1>
  <p>We are here to listen. Book straight into the calendar, give us a call, or send an email.</p>
  <div class="btn-row"><a class="btn btn--amber" href="#BOOK#">Schedule Now</a></div></div></div>
</section>'''
    body += section(f'<div class="contact-grid">{info}{book}</div>')
    body += section(head_block("Frequently Asked Questions",
                    "Common questions about our counseling services and how to reach us.")
                    + faq_block(FAQS_CONTACT, two_col=True), mod="shell")
    body += section(clinician_about())
    body += band("Take the First Step Toward Healing",
                 "A free 15-minute consultation is a low-pressure way to find out whether this is the right "
                 "fit for you.", btn=("#BOOK#", "Schedule Now"))

    return page("contact.html", "Contact Us",
        f"Contact Cardinal Counseling in Indiana. Call {SITE['phone']}, email, or book a free 15-minute "
        "consultation with Lilian Smith, LCSW through Headway.", body, faq_jsonld(FAQS_CONTACT))


def build_blog():
    posts = [
        ("Understanding Anxiety and What Actually Helps", "Anxiety",
         "What anxiety does in the body, and grounding techniques that work in the moment it rises."),
        ("Grief Does Not Move in Stages", "Grief",
         "Why the five-stages idea is widely misunderstood, and how to make room for loss without pausing your life."),
        ("What Trauma-Informed Care Actually Means", "Trauma",
         "The phrase gets used a lot. Here is what it looks like in practice when you are the one in the room."),
        ("Is Online Therapy as Effective as In Person?", "Telehealth",
         "What the research says about virtual counseling, and who tends to benefit most from it."),
        ("Faith and Therapy Are Not in Conflict", "Faith",
         "How counseling can hold your spiritual life as part of the work rather than setting it aside."),
        ("Small Routines That Survive a Hard Week", "Wellness",
         "Why most self-care advice fails, and how to build habits that hold when things get difficult."),
    ]
    cards = "".join(
        f'<div class="card" style="text-align:left;align-items:stretch">'
        f'<p class="eyebrow" style="margin-bottom:.4rem">{esc(tag)}</p>'
        f'<h3>{esc(t)}</h3><p>{esc(d)}</p>'
        f'<span class="field-hint" style="margin-top:auto;padding-top:16px">Coming soon</span></div>'
        for t, tag, d in posts)

    body = f'''<section class="banner">
  <div class="banner__media"><img src="assets/img/nature-calm.webp" alt="" width="1280" height="720"></div>
  <div class="wrap"><div class="banner__inner"><h1>Insights &amp; Resources</h1>
  <p>Practical writing on anxiety, grief, trauma, and everyday mental wellness, meant to be useful between
  sessions.</p></div></div>
</section>'''
    body += section(f'<div class="grid grid--3">{cards}</div>')
    body += band("Prefer to Talk to Someone?",
                 "Reading helps, but it is not the same as being heard. We are here when you are ready.",
                 btn=("#BOOK#", "Schedule Now"))
    return page("blog.html", "Insights &amp; Resources",
        "Articles on anxiety, grief, trauma, telehealth, and mental wellness from Lilian Smith, LCSW at "
        "Cardinal Counseling.", body)


def build_privacy():
    upd = datetime.date.today().strftime("%B %d, %Y")
    body = f'''<section class="banner">
  <div class="banner__media"><img src="assets/img/nature-calm.webp" alt="" width="1280" height="720"></div>
  <div class="wrap"><div class="banner__inner"><h1>Privacy Policy</h1>
  <p>How we collect, use, and protect your information, in plain language.</p></div></div>
</section>'''
    body += section(f'''<div class="prose">
<div class="notice" style="margin-bottom:32px"><strong>Template notice.</strong>
<p style="margin-top:.5em">This policy is a starting point, not legal advice. A counseling practice handling
protected health information has obligations under HIPAA and Indiana law beyond what a website privacy policy
covers, including a separate Notice of Privacy Practices. Have this reviewed by a qualified attorney before
publishing, then delete this notice.</p></div>

<p class="field-hint"><em>Last updated: {upd}</em></p>

<p>At {esc(SITE['legal_name'])}, we understand how important privacy is to a safe therapeutic relationship.
This policy explains how we handle your information.</p>

<h2>Information we collect</h2>
<ul>
<li><strong>Information you provide:</strong> your name, email, phone number, and the contents of any message
you send through this website.</li>
<li><strong>Clinical records:</strong> if you become a client, treatment records are maintained as required by
law and professional standards. These are protected health information and are handled separately from this
website.</li>
<li><strong>Website usage data:</strong> basic aggregated information about pages visited, used only to
understand how the site performs.</li>
</ul>

<h2>How we use your information</h2>
<p>To respond to inquiries, schedule and provide counseling, handle billing and insurance where applicable,
and meet our legal and professional obligations. We do not sell your personal information or share it for
advertising.</p>

<h2>Confidentiality of counseling</h2>
<p>What you share in session is confidential and protected by law. Narrow exceptions require disclosure,
including a serious risk of harm to yourself or another person, suspected abuse or neglect of a child or
dependent adult, or a valid court order. Your clinician reviews these limits with you at the start of
treatment.</p>

<h2>How we protect your information</h2>
<p>We use administrative, technical, and physical safeguards, including secure systems for scheduling,
telehealth, and record keeping. No internet transmission is completely secure, so please avoid sending
sensitive clinical details through the website form or ordinary email.</p>

<h2>Your rights</h2>
<p>You may request access to the information we hold about you, ask for corrections, and request deletion
where the law permits. Clinical records are subject to retention requirements that may limit deletion.
Contact us using the details below to make a request.</p>

<h2>Cookies and analytics</h2>
<p>This website uses Google Analytics to understand how visitors find and use the site, such as which pages
are viewed and roughly where visitors are located. This helps us improve the site. Google Analytics sets
cookies and collects information including a truncated IP address, device type, and browser.</p>
<p>We do not use this data to identify individual visitors, and we do not combine it with any clinical
information. You can block or delete cookies through your browser settings at any time, and you can opt out
of Google Analytics entirely using the
<a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics Opt-out
Browser Add-on</a>.</p>

<h2>Third-party services</h2>
<p>We use a small number of providers, including a website host and Headway for scheduling and billing.
Providers handling protected health information do so under a business associate agreement.</p>

<h2>Children's privacy</h2>
<p>This website is not directed to children under 13. When we provide counseling to a minor client, consent
is obtained from a parent or legal guardian as required by law.</p>

<h2>Contact us</h2>
<ul>
<li>Phone: <a href="tel:{SITE['phone_href']}">{esc(SITE['phone'])}</a></li>
<li>Email: <a href="mailto:{SITE['email']}">{esc(SITE['email'])}</a></li>
<li>Mail: {esc(SITE['address_full'])}</li>
</ul>
</div>''')
    return page("privacy-policy.html", "Privacy Policy",
        "How Cardinal Counseling collects, uses, and protects your personal information.", body)


def build_404():
    body = ('<section class="section center"><div class="wrap">'
            '<p class="eyebrow">404</p><h1>We could not find that page</h1>'
            '<p class="lede">The page you are looking for may have moved or no longer exists.</p>'
            '<div class="btn-row"><a class="btn btn--forest" href="index.html">Return Home</a>'
            '<a class="btn btn--outline" href="contact.html">Contact Us</a></div></div></section>')
    return page("404.html", "Page Not Found", "The page you are looking for could not be found.", body)


def build_extras(pages):
    today = datetime.date.today().isoformat()
    urls = "".join(
        f'  <url><loc>{SITE["domain"]}/{"" if p == "index.html" else p}</loc>'
        f'<lastmod>{today}</lastmod><priority>{"1.0" if p == "index.html" else "0.8"}</priority></url>\n'
        for p in pages if p != "404.html")
    open(os.path.join(HERE, "sitemap.xml"), "w").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(os.path.join(HERE, "robots.txt"), "w").write(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE['domain']}/sitemap.xml\n")
    with open(os.path.join(HERE, "_redirects"), "w") as f:
        f.write("# Old WordPress URLs -> new pages (301). Keeps inbound links working.\n")
        for o, n in LEGACY_URLS:
            f.write(f"{o:<22} {n:<24} 301\n")
        f.write("\n# Extension-less URLs\n")
        for pg in pages:
            if pg in ("index.html", "404.html"): continue
            f.write(f"/{pg[:-5]:<21} /{pg:<23} 301\n")
    hp = os.path.join(HERE, "_headers")
    if not os.path.exists(hp):
        open(hp, "w").write("/*\n  X-Frame-Options: SAMEORIGIN\n  X-Content-Type-Options: nosniff\n"
                            "  Referrer-Policy: strict-origin-when-cross-origin\n\n"
                            "/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n")


if __name__ == "__main__":
    built = [build_home(), build_services(), build_insurance(), build_contact(),
             build_blog(), build_privacy(), build_404()]
    build_extras(built)
    print("Built:", ", ".join(built))

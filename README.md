# Cardinal Counseling — static site

The former WordPress/Elementor site, rebuilt as plain HTML, CSS, and a little JavaScript.
No WordPress, no PHP, no database, no plugins, no monthly hosting bill.

Hosting this on **Cloudflare Pages** is free.

---

## 1. Deploy to Cloudflare Pages (about 5 minutes)

### Option A — drag and drop (no Git required)

1. Log in to the Cloudflare dashboard.
2. Go to **Workers & Pages → Create → Pages → Upload assets**.
3. Give the project a name, then drag this entire folder onto the upload area.
4. Click **Deploy**. You will get a live URL like `cardinal-counseling.pages.dev`.

To publish a change later, repeat step 2–4 with the updated folder.

### Option B — connect a Git repo (recommended long term)

1. Push this folder to a GitHub or GitLab repository.
2. In Cloudflare: **Workers & Pages → Create → Pages → Connect to Git**.
3. Pick the repo. When it asks for build settings:
   - **Framework preset:** None
   - **Build command:** *(leave empty)*
   - **Build output directory:** `/`
4. Deploy. From then on, every push republishes the site automatically.

### Point the real domain at it

1. In your Pages project: **Custom domains → Set up a custom domain**.
2. Enter the domain (e.g. `cardinalcounseling.com`).
3. If the domain's DNS is already on Cloudflare, it configures itself.
   If not, Cloudflare shows you the CNAME record to add at your current registrar.
4. HTTPS is issued automatically. Nothing to buy or renew.

> **Before you switch DNS over**, note down anything still living on the old
> WordPress host — email accounts, form submissions, blog posts, uploaded media.
> Once WordPress hosting lapses, that data is gone.

---

## 2. What is verified, and what still needs you

Real data was pulled from the live-site crawl, the Google Business Profile, and Google
search results, and is now baked in. Edit the `SITE` dict at the top of `build.py` and
re-run `python3 build.py` to change any of it.

**Verified and in place**

| Field | Value | Source |
|---|---|---|
| Domain | cardinalcounselingindiana.com | site crawl |
| Clinician | Lilian Smith, LCSW — 28+ years | Google Business Profile |
| Email | lilian@cardinalcounselingindiana.com | Google search result |
| Address | 5747 N Post Rd, Indianapolis, IN 46216 | Google Business Profile |
| Booking | Headway (care.headway.co/providers/lilian-smith) | site crawl |
| Insurance | Aetna, Anthem, Cigna, Optum + private pay | Google search result |
| Socials | Instagram, Pinterest, LinkedIn, YouTube | GBP + crawl |
| Psychology Today | profile #963674 | site crawl |

**Two phone numbers are in circulation — pick one**

- Website contact page: **(317) 961-2738**  ← currently used on the site
- Google Business Profile: **(317) 759-0648**

Inconsistent name/address/phone across listings hurts local search ranking, and more
practically, one of these may ring somewhere nobody is answering. Confirm which is
correct, then make the site, the Google Business Profile, Psychology Today, and any
directory listings all match.

**A wrong ZIP is published in at least one place.** The old site's own map link read
`Indianapolis, 46204` while Google resolves the address to **46216**. The build uses
46216. Worth correcting anywhere 46204 still appears.

**Still needed from you**

- **Office hours.** The build says Mon–Fri 9:00 AM – 5:00 PM. Google shows only
  "Closes 5 PM" — confirm the real daily hours.
- **A headshot of Lilian.** The About and service pages currently use a stock photo
  where her portrait should go. Drop a real one into `assets/img/` and update the
  `clinician_block()` function.
- **Session rates.** No dollar figures were published anywhere, so the site says
  "contact us for current rates."
- **Does she still offer couples and family therapy?** The Elementor build had pages
  for both, but the Google Business Profile describes only individual virtual therapy
  for teens, adults, and seniors. If she has dropped them, delete
  `couples-counseling.html` and `family-therapy.html` and remove them from
  `SERVICE_PAGES` in `build.py`.

**No testimonials appear on this site, deliberately.** The practice has zero published
reviews, so any client quote would be invented. The original Elementor build contained
three fabricated ones; they have been removed. In their place is a `trust_block()` built
from verifiable facts — 28 years of experience, LCSW licensure, statewide telehealth,
insurance through Headway. If real consented client feedback is collected later, it can
be added then.

**The privacy policy is still a template** with a visible notice saying so. A practice
handling protected health information needs a separate HIPAA Notice of Privacy Practices
and an attorney review. Remove the notice once that is done.

## 3. Make the contact form actually work

Static sites cannot process forms by themselves. Pick one:

**Easiest — a hosted form endpoint (free tiers, ~2 minutes)**

[Web3Forms](https://web3forms.com), [Formspree](https://formspree.io), or
[Basin](https://usebasin.com). Sign up, get an endpoint URL, then in `build.py` set:

```python
"form_action": "https://api.web3forms.com/submit",
```

and re-run `python3 build.py`. (Web3Forms also needs a hidden `access_key` input —
their docs show the exact snippet.)

**Self-hosted — Cloudflare Pages Functions**

`functions/api/contact.js` is included and ready. It emails submissions via
[Resend](https://resend.com) (free tier: 3,000 emails/month). Setup instructions are in
the comments at the top of that file. Then set `"form_action": "/api/contact"` in
`build.py` and rebuild.

If you use a hosted endpoint instead, delete the `functions/` folder.

> **Important:** whichever you choose, a plain web form is **not** a HIPAA-compliant
> channel for protected health information. The form already warns visitors not to
> include sensitive medical details. For anything clinical, use a HIPAA-compliant
> intake or telehealth platform with a signed business associate agreement.

The newsletter form on `blog.html` needs the same treatment — point it at Mailchimp,
Buttondown, ConvertKit, or whatever list tool the practice uses.

---

## 4. Editing the site

Two ways, pick one and stick with it:

**Recommended — edit `build.py`, then run `python3 build.py`.**
All content lives in that one file. The header, footer, and navigation are defined once
and applied to every page, so a change to the phone number or a nav link updates all 13
pages at once. Requires Python 3 (already on any Mac or Linux machine; free on Windows).

**Alternative — edit the `.html` files directly.**
Perfectly fine, and no tooling needed. But the header and footer are duplicated into
every page, so a nav change means editing 13 files. If you go this route, **stop running
`build.py`** — it overwrites the `.html` files.

### Adding blog posts

The blog page currently shows placeholder cards. When you have real posts, either:

- Write each post as its own `.html` file (copy the structure of an existing page and
  use the `.prose` CSS class for the body), and link the cards on `blog.html` to them; or
- Move the blog to a hosted service (Ghost, Substack, Buttondown) and link out. This
  keeps the marketing site static and free while giving the practice a real editor.

### Colors and fonts

Everything is defined at the top of `assets/css/style.css` in the `:root` block. Change
a hex value there and it applies site-wide. Current palette:

- `--primary` `#2E4A44` deep evergreen
- `--accent` `#A8443E` muted cardinal red
- `--sand` `#F3EFE8`, `--cream` `#FBF9F5` warm neutrals
- Fonts: Lora (headings) + Poppins (body), loaded from Google Fonts

---

## 5. What is in this folder

```
index.html                 Home
about.html                 About the practice + team
services.html              Services overview
individual-therapy.html    Individual therapy
couples-counseling.html    Couples counseling
family-therapy.html        Family therapy
get-started.html           How it works, telehealth, first steps
rates-insurance.html       Payment, insurance, sliding scale
faq.html                   16 FAQs
blog.html                  Blog index + newsletter signup
contact.html               Contact form, details, map
privacy-policy.html        Privacy policy (template)
404.html                   Not-found page (Cloudflare serves this automatically)

assets/css/style.css       All styling
assets/js/main.js          Mobile menu + footer year (that's all the JS there is)
assets/img/                7 images from the original site

functions/api/contact.js   Optional contact-form handler (delete if unused)
build.py                   Generates every .html file above
_headers                   Security headers + asset caching (Cloudflare reads this)
robots.txt, sitemap.xml    Search engine basics
```

## 6. SEO continuity

The old site had four pages. `_redirects` maps each old URL to its new home with a 301,
so inbound links from Psychology Today, the Google Business Profile, and any directory
listing keep working:

```
/services/        -> /services.html
/contact/         -> /insurance-fees/ ... (see _redirects for the full map)
```

Extension-less URLs also redirect, so `/about` works as well as `/about.html`.

Once the site is live, verify the domain in **Google Search Console** and submit
`sitemap.xml`. Google was already prompting about this domain, which means it is
indexed and the crawler will notice the change.

A Screaming Frog audit of the old site flagged issues this rebuild fixes:
missing meta descriptions on all four pages, missing `<h1>` on two, a non-sequential
`<h1>`, missing `X-Frame-Options` / `X-Content-Type-Options` / `Referrer-Policy` headers,
and `target="_blank"` links without `rel="noopener"`.

Two real bugs from the old site are also fixed: the **Pinterest icon linked to Instagram**
(the actual Pinterest account is `pinterest.com/Cardinal_Counseling`), and the **Client
Portal link contained an expiring session token** — it now points at the clean Headway
login URL.

## 7. What did not carry over from WordPress

Removed because it required a server, or because it was broken:

- **Elementor** and all its plugin overhead. Page layouts were rebuilt in plain CSS.
- **Elementor form processing** and the submissions database — see section 3.
- **The London Eye map** on the privacy policy page.
- **"Learn More" buttons that linked nowhere** — they now link to real pages or were removed.
- **Google Maps embed** on the contact page is now a plain iframe with no API key needed.

Kept and improved:

- All page copy, reorganized and lightly edited for consistency.
- Accessible markup: skip link, keyboard-navigable menu, `aria-current` on the active
  nav item, visible focus rings, alt text on every image, and text contrast that meets
  WCAG AA.
- FAQ sections use native `<details>` elements — they work with JavaScript disabled.
- Structured data (`MedicalBusiness` and `FAQPage` schema) for search results.
- A crisis-resources notice (988) in the footer and on the contact and get-started pages.

## 8. Testing locally

From this folder:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>. You can also just double-click `index.html`.

---

## 9. Getting client approval without touching the live domain

You do **not** need to redirect the domain to get the site reviewed.

Every Cloudflare Pages project gets a permanent free URL like
`cardinal-counseling.pages.dev`. Deploy there, send the client that link, and leave
DNS exactly where it is. The current site stays up the whole time. When the client
approves, you add the custom domain and cut over in about two minutes.

**While the site is under review**, open `_headers` and uncomment the two
`X-Robots-Tag: noindex, nofollow` lines near the top, then redeploy. That keeps the
preview out of Google so it never competes with the live site in search results.
**Comment them back out before launch** or the real site will stay invisible to search.

### If you need to drop WordPress hosting before the client signs off

Point the domain at Cloudflare Pages now, and gate the site so only the client sees it:

1. Add the custom domain in your Pages project (**Custom domains → Set up a domain**).
2. Go to **Zero Trust → Access → Applications → Add an application → Self-hosted**.
3. Set the domain to your site, and add a policy allowing only the client's email
   address (Action: Allow, Include: Emails → their address).

Visitors get a one-time email code to enter. Free for up to 50 users. Delete the Access
application when you go live.

### Two things to check before you cancel WordPress hosting

- **Email.** If the practice's email runs through the same host (very common with cPanel
  hosting), cancelling kills their inbox. Check the domain's **MX records** first. If they
  point at the WordPress host, move email to Google Workspace or Microsoft 365 *before*
  you cancel, not after.
- **Anything you cannot re-create.** Blog posts, form submissions, uploaded media,
  customer records. Export it all while the host is still running. Once the account
  closes, it is gone.

### A redirect is possible, but usually the wrong tool

If you specifically want the domain to bounce to the preview, Cloudflare **Redirect
Rules** (Rules → Redirect Rules) will do it. But visitors would see `pages.dev` in the
address bar, and search engines would start treating the domain as moved. For a review
period, the `.pages.dev` link or Cloudflare Access is cleaner.

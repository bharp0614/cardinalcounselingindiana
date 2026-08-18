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

Real data was pulled from the live-site crawl, the Google Business Profile, and search
results, and is baked in. Edit the `SITE` dict at the top of `build.py` and re-run
`python3 build.py` to change any of it.

| Field | Value |
|---|---|
| Domain | cardinalcounselingindiana.com |
| Clinician | Lilian Smith, MSW, LCSW — 28+ years |
| Phone | (317) 759-0648 (Google Voice business line) |
| Email | lilian@cardinalcounselingindiana.com |
| Address | 5747 N Post Rd, Indianapolis, IN 46216 |
| Booking | Headway (all CTAs route here) |
| Insurance | Aetna, Anthem BCBS, Cigna, Optum/UHC, Humana MA, Quest, Ascension, Carelon, select Medicaid |
| Socials | Instagram, Pinterest, LinkedIn, YouTube, Psychology Today |

### Assets still needed

Three placeholders are in place and clearly marked:

- **Logo.** `logo()` in `build.py` renders a plain wordmark in a double frame. Save the
  real logo as `assets/img/logo.svg` and replace the function body with
  `return '<img src="assets/img/logo.svg" alt="Cardinal Counseling">'`.
- **Lilian's headshot.** The About block shows a labelled grey circle. Drop the photo at
  `assets/img/lilian-smith.webp` and swap the placeholder in `clinician_about()`.
- **Hero photo.** `assets/img/hero-room.webp` is currently a stand-in. Replace the file
  with the real living-room image and nothing else needs to change.

### Phone number — resolved

The site publishes **(317) 759-0648**, the Google Voice business line confirmed on the
Google Business Profile.

**(317) 961-2738 is Lilian's personal number and must not be published.** It appeared on
the old WordPress site and on the printed marketing banner in the brand assets. Since the
old site is already down, the web exposure is gone, but it is worth scrubbing from:

- the marketing banner / business card graphics
- Psychology Today (profile #963674)
- any directory listing, insurance panel profile, or Headway profile
- anything already printed

For a solo practitioner working from a home-linked address, a published personal cell is
worth chasing down properly rather than leaving to decay.

### Also outstanding

- **Office hours.** The build says Mon–Fri 9:00 AM – 5:00 PM. Google shows only
  "Closes 5 PM" — confirm the real daily hours.
- **Session rates.** No figures were published anywhere, so the site says to contact for
  current rates.
- **The privacy policy is a template** with a visible notice saying so. A practice
  handling protected health information needs a separate HIPAA Notice of Privacy
  Practices and an attorney review. Delete the notice once that is done.
- **A typo in the marketing banner** (not on this site, but wherever that graphic is
  used): "In-Network with Anthem, UnitedHealthhrare, Atema, Cigna & Eskrusi Health
  Advantage" should read UnitedHealthcare, Aetna, and Ascension.

**No testimonials appear on this site, deliberately.** The practice has zero published
reviews, so any client quote would be invented. If real consented feedback is collected
later, it can be added then.

## 3. There is no contact form, on purpose

Every path to contact routes to **Headway**, phone, or email. A standard web form is not
a HIPAA-compliant channel for protected health information, so the site does not collect
any. The contact page explains this to visitors, and the FAQ answers it directly.

This also means there is nothing to wire up — no form endpoint, no serverless function,
no third-party form service. One less thing to maintain and one less place for PHI to
leak.

## 3c. Analytics

Google Analytics 4 (`G-LNN7QHDSZ1`) loads on all seven pages. It is controlled from one
place — set `"ga_id"` to an empty string in the `SITE` dict in `build.py` and re-run the
build to remove it from every page at once.

The privacy policy discloses it, including what it collects and how to opt out. If you
ever swap analytics tools, update that section too.

**Worth a conversation with whoever advises Lilian on HIPAA.** Tracking technologies on
health care providers' websites have been a live regulatory question. HHS OCR issued
guidance in 2022, revised it in 2024, and in June 2024 a federal court vacated the part
covering unauthenticated public pages — the kind of pages this site is made of. OCR later
withdrew its appeal. The practical read is that analytics on a public marketing site is
common and lower-risk than tracking behind a login, but this is not settled ground and
it is not my call to make.

Two things that reduce risk regardless of how the law lands:

- **Keep condition-specific detail out of URLs and event names.** Page paths like
  `/services.html#trauma` are fine as navigation, but avoid building custom events that
  pair a visitor identifier with a specific condition.
- **This site has no form and no login**, so it collects no PHI directly. That is a real
  advantage — keep it that way.

## 3b. A note on fonts

The site loads **Source Sans 3** and **Parisienne** from Google Fonts. Two things worth
knowing:

1. I could not verify the rendering — Google Fonts is blocked in the environment I built
   this in, so my screenshots show system fallback fonts. It will look correct once
   deployed. Check it yourself on the first preview.
2. **Consider self-hosting the fonts.** Loading them from Google's CDN sends every
   visitor's IP address to Google. For a therapy practice, where the mere fact of a visit
   is sensitive, keeping that in-house is the better default. Download the font files,
   drop them in `assets/fonts/`, and replace the `<link>` tag with local `@font-face`
   rules. It is also faster.

Once the real logo image is in place, Parisienne is no longer needed at all.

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

# Blog articles

## Publishing calendar (bi-weekly, rescheduled December 4, 2026)

| Date | Post | File | Status |
|---|---|---|---|
| December 8, 2026 | How Detailing Keeps Up Your Vehicle's Value | `does-detailing-increase-car-value.html` | Written; repo dates moved from Nov 20, 2026 |
| December 22, 2026 | How to Maintain Your Ceramic Coating: Owner's Guide | — | Not written yet |
| January 5, 2027 | Spray Ceramic vs Professional Ceramic Coating: What's the Real Difference? | — | Not written yet |
| January 19, 2027 | How Much Does Ceramic Coating Cost in Kelowna? (2026 Price Guide) | `ceramic-coating-cost-kelowna.html` | Written; repo dates moved from Dec 3, 2026 |
| February 2, 2027 | Best Ceramic Coating in Kelowna: 8 Things to Check Before You Book | `best-ceramic-coating-kelowna.html` | Written; repo dates moved from Dec 3, 2026 |

The three written posts are already live in Webflow CMS with their old dates (see each post's notes below). The repo HTML (`article:published_time`, `datePublished`, byline `<time>`) now carries the new dates; the live Webflow items have not been changed.

## ppf-vs-ceramic-coating-kelowna.html — publish date: November 12, 2026

The file holds full meta tags (title, description, canonical, Open Graph, Twitter) and three JSON-LD schema blocks (Article, FAQPage, AutoBodyShop/LocalBusiness), plus the article body inside `<article>`.

### Webflow setup
| Field | Value |
|---|---|
| CMS Name | PPF vs Ceramic Coating in Kelowna: Which Does Your Car Need? |
| Slug | `ppf-vs-ceramic-coating-kelowna` |
| Meta title | PPF vs Ceramic Coating in Kelowna: Which Do You Need? |
| Meta description | PPF stops rock chips; ceramic coating adds gloss and easy washing. A Kelowna installer explains the difference and when to combine both. |
| Featured image alt | Drew's Autosports technician installing clear paint protection film on a front bumper in a Kelowna detailing studio |

The Blogs collection has **Meta Title** (`meta-title-2`) and **Meta Description** (`meta-description-2`) fields. The Blogs Template binds `<title>` and `<meta name="description">` to them, so fill both for every post. The meta title must differ from the post Name. Paste the JSON-LD into the template's custom code.

### Before publishing
| Item | What's needed | Notes |
|---|---|---|
| Shop address | Confirm Unit 19 - 2550 Acland Rd | Homepage FAQ lists a different address |
| PPF brand | Confirm which film Drew's installs | Swap out XPEL references if different |
| Author byline | Name, title, certification, review date | Key EEAT signal; also update Article schema `author` |
| First-hand section | Okanagan paragraph + 2 before/after photos | Use real vehicles from the gallery |
| Featured image | Upload and replace `og:image` / `twitter:image` / `<img>` URL | Placeholder path used for now |
| Related reading | Link "Maintaining Your Ceramic Coating" and "Spray Ceramic vs Professional Ceramic" once live | Internal linking |
| External links | Confirm XPEL, CARFAX Canada, DriveBC, Wikipedia URLs resolve | Could not be checked from the build environment |

## how-to-wash-your-car-at-home.html — publish date: November 19, 2026

Holds full meta tags plus four JSON-LD blocks (Article, HowTo, FAQPage, AutoBodyShop/LocalBusiness) and the article body inside `<article>`. Client never confirmed the byline, first-hand note, shop-specific mistake or photos, so those were removed; the byline reads "the Drew's Autosports detailing team". Unpublished related posts (Maintaining Your Ceramic Coating, How Detailing Keeps Up Vehicle Value) were swapped for existing posts.

### Webflow setup
| Field | Value |
|---|---|
| CMS Name | How to Properly Wash Your Car at Home (Without Scratching the Paint) |
| Slug | `how-to-wash-your-car-at-home` |
| Meta title | How to Wash Your Car at Home Without Scratches \| Kelowna |
| Meta description | A Kelowna detailer's step-by-step guide to washing your car at home: the two-bucket method, the right tools, drying without swirls, and local water rules. |
| Featured image alt | Two wash buckets with grit guards and a microfiber mitt beside a black SUV in a Kelowna driveway |

**Published to Webflow CMS on November 19, 2026** (Blogs item `6aff2a6fd94f9a331af09b19`). No car-wash photo existed in the asset library, so the featured image is the existing black Porsche on the wet studio floor, alt: "Glossy black Porsche on a freshly washed detailing-studio floor at Drew's Autosports in Kelowna". Swap in a two-bucket photo (and the draft's alt text) when one is available.

## does-detailing-increase-car-value.html — publish date: December 8, 2026 (rescheduled from November 20, 2026)

Holds full meta tags plus three JSON-LD blocks (Article, FAQPage, AutoBodyShop/LocalBusiness) and the article body inside `<article>`. Client never confirmed the following, so they were removed: author byline (now "the Drew's Autosports detailing team"), the XPEL dealership-survey stat, the Okanagan weather first-hand section and customer example, the pre-sale pricing FAQ, and photo placeholders. Related reading now links the two live posts.

### Webflow setup
| Field | Value |
|---|---|
| CMS Name | How Detailing Keeps Up Your Vehicle's Value (and Gets You More at Trade-In) |
| Slug | `does-detailing-increase-car-value` |
| Meta title | Does Detailing Increase Car Value? Kelowna Guide |
| Meta description | Condition is one of the biggest factors in trade-in and resale value. Learn how regular detailing, paint correction and protection keep your car worth more. |
| Featured image alt | Before and after of a faded SUV hood restored by paint correction at Drew's Autosports in Kelowna |

**Published to Webflow CMS on November 19, 2026** (Blogs item `6aff2bedfb6b306618d6a2cc`). No before/after photo existed, so the featured image is the existing white Porsche 911 photo, alt: "Glossy white Porsche 911 with clean, swirl-free paint parked beside autumn trees". Swap in a before/after photo (and the draft's alt text) when available.

## Blog template link styling (November 19, 2026)
The site's global `a` style has no underline and uses #ddd, the same as body text, so links in posts looked like plain text. A `<style>` block in the Blogs Template page head now gives `.w-richtext a` the brand blue (#4a78d8) with an underline. Published with a full site publish on November 19, 2026.

## Shop address update (November 20, 2026)
Confirmed address: Unit 19 - 2550 Acland Rd, Kelowna, BC, V1X 7L4. Updated in the CTA line and LocalBusiness schema (`postalCode`) of `how-to-wash-your-car-at-home.html` and `does-detailing-increase-car-value.html`, and in both live Webflow Blogs items (republished November 20, 2026).

## Webflow CMS rules (from the SE Ranking audit, Nov 2026)

The audit flagged **Multiple H1 tags**, **Identical Title and H1** and **Alt text missing**. Root causes and the rules that prevent them:

| Audit issue | Root cause | Rule |
|---|---|---|
| Multiple H1 tags (all blog posts) | The Blogs Template renders the CMS **Name** as the page `<h1>`, and every post's **Article** rich text also started with its own `<h1>` | The Article field never contains `<h1>`. Start with the intro paragraph; use `<h2>`/`<h3>` for sections |
| Identical Title and H1 (all blog posts) | The template's SEO title was bound to **Name**, the same value as the H1 | The template's SEO title binds to **Meta Title**. Every post needs a Meta Title that differs from its Name |
| Alt text missing (every page) | Site assets (pulse dot, header logo, home and location images) and CMS image fields (Services thumbnail and secondary image, Galleries main, older blog images) were uploaded with no alt text; image elements fall back to the asset's alt and rendered `alt=""` | Set alt text when uploading any asset, and fill the alt on every CMS image field |

Before pasting an article into the CMS, check it:

```bash
python3 tools/check_cms_article.py blog/<article>.html
```

The checker reads the content after the `<header>` block (the part that goes into the Article field). It fails if that content has an `<h1>`, or if any `<img>` has an empty or placeholder alt.

### Fixes applied in Webflow (November 30, 2026)
- **H1:** Removed the leading `<h1>` from the Article field of all 8 Blogs items. The template's Name heading is now the only H1 on each post.
- **Title vs H1:** Added Blogs fields Meta Title (`meta-title-2`) and Meta Description (`meta-description-2`), filled them for all 8 posts, and bound the Blogs Template SEO title and description to them. The description was previously one hardcoded sentence shared by every post.
- **Alt text:** Set alt text on site assets `pulse-dot-animated.svg`, `DA-Logo (2) 1.png`, `Overlay+Image (1).png` and `Image.png`. Filled the alt on Services Image Thumbnail and Secondary Image (5 items), Galleries Main (6 items) and the 3 older blog featured images.
- Published the site and all edited CMS items.

## ceramic-coating-cost-kelowna.html — publish date: January 19, 2027 (rescheduled from December 3, 2026)

January post 2 of 2. Holds full meta tags plus three JSON-LD blocks (Article, FAQPage, AutoBodyShop/LocalBusiness with `priceRange` "$1,200+" and starting prices per service) and the article body. Byline: Drew, Owner, Master Certified Ceramic Coating Installer. Unconfirmed items were removed before publishing: per-package starting prices (the package list shows prep and studio time only), the financing FAQ, the "What We See in the Shop" first-hand section and photo, and the mention of the unpublished spray vs professional ceramic guide.

### Webflow setup
| Field | Value |
|---|---|
| CMS Name | How Much Does Ceramic Coating Cost in Kelowna? (2026 Price Guide) |
| Slug | `ceramic-coating-cost-kelowna` |
| Meta title | Ceramic Coating Cost in Kelowna: 2026 Price Guide |
| Meta description | How much is ceramic coating in Kelowna? Packages start at $1,200. A certified installer explains what drives the price, what's included, and what to avoid. |
| Featured image alt | Black Chevrolet Silverado with a fresh ceramic coating in the Drew's Autosports detailing studio in Kelowna |

**Published to Webflow CMS on December 3, 2026** (Blogs item `6b11a525ea6a9d6445a7ca31`). Tables were converted to bulleted lists for the rich-text field. No photo of a coating being applied to an SUV hood existed, so the featured image is the existing black Silverado studio photo (the same image as the PPF vs Ceramic post). Swap in the draft's photo when available.

### Still to add when confirmed
- Starting price for Silver, Gold, Platinum and OMG; years of protection per package.
- Financing FAQ (add to the FAQPage schema too) if Drew's offers it.
- Drew's first-hand paragraph + before/after photo.
- Link the spray vs professional ceramic and maintenance guides once live.

## best-ceramic-coating-kelowna.html — publish date: February 2, 2027 (rescheduled from December 3, 2026)

February post 1. Holds full meta tags plus three JSON-LD blocks (Article, FAQPage, AutoBodyShop/LocalBusiness) and the article body. Unconfirmed items were removed before publishing: the Google review count (copy now says "5.0 rating on Google"; `aggregateRating` was dropped because it needs a count), the first-hand section and photo, and the optional coating brand. The aftercare point links the live home-wash guide instead of the unpublished maintenance guide.

### Webflow setup
| Field | Value |
|---|---|
| CMS Name | Best Ceramic Coating in Kelowna: 8 Things to Check Before You Book |
| Slug | `best-ceramic-coating-kelowna` |
| Meta title | Best Ceramic Coating in Kelowna: What to Check First |
| Meta description | Searching for the best ceramic coating in Kelowna? A certified installer shares 8 things to check before you book, questions to ask, and red flags. |
| Featured image alt | Freshly ceramic coated vehicle reflecting studio lights inside Drew's Autosports in Kelowna |

**Published to Webflow CMS on December 3, 2026** (Blogs item `6b11a54093f7795c40c93ce3`). Featured image is the existing teal coated-panel studio photo. Tables were converted to bulleted lists.

### Still to add when confirmed
- Current Google review count (copy and, if wanted, `aggregateRating` with a numeric `reviewCount`; Google won't show stars for self-serving ratings either way).
- Drew's first-hand paragraph + photo; coating brand (optional).

# Blog articles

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

Note: the Blogs collection currently has no meta title / meta description fields; the template uses the post Name as the title. Add those fields (as the Services collection has) to use the meta title above, and paste the JSON-LD into the template's custom code.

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

## ceramic-coating-cost-kelowna.html — publish date: December 3, 2026

December blog post 1 of 2. Same structure as above: full meta tags plus Article, FAQPage and AutoBodyShop/LocalBusiness JSON-LD (with `priceRange` "$1,200+" and starting prices for each service).

### Webflow setup
| Field | Value |
|---|---|
| CMS Name | How Much Does Ceramic Coating Cost in Kelowna? (2026 Price Guide) |
| Slug | `ceramic-coating-cost-kelowna` |
| Meta title | Ceramic Coating Cost in Kelowna: 2026 Price Guide |
| Meta description | How much is ceramic coating in Kelowna? Packages start at $1,200. A certified installer explains what drives the price, what's included, and what to avoid. |
| Featured image alt | Drew's Autosports installer applying ceramic coating to a black SUV hood in a climate-controlled Kelowna studio |

### Before publishing
| Item | What's needed | Notes |
|---|---|---|
| Package prices | Starting price for Silver, Gold, Platinum and OMG | $1,200, $399 and $1,400 verified on GBP; per-tier prices still needed |
| Package warranty | Years of protection per package | Homepage FAQs conflict; not used in this draft |
| Financing | Yes or no | If yes, write the answer and add it to the FAQPage schema; if no, delete the FAQ (it is already left out of the schema) |
| First-hand section | Drew's paragraph + before/after photo | Placeholder in "What We See in the Shop" |
| Featured image | Upload and replace `og:image` / `twitter:image` / `<img>` URL | Placeholder path used for now |
| Related reading | Link "Spray Ceramic vs Professional Ceramic" and "Maintaining Your Ceramic Coating" once live | Link to Dec post 2 is already in place; it will 404 until that post is live |

## best-ceramic-coating-kelowna.html — publish date: [TBD]

December blog post 2 of 2. Article, FAQPage and AutoBodyShop/LocalBusiness JSON-LD (with `aggregateRating`).

### Webflow setup
| Field | Value |
|---|---|
| CMS Name | Best Ceramic Coating in Kelowna: 8 Things to Check Before You Book |
| Slug | `best-ceramic-coating-kelowna` |
| Meta title | Best Ceramic Coating in Kelowna: What to Check First |
| Meta description | Searching for the best ceramic coating in Kelowna? A certified installer shares 8 things to check before you book, questions to ask, and red flags. |
| Featured image alt | Freshly ceramic coated vehicle reflecting studio lights inside Drew's Autosports in Kelowna |

### Before publishing
| Item | What's needed | Notes |
|---|---|---|
| Publish date | Replace every `[YYYY-MM-DD]` / `[publish date]` | Meta tags, Article schema, byline |
| Google review count | Current count | Replace `[180+ confirm current count]`, `[180+]` and schema `reviewCount` (must be a number) |
| Coating brand | Optional | Add to the "best brand" FAQ and its schema answer |
| First-hand section | Drew's paragraph + photo | Placeholder in "What We See in the Shop" |
| Featured image | Upload and replace image URLs | Placeholder path used for now |
| Location pages | Confirm `/locations/naramata`, `/oliver`, `/osoyoos` exist | Not used by earlier posts |
| Related reading | Link "Ceramic coating maintenance guide" and "Spray Ceramic vs Professional Ceramic" once live | |

Note: Google doesn't show review stars for a business's own `aggregateRating` on its own site (self-serving reviews), so the rating markup is harmless but won't produce stars in search results.

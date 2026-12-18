# Location pages

## osoyoos.html — `/locations/osoyoos` (draft copy by Hyrum, Dec 16, 2026; built Dec 18, 2026)

Replaces all body copy on the live Osoyoos page. Standalone HTML with its own styles (dark theme, #ddd text, brand blue #4a78d8 to match the site), full meta tags and three JSON-LD blocks: AutoBodyShop/LocalBusiness (Osoyoos and South Okanagan in `areaServed`, starting prices from the Google Business Profile list checked Dec 2, 2026), BreadcrumbList and FAQPage.

### SEO settings
| Field | Value |
|---|---|
| URL | `/locations/osoyoos` (keep as is) |
| Title tag | Ceramic Coating & PPF for Osoyoos Drivers \| Drew's Autosports (61 chars) |
| Meta description | Ceramic coating, PPF and detailing for Osoyoos cars, trucks, boats and RVs. Protection built for South Okanagan sun. Free quote in 24 hours. (141 chars) |
| H1 | Ceramic Coating & PPF for Osoyoos Drivers |

Primary keyword: ceramic coating Osoyoos. Service H2s: Ceramic Coating Osoyoos, Paint Correction Osoyoos, Auto Detailing Osoyoos, Paint Protection Film Osoyoos, Boat Detailing Osoyoos. Body variants: car detailing, PPF, RV detailing (Osoyoos).

### Page sections
Hero (background photo) → five service sections (alternating image/copy, price badge on the image, check-list, button) → How Osoyoos customers book (4 steps, pickup note, directions, Google Map embed) → Who's doing the work (photo + stats strip) → Reviews (3 cards) → FAQ (accordion) → Also serving / Helpful reading → final CTA with NAP block.

Removed from the old page: "Osoyoos's Best", "Limited spots this month", "Kelowna's most trusted", and the "decade-lasting" meta claim.

### Before publishing (do not publish a bracket)
Every unconfirmed value is wrapped in `<span class="tbc">[…]</span>` and shows highlighted in orange. Fill or remove each one, including the copies in the FAQPage JSON-LD.

| Item | What's needed |
|---|---|
| Drive time | Google Maps, Osoyoos town centre → Unit 19 - 2550 Acland Rd (copy assumes about 2 hours; hero, directions card, FAQ + schema) |
| Job length | `[X days]` for ceramic coating and for PPF / paint correction (steps + FAQ + schema) |
| PPF | Confirm the film is self-healing |
| Boat/RV price | Is $75 per foot or an entry service? Label it (e.g. "from $75/ft"), price badge + list |
| Mobile installs | Confirm there are none (FAQ) |
| Stats | 12+ years, 2,400+ vehicles, 5.0 from 180+ reviews. Delete the stats block if not confirmed |
| Reviews | Paste 1–3 real Google reviews word for word (Osoyoos / Oliver / Penticton preferred) |
| Images | Only the hero and ceramic coating photos are real site assets. Upload photos for paint correction, interior detail, PPF install, boat hull and Drew in the studio, then replace the `/images/locations/…` placeholder `src` values (alt text is already written) |
| Location links | Confirm `/locations/oliver` and `/locations/naramata` exist; add Penticton (commented out) only if its page exists |
| Helpful reading | Add "How to Maintain Your Ceramic Coating" (commented out in FAQ and reading list) once published |
| Later | Warranty years per package and financing FAQ, only once Drew confirms |

NAP block must match the Google Business Profile exactly: Drew's Autosports · Unit 19 - 2550 Acland Rd, Kelowna, BC V1X 7L4 · (778) 562-5004 · Open 7 days, by appointment only.

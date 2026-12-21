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

### Repo page status
`osoyoos.html` now matches the published Webflow wording: no brackets, and the unconfirmed stats strip and placeholder review cards are removed. The checklist below is kept as the list of facts to confirm with Drew.

### Facts to confirm (originally "Before publishing")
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

## oliver.html — `/locations/oliver` (draft copy, built and published Dec 21, 2026)

Same layout as Osoyoos, from the Oliver draft. Title "Ceramic Coating & PPF for Oliver Drivers | Drew's Autosports"; meta description "Ceramic coating, PPF and detailing for Oliver cars, trucks and boats. Protection built for South Okanagan sun and vineyard dust. Free quote in 24 hours." (152 chars); H1 "Ceramic Coating & PPF for Oliver Drivers". Service H2s use the "[service] in Oliver" form.

Left out of the published page, as on Osoyoos: the hero location line and small print, the [1.5 hours] drive time, the [X days] job lengths, the unconfirmed stats strip, the placeholder reviews (replaced by a "Read all our Google reviews" link), the map embed (a Google Maps directions link instead), and the "[Confirm with Drew]" note on the $75 price. "Looks right" in the hero was changed to "looks good". Same facts to confirm as the Osoyoos list below; drive time for Oliver is the draft's 1.5 hours.

## summerland.html — `/locations/summerland` (draft copy, built and published Dec 21, 2026)

Same layout. Title "Ceramic Coating & PPF for Summerland Drivers | Drew's Autosports"; meta description "Ceramic coating, PPF and detailing for Summerland cars, trucks and boats. Protection for lakeside sun and Highway 97 rock chips. Free quote in 24 hours." (153 chars); H1 "Ceramic Coating & PPF for Summerland Drivers"; final CTA "Ready to protect your vehicle?". Booking H2 "A short drive, and we make it easy". Related: Peachland, Naramata, Oliver, Kelowna.

Different service photos from Osoyoos and Oliver (all existing site assets): white Porsche 911 (ceramic coating), red Ferrari (paint correction), technician detailing a red car (auto detailing), white Camaro front end (PPF), black boat stern (boats). The boat photo is small (388 px wide); replace it when a larger boat photo is available.

Left out until Drew confirms: the [45 minutes] drive time, [X days] job lengths, stats strip, pasted reviews, map embed and the $75 note. Hero location line and small print left out as on the other pages.

Template fix on Dec 21, 2026: the hero H1 was a fixed 80px on phones, so "SUMMERLAND" ran past the screen edge. The custom-page CSS embed now sets `.heading_hero` to `clamp(2.75rem, 14vw, 5rem)` below 480px. It only loads on custom location pages, so other pages are unchanged.

## naramata.html — `/locations/naramata` (draft copy, built and published Dec 21, 2026)

Same layout. Title "Ceramic Coating & PPF in Naramata | Drew's Autosports"; meta description "Ceramic coating, PPF and boat detailing for Naramata vehicles and boats. Protection from lake sun and Naramata Road gravel. Free quote in 24 hours." (147 chars); H1 "Ceramic Coating & PPF for Naramata"; FAQ H2 "Questions from Naramata customers"; final CTA "Ready to protect your vehicle or boat?". Related: Summerland, Peachland, Oliver, Kelowna.

Photos: green Lamborghini (ceramic coating), teal paint close-up (paint correction), GMC Yukon (auto detailing), red Ferrari front end (PPF), boat on trailer (boats). The Ferrari badge close-up and the Mustang front were tried first and swapped out: the badge image has a built-in black border and the Mustang was too dark on the page.

Left out until Drew confirms: the [1 hour] drive time (FAQ now says "reached via Penticton and Highway 97"), [X days] job lengths, stats strip, pasted reviews, map embed and the $75 note. Hero location line and small print left out as on the other pages.

## peachland.html — `/locations/peachland` (draft copy, built and published Dec 21, 2026)

Same layout. Title "Ceramic Coating & PPF for Peachland Drivers | Drew's Autosports"; meta description "Ceramic coating, PPF and detailing for Peachland cars, trucks and boats. Protection from lakeside sun and Highway 97 rock chips. Free quote in 24 hours." (152 chars); H1 "Ceramic Coating & PPF for Peachland Drivers"; booking H2 "A short drive, and we make it easy"; final CTA "Ready to protect your vehicle?". Related: Summerland, Kelowna, Naramata.

Photos: white Porsche 911 (ceramic coating), red Ferrari (paint correction), GMC Yukon (auto detailing), black Porsche on the highway (PPF), boat on trailer (boats).

Left out until Drew confirms: the [30 minutes] drive time, [X days] job lengths, stats strip, pasted reviews, map embed and the $75 note. Hero location line and small print left out as on the other pages.

## lake-country.html — `/locations/lake-country` (draft copy, built and published Dec 21, 2026)

Same layout. Title "Ceramic Coating & PPF in Lake Country | Drew's Autosports"; H1 "Ceramic Coating & PPF for Lake Country Drivers"; final CTA "Ready to protect your vehicle?". Related: Kelowna, Vernon.

Changed from the draft because they state the unconfirmed [20 minutes] drive time:
- Meta description: "…cars, trucks and boats, from Winfield to Oyama. Free quote in 24 hours." (the draft had "20 minutes from Winfield").
- Booking H2: "A short drive down the highway" (draft: "Twenty minutes down the highway"). The intro says the studio is "a short drive south on Highway 97"; the draft's "one of the closest on your side of town" was left out as an unverified claim.
- FAQ "Can I drop my car off on the way to work?" ends at "Let us know your timing when you book." (earliest drop-off time not confirmed).

Photos: green Lamborghini, teal paint close-up, technician detailing a red car, white Camaro front end, boat on trailer.

Template change on Dec 21, 2026: the shared closing paragraph now ends "…so you can plan your drop-off." instead of "…plan the trip up Highway 97", which was wrong for Lake Country (south to Kelowna). This applies to every custom page.

## vernon.html — `/locations/vernon` (draft copy, built and published Dec 21, 2026)

Same layout. Title "Ceramic Coating & PPF for Vernon Drivers | Drew's Autosports"; meta description "Ceramic coating, PPF and detailing for Vernon cars, trucks and boats. Protection from winter road salt, sand and summer sun. Free quote in 24 hours." (150 chars); H1 "Ceramic Coating & PPF for Vernon Drivers"; eyebrow "Serving Vernon & the North Okanagan"; final CTA "Ready to protect your vehicle year-round?". Related: Lake Country, Kelowna.

Helpful reading: the draft's "How to Maintain Your Ceramic Coating (once published)" is already live at `/blog/ceramic-coating-maintenance`, so it's linked in Helpful reading and in the road-salt FAQ answer.

Photos: white Porsche 911 (ceramic coating), teal paint close-up (paint correction), GMC Yukon (auto detailing), red Ferrari front end (PPF), boat on trailer (boats).

Left out until Drew confirms: the [45 minutes] drive time, [X days] job lengths, stats strip, pasted reviews, map embed and the $75 note. Hero location line and small print left out as on the other pages.

## kelowna.html — `/locations/kelowna` (draft copy, built and published Dec 21, 2026)

Same layout, now on the Kelowna item too (it was the last one on the old shared layout). Title "PPF, Detailing & Ceramic Coating in Kelowna | Drew's Autosports"; H1 "Ceramic Coating, PPF & Detailing in Kelowna"; eyebrow "Our Kelowna studio"; booking H2 "Visit our Kelowna studio"; final CTA "Ready to book your vehicle in?". The ceramic coating section is kept short and links to the homepage and the cost article. Related: "Areas we serve" links all seven towns; Helpful reading adds "Best Ceramic Coating in Kelowna: 8 Things to Check".

Changed from the draft:
- Meta description says "our Acland Rd studio" instead of "our Rutland studio" (the draft asks to confirm whether Acland Rd is described as Rutland).
- The Webflow hero has no Get Directions button, so the directions link is in the booking section ("Find us", Google Maps). The repo copy has Get Directions in the booking card and the final CTA.

Photos: green Lamborghini, teal paint close-up, technician detailing a red car, white Camaro front end, boat on trailer.

Left out until Drew confirms: the hero location line with [10–20 minutes], the neighbourhood drive-time table (Rutland, Glenmore, Downtown, Mission, West Kelowna), [X days] job lengths, stats strip, pasted reviews and the map embed (Webflow).

Switching Kelowna to the custom layout also hides the shared sections there, including Section Contact ("Kelowna's most trusted"), which no longer shows on any location page.

## Webflow implementation (Locations CMS template)

The draft is also built in Webflow on the shared **Locations Template**. **Published on Dec 18, 2026** (full-site publish to drewsautosports.com and www). Backup taken first: "Before Osoyoos location page rebuild (Dec 18, 2026)".

### How it works
Two new Switch fields on each Locations item control the layout:

| Field | All eight towns (Osoyoos, Oliver, Summerland, Naramata, Peachland, Lake Country, Vernon, Kelowna) |
|---|---|
| Use custom page | on |
| Show shared sections | off |

- **Custom page on** shows: hero location line + "Call or Text" hero button, *Custom: Location services* (5 image/copy rows), *Custom: Booking + trust*, *Custom: FAQ + related + CTA* (after testimonials).
- **Shared sections on** shows the existing hero stats, the "View Our Services" button, Section Contact (now inside a wrapper so it can be hidden), the shared About and Services sections.
- The "From the Shop" gallery and testimonials still show on every page.
- SEO title and description now come from the new **Meta title** and **Meta description** fields. The other locations keep "{Name} Ceramic Coating" and their existing description, so they look the same as before.
- Fixed for every location: the hero "Get a Free Quote" button had no link and now goes to `/freequote`.

To give another town the new layout, fill its service, booking, trust, FAQ, related and **CTA Heading** fields and switch it over. The final CTA heading is bound to the CTA Heading field (added Dec 21, 2026), so it names each town.

### Published wording (brackets removed, not confirmed)
Before publishing, each unconfirmed fact was taken out of the copy rather than guessed:

| Was | Now live | When Drew confirms |
|---|---|---|
| about [2 hours] up Highway 97 (hero, FAQ) | "a straight drive up Highway 97" / "north on Highway 97" | add the drive time back |
| [X days] (booking step 3, FAQ) | "Timing depends on the service and your vehicle. We'll tell you exactly how long before you book." | add the day counts |
| clear [self-healing] film | "a clear film" | add "self-healing" if true |
| from $75 [/ft?] (boat price badge + list) | "From $75" | add "/ft" if per foot |
| [no mobile installs] (FAQ) | removed | add the line if confirmed |

### Still open
- FAQPage JSON-LD isn't added yet. Template custom code applies to every item, so add it per page with a CMS-bound embed.
- Hidden site-wide on Dec 18, 2026 until Drew confirms: the navbar "Now booking — Limited spots this month" banner (desktop and tablet) and the testimonial line "5.0 — based on 180+ verified reviews". Both are switched off, not deleted, so they're easy to turn back on.
- Section Contact ("Kelowna's most trusted") is no longer shown on any location page now that all eight use the custom layout. Check other pages for the "decade" descriptions.

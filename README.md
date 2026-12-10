# RepairLink Static Website

A static HTML/CSS/JavaScript website for `repairlink.store`. No WordPress or build framework is required to host the generated site.

## What's included

- Home, About, Contact, Services, Service Areas, How It Works, Resources, Privacy Policy, Terms, Accessibility, Thank You, and 404 pages.
- Six main service hubs: Plumbing, HVAC, Roofing, Garage Door, Electrical, and Fire Damage Restoration.
- 47 dedicated subservice pages (8 each for five categories and 7 for Garage Door).
- 50 state directory pages, 25 metro city pages, and 147 neighborhood directory pages. Location directory pages are intentionally `noindex` until verified against current service/ZIP coverage.
- Responsive CSS, accessible navigation, basic ZIP validation, metadata, canonical tags, Organization/WebSite/Service/Article/WebPage JSON-LD, robots.txt, and XML sitemap.
- A coverage CSV template and script for creating verified service-location and neighborhood pages.
- An optional Cloudflare Pages Function at `functions/api/lead.js` for forwarding leads to your own secure webhook.

## Important before launch

1. **Coverage:** The public coverage tool is ZIP-code/service based and can change. The full ZIP-level data could not be reliably extracted into this build. Do not treat the included neighborhood seed list as proof of coverage. Use your current downloaded service/ZIP spreadsheet to populate `coverage.csv`, then run `python generate_coverage_pages.py coverage.csv --output site`. Review every generated page before publishing. The included script is a starting generator; adapt its content template and add each page to the sitemap after checking unique content and actual provider capacity.
2. **Forms:** Static HTML cannot securely store or deliver form submissions by itself. The Contact form posts to `/api/lead`. The included Cloudflare Pages Function forwards submissions only after you configure the `LEAD_WEBHOOK_URL` environment variable (and optional `LEAD_WEBHOOK_SECRET`). Without that webhook, the function returns an error and no lead is delivered. Test spam protection, consent, routing, and notifications before launch. The ZIP search currently routes the visitor to the Contact page with the ZIP query parameter; it does not query a live coverage database.
3. **Business details:** No street address or phone number is published, as requested. Add verified business contact details only when you want them public. Do not add a fake local office or LocalBusiness schema.
4. **Legal pages:** Privacy and Terms are starter templates, not legal advice. Update them to match your actual data recipients, retention, tracking, jurisdiction, and business operations.
5. **Claims:** Do not claim 24/7 dispatch, licensed/insured/vetted providers, guaranteed response, fixed pricing, or service availability unless you can substantiate each claim.
6. **SEO:** No website can guarantee a Google ranking, impressions, or leads. Submit the sitemap to Google Search Console after deployment and monitor indexing, Core Web Vitals, queries, clicks, and lead conversions.

## Deploy to Cloudflare Pages

1. Extract the ZIP.
2. Create a Cloudflare Pages project and upload the contents of the `site` folder (or connect a Git repository whose build output directory is `site`).
3. For Git-based Cloudflare Pages deployment, set the build output directory to `site`; keep the root-level `functions/` folder in the repository so the lead endpoint is deployed. A pure drag-and-drop static upload will not deploy the Pages Function, so the form will not deliver leads until you deploy the function or connect another endpoint.
4. Add `repairlink.store` as a custom domain in Cloudflare Pages and follow its DNS instructions.
5. Test the homepage, all navigation links, mobile layout, 404 page, canonical URLs, sitemap, robots.txt, and forms.
6. Add the property to Google Search Console and submit `https://repairlink.store/sitemap.xml`.

## Coverage workflow

- Download the current service-by-ZIP coverage spreadsheet from your lead source.
- Keep only your six target services: plumbing, HVAC, roofing, garage door, electrical, and fire damage restoration.
- Normalize to the CSV columns in `coverage-template.csv`: `service,state_slug,city_slug,city_name,state_code,zip,neighborhoods`.
- One row represents one service + ZIP combination. `neighborhoods` is an optional semicolon-separated list, and should only include neighborhoods that are actually within the relevant city/ZIP area.
- Run the generator and review content. Do not mass-publish thin or near-duplicate pages. A neighborhood page should only be indexed when the service is genuinely available and the page has useful, unique local information.

## Files

- `site/` — deployable website.
- `build_site.py` — regenerates the initial site.
- `site/generate_coverage_pages.py` — generator for verified coverage rows; creates service/city and service/neighborhood pages plus a URL list.
- `site/coverage-template.csv` — sample CSV schema only; sample rows are illustrative and not proof of coverage.

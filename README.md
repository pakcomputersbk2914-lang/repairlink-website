# RepairLink Static Website

A static HTML/CSS/JavaScript website for `https://repairlink.store/`. The deployable website files are stored directly in the repository root. There is no `site/` directory in the current GitHub deployment layout and no framework build is required.

## What's included

- Home, About, Contact, Services, Service Areas, How It Works, Resources, Privacy Policy, Terms, Accessibility, Disclaimer, Thank You, and 404 pages.
- Six main service hubs: Plumbing, HVAC, Roofing, Garage Door, Electrical, and Fire Damage Restoration.
- Dedicated subservice pages and service-area directories.
- Responsive CSS, accessible navigation, metadata, canonical tags, structured data, `robots.txt`, and `sitemap.xml`.
- A coverage CSV template and a script for creating location pages from verified service-by-ZIP records.
- An optional Cloudflare Pages Function at `functions/api/lead.js` for forwarding a form submission to a secure webhook.

## Current deployment layout

The production website is served from the repository root:

- `index.html`, `about/`, `services/`, `service-areas/`, and the other public folders are at the root.
- Static assets are in `assets/`.
- Cloudflare Pages Functions are in `functions/api/`.

For a Git-connected Cloudflare Pages project, use the repository root as the root directory, leave the build command blank, and set the build output directory to `.` (the repository root). Keep the `functions/` directory in the repository so Pages can detect the optional function.

Do not set the output directory to `site` for this repository layout; that directory is not the current production source tree.

## Forms and lead delivery

The current Contact page uses phone links; it does not contain an HTML lead-submission form. The optional `/api/lead` Pages Function is present but will return a configuration error unless `LEAD_WEBHOOK_URL` is set in Cloudflare Pages environment variables. If a form is added later, connect it to this endpoint and test end-to-end delivery before advertising that requests are being received.

Optional environment variables:

- `LEAD_WEBHOOK_URL` — HTTPS endpoint you control (CRM, automation platform, or secure webhook receiver).
- `LEAD_WEBHOOK_SECRET` — optional bearer token expected by the receiver.
- `ALLOWED_ORIGIN` — optional; defaults to `https://repairlink.store`.

Keep webhook URLs and secrets out of browser JavaScript. Configure rate limiting and spam protection before accepting public submissions. A direct static upload does not deploy the root-level Pages Function.

## Coverage workflow

- Use only current, verified service-by-ZIP records.
- Keep the six target services: plumbing, HVAC, roofing, garage door, electrical, and fire damage restoration.
- Normalize rows to the columns in `coverage-template.csv`: `service,state_slug,city_slug,city_name,state_code,zip,neighborhoods`.
- One row represents one service + ZIP combination. The optional `neighborhoods` field is a semicolon-separated list; include only neighborhoods that genuinely fall within the relevant city/ZIP area.
- To generate pages into the current repository layout, run:

```bash
python generate_coverage_pages.py coverage.csv --output .
```

Review every generated page for accurate location mapping, unique local value, and real provider availability. Add only approved pages to `sitemap.xml`. Do not mass-publish thin or near-duplicate pages.

## Important before launch

1. Confirm that the public telephone number shown in site links is controlled by RepairLink and routes as intended.
2. Confirm actual provider capacity before publishing or promising service availability in any ZIP code.
3. Update the Privacy Policy to match actual data recipients, retention practices, analytics, and call handling.
4. Do not claim 24/7 dispatch, licensed/insured/vetted providers, guaranteed response, fixed pricing, or service availability unless each claim is substantiated.
5. Test the homepage, navigation, mobile layout, 404 page, canonical URLs, sitemap, robots.txt, and all contact routes after deployment.
6. No website can guarantee Google rankings, indexing, impressions, or leads. Monitor Search Console and verify real contact outcomes.

## Source and maintenance files

- Public site: repository root.
- `functions/api/lead.js`: optional Cloudflare Pages lead webhook.
- `generate_coverage_pages.py`: generator for verified service-location pages.
- `coverage-template.csv`: CSV schema template.
- `build_site.py`: legacy initial-site/package generator; it is not required for the current root-based Pages deployment.
- `SEO-PLAN.md`: SEO implementation notes.

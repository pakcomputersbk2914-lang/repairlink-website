# Deployment and lead-form setup

## Cloudflare Pages

For the optional lead endpoint, use a Git-connected Cloudflare Pages project:

- Repository root: project root (the folder containing `functions/` and `site/`).
- Build command: leave blank.
- Build output directory: `site`.
- The `functions/api/lead.js` file becomes `/api/lead`.

Add these environment variables in Cloudflare Pages > Settings > Environment variables:

- `LEAD_WEBHOOK_URL` — HTTPS endpoint you control (CRM, automation platform, or secure webhook receiver).
- `LEAD_WEBHOOK_SECRET` — optional bearer token expected by your webhook receiver.
- `ALLOWED_ORIGIN` — optional; defaults to `https://repairlink.store`.

Do not put webhook URLs or secrets in browser JavaScript. Keep secrets only in Cloudflare environment variables. Test the webhook with a test lead before taking live submissions. Configure rate limiting / Turnstile or equivalent anti-spam protection for production.

A direct static drag-and-drop upload does not include the root-level Pages Function. If you use direct upload, connect the form to another secure form endpoint instead, or deploy the Pages Function through a Git-connected Pages project.

## Form delivery test

1. Set `LEAD_WEBHOOK_URL` and deploy.
2. Submit a test request using a valid test email and ZIP code.
3. Confirm the webhook receives the fields and the lead appears in the correct inbox/CRM.
4. Confirm notification delivery and failure handling.
5. Update the Privacy Policy to identify actual recipients and retention practices.
6. Never represent a browser confirmation as a delivered lead unless the server and webhook confirm success.

## ZIP coverage import

The website's ZIP field currently passes the entered ZIP to the contact page. It does not query live coverage. Use the current service-by-ZIP coverage export to create a CSV based on `site/coverage-template.csv`, then run:

```bash
python site/generate_coverage_pages.py coverage.csv --output site
```

The script creates service/city and service/neighborhood pages for the supplied rows, plus `site/coverage-generated-urls.txt`. Review every page for accurate neighborhood-to-ZIP mapping, unique local value, and real provider availability. Add only approved pages to `sitemap.xml` and keep unverified location pages noindex.

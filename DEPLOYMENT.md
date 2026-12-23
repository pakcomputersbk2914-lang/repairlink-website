# Deployment and lead-form setup

## Cloudflare Pages production layout

The current production site files are stored directly in the Git repository root. There is no current `site/` folder in the repository's deployable layout.

For the Git-connected Cloudflare Pages project:

- Production branch: `main`
- Root directory: repository root (leave blank)
- Build command: leave blank
- Build output directory: `.` (repository root)
- Static pages: root `index.html` plus the root-level page folders and `assets/`
- Optional Pages Function: `functions/api/lead.js`

Do not configure `site` as the build output directory for the current repository layout. The `functions/` folder must remain in the repository for Cloudflare Pages to detect the function.

After a Git push, confirm the Pages deployment has completed successfully before treating the change as live. Check both the deployment status and the public domain.

## Optional lead endpoint

The endpoint at `/api/lead` forwards valid POST form submissions to a webhook. It returns HTTP 503 when `LEAD_WEBHOOK_URL` is not configured.

Add these variables in Cloudflare Pages > Settings > Environment variables:

- `LEAD_WEBHOOK_URL` — HTTPS endpoint you control (CRM, automation platform, or secure webhook receiver).
- `LEAD_WEBHOOK_SECRET` — optional bearer token expected by your webhook receiver.
- `ALLOWED_ORIGIN` — optional; defaults to `https://repairlink.store`.

Do not put webhook URLs or secrets in browser JavaScript. Keep secrets only in Cloudflare environment variables. Configure rate limiting and spam protection before accepting public submissions.

Important: the current Contact page does not contain an HTML lead form; it uses phone links. The optional endpoint is not a substitute for a form UI. If a form is added, test the full submission path and verify the webhook receives the data before claiming lead delivery.

## Form delivery test (if a form is enabled)

1. Set `LEAD_WEBHOOK_URL` and deploy.
2. Submit a test request using a valid test email and ZIP code.
3. Confirm the webhook receives all expected fields and the lead appears in the correct inbox/CRM.
4. Confirm notification delivery and failure handling.
5. Update the Privacy Policy to identify actual recipients and retention practices.
6. Never represent a browser confirmation as a delivered lead unless the server and webhook confirm success.

## ZIP coverage import

The website's ZIP field currently passes an entered ZIP to the Contact page; it does not query a live coverage database. Use the current service-by-ZIP coverage export to create a CSV based on `coverage-template.csv`, then run:

```bash
python generate_coverage_pages.py coverage.csv --output .
```

The script creates service/city and service/neighborhood pages, plus a generated URL list. Review every page for accurate neighborhood-to-ZIP mapping, unique local value, and actual provider availability. Add only approved pages to `sitemap.xml` and keep unverified location pages out of the index.

## Direct static upload

A direct static upload does not include the root-level Pages Function. If using direct upload, connect any future form to another secure form endpoint or deploy the Pages Function through a Git-connected Pages project.

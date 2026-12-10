# SEO implementation notes for RepairLink

## Target service taxonomy

Each core category has a hub page and dedicated supporting pages. Use the exact service intent in title/H1, explain the job scope, symptoms, evaluation process, safety limits, and questions to ask. Add links among closely related subservices and back to the hub.

## Keyword clusters (research starting points, not search-volume claims)

- Plumbing: plumber, emergency plumber, drain cleaning, leak detection, water heater repair, sewer line repair, pipe repair, toilet repair, sump pump service.
- HVAC: HVAC repair, AC repair, AC installation, furnace repair, heating installation, heat pump service, HVAC maintenance, ductwork repair, thermostat installation.
- Roofing: roofer, roof repair, roof replacement, roof inspection, storm damage roof repair, roof leak repair, shingle roofing, metal roofing, flat roofing.
- Garage Door: garage door repair, spring replacement, opener repair, garage door installation, panel repair, track and roller repair, garage door maintenance.
- Electrical: electrician, emergency electrician, panel upgrade, wiring repair, outlet repair, lighting installation, circuit breaker repair, EV charger installation, surge protection.
- Fire Damage Removal & Restoration: fire damage removal, fire damage cleanup, smoke damage cleanup, soot removal, smoke odor removal, contents cleaning, structural fire repair, fire-related water damage, emergency board-up.

## Entities and semantic relationships

Use entities naturally in copy: plumbing systems, water supply, drainage, fixtures, water heaters; HVAC systems, air conditioning, furnaces, heat pumps, ductwork, thermostats; roofing materials, flashing, shingles, membranes, roof ventilation; garage door springs, tracks, rollers, openers, photo-eyes; electrical panels, circuit breakers, wiring, GFCI, EV charging; fire restoration, smoke, soot, contents, structural materials, water extraction. Do not repeat entity lists unnaturally.

## Structured data

The generated pages include WebSite, WebPage, Service, and Article JSON-LD where relevant. There is no LocalBusiness markup because no public office location was supplied and the site should not imply that it operates a local trade business. Review schema against actual business facts before deployment.

## Indexing rules

Core service and educational pages are included in the sitemap. State/city/neighborhood directory pages are noindex and excluded from the sitemap until verified service + ZIP coverage is loaded and the page has unique local value. This avoids publishing unsubstantiated location claims and doorway pages.

## Conversion and analytics

Before launch, configure a secure form endpoint, spam controls, a privacy-compliant analytics setup, event tracking for form starts/submissions, and call tracking only if a real business phone number and compliant call routing are available. Never count a client-side success message as a delivered lead.

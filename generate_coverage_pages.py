#!/usr/bin/env python3
import argparse,csv,re
from pathlib import Path
p=argparse.ArgumentParser(description='Generate location pages from verified service-by-ZIP coverage')
p.add_argument('csv_file'); p.add_argument('--output',default='site'); a=p.parse_args(); root=Path(a.output)
services={'plumbing':'Plumbing','hvac':'HVAC','roofing':'Roofing','garage-door':'Garage Door','electrical':'Electrical','fire-damage-restoration':'Fire Damage Restoration'}
rows=list(csv.DictReader(open(a.csv_file,encoding='utf-8-sig'))); urls=[]
for r in rows:
 s=r.get('service','').strip().lower(); state=r.get('state_slug','').strip().lower(); city=r.get('city_slug','').strip().lower(); name=r.get('city_name','').strip(); code=r.get('state_code','').strip().upper(); z=r.get('zip','').strip()
 if s not in services or not re.fullmatch(r'\d{5}',z) or not all([state,city,name,code]): continue
 neighborhoods=[x.strip() for x in r.get('neighborhoods','').split(';') if x.strip()]
 title=f'{services[s]} in {name}, {code}'
 intro=f'{services[s]} information for ZIP code {z} in {name}, {code}. Confirm current provider capacity, exact address eligibility, and project details before accepting a request.'
 def write_page(path,heading,description,body):
  path.mkdir(parents=True,exist_ok=True); rel='/' + str(path.relative_to(root)).replace('\\','/') + '/'
  html='<!doctype html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+heading+' | RepairLink</title><meta name="description" content="'+description+'"><meta name="robots" content="index,follow"><link rel="canonical" href="https://repairlink.store'+rel+'"><link rel="stylesheet" href="/assets/css/styles.css"></head><body><main class="container section content"><a href="/">RepairLink</a> / <a href="/service-areas/">Service Areas</a><span class="tag">VERIFIED SERVICE / ZIP RECORD</span><h1>'+heading+'</h1><p>'+description+'</p>'+body+'<div class="callout">A ZIP-code match does not guarantee current provider capacity, an appointment, or acceptance of a specific job. Confirm directly before relying on service availability.</div><a class="btn dark" href="/contact/?zip='+z+'">Request availability →</a></main></body></html>'
  (path/'index.html').write_text(html); urls.append('https://repairlink.store'+rel)
 citypath=root/'service-areas'/state/city/s
 body='<h2>Service considerations</h2><p>Describe the problem, affected equipment or materials, and whether the work is repair, replacement, inspection, or restoration. Ask for written scope, qualifications, timing, and pricing.</p><h2>Neighborhoods in this service area</h2><ul>'+''.join('<li>'+n+'</li>' for n in neighborhoods)+'</ul>'
 write_page(citypath,title,intro,body)
 for n in neighborhoods:
  nslug=re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')
  ntitle=f'{services[s]} in {n}, {name}, {code}'
  nintro=f'{services[s]} service-area information for {n}, {name}, {code}, associated with ZIP code {z}. Confirm the property address and provider capacity before booking.'
  nbody='<h2>Planning the service</h2><p>Neighborhood boundaries and postal ZIP boundaries do not always match. Confirm the property ZIP code, exact work location, and whether the provider accepts this job type. Ask for a written estimate and verify credentials where required.</p><h2>Related service information</h2><p>Read the main <a href="/services/'+s+'/">'+services[s]+' service guide</a> for general information and preparation questions.</p>'
  write_page(citypath/nslug,ntitle,nintro,nbody)
with open(root/'coverage-generated-urls.txt','w',encoding='utf-8') as f: f.write('\n'.join(sorted(set(urls))))
print('Generated',len(urls),'verified service-area pages. Review content and sitemap before publishing.')

#!/usr/bin/env python3
"""Dependency-free static check: internal links/assets, fragment targets, metadata, JSON-LD."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]/'docs'
class Doc(HTMLParser):
 def __init__(self,p):
  super().__init__(convert_charrefs=True);self.links=[];self.ids=set();self.dupes=[];self.h1=0;self.title='';self.in_title=False;self.description='';self.in_schema=False;self.schema=[];self.schema_buffer='';self.images=[];self.feed(p.read_text(encoding='utf-8'))
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id'in a:
   if a['id'] in self.ids:self.dupes.append(a['id'])
   self.ids.add(a['id'])
  if tag=='h1':self.h1+=1
  if tag=='title':self.in_title=True
  if tag=='meta' and a.get('name')=='description':self.description=a.get('content','')
  if tag=='script' and a.get('type')=='application/ld+json':self.in_schema=True;self.schema_buffer=''
  if tag in ('a','link') and a.get('href'):self.links.append(a['href'])
  if tag in ('img','script') and a.get('src'):self.links.append(a['src'])
  if tag=='img':self.images.append(a)
 def handle_endtag(self,tag):
  if tag=='title':self.in_title=False
  if tag=='script' and self.in_schema:self.schema.append(json.loads(self.schema_buffer));self.in_schema=False
 def handle_data(self,s):
  if self.in_title:self.title+=s
  if self.in_schema:self.schema_buffer+=s
pages={p:Doc(p) for p in root.rglob('*.html')};errors=[];titles=set();descs=set();count=0
for p,d in pages.items():
 name=str(p.relative_to(root));
 if d.h1!=1:errors.append(f'{name}: H1 count {d.h1}')
 if not d.title or d.title in titles:errors.append(f'{name}: missing/duplicate title')
 if not d.description or d.description in descs:errors.append(f'{name}: missing/duplicate description')
 titles.add(d.title);descs.add(d.description)
 if d.dupes:errors.append(f'{name}: duplicate IDs {d.dupes}')
 if p.name!='404.html' and not d.schema:errors.append(f'{name}: missing JSON-LD')
 for a in d.images:
  if 'alt' not in a:errors.append(f'{name}: missing alt')
  if not a.get('width') or not a.get('height'):errors.append(f'{name}: missing image dimensions')
 for l in d.links:
  u=urlsplit(l)
  if u.scheme or u.netloc:continue
  if p.name=='404.html' and u.path.startswith('/'):continue # deployment-aware 404 path
  dest=(p.parent/unquote(u.path)).resolve() if u.path else p
  if dest.is_dir():dest=dest/'index.html'
  count+=1
  if not dest.exists():errors.append(f'{name}: missing {l}')
  elif u.fragment and dest in pages and unquote(u.fragment) not in pages[dest].ids:errors.append(f'{name}: missing fragment {l}')
ET.parse(root/'sitemap.xml')
print(f'{len(pages)} HTML files; {count} internal link/asset references; {len(errors)} errors.')
if errors: print('\n'.join(errors));raise SystemExit(1)

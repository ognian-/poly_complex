"""Collect read-only source pins; primary-source premises stay attributed."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
 roles=['theory328-hodge-source-review.json','theory328-trace-artin-corpus.json','theory328-geometric-corpus.json']
 pins={};families=set()
 def add(p,h):
  assert file_sha(ROOT/p)==h,p
  if p in pins:assert pins[p]==h,p
  pins[p]=h
 for s in read(roles[0])['mirrored_primary_sources']:
  add(s['path'],s['raw_sha256']);families.add(s['id'])
  add(str((ROOT/s['path']).parent.parent/'source.tar'),s['archive_sha256'])
 for s in read(roles[1])['sources']:
  families.add(s['paper'])
  for key in ('archive','file'):add(s[key]['path'],s[key]['sha256'])
 for s in read(roles[2])['contacts']:
  if 'primary_url' in s:continue
  families.add(s['paper'])
  if 'paths' in s:
   for p,h in zip(s['paths'],s['sha256']):add(p,h)
  else:add(s['path'],s['sha256'])
 standard=read(roles[0])['browser_primary_consultation']
 standard+= [s for s in read(roles[2])['contacts'] if 'primary_url' in s]
 install('theory328-corpus.json',json_data({'schema':'Theory328Corpus-v1',
  'review':pin('theory328-corpus.md'),'role_evidence':[pin(p) for p in roles],
  'source_pins':pins,'primary_preprint_families':sorted(families),
  'standard_primary_premises':standard,'web_access_date':'2026-09-30',
  'blind_before_conditioned':True,'mirror_read_only':True,'mirror_downloads_or_changes':0,
  'source_nearness_does_not_bind_receiver':True,'automatic_promotions':0}))
 print('PASS source intake',len(families),'families',len(pins),'immutable mirror inputs')
if __name__=='__main__':build()

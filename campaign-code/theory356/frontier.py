"""Versioned retained frontier and advisory intake questions; never promotes."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,argparse,subprocess,sys
ROOT=Path(__file__).resolve().parents[2]
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest(),'bytes':(ROOT/p).stat().st_size}
def rows():
 return [json.loads(s) for p in ['discovery-frontier/events-v1.jsonl','discovery-frontier/theory356-events.jsonl'] for s in (ROOT/p).read_text().splitlines()]
def view(line=None):
 heads={};orig={}
 for x in rows():
  if x['event']=='discovered':orig[x['relation_id']]=x
  heads[x['relation_id']]=x
 return [{'relation_id':k,'status':v['event'],'question':orig[k]['question'],'lines':orig[k]['lines'],'next_probe':v.get('next_probe',orig[k]['next_probe']),'evidence':v.get('evidence',orig[k].get('provenance',[]))} for k,v in heads.items() if line is None or line in orig[k]['lines']]
def validate():
 m=read('discovery-frontier/manifest-v2.json');old=read(m['parent_manifest']['path'])
 assert pin(m['parent_manifest']['path'])['sha256']==m['parent_manifest']['sha256']
 assert pin(old['event_prefix']['path'])['sha256']==old['event_prefix']['sha256']
 for p in old['frozen_baseline_pins']:
  if p['path'] in ('search-current.json','search-manual.md'):
   raw=subprocess.check_output(['git','show',old['baseline_commit']+':'+p['path']],cwd=ROOT)
   assert sha256(raw).hexdigest()==p['sha256']
  else:assert pin(p['path'])['sha256']==p['sha256']
 for p in m['pins']:assert pin(p['path'])['sha256']==p['sha256'],p['path']
 data=rows();assert [x['sequence'] for x in data]==list(range(1,len(data)+1))
 for x in data:assert type(x['automatic_promotions']) is int and x['automatic_promotions']==0
 assert m['selected_statuses']==dict(Counter(v['status'] for v in view()))
 return dict(status='PASS',selected_statuses=m['selected_statuses'],original_slot_accounting_complete=True,manual_semantic_mapping_complete=False,receiver_local_adjudication_complete=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();sp=p.add_subparsers(dest='cmd',required=True)
 l=sp.add_parser('list');l.add_argument('--line');sp.add_parser('validate')
 a=p.parse_args();print(json.dumps(validate() if a.cmd=='validate' else {'automatic_promotions':0,'selected_relations':view(a.line),'full_advisory_slot_pool':'literature/intake-backlog/theory356/manifest.json'},indent=2,sort_keys=True))
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Complete the eleven unfinished blind selectors using one public owner."""
import hashlib,json,pathlib,time
from datetime import datetime,timezone
from types import SimpleNamespace
import theory368_search as api
R=pathlib.Path(__file__).resolve().parents[3];O=pathlib.Path(__file__).resolve().parent
B=O/'batch-completion'
def utc():return datetime.now(timezone.utc).isoformat()
def pin(p):
 p=str(p);b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,d):
 with p.open('x') as f:json.dump(d,f,sort_keys=True,indent=2);f.write('\n')
plan=json.loads((O/'batch-completion-plan-v1.json').read_text())
start=utc();clock=time.monotonic();live=None;results=[]
try:
 config,ref=api.load_config('theory376-search-current-v1.json')
 live=api.load_backend(config).AtlasObjectBoundSearch(given=[],use_catalogue=False,config=config['data'])
 for probe in plan['unfinished_probes']:
  now=utc();t=time.monotonic()
  result=live.interfaces(probe['obligation']['expected_type'],16)
  result=api.attach_declaration_cautions(result,SimpleNamespace(command='interfaces'),config)
  row=dict(id=probe['id'],start_utc=now,end_utc=utc(),elapsed_seconds=time.monotonic()-t,result=result,automatic_promotions=0)
  save(B/(probe['id']+'.json'),row);results.append(row)
 live.verify()
finally:
 if live is not None:live.close()
save(B/'execution-v1.json',dict(schema='Theory377BlindSingleOwnerCompletion-v1',start_utc=start,end_utc=utc(),elapsed_seconds=time.monotonic()-clock,public_API='AtlasObjectBoundSearch(given=[],use_catalogue=False,config=data).interfaces(exact_output_sort,16)',backend=config['backend'],configuration=ref,given=[],catalogue=False,native_checker_calls=0,owner_closed=True,results=results,automatic_promotions=0))
print(json.dumps(dict(completed=len(results),elapsed_seconds=time.monotonic()-clock,owner_closed=True)))

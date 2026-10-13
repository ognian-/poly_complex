"""Bounded actual401 checked-service and typed-policy advisory execution.

Consumes exact root-selected candidate contracts. Writes only this owned support
folder. Root must install the exact review-runtime documentary bytes separately;
there is no registry, atlas, grammar, ledger, alias, or mathematical admission.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import argparse,copy,gzip,json,subprocess,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def need(ok,why):
 if not ok:raise ValueError(why)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;need(p.resolve().is_relative_to(R)and not p.is_symlink(),'Contained exact file required');b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,x):
 p=D/name;need(p.resolve().is_relative_to(D),'Owned output only');raw=(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();need(len(raw)<100_000_000,'Individual Git size cap');need(not p.exists()or p.read_bytes()==raw,'Immutable output differs: '+name);p.parent.mkdir(parents=True,exist_ok=True)
 if not p.exists():p.write_bytes(raw)
 return pin(p)
def read(name):return json.loads((D/name).read_bytes())
def load(contracts):
 cp=pin(contracts);doc=json.loads(core.read_pin(cp));rows=doc['services'];cap=json.loads((R/'campaign-code/theory401/prep/predecessor-capture-v1.json').read_bytes());cfg=json.loads(core.read_pin(cap['current_search']));old=json.loads(core.read_pin(cap['checked_service_prefix']));core.read_pin(cap['current_manual'])
 need(rows and len({r['id']for r in rows})==len(rows),'Unique nonempty current candidates required')
 need(len(old['services'])==cap['previous_checked_service_count']==210,'Actual current predecessor service count')
 need(not {r['id']for r in rows}&{r['id']for r in old['services']},'Duplicate inherited candidate')
 for r in rows:
  need(r['capability']=='checked-instance'and r['native_source_port']is False and r['automatic_promotions']==0,'Candidate authority boundary')
  for ref in [r['implementation'],*r['dependencies'],*r['evidence'],*[r[k+'_example']for k in ('positive','changed','hostile')]]:core.read_pin(ref)
 return cp,rows,cap,cfg,old

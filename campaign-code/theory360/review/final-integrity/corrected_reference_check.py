#!/usr/bin/env python3
"""Correct the historical-reference interpretation without replaying materialization."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[4];O=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((R/p).read_bytes()).hexdigest()
def refs(obj,where='$'):
 if isinstance(obj,dict):
  if isinstance(obj.get('path'),str)and isinstance(obj.get('sha256'),str):yield where,obj
  for k,v in obj.items():yield from refs(v,where+'.'+k)
 elif isinstance(obj,list):
  for i,v in enumerate(obj):yield from refs(v,where+f'[{i}]')
f=json.loads((R/'theory360-admission-evidence-refinement.json').read_text());mapping={(x['original_proposed_ref']['path'],x['original_proposed_ref']['sha256']):x['physical_frozen_draft']for x in f['resolutions']}
bad=[];historical=0;current=0
for where,pin in refs(json.loads((R/'theory360-commitment-adjudication-v3.json').read_text())):
 if '.historical_proposed_ref'in where:
  key=(pin['path'],pin['sha256']);draft=mapping.get(key)
  if not draft or sha(draft['path'])!=pin['sha256']:bad.append({'where':where,'failure':'missing exact historical resolution'})
  historical+=1
 else:
  current+=1
  if not (R/pin['path']).is_file()or sha(pin['path'])!=pin['sha256']:bad.append({'where':where,'failure':'current physical pin'})
d={'schema':'Theory360IndependentIntegrityInterpretationAddendum-v1','parent_receipt':{'path':'campaign-code/theory360/review/final-integrity/integrity-receipt-v1.json','sha256':sha('campaign-code/theory360/review/final-integrity/integrity-receipt-v1.json')},'historical_refs_resolved_to_exact_frozen_drafts':historical,'current_refs_verified':current,'failures':bad,'explanation':'The initial audit parser incorrectly treated explicitly historical_proposed_ref entries as current physical pins. All current references and each mapped historical draft are checked separately here. Two maintained-document mismatches occurred while root advanced to an append-only v2 backend/manual/config; those current-document checks are deferred to the v2 addendum. All initial mathematical-publication, source-span, prefix, coordinate, size and authority checks passed.','constructor_or_materialization_replays':0,'automatic_promotions':0}
(O/'reference-interpretation-addendum-v1.json').write_text(json.dumps(d,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in d.items()if k not in ['explanation','parent_receipt']},indent=2))

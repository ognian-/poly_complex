#!/usr/bin/env python3
"""Complete the independently identified current-receiver qualifications."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory405/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b
 else:f.write_bytes(b)
p=D+'root/selected-records-input-v2.json';j=json.loads((R/p).read_text());changes=[]
for r in j['records']:
 old=r['actual_receiver'];new=old
 new=new.replace('Actual four-branch CM19 donors lambda=4,5,11 at good prime191,','Actual four-branch CM19 donors lambda=6,8,12 at good prime191, retaining the older lambda=4,5,11 exclusions as inputs,')
 new=new.replace('Five scalar Fourier modes do not yet specify seven-component normal insertions.','The five declared scalar Hamiltonians now specify a seven-by-five normal adapter with constant kernel and rank four. The original physical normal insertions and their Floer responses remain to be compared.')
 new=new.replace('Actual finite ordinary W3 subgroup','Actual finite ordinary W4 shifted subgroup and its W3 Frobenius target')
 if r['ordinal']==48:new='Actual ordinary length-four p-typical de Rham-Witt shifted nine-form subgroup of F3[e]/e^10, with explicit Frobenius to the length-three subgroup, Verschiebung and restriction. This is a finite ordinary module, not the full derived Nygaard or solid receiver.'
 if old!=new:
  r['actual_receiver']=new;r['evidence'].append(pin(D+'root/qualify_selection_v3.py'))
  r['receiver_revision_input']=dict(manifest=pin(p),json_pointer=f"/records/{r['ordinal']-1}")
  changes.append(dict(ordinal=r['ordinal'],before=old,after=new))
j['previous_revision']=pin(p);j['schema']='Theory405RootSelectedRecords-v3'
j['qualification']='All reviewed current receiver descriptions reflect the actual changed donor, Witt length, Hamiltonian adapter and original-marking producer. Historical candidates and earlier selections remain frozen.'
freeze(D+'root/current-receiver-qualifications-v2.json',dict(schema='Theory405CurrentReceiverQualifications-v2',root_adjudicated=True,automatic_promotions=0,records=changes,previous=pin(D+'root/current-receiver-qualifications-v1.json')))
freeze(D+'root/selected-records-input-v3.json',j)
print('Frozen final current receiver selection v3; changed receivers:',len(changes))

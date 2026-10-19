import json,gzip,hashlib
from pathlib import Path
R=Path('/home/ogi-agent/github/poly_complex');D=R/'campaign-code/theory434/review-late-source';out={};docs={};checks={}
def document(pin):
 p=R/pin['path']
 if str(p) not in docs:
  raw=p.read_bytes();assert len(raw)==pin['bytes'] and hashlib.sha256(raw).hexdigest()==pin['sha256'];docs[str(p)]=json.loads(gzip.decompress(raw) if p.suffix=='.gz' else raw)
 return docs[str(p)]
def resolve(ref):
 d=document(ref['manifest'])
 for k in ref['json_pointer'].split('/')[1:]:d=d[int(k)] if isinstance(d,list) else d[k]
 assert ref['full_record_preserved'];return d
for kind in ['literal','source','discussion','discovery']:
 p=R/f'campaign-code/theory434/root/{kind}-consumer-adjudication-v1.json.gz';d=json.loads(gzip.decompress(p.read_bytes()));indices=[]
 for r in d['rows']:
  original=resolve(r['exact_original_consumer']);inherited=resolve(r['inherited_consumer']);assert r['root_adjudicated'] and not r['full_parent_closed'];assert r['root_current_receiver_admission']['path'].endswith('receiver-qualifications-v2.json');indices.append(r['exact_original_consumer']['json_pointer'])
 if kind!='discovery':assert len(indices)==len(set(indices))
 # Full predecessor row count must equal exact pointers, with no omitted facet.
 predecessor=document(d['rows'][0]['exact_original_consumer']['manifest'])
 if kind!='discovery':
  assert len(predecessor['rows'])==len(indices);assert set(indices)=={f'/rows/{j}' for j in range(len(indices))}
 else:
  assert len(predecessor['questions'])==len(set(indices));assert set(indices)=={f'/questions/{j}' for j in range(len(predecessor['questions']))}
  inherited_doc=document(d['rows'][0]['inherited_consumer']['manifest']);assert len(inherited_doc['rows'])==len(d['rows']);assert {r['inherited_consumer']['json_pointer'] for r in d['rows']}=={f'/rows/{j}' for j in range(len(d['rows']))}
 out[kind]={'rows':len(indices),'every_original_row_carried_once':kind!='discovery','distinct_original_questions':len(set(indices)),'all_original_and_inherited_pointers_resolve':True,'full_parent_closure':False,'root_current_qualification':'v2'}
out['automatic_promotions']=0;(D/'carry-audit-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

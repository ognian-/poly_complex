import sys,json,gzip,hashlib,datetime
from pathlib import Path
sys.path.insert(0,'campaign-code/theory387/continuity-prep')
from read_inventory_v1 import Adapter
P=Path(__file__).parent
A=Adapter('campaign-code/theory387/continuity-prep/adapter-input-v2.json')
x=json.load(open('campaign-code/theory387/continuity-prep/assignment-geometry-v1.json'))
rows=[];facets={}
for b in x['original_binding_assignments']:
 r=A.binding_payload(b['commitment_id'],b['facet_id'],all_contexts=True)
 latest=r.pop('latest_receiver');r['latest_receiver_refs']={k:v for k,v in latest.items() if k.endswith('_ref') or k.endswith('_refs')}
 r['latest_root_current_residual']=latest.get('latest_root_current_residual')
 rows.append(r)
 facets.setdefault(b['facet_id'],r)
payload=dict(schema='Theory387GeometryLiteralPayload-v1',bindings=rows,source_actions=[dict(ordinal=s['inventory_ordinal'],literal=A.actions[s['inventory_ordinal']]) for s in x['original_literal_source_action_assignments']],documents=A.documents,all_contexts_preserved=True,automatic_promotions=0)
(P/'literal-payload-compact-v1.json.gz').write_bytes(gzip.compress(json.dumps(payload,sort_keys=True).encode(),mtime=0))
qs=[]
for fid,r in facets.items():
 o=r['original_registered_context']; c=r['current_context'];
 qs.append(dict(facet_id=fid,question=json.dumps(o,ensure_ascii=False)[:2200],original_context=o,current_context=c))
reverse=['nonseparating compactified Jacobian conductor theta line normalization boundary stabilizer descent','Hermitian quartic Frobenius line lattice fixed sublattice integral saturation','CM cyclotomic divisor product integral straightening A3 polarization correspondence','CM theta odd Schwartz gradient Gaussian tail Weil same common cover rational H1','K3 actual section Mukai Clifford cap trace deformation kernel','multi Rees valuation integral central fibre log canonical supported nearby specialization','nonample cyclic surface cover new irregularity mixed fundamental class','Gale proper character harmonic period smooth cellular gauge Laurent pairing']
freeze=dict(schema='Theory387GeometryProspectiveQuestions-v1',frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline='41e7f581721a6115b1001485f7c8d9141022e03d',tests=[dict(ordinal=t['original_ordinal'],test_id=t['original_test']['id'],experiment=t['original_test']['experiment'])for t in x['tests']],facets=qs,reverse_source_questions=reverse,constructors_chosen=False,automatic_promotions=0)
if not (P/'before-search-v1.json').exists(): (P/'before-search-v1.json').write_text(json.dumps(freeze,indent=2))
(P/'facets-readable-v1.txt').write_text('\n\n'.join(f"{i} {f['facet_id']}\n{json.dumps(f['original_context'],ensure_ascii=False)}"for i,f in enumerate(qs)))
print('bindings',len(rows),'facets',len(facets),'sources',len(payload['source_actions']))

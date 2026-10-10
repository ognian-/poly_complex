"""Publish only explicit root-selected, freshly reviewed mathematical decisions."""
from pathlib import Path
from hashlib import sha256
import copy,json,sys
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'apoly'))
from federated_atlas import manifest_chain, canonical as atlas_canonical
from theory253_global_index import grammar_chain

def data(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def compact(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x,raw=False):
 b=x if raw else data(x);f=ROOT/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
NOTE='campaign-code/theory370/root/CM15-carrier-qualification-v1.md'
RECORDS='atlas-deltas/theory370/reviewed-records-v2.json';ADMISSION='campaign-code/theory370/root/scoped-math-admission-v2.json'
records=read('campaign-code/theory370/root/selected-records-input-v2.json')['records']
parents={q['commitment_id'] for q in read('campaign-code/theory370/execution-scope-v1.json')['questions']}
assert len(parents)==63 and all(set(r['parents'])<=parents for r in records)
record_ref=freeze(RECORDS,dict(schema='ReviewedFrontierRecords-v1',records=records,mathematical_results=sum(r['record_kind']=='scoped-result' for r in records),pending_questions=sum(r['record_kind']=='pending-question' for r in records),automatic_promotions=0))
admission_ref=freeze(ADMISSION,dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',status='ADMITTED-SCOPED-WITH-GUARDS',automatic_promotions=0,root_mathematics=pin(NOTE),scope_execution_complete=False,decisions=[dict(id=r['id'],record_sha256=sha256(compact(r)).hexdigest(),authority_class=r['authority_class'],original_parent_closed=False) for r in records]))
lib=copy.deepcopy(read('atlas-deltas/theory370/reviewed-frontier-manifest-v1.json'));assert lib['libraries'][-1]['campaign']=='Theory370';lib['libraries'][-1]=dict(campaign='Theory370',admission=admission_ref,records=record_ref);lib['previous_manifest']=pin('atlas-deltas/theory370/reviewed-frontier-manifest-v1.json')
library_ref=freeze('atlas-deltas/theory370/reviewed-frontier-manifest-v2.json',lib)
freeze('theory370-discovery-backlog-v2.json',dict(schema='Theory370PersistentDiscoveryBacklog-v1',original_complete_scope=pin('campaign-code/theory370/execution-scope-v1.json'),inherited_parents=63,inherited_operative_pairs=1229,inherited_facets=290,inherited_historical_variants=1508,inherited_source_actions=46,new_facets=[dict(facet_id=r['id'],parents=r['parents'],question=r['remaining_operand'],completion_test=r['remaining_operand'],evidence=r['evidence'],guards=r['guards'],status='pending',scope_of_completed_local_result=r['statement'],broad_parent_closed=False,automatic_promotions=0) for r in records],authoritative_records=record_ref,root_admission=admission_ref,complete_successor_freeze_pending=True,automatic_promotions=0))
physical_records=[records[-1]]
parentatlas='atlas-deltas/theory370/atlas/manifest.json';chain,base=manifest_chain(ROOT,parentatlas);target=json.loads(base.read_bytes());cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
for entry in chain:
 m=entry['data']
 for col in cols:
  assert len(target[col])==m['collections'][col]['parent_length']
  raw=(ROOT/m['deltas'][col]['path']).read_bytes();assert sha256(raw).hexdigest()==m['deltas'][col]['file_sha256']
  for line in raw.splitlines():
   item=json.loads(line);assert item['collection']==col and item['ordinal']==len(target[col]);target[col].append(item['payload'])
  assert len(target[col])==m['collections'][col]['target_length']
 target=dict(m['top_level_overlay'],**{c:target[c] for c in cols})
digest=lambda x:sha256(atlas_canonical(x).encode('ascii')).hexdigest();old=chain[-1]['data'];assert digest(target)==old['target_semantic_digest']
parent_ids={}
for cid in parents:
 matches=[r['id'] for r in target['nodes'] if 'question' in r['id'] and r['id'].endswith('-'+cid)];assert matches,cid;parent_ids[cid]=sorted(matches)[0]
add={c:[] for c in cols}
for r in physical_records:
 add['nodes'].append(dict(r,name=r['statement'],lineage='theory370',carrier=RECORDS,root_admission=admission_ref,executor=None))
 for cid in sorted(set(r['parents'])):
  add['edges'].append(dict(id='t370-rel-'+r['id']+'-'+cid,source=r['id'],target=parent_ids[cid],kind='enriches-pending-receiver',strength='scoped-written' if r['record_kind']=='scoped-result' else 'question',guards=r['guards'],parent_commitment_id=cid,semantic_executable=False,automatic_promotions=0,evidence=record_ref,full_parent_closed=False,open_frontier=True))
 add['proof_routes'].append(dict(id='t370-route-'+r['id'],name=r['statement'],carrier=RECORDS,authority_class=r['authority_class'],evidence=r['evidence'],root_admission=admission_ref,semantic_executable=False,automatic_promotions=0,full_parent_closed=False,construction_defined=r['record_kind']=='scoped-result'))
 add['residual_signatures'].append(dict(id='t370-residual-'+r['id'],parent_ids=r['parents'],question=r['remaining_operand'],guards=r['guards'],status='pending',automatic_promotions=0,evidence=record_ref,semantic_executable=False))
meta={};deltas={}
for col in cols:
 n=len(target[col]);target[col].extend(add[col]);assert len({r['id'] for r in target[col]})==len(target[col]),col
 path='atlas-deltas/theory370/qualification/atlas/'+col+'.jsonl';raw=b''.join((atlas_canonical(dict(collection=col,ordinal=n+i,payload=r))+'\n').encode('ascii') for i,r in enumerate(add[col]));p=freeze(path,raw,raw=True)
 meta[col]=dict(parent_length=n,delta_length=len(add[col]),target_length=len(target[col]),target_collection_digest=digest(target[col]));deltas[col]=dict(path=path,file_sha256=p['sha256'],record_count=len(add[col]))
target['current_receiver_qualifications']={'t370-CM15-primitive-integral-rational-exceptional-Hodge-target':'t370-CM15-full-Jacobian-mixed-factor-carrier-qualification'}
target['active_search']='theory370-search-current-v2.json';target['reviewed_mathematical_extension']=dict(manifest=library_ref,authority_boundary='Scoped reviewed written/source/computational/formal-kernel results; no new native rule or parent closure.');target['new_counts']={c:len(add[c]) for c in cols};target['global_counts']={c:len(target[c]) for c in cols}
atlas_ref=freeze('atlas-deltas/theory370/qualification/atlas/manifest.json',dict(format_version=2,parent_manifest=parentatlas,parent_manifest_sha256=pin(parentatlas)['sha256'],parent_semantic_digest=old['target_semantic_digest'],target_semantic_digest=digest(target),collections=meta,deltas=deltas,top_level_overlay={k:v for k,v in target.items() if k not in cols}))
parentgrammar='atlas-deltas/theory370/grammar-manifest.json';og,_=grammar_chain(ROOT,parentgrammar);gm=read(parentgrammar)
written=[dict(id='t370-written-'+r['id'],name='Theory370['+r['id']+']',arity=1,input_sorts=['WrittenReceiverSpecification370'],output_sort='ScopedWrittenResult370',receiver_record_id=r['id'],guards=r['guards'],authority_class=r['authority_class'],semantic_executable=False,native_binding=None,evidence=record_ref,automatic_promotions=0) for r in physical_records if r['record_kind']=='scoped-result']
gpath='atlas-deltas/theory370/qualification/grammar.jsonl';raw=b''.join((atlas_canonical(dict(ordinal=len(og)+i,payload=r))+'\n').encode('ascii') for i,r in enumerate(written));gp=freeze(gpath,raw,raw=True)
grammar_ref=freeze('atlas-deltas/theory370/qualification/grammar-manifest.json',dict(format_version=2,kind='grammar-delta',parent_manifest=parentgrammar,parent_manifest_sha256=pin(parentgrammar)['sha256'],parent_length=len(og),parent_target_digest=gm['target_digest'],delta_length=len(written),delta_path=gpath,delta_sha256=gp['sha256'],target_length=len(og)+len(written),target_digest=digest(og+written)))
freeze('theory370-mechanism-contracts-qualification-v1.json',dict(schema='ReviewedWrittenMechanismDelta-v1',parent_inventory=pin('theory370-mechanism-contracts-v1.json'),contracts=written,root_admission=admission_ref,new_native_rules=0,new_native_interfaces=0,new_written_contracts=len(written),automatic_promotions=0,semantic_executable=False))
# Explicit coordinate names preserve the exact receiver and values in evidence.
coord_specs=[('cm15-full-joint-carrier','t370-CM15-full-Jacobian-mixed-factor-carrier-qualification',dict(full_Jacobian_dimension=7,full_H1_rank=14,full_H4_coordinates=1001,primitive_factor_dimension=4,primitive_H1_rank=8,primitive_H4_coordinates=70,tau_factor_multidegree_X15_J3_J5=[2,1,1],other_orbit_multidegree_X15_J3_J5=[2,0,2],integral_product_marking=False))]
byid={r['id']:r for r in records}
coords=[]
for label,ident,values in coord_specs:
 r=byid[ident];coords.append(dict(id='t370-coordinate-'+label,name=label,coordinate_type='Scoped exact mathematical invariants and guarded parameters',carrier=ident,coefficient='See exact receiver/source/domain/orientation guards',axes=[dict(name='named_invariant',labels=list(values))],values=values,exact=True,evidence=r['evidence'],guards=r['guards'],authority=r['authority_class'],semantic_executable=False,automatic_promotions=0))
cp='theory370-coordinate-delta-v2.jsonl';cr=freeze(cp,b''.join((atlas_canonical(r)+'\n').encode('ascii') for r in coords),raw=True);pc=read('theory370-coordinate-delta.json')
coord=freeze('theory370-coordinate-delta-v2.json',dict(schema='CoordinateRegistryAppendDelta-v1',parent_manifest=pin('theory370-coordinate-delta.json'),parent_delta=pc['jsonl'],parent_delta_sha256=pc['jsonl_sha256'],parent_count=pc['target_count'],new_count=len(coords),target_count=pc['target_count']+len(coords),jsonl=cp,jsonl_sha256=cr['sha256'],digest=digest(coords),records=coords,main_adjudicated=True,automatic_promotions=0))
cfg=copy.deepcopy(read('theory370-search-current-v1.json'));cfg.update(schema='Theory370CurrentSearch-v1',documentation_revision='theory370-v2',immutable_configuration='theory370-search-current-v2.json',immutable_manual='theory370-search-manual-v2.md',manual='theory370-search-manual-v2.md',status='Theory370 reviewed mathematical extension installed; full scope closure recorded separately.',closing_campaign_gate=pin('theory369-closure-v1.json'),current_written_atlas=atlas_ref,current_written_grammar=grammar_ref,current_written_coordinates=coord)
cfg['historical_theory369_recurrent_lanes']=cfg['recurrent_lanes'];cfg['recurrent_lanes']=dict(automatic_promotions=0,blind='campaign-code/theory370/blind/advisory-v1.json',conditioned='halo-deltas/theory370/manifest.json',corpus=['campaign-code/theory370/analytic/advisory-v1.json','campaign-code/theory370/geometry/advisory-manifest-v1.json','campaign-code/theory370/integral-history/final-advisory-manifest-v3.json'],trajectory='campaign-code/theory370/trajectory/manifest-v1.json',closure_required=True)
cfg['reviewed_frontier']['manifest']=library_ref
freeze('theory370-search-current-v2.json',cfg);(ROOT/'search-current.json').write_bytes(data(cfg))
total=sum(len(read(e['records']['path'])['records']) for e in lib['libraries']);scoped=sum(read(e['records']['path'])['mathematical_results'] for e in lib['libraries']);pending=total-scoped
manual=f'''# Search operator manual — Theory370 reviewed frontier

The maintained entry is `apoly/current_atlas_search.py`, defaulting to
`search-current.json`, frozen as `theory370-search-current-v2.json`.
The cumulative reviewed arm has {total} records: {scoped} scoped results and
{pending} accepted pending questions. The actual Source backend remains the
frozen Theory368 installation with427 native rules/439 interfaces. Written
contracts are searchable guarded descriptions; they supply no new native port.

Current data: `atlas-deltas/theory370/qualification/atlas/manifest.json`,
`atlas-deltas/theory370/qualification/grammar-manifest.json`, `theory370-coordinate-delta-v2.json`.
These append to historical mathematical evidence; the old Source index is
not represented as rebuilt. Full guard and authority metadata remain returned.
All63 original broad parents and15hard benchmark gates stay pending.

```bash
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py info
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query t370-CM15-primitive-integral-rational-exceptional-Hodge-target --reviewed-only --limit 1
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query t370-CM11-all-power-Hodge-divisor-generation --reviewed-only --limit 1
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query t370-literal-clock-37471-node-EML-producer --reviewed-only --limit 1
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query t370-finite-EML-Gamma-differential-algebraic-separator --reviewed-only --limit 1
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query t370-fourteen-native-Work2-sharp-rays --reviewed-only --limit 1
./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py query rdic-normalized-diffuse-gamma --reviewed-only --limit 4
```

Reviewed-only mode creates no Source owner or checker calls. Exact record and
parent addresses precede literal token-overlap ranking, stableID ties; the
full eligible ID order precedes display caps. Empty results are bounded by the
frozen library and query. Receiver-scope/polarity selectors are Source-only and
are rejected in reviewed-only mode. Every result is verified against root
admission and full evidence/operator content pins before/after operations;
metadata is detached. Changed dependencies permanently poison an owner even
after restoration. Trusted local Python/kernel and no adversarial concurrent
writer remain assumptions. Automatic promotions remain zero.

The original clock is its infinite-mean integral exponent, distinct from the
Gamma special function and finite independent Gamma SUM approximations.
The executed midpoint16atom DAG has compact bounds; whole inverse-Mellin
requires its own shape floor, both tails and Gamma normalization. CM15tau
is a primitive integral Hodge target, not an exceptional CH2cycle. Product
surface comparison needs a declared dual identification/diagonal pullback.
The CM15 carrier is full A15=Jac(C15), genus7/H1rank14. Primitive means the integral gcd-one vector, not the dimension-four factor; its mixed factor legs and polarization diagonal remain explicit. The full CM11 all-power divisor theorem is rational cohomology, not Chow-ring
or standing-target generation. Exact finite lifting failures retain their
precise ramification/residue bounds. The Lean label applies only to the
stable real arithmetic value/positivity kernel.

Callable Source/native/chart/grammar/coordinate/mechanism recipes and corpus
routing retain their established independent supplied-input, goal, budget and
owner-close boundaries in [Theory368](theory368-search-manual-v3.md). Historical
reviewed recipes and permanent-owner controls are retained in
[Theory369](theory369-search-manual-v6.md). Both September/October literature
intakes remain source-scoped; mirrors remain read-only. Source/native evidence
is retained without trust replay where code/data dependencies are unchanged.
'''
freeze('theory370-search-manual-v2.md',manual.encode(),raw=True);(ROOT/'search-manual.md').write_bytes(manual.encode())
report=freeze('theory370-scoped-math-publication-v2.json',dict(schema='Theory370ScopedMathematicsPublication-v1',root_admission=admission_ref,records=record_ref,search_library=library_ref,atlas=atlas_ref,grammar=grammar_ref,coordinates=coord,global_counts={c:len(target[c]) for c in cols},new_counts={c:len(add[c]) for c in cols},scoped_mathematical_records=sum(r['record_kind']=='scoped-result' for r in records),pending_new_questions=sum(r['record_kind']=='pending-question' for r in records),cumulative_reviewed_records=total,cumulative_scoped=scoped,cumulative_pending=pending,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0))
print(json.dumps(dict(status='PUBLISHED-SCOPED-MATH',records=len(records),publication=report,cumulative=total,automatic_promotions=0),indent=2))

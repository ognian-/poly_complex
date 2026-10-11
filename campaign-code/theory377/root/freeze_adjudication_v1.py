"""Explicit root decisions after independent proof and complete coverage reviews."""
from pathlib import Path
import copy,hashlib,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory377/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();assert len(b)<100_000_000
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def ref(p,ptr,x):
 b=json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
 return dict(manifest=pin(p),json_pointer=ptr,canonical_bytes=len(b),canonical_sha256=hashlib.sha256(b).hexdigest())
reviews=[];seals=[];verified=0;rv={}
for lane in ['geometry','integral','analytic']:
 sp=D+'review-'+lane+'/seal-v1.json';s=read(sp);p=D+'review-'+lane+('/final-advisory-v1.json' if lane=='analytic' else '/advisory-v1.json');x=read(p)
 assert x['blocking_issues']==[],p
 ps=s.get('files',s.get('artifacts',s.get('all_artifact_pins',[])))
 if isinstance(ps,dict):ps=list(ps.values())
 assert ps
 assert any(q['path']==p for q in ps),p
 for q in ps:
  z=pin(q['path']);assert z['bytes']==q['bytes'] and z['sha256']==q['sha256'],q['path'];verified+=1
 reviews.append(p);seals.append(sp);rv[lane]=x
pp=D+'review-publication/coverage-proposal-v1.json';p=read(pp)
assert p['root_adjudicated'] is False
assert len(p['rows'])==2339 and len(p['parent_rows'])==63 and len(p['source_action_rows'])==46
assert len({(x['commitment_id'],x['facet_id']) for x in p['rows']})==2339
assert D+'review-analytic/actual-binding-probes-v1.json.gz' in (R/pp).read_text()
assert read(D+'review-publication/engineering-verification-v1.json')['status']=='PASS-ENGINEERING-ONLY'
# Root reviewed these literal records and specifically chose all20 scoped results.
sources=[dict(path=D+'root/normalized-'+lane+'-candidates-v1.json',record_kind='from-record',lane=lane) for lane in ['geometry','integral-history','analytic','root']]
sources.append(dict(path=D+'root/additional-review-discovery-candidates-v1.json',record_kind='from-record',lane='analytic'))
raw=[(s,x) for s in sources for x in read(s['path'])['records']]
assert len(raw)==20 and len({r['id'] for _,r in raw})==20
handoff=read(D+'root/root-residual-decisions-v1.json');assert set(handoff['residual_targets'])=={r['id'] for _,r in raw}
qual={}
for lane,x in rv.items():
 rows=x.get('records',x.get('per_candidate_verdicts',x.get('candidate_adjudications',[])))
 if lane=='geometry':rows=[dict(id=k,qualifiers=v['qualifications']) for k,v in x['per_candidate_qualifications'].items()]
 for a in rows:
  ident=a.get('id',a.get('candidate_id'))
  if ident=='t377-analytic-selected-allorder-L2-graph-domains':ident='t377-exponential-selected-allorder-Hilbert-domains'
  guards=a.get('qualifiers',a.get('required_qualifications',a.get('required_qualification',[])))
  if isinstance(guards,str):guards=[guards]
  if ident:qual[ident]=dict(additional_guards=guards)
qual.setdefault('t377-cubic329-complete-projective-plane-exclusion',{}).update(parents=['cubic329-planes-away-directrix','hodge-cubic329-producer-growth','hodge-cubic329-target-membership'])
qual.setdefault('t377-analytic-original-changed-clock-fractional-transport',{}).update(additional_evidence_paths=[D+'root/analytic-proof-qualification-v1.md'])
qual.setdefault('t377-analytic-retained-Gamma-reference-refinement',{}).update(additional_evidence_paths=[D+'root/retained-chart-mark-qualification-v1.md'])
qual.setdefault('t377-CM19-fourbranch-actual-map-and-monodromy-tests',{}).update(additional_evidence_paths=[D+'root/odd-projective-order-strong-irreducibility-proof-v1.md',D+'root/geometric-reopening-primary-pins-v1.json'])
qual.setdefault('t377-cubic329-complete-projective-plane-exclusion',{}).update(additional_evidence_paths=[D+'root/proper-singleton-lift-obstruction-proof-v1.md',D+'root/geometric-reopening-primary-pins-v1.json'])
authority={r['id']:'independently-reconstructed-scoped-written-result-with-explicit-source-imports-and-exact-controls' for _,r in raw}
authority['t377-cubic329-complete-projective-plane-exclusion']='independently-reconstructed-exact-computational-certificate-with-proper-finite-global-derivation'
authority['t377-native-integral-degree-two-stabilizers']='independently-reconstructed-scoped-written-theorem-and-callable-exact-arithmetic-service'
corrections=[D+'root/analytic-proof-qualification-v1.md',D+'root/retained-chart-mark-qualification-v1.md',D+'root/proper-singleton-lift-obstruction-proof-v1.md',D+'root/odd-projective-order-strong-irreducibility-proof-v1.md',D+'root/selected-clock-allorder-domain-proof-v1.md']
note=(R/(D+'root/mathematical-adjudication-draft-v1.md')).read_text()
note=note.replace('mathematical adjudication draft','mathematical adjudication')
a=note.index('This draft records');b=note.index('\n\nThe main advance',a)
note=note[:a]+'Root admits the20 explicitly whitelisted scoped results. Fresh independent\nmathematical reviews and the complete receiver-coverage proposal have been\nchecked. Their exact qualifications and source imports remain operative.'+note[b:]
note=note.replace('Actual\nperiod monodromy may reject a flat rank-one subsystem on the full punctured\nbase; it does not reject exceptional fibres or arbitrary finite base changes.', 'The actual\nperiod companions have projective order19 and no common eigenline. The finite\nprojective-orbit argument proves irreducibility after every finite base change\nof the punctured family. Exceptional individual fibres remain unexcluded.')
a=note.index('The full GF7 cubic plane scheme');b=note.index('\n\nEvery source action',a)
note=note[:a]+'The full GF7 cubic plane scheme has been independently reconstructed in all20\ncharts:17 reduced points with the same Plucker coordinates and3 unit ideals.\nThe full mod49 defect has an exact left-null witness. Properness and Nakayama\ntherefore exclude all characteristic-zero planes, including ramified families.\nThis is a global conclusion for the pinned cubic, with an exact computational\nfoundation. It excludes neither nonplanar surfaces nor other cubic equations.'+note[b:]
note+='\n\nThe analytic author’s258 future-test rows remain historical plans. They are\nnot counted as substantive execution. The fresh reviewer’s44 actual guard\nprobe families, all258 facet applications and953 fully addressed binding\ncomparisons are the operative coverage. Exact missing-input dispatch is\ndistinct from executing an unavailable constructor. All2339 bindings receive\na reviewed construction, source investigation or actual premise comparison;\nthese are not2339 independent solutions.\n\nThe selected-clock all-order Hilbert graph-domain comparison was discovered\nduring review and independently reconstructed by root; its explicit same-L\nguard and L-infinity/cb/sector residuals are published. No Lean kernel proof\nof these deeper geometric or analytic results is claimed. The actual exact\narithmetic service and portable written mechanisms remain distinct from\nnative Source execution. All15 benchmark gates and all63 broad parents stay\nopen; exact local lifecycle decisions and residual handoffs govern the next\npass. No pending companion is manufactured solely because a result exists.\n'
f=R/(D+'root/mathematical-adjudication-v1.md');assert not f.exists();f.write_text(note)
freeze(D+'root/reviewed-mathematics-freeze-v1.json',dict(schema='RootReviewedMathematicsFreeze-v1',root_adjudicated=True,root_mathematical_adjudication=pin(str(f.relative_to(R))),reviews=[pin(z) for z in reviews],review_seals=[pin(z) for z in seals],lane_advisories=[pin(D+l+'/advisory-v1.json') for l in ['geometry','integral-history','analytic']],corrective_evidence=[pin(z) for z in corrections],engineering_coverage=pin(pp),verified_review_pins=verified,unresolved_blocking_issues=[],automatic_promotions=0,new_native_ports=0,all15_hard_gates_open=True,required_analytic_operative_coverage=pin(D+'review-analytic/actual-binding-probes-v1.json.gz'),review_discovery_alias={'t377-exponential-selected-allorder-Hilbert-domains':'t377-analytic-selected-allorder-L2-graph-domains'}))
freeze(D+'root/explicit-root-whitelist-v1.json',dict(schema='ExplicitRootMathematicalWhitelist-v1',accepted_record_ids=[r['id'] for _,r in raw],candidate_sources=sources,authority_by_id=authority,operative_record_qualifications=qual,residual_targets=handoff['residual_targets'],automatic_promotions=0,source_records_unchanged=True,broader_parents_closed=0))
common=dict(root_adjudicated=True,original_parent_closed=False,broader_original_completion_test_satisfied=False,automatic_promotions=0,mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),qualification_refs=[pin(z) for z in corrections]+[pin(z) for z in reviews])
rows=[dict(common,commitment_id=x['commitment_id'],facet_id=x['facet_id'],full_engineering_binding_ref=ref(pp,'/rows/'+str(i),x),disposition='Reviewed actual new construction, exact-source investigation or performed current-producer premise/guard comparison; missing-input dispatch and future plans remain distinct; original contexts control.') for i,x in enumerate(p['rows'])]
prs=[dict(common,commitment_id=x['commitment_id'],full_engineering_parent_ref=ref(pp,'/parent_rows/'+str(i),x),status='partial') for i,x in enumerate(p['parent_rows'])]
ars=[dict(common,global_source_inventory_index=x['global_source_inventory_index'],commitment_id=x['commitment_id'],full_engineering_source_action_ref=ref(pp,'/source_action_rows/'+str(i),x),original_action_closed=False,source_theorem_imported=False) for i,x in enumerate(p['source_action_rows'])]
freeze(D+'root/complete-receiver-coverage-v1.json',dict(schema='RootCompleteReceiverCoverage-v1',root_adjudicated=True,parents=63,operative_facets=574,bindings=2339,all_historical_context_occurrences=5307,source_actions=46,authored_facet_roles=735,engineering_proposal=pin(pp),rows=rows,parent_rows=prs,source_action_rows=ars,completed_local_input_bindings=45,analytic_actual_coverage=pin(D+'review-analytic/actual-binding-probes-v1.json.gz'),automatic_promotions=0))
# Exact whole-facet and partial-clause decisions are separately root-authored.
life=read(D+'root/root-lifecycle-decisions-v1.json');old=read('campaign-code/theory376/root/local-debt-lifecycle-v1.json');completed=copy.deepcopy(old);assert len(old['completed_bindings'])==45
seen={(r['commitment_id'],r['facet_id']) for r in old['completed_bindings']};current={(r['commitment_id'],r['facet_id']) for r in p['rows']}
relations=[]
for d in life['new_completed_bindings']:
 pair=(d['commitment_id'],d['facet_id']);assert pair in current and pair not in seen;seen.add(pair)
 row=dict(d,status='completed-local-test',broader_parent_closed=False,root_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),evidence=[pin(z) for z in reviews]+[pin(D+'root/root-lifecycle-decisions-v1.json')]);completed['completed_bindings'].append(row)
 relations.append(dict(source=d['new_scoped_producers'][0],target=d['facet_id'],commitment_id=d['commitment_id'],evidence=row['evidence']))
completed.update(current_campaign='Theory377',parent_lifecycle=pin('campaign-code/theory376/root/local-debt-lifecycle-v1.json'),new_exact_local_discharges=len(life['new_completed_bindings']),current_precise_facet_discharges=life['counts_by_facet'],partial_completed_clauses=life['partial_completed_clauses'],root_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'))
freeze(D+'root/local-debt-lifecycle-v1.json',completed);freeze(D+'root/local-discharge-relations-v1.json',dict(rows=relations,all_broad_original_parents_pending=True,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-ADJUDICATED',scoped=20,pending_new=0,coverage=2339,new_local_bindings=len(life['new_completed_bindings']),historical_completed=len(completed['completed_bindings']))))

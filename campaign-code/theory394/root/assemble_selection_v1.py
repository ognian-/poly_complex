"""Root adoption of individually reviewed current clauses; never a search promotion."""
from pathlib import Path
from hashlib import sha256
import argparse,copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory394/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def flat(x):return [z for y in x for z in flat(y)]if isinstance(x,list)else[x]
def freeze(p,v):
    b=(json.dumps(v,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();p=R/p
    if p.exists():assert p.read_bytes()==b,p
    else:p.write_bytes(b)
ap=argparse.ArgumentParser();ap.add_argument('--root-adjudicated',action='store_true');args=ap.parse_args()
assert args.root_adjudicated,'Explicit root mathematical decision required'
catpath=D+'continuity-review/candidate-catalogue-v1.json';cat=read(catpath)['records']
apath=D+'review-analytic-integral/advisory-review-v1.json';gpath=D+'review-geometry-root/per-test-reviews-v1.json'
ar=read(apath);gr=read(gpath)
a={r['ordinal']:r for r in ar.get('rows',ar.get('records',[]))}
g={r['ordinal']:r for r in gr.get('records',gr.get('rows',[]))}
assert not(set(a)&set(g))and set(a)|set(g)==set(range(1,74))
proofs={'root':'root-derivations-v1.md','analytic':'primary-proofs-v1.md',
        'integral-history':'integral-derivations-v1.md','geometry':'geometry-derivations-v1.md'}
services={64:['t394-certified-triangular-trace'],73:['t394-gasket-finite-perturbation-checker']}
# Root writes and reviews these corrections only after the fresh review reports.
decisions=read(H+'selected-clause-decisions-v1.json')
assert decisions['root_adjudicated']is True and decisions['automatic_promotions']==0
overrides={r['ordinal']:r for r in decisions['rows']}
assert set(overrides)==set(range(1,74)),'Every current clause requires a root decision'
rows=[]
for old in cat:
    r=copy.deepcopy(old);n=r['ordinal'];lane=r['lane'];v=a[n]if n in a else g[n];decision=overrides[n]
    assert not v.get('blocking_fault',False)and v['verdict'].startswith('accept'),(n,v['verdict'])
    assert decision['decision']=='admit-scoped-with-guards'and decision['independent_review']==pin(apath if n in a else gpath)
    ref=r.get('full_inherited_test_ref')
    inherited=read(ref['manifest']['path']) if ref else None
    if ref:
        for key in ref['json_pointer'].strip('/').split('/'):
            inherited=inherited[int(key)] if isinstance(inherited,list) else inherited[key]
    r['inherited_receiver_description']=inherited.get('actual_receiver') if inherited else None
    r['inherited_receiver_reference']=ref
    for field in ('actual_receiver','statement','remaining_operand','next_exact_test'):
        assert isinstance(decision[field],str)and decision[field].strip(),(n,field)
        r[field]=decision[field]
    r.update(schema='ReviewedTypedMathematics-v1',record_kind='scoped-result',campaign='Theory394',
        integration_lane=lane,root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,
        independent_review_required=False,authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',
        semantic_executable=False,native_composable=False,native_ports=0,native_input_inferred=False,
        full_parent_closed=False,automatic_promotions=0,status='admitted-scoped-with-receiver-guards',
        original_completion_tests_pending=True,callable_services=services.get(n,[]),
        reviewed_verdict=v['qualification'],independent_review_depth=v['review_depth'],no_global_formal_proof_inferred=True)
    r['candidate_guards_preserved']=r.get('guards',[])
    r['guards']=list(dict.fromkeys(decision['guards']+[v['qualification'],r['remaining_operand']]))
    assert all(isinstance(s,str)and s for s in r['guards'])
    extras=[pin(D+lane+'/'+proofs[lane]),pin(apath if n in a else gpath),
            pin(H+'mathematical-adjudication-v1.md'),pin(H+'selected-clause-decisions-v1.json')]
    evidence=r.get('evidence',[]);evidence=evidence if isinstance(evidence,list)else[evidence]
    r['evidence']=[]
    for e in evidence+v.get('evidence',[])+decision.get('additional_evidence',[])+extras:
        q=pin(e['path']if isinstance(e,dict)else e)
        if q not in r['evidence']:r['evidence'].append(q)
    r['written_proof']=decision.get('written_proof',pin(D+lane+'/'+proofs[lane]));r['original_candidate']=r['full_original_record_refs'][0]
    rows.append(r)
assert [r['ordinal']for r in rows]==list(range(1,74))and len({r['id']for r in rows})==73
freeze(H+'selected-records-input-v1.json',dict(schema='Theory394RootSelectedRecords-v1',root_adjudicated=True,
    adjudicated_by='root',automatic_promotions=0,records=rows,catalogue=pin(catpath),
    fresh_reviews=[pin(D+'review-analytic-integral/seal-v1.json'),pin(D+'review-geometry-root/seal-v1.json')]))
print('Root selected73 individually reviewed clauses; no broad closure or native promotion.')

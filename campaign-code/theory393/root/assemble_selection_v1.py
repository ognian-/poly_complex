"""Explicit root adoption of corrected, independently reviewed Theory393 clauses."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory393/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def flat(x):return [z for y in x for z in flat(y)] if isinstance(x,list) else [x]
def freeze(p,v):
 b=(json.dumps(v,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();p=R/p
 if p.exists():assert p.read_bytes()==b,p
 else:p.write_bytes(b)
cat=read(D+'continuity-review/candidate-catalogue-v1.json')['records']
receiver_ref=H+'current-receiver-descriptions-v1.json'
receivers={x['ordinal']:x['actual_receiver']for x in read(receiver_ref)['rows']}
ap=D+'review-analytic-integral/advisory-review-v1.json';gp=D+'review-geometry-root/per-test-reviews-v1.json'
ar=read(ap);a={r['ordinal']:r for r in ar['rows']};g={r['ordinal']:r for r in read(gp)['records']}
assert not ar['unresolved_fatal_defects_in_current_scoped_results']
assert not(set(a)&set(g)) and set(a)|set(g)==set(range(1,73))
proofs={'root':'root-derivations-v1.md','analytic':'primary-proofs-v1.md','integral-history':'integral-derivations-v1.md','geometry':'geometry-derivations-v1.md'}
services={2:['t393-conditional-path-laplacian'],67:['t393-conditional-path-laplacian'],72:['t393-conditional-dpp-chain-checker']}
rows=[]
for old in cat:
 r=copy.deepcopy(old);n=r['ordinal'];lane=r['lane'];v=a[n] if n in a else g[n]
 r['inherited_receiver_description']=r['actual_receiver'];r['actual_receiver']=receivers[n]
 assert not v.get('blocking_fault',False) and v['verdict'].startswith('accept'),(n,v['verdict'])
 r.update(schema='ReviewedTypedMathematics-v1',record_kind='scoped-result',campaign='Theory393',
  integration_lane=lane,root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,
  independent_review_required=False,authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',
  semantic_executable=False,native_composable=False,native_ports=0,native_input_inferred=False,
  full_parent_closed=False,automatic_promotions=0,status='admitted-scoped-with-receiver-guards',
  original_completion_tests_pending=True,callable_services=services.get(n,[]),
  reviewed_verdict=v['qualification'],independent_review_depth=v['review_depth'],no_global_formal_proof_inferred=True)
 guards=[];structured=[]
 for guard in flat(r.get('guards',[])):
  if isinstance(guard,str):guards.append(guard)
  else:
   assert isinstance(guard,dict);structured.append(guard)
   if guard.get('coefficient_domain_marking_variance'):guards.append(guard['coefficient_domain_marking_variance'])
   if guard.get('no_original_CM15_H1_substitution'):guards.append('No substitution for the original CM15 H1 maps is supplied.')
   if guard.get('signed_cycles_allowed'):guards.append('Signed integral cycles are allowed on this declared receiver; effectivity is not claimed.')
 if structured:r['inherited_structured_guards']=structured
 r['guards']=list(dict.fromkeys(guards+[v['qualification'],r['remaining_operand']]))
 if n in (1,55):
  r['statement']+=' All primal boxes and dual certificates use the retained anisotropic norm max_j |x_j|/w_j, w_j=1+(j mod3)/5.'
 if n in (24,32):
  r['statement']+=' The515 moments include formal node0, whose Chern contribution vanishes; actual positive-node objects use the moments of degree at least2.'
 if n==35:
  r['statement']+=' Any additional positive bounded summand must be smooth or in the same form domain with an explicit cap-energy bound; boundedness alone is insufficient.'
 if n==38:
  r['statement']+=' H0 is Z for the trivial character and Z/2 for all15 nontrivial sign characters; the primary H0_free field omitted this torsion.'
 if n==48:
  previous_remaining=r['remaining_operand'];r['historical_guards']=list(r['guards'])
  r['statement']='The relative two-level Witt coefficient/form presentation over F4[e]/e10 is established by coefficient generation/cardinality and a written initiality argument including Fd[a]=a da for arbitrary Teichmuller inputs. Exact checks retain F,V,d,900 Leibniz controls and the critical dlog; additive H1 is (Z/2)^8 plus (Z/4)^2. All19 levels of the explicitly generated multiplicative differential filtration are computed.'
  r['remaining_operand']='A longer-length restriction/Verschiebung comparison and an explicit identification or obstruction against a specifically named source Nygaard/Rees complex; no infinite Witt tower is inferred.'
  r['next_exact_test']='Extend the relative length-two presentation to the next length with compatible restriction/F/V and compare the actual critical class and declared filtration to a named source Nygaard/Rees receiver.'
  r['guards']=[x for x in r['guards']if x not in [previous_remaining,'Initiality/presentation argument is supplied for independent review.']]+[r['remaining_operand']]
  r['relative_length_two_initiality_written_proof']=True
  r['universal_witt_identification_from_finite_checks']=False
  r['source_nygaard_identification']=False
 if n==52:
  r['statement']='The actual reciprocal chart r=1/u+(z+n)^3-z³ has full third-jet and inverse-transpose dual overlaps for every integer n. Its full metric transforms by J^-t H J^-1. The |u|² factor is the pushed coordinate-density factor relative to dz dr dh, with detJ=-u^-2 and reversed orientation; a scalar relative to the transported Riemannian volume changes only by composition.'
 extras=[pin(D+lane+'/'+proofs[lane]),pin(ap if n in a else gp),pin(H+'mathematical-adjudication-v1.md'),pin(receiver_ref)]
 if n==56:extras +=[pin(H+'section-objective-addendum-v1.json'),pin(H+'section-objective-correction-v1.md')]
 if n==71:extras +=[pin(H+'phase-af-index-addendum-v1.json'),pin(H+'phase-graph-index-addendum-v1.json')]
 if n in (18,69):extras +=[pin(H+'sources/geometry-primary-web-pins-v1.json')]
 if n==38:extras +=[pin(D+'review-analytic-integral/clique-complete-character-homology-v1.json')]
 evidence=r.get('evidence',[]);evidence=evidence if isinstance(evidence,list)else[evidence];r['evidence']=[]
 for e in evidence+v.get('evidence',[])+extras:
  q=pin(e['path'] if isinstance(e,dict) else e)
  if q not in r['evidence']:r['evidence'].append(q)
 r['written_proof']=pin(D+lane+'/'+proofs[lane]);r['original_candidate']=r['full_original_record_refs'][0];rows.append(r)
assert [r['ordinal'] for r in rows]==list(range(1,73)) and len({r['id']for r in rows})==72
freeze(H+'selected-records-input-v1.json',dict(schema='Theory393RootSelectedRecords-v1',root_adjudicated=True,
 adjudicated_by='root',automatic_promotions=0,records=rows,catalogue=pin(D+'continuity-review/candidate-catalogue-v1.json'),
 fresh_reviews=[pin(D+'review-analytic-integral/seal-v1.json'),pin(D+'review-geometry-root/seal-v1.json')]))
print('Root selected72 scoped clauses, seven explicit current-view qualifications, no broad closure.')

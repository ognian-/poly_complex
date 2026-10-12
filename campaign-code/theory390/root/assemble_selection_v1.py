from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory390/';RD=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p;b=(R/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(p,j):
 t=R/p;t.parent.mkdir(parents=True,exist_ok=True);t.write_text(json.dumps(j,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
cat=read(D+'continuity-review/candidate-catalogue-v1.json')['records']
primary={}
for lane,path,key in [('integral-history','integral-history/per-test-results-v1.json','rows'),('geometry','geometry/per-test-results-v1.json','records'),('root','root/per-test-results-v1.json','records'),('analytic','analytic/proposed-records-v1.json','records')]:
 for i,r in enumerate(read(D+path)[key]):
  n=r.get('ordinal',r.get('test_ordinal',(r.get('test_ordinals') or [None])[0]));assert n
  primary[n]=(lane,r,pin(D+path),'/'+key+'/'+str(i))
rev={r['test']:r for r in read(D+'review-analytic-integral/claim-review-v1.json')['rows']}
proofs={'integral-history':'integral-history/integral-derivations-v1.md','analytic':'analytic/primary-proofs-v1.md','geometry':'geometry/geometry-derivations-v1.md','root':'root/root-derivations-v1.md'}
services={56:['t390-positive-chain'],60:['t390-cube-scale'],61:['t390-compression-metric'],68:['t390-primitive-orbit-norm-guard'],24:['t390-actual-k3-extension-ext-evaluation'],33:['t390-actual-k3-extension-ext-evaluation'],40:['theory390-native-tag-recorder'],53:['theory390-native-tag-recorder'],63:['theory390-native-tag-recorder'],62:['t390-analytic-hierarchy-checker'],64:['t390-analytic-critical-checker'],65:['t390-analytic-physical-checker'],59:['t390-analytic-heisenberg-checker'],13:['t390-analytic-thorin-checker'],41:['t390-analytic-thorin-checker'],52:['t390-analytic-physical-checker'],30:['t390-analytic-physical-checker'],8:['t390-analytic-law-checker'],14:['t390-analytic-law-checker']}
def flat(x):
 return sum([flat(y) for y in x],[]) if isinstance(x,list) else [x]
rows=[]
for c in cat:
 n=c['ordinal'];lane,p,ref,ptr=primary[n];r=copy.deepcopy(c)
 r.update(schema='ReviewedTypedMathematics-v1',record_kind='scoped-result',campaign='Theory390',integration_lane=lane,root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,independent_review_required=False,authority_class='reviewed-written-and-selectively-reconstructed-exact-result',semantic_executable=False,native_ports=0,native_input_inferred=False,full_parent_closed=False,automatic_promotions=0,status='admitted-scoped-with-receiver-guards',original_completion_tests_pending=True,callable_services=services.get(n,[]),original_candidate={'manifest':ref,'json_pointer':ptr,'full_record_preserved':True})
 r['statement']=p.get('statement',c['statement']);r['remaining_operand']=p.get('remaining_operand',c['remaining_operand'])
 r['guards']=list(dict.fromkeys(flat(c.get('guards',[])+p.get('guards',[])+[r['remaining_operand']])))
 if n in rev:
  rr=rev[n];r['reviewed_verdict']=rr['reason'];r['guards'].append(rr['reason']);r['independent_review_depth']=rr['review_depth'];review='review-analytic-integral/claim-review-v1.json'
 else:review='review-geometry-root/review-v1.json';r['independent_review_depth']='Focused independent review plus root reading of full proof; selective reconstruction stated in review.'
 if n==1:r['statement']='At t14 the exact original Work2 dual optimum has162 admissible primary sectors,105 primary minima and104 strict secondary competitor bounds. The previously active upper constraint220 releases, with a new exact KKT certificate and marked Cayley–Menger determinants.'
 if n==25:r['statement']+=' H0=Z^3 for the displayed integer matrix model; actual2-adic coefficient base change gives Z_2^3.'
 if n in [24,32]:r['guards'].append('Full-p algebraic-gluing obstruction requires rho nonzero and the exact source Picard19 K3 receiver; arbitrary idempotent completion is excluded.')
 if n==63:r['guards'].append('Product maps commute on their common admissible domain because complete recorder components are disjoint.')
 r['evidence']=[]
 pev=p.get('evidence',[]);pev=[pev] if isinstance(pev,dict) else pev
 for x in [*pev,pin(D+proofs[lane]),pin(D+review),pin(RD+'mathematical-adjudication-v1.md')]:
  q=pin(x if isinstance(x,str) else x['path'])
  if q not in r['evidence']:r['evidence'].append(q)
 r['written_proof']=pin(D+proofs[lane]);r['source_action_results_ref']=pin(D+'continuity-review/source-followups-v1.json')
 rows.append(r)
extra=read(RD+'coprime-product-chow-record-v1.json');extra['id']=extra.pop('record_id');extra['ordinal']=69;extra['test_ordinals']=[69];extra['title']='Coprime CM product integral Chow projector and retained choices';extra['record_kind']='scoped-result';extra['remaining_operand']=extra.pop('successor');extra.update(root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,full_parent_closed=False,semantic_executable=False,native_ports=0,callable_services=[],integration_lane='root',status='admitted-scoped-with-receiver-guards',consumes_record_ids=[]);extra['evidence'].append(pin(RD+'mathematical-adjudication-v1.md'));rows.append(extra)
assert len(rows)==69 and len({r['id'] for r in rows})==69 and len(primary)==68
write(RD+'selected-records-input-v1.json',{'schema':'Theory390RootSelectedRecords-v1','root_adjudicated':True,'adjudicated_by':'root','automatic_promotions':0,'records':rows,'fresh_reviews':[pin(D+'review-analytic-integral/seal-v2.json'),pin(D+'review-geometry-root/review-v1.json')]})
print('ROOT SELECTED',len(rows))

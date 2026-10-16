"""Root decision: select immutable source records with explicit review qualifications."""
from pathlib import Path
from hashlib import sha256
import json,copy,re
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'campaign-code/theory425/root'
def read(p):return json.loads((ROOT/p).read_bytes())
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,x):
 p=D/name;b=canonical(x)+b'\n';assert len(b)<100000000;p.write_bytes(b);return pin(p)
def norm(x):
 if isinstance(x,dict):return {k:(str(Path(v).relative_to(ROOT))if k=='path'and isinstance(v,str)and v.startswith(str(ROOT)+'/')else norm(v))for k,v in x.items()}
 if isinstance(x,list):return[norm(v)for v in x]
 return x
reviews=[pin('campaign-code/theory425/'+p)for p in ['review-root/advisory-packet-v1.json','review-lanes/advisory-review-v1.json','review-analytic/advisory-review-v1.json','review-runtime/advisory-review-v1.json']]
quals=[
 dict(id='current-receiver-and-successor-labels',scope='Root88, integral25/28/58/66/67, analytic84/85, runtime87',decision='The132 supports are already uniquely irreducible; seekequations/places/transport. Currentboundaryresult usesoriginalunsuspendedP2; oldZ-suspensionretainedseparately. Octicx²formreceiver isexplicitlyseparatefromEplus/Ciani. Admission/testingphasework isaccountedbypublication, notcarriedasmathematicalproducerdebt.'),
 dict(id='embedded-peer-pin-and-Gaussian-branch-corrections',scope='Integral propagated peer views',decision='Five pending peer pins now resolve to the final independently reviewed geometry bounded-followups output6c28a999; historical bytes remain frozen. Gaussian excluded branch is A=0,D=exp(r²/2), not A=exp(r²/2).',evidence=pin('campaign-code/theory425/root/embedded-evidence-pin-audit-v1.json')),
 dict(id='chain-homotopy-and-factor-boundary',scope='C49 original-loop consumers',decision='Integral homology coordinates and a unimodular rank2 pairing quotient do not give explicit cellular chain homotopies or an algebraic elliptic factor.'),
 dict(id='octic-variance-and-localization',scope='Octic primitive rank900',decision='Cohomology action is inverse transpose of homology. Z[1/2] primitivity leaves2-primary Smith, original24/Pham, nativeT and Chow comparisons.'),
 dict(id='work2-radius-independent-review-route',scope='All current Work2 secondary-optimality consumers',decision='Use the independently rebuilt80 unconstrained competing-sector energy lowerbounds over the entire new interval; old propagatedgapformula is not sole proof.',evidence=pin('campaign-code/theory425/review-lanes/independent-work2-energy-output-v1.json')),
 dict(id='theta-current-peer-input',scope='Integral02,03,16,46,60 and all sameoperand consumers',decision='Analytic9sectionbasis and chosen clock/shift pair now supplied. Algebraic equations, multiplication, arbitrary conductor translations and marked descent remain.'),
 dict(id='cm15-no-indecomposability-admission',scope='Geometry17,68',decision='Admit rational cohomological Picard-bundle Chern formula; omit unproved nonsplit descriptor.'),
 dict(id='fixed-catalog-and-CM19-completed-operands',scope='All support/catalogue and CM19 consumers',decision='174fixedfunctionrecipes/312fixedrelations were completed424. The bounded232height<=8quadraticdonorcensus is completed425. Preserve moving-support/equations and unrestricted donors.'),
 dict(id='analytic-authority-and-normalization',scope='All analytic consumers',decision='Explicit normalized NPT state; fixedfiniteancilla entropyAC withtailheadterm; Gamma generalpositiveintegral and GEMunboundedstopping writtenonly; octicmultipliernotfullGM; sourceentireclaimnotimported.'),
 dict(id='search-contract-and-runtime-boundary',scope='Runtime87 and all callable consumers',decision='3checkedservices,6manualcontracts,0newnativeports. Frozenregistryvisibilityrepair, jointreceiverqualification and exactfamilyexclusion retained; annotationsnotlearnedgeneralization.'),
]
qualpin=put('receiver-qualifications-v2.json',dict(schema='Theory425RootReceiverQualifications-v1',adjudicated_by='root',root_adjudicated=True,decisions=quals,independent_reviews=reviews,mathematical_adjudication=pin(D/'mathematical-adjudication-v1.md'),automatic_promotions=0))
old=read('campaign-code/theory424/root/selected-records-input-v2.json')['records'];oldby={r['ordinal']:r for r in old}
records=[];origins=[]
for path in ['analytic/proposed-records-v1.json','geometry/proposed-records-v1.json','integral-history/proposed-records-v1.json','root/proposed-records-v2.json','runtime/proposed-records-v1.json']:
 rel='campaign-code/theory425/'+path;raw=read(rel)
 for i,original in enumerate(raw['records']):
  r=norm(copy.deepcopy(original));n=r['ordinal'];r['parents']=oldby[n]['parents'];r['root_adjudicated']=True;r['root_adoption_required']=False;r['root_admission_required']=False;r['semantic_executable']=False;r['native_ports']=0;r['native_composable']=False;r['automatic_promotions']=0;r['full_parent_closed']=False;r['full_original_predicate_closed']=False;r['broader_parent_closed']=False;r['record_kind']='scoped-result';r['authority_class']='root-adjudicated-receiver-local-written-and-exact-computational';r['authority']='Scoped proof/computation with independent reconstruction at the declared review depth; no formal or native authority.'
  r['historical_candidate_record']=dict(manifest=pin(rel),json_pointer='/records/'+str(i),full_record_preserved=True)
  r['evidence']=[pin(p['path']) if p['path']=='campaign-code/theory425/geometry/bounded-followups-output-v1.json' else p for p in r['evidence']]
  for key in ['statement','construction','changed_receiver_local_result']:
   if key in r:r[key]=r[key].replace('fixedA=exp(r²/2) branch','fixedA=0,D=exp(r²/2) branch')
  r['evidence']=list({canonical(p):p for p in r['evidence']+[qualpin,pin(D/'mathematical-adjudication-v1.md')]+reviews}.values())
  r.setdefault('guards',[]);r['guards']+=['Current425rootreceiverqualifications and precise independentreviewdepth are binding.','A producer on a named geometric/source receiver is not its missing original consumer comparison; shared propagation has no independent proof credit.']
  if path.startswith('geometry')and n in [17,68]:
   for k in ['statement','construction','changed_receiver_local_result']:
    if k in r:r[k]=r[k].replace('New nonsplit Picard-bundle candidates','New Picard-bundle candidates')
   r['guards'].append('The Picard-bundle c2 statement is rational cohomological; nonsplitting/indecomposability is not established here.')
  if path.startswith('integral-history')and n in [2,3,16,46,60]:
   r['statement']+=' Current peer completion supplies the actual analytic9-section theta basis and specified clock/shift pair; its algebraic section equations and arbitrary conductor translations remain separate.';r['construction']=r['statement']
   for k in ['remaining_operand','next_exact_test']:
    if k in r:r[k]=r[k].replace('Actual Theta basis, multiplication/translation matrices, expanded equations','Algebraic Weierstrass section equations, multiplication constants, arbitrary conductor translations, expanded equations')
  if 'Work2' in r['statement']and ('80' in r['statement']or n==1):
   r['evidence'].append(pin('campaign-code/theory425/review-lanes/independent-work2-energy-output-v1.json'));r['guards'].append('Global secondary optimality uses the independently reconstructed radius-independent80-gap certificate; the inherited gap polynomials alone are not its proof.')
  if n==87:r['callable_services']=['t425-c49-old-loops-checked-v1','t425-signed22-filler-checked-v1','t425-octic-transport-checked-v1']
  if n==89:r['callable_services']=['t425-c49-old-loops-checked-v1']
  if n==88:
   for key in ['remaining_operand','next_exact_test']:
    r[key]=r[key].replace('produce genuinely new132 supports','produce explicit equations, places and moving transport for the132 already uniquely irreducible supports')
  if n in [25,28,58,66,67]:
   r['actual_receiver']=r['actual_receiver'].replace('Current scoped producer: Z times','Inherited separate scoped producer: Z times')+' Current425 normality obstruction is on the original unsuspended P2(Q2) with constant diag(2,1,1) and the specified upper/lower shears; no identification with the suspended or finite PF receivers is inferred.'
  if n in [84,85]:
   r['actual_receiver']+=' Current425 period producer is separately the actual varying octic z^8=x^8+1+s*x^4, s=2sqrt(1+rho^8), with selected x²-scaled forms and the retained two-sheet radial cycle. This is not an Eplus or Ciani period computation.'
  if n==87:
   r['remaining_operand']=r['remaining_operand'].replace('Current service candidates await root admission and actual qualified public frontend validation. ','Publication-specific admission and frontend validation are accounted by their separate current publication records; they are not mathematical producer debt for the successor. ')
  r['root_decision_evidence']=qualpin
  for p in r['evidence']:assert pin(p['path'])==p,p
  records.append(r);origins.append(dict(record_id=r['id'],ordinal=n,candidate=r['historical_candidate_record'],root_qualification=qualpin))
records.sort(key=lambda r:r['ordinal']);assert[n['ordinal']for n in records]==list(range(1,90))
selected=put('selected-records-input-v2.json',dict(schema='Theory425RootSelectedRecords-v1',records=records,root_adjudicated=True,adjudicated_by='root',root_decision=qualpin,independent_reviews=reviews,automatic_promotions=0))
put('selected-record-precedence-v2.json',dict(schema='Theory425RootSelectedPrecedence-v1',rows=origins,selected=selected,root_adjudicated=True,automatic_promotions=0))
# Historical source records are immutable. Current qualification overlays follow
# only an already explicit current-producer projection; no inferred lineage cast.
cfg=read('theory424-search-current-v1.json');oldqp=cfg['reviewed_frontier']['current_receiver_qualifications'];oldq=read(oldqp['path']);qrows=[];mapped=0
for i,q0 in enumerate(oldq['qualifications']):
 q=copy.deepcopy(q0);projection=q.get('current_receiver_projection',{});rref=projection.get('selected_record',q.get('exact_selected_record'))
 if rref and rref.get('manifest',{}).get('path')=='campaign-code/theory424/root/selected-records-input-v2.json':
  pointer=rref['json_pointer'];match=re.fullmatch(r'/records/(\d+)',pointer)
  if match:
   r=records[int(match.group(1))];mapped+=1
   q['current_statement']=r['statement'];q['current_actual_receiver']=r['actual_receiver'];q['current_remaining_operand']=r['remaining_operand'];q['current_next_exact_test']=r['next_exact_test'];q['retained_residual']=r['remaining_operand'];q['current_guards']=list(dict.fromkeys(q['current_guards']+r['guards']))
   q['current_receiver_projection']=dict(record_id=r['id'],selected_record=dict(manifest=selected,json_pointer='/records/'+str(r['ordinal']-1),full_record_preserved=True),prior_projection=projection,root_adjudicated=True,automatic_promotions=0)
   q['evidence']=list({canonical(p):p for p in q['evidence']+[qualpin,selected]}.values())
   q['prior_exact_qualification']=dict(manifest=oldqp,json_pointer='/qualifications/'+str(i),full_record_preserved=True)
 qrows.append(q)
for i,r in enumerate(records):
 qrows.append(dict(record_id=r['id'],historical_record_sha256=sha256(canonical(r)).hexdigest(),historical_record_manifest=selected,exact_selected_record=dict(manifest=selected,json_pointer='/records/'+str(i),full_record_preserved=True),current_statement=r['statement'],current_actual_receiver=r['actual_receiver'],current_guards=r['guards'],current_remaining_operand=r['remaining_operand'],current_next_exact_test=r['next_exact_test'],evidence=r['evidence'],native_execution=False,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,authority_boundary='Scoped original receiver only; no native or full-parent closure.'))
assert len(qrows)==814
qpin=put('reviewed-record-receiver-qualifications-v2.json',dict(schema='ReviewedRecordReceiverQualifications-v1',campaign=425,qualifications=qrows,previous_qualifications=oldqp,current_selection=selected,root_qualification=qualpin,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,mapped_historical_current_projections=mapped))
print(json.dumps(dict(selected=selected,qualifications=qpin,historical_projections_updated=mapped)))

"""Root's explicit mathematical decisions; mechanical serialization follows them."""
from pathlib import Path
from hashlib import sha256
import json, copy, gzip, re
ROOT=Path(__file__).resolve().parents[3]; D=ROOT/'campaign-code/theory426/root'
def read(p):
 p=ROOT/p;b=p.read_bytes();return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,x):
 p=D/name;b=canonical(x)+b'\n';assert len(b)<100000000
 if p.exists():assert p.read_bytes()==b, 'Immutable output differs: '+str(p)
 else:p.write_bytes(b)
 return pin(p)
def norm(x):
 if isinstance(x,dict):return {k:(str(Path(v).relative_to(ROOT)) if k=='path' and isinstance(v,str) and v.startswith(str(ROOT)+'/') else norm(v))for k,v in x.items()}
 if isinstance(x,list):return[norm(v)for v in x]
 return x
reviews=[pin('campaign-code/theory426/'+p)for p in ['review-math-a/review-v1.json','review-math-b/review-v1.json','runtime/frontend-review-v1.json']]
pd='Some PD choices are distinguished by the relation cprime(t)d18dt and J^[3]=(c d18). Distinct choices need not give distinct classical filtered complexes: c=1 and c=2 have the same complex but different gamma3 operations. Frobenius annihilating J does not recover those operations. No claim excludes a different nonidentity PD isomorphism or proves a derived distinction.'
cable='The original full degree-one operator is Hplus=dd*+W(s), W(s)=1/4-1/[4(1+s)^2], on edge L2 with endpoint-flux derivative conditions. The Theory425 alpha/beta formulas compute dd* moments only. Corrected full moments retain nonzero memory; original historical evidence is preserved.'
decisions=[
 dict(id='PD-choice-information-loss',tests=[26,27,42,43,48,49],decision=pd,evidence=pin('campaign-code/theory426/review-math-a/pd-choice-loss-counterexample-v1.json')),
 dict(id='full-cable-potential',decision=cable,evidence=pin('campaign-code/theory426/integral-history/cable-qualification-v1.json')),
 dict(id='C49-certified-observer',decision='Use only v4 outward rational interval endpoints. Two Prym characters separate four radical directions, and E0 push separates the six-span. Conditional inverse gives uniqueness if a represented input exists; it proves neither existence nor caller enclosure validity. Full49x98 periods, original marks and algebraic Prym factors remain.',evidence=pin('campaign-code/theory426/root/numerical-qualification-v1.json')),
 dict(id='phi-rank-extension',decision='Each phi(Bj) is outside the old six-dimensional rational span, proving rank at least7 after adjoining one. No independence of all three images or actual98 coordinates is inferred.'),
 dict(id='octic-current-obstruction',decision='For every nonzero rational k, the four unprojected transported cycle columns have complex rank3 and no nonzero rational kernel. This does not revoke the selected projected Vk dimension2 or Theory296 relative cycle existence. Enlarge the diagonal orbit or construct the actual projector; do not repeat the exhausted four-span.'),
 dict(id='target-Bockstein',decision='The literal target obstruction is nonliftable even modulo4 and survives changed representatives. It is not the fourfold monodromy Smith calculation or original24/Pham transfer.'),
 dict(id='conductor-Ext-variance',decision='The conductor-including resolution computes dualizing Ext(B,A), not selfExt(B,B), global Ext, Cech d2 or all16 directions.'),
 dict(id='theta-current-products',decision='All81 analytic theta products and the specified conductor translation are supplied. Algebraic Weierstrass sections, twisted constants, retained gluing scalar and original cochain/marked descent remain.'),
 dict(id='crystalline-current-inputs',decision='Actual AS3 F,V and deck at98/75 and selected A5/J7 maps are supplied with weighted-pole precision proof. Smith lengths91/62 and saturated A5 kernel are finite integral inputs; A5 polarization obstruction and filtered/algebraic/original95 maps remain.'),
 dict(id='K3-support-existence',decision='The132 supports already exist uniquely. The equation criterion and field bound1620 do not give individual coefficients, complex places or NS markings.'),
 dict(id='conic-bounded-failure',decision='The10m29s exact compositum run did not decide the specified equality. Preserve as pending-question, zero positive-result credit, and retain modular/height and smaller-field alternatives.'),
 dict(id='integral-original-boundaries',decision='Signed22 finite contraction and cochain correction, native first twisted k, original Work2 chamber and transverse rank2, Q8 retained metric/cup covariance and compact orbit entropy have their distinct actual receivers. No absent original geometric/cochain map is inferred.'),
 dict(id='analytic-guards',decision='Local8parameter force solution is not12 initialized endpoints/global flow. GEM stopping-attempt/retained-term moments are not digit/clock bounds. Chosen AF metric is not original geometry. Infinite typeI AC excludes arbitrary ancillary algebras. Eight NPT steps are not stationarity. Gamma auxiliary pole classification is not selected normalizer.'),
 dict(id='runtime-current-fields',decision='Project current actual and original receivers independently only when explicitly supplied; preserve historical values and fallback. The named frontend controls admit this scoped software result, not native construction or mathematical marking.'),
 dict(id='continuity-and-authority',decision='32 distinct records and89 test handoffs are different counts. Every original question/completion/interface is retained. Shared producers have no additional experiment credit. Root scoped admission does not imply blanket independent reconstruction, formal verification, native composition or whole-parent closure.')]
qp=put('receiver-qualifications-v1.json',dict(schema='Theory426RootReceiverQualifications-v1',decisions=decisions,independent_reviews=reviews,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
files=['root/proposed-records-v1.json','analytic/proposed-records-v1.json','geometry/proposed-records-v1.json','integral-history/mathematical-family-records-v1.json']
old=read('campaign-code/theory425/root/selected-records-input-v2.json')['records'];oldby={r['ordinal']:r for r in old}
extra={'t426-analytic-physical':[6,7,36,63],'t426-analytic-bits':[40,44,63],'t426-analytic-gamma':[44],'t426-geometry-as3':[42,48],'t426-geometry-crystalline-maps':[42,48],'t426-analytic-pd':[42,43,48], 't426-root-prym-periods':[2,3,16,46,53,60], 't426-geometry-theta':[3,60]}
receivers={
 'conductor-resolution':'Actual local normalization module B=Q[r,t] over A=Q[r,v,u,s], v=t^m,u=rt,s=vt, for m2/m3 with m4 changed control.',
 'theta':'Actual analytic (1,9) theta basis on the fixed marked surface, all81 products and specified Q2 conductor-kernel translation; retained characteristic and gluing scalar.',
 'as3':'Actual original Artin-Schreier curve v^3-v=y^4-y^2, six-form source lattice, F,V and deck at precision98/75.',
 'crystalline-maps':'Actual AS3 rank6 source to selected A5 rank4 and J7 rank6 targets at both coefficient choices c,c+3; literal semilinear F,V maps.',
 'moment':'Actual moment correspondence operations l1 through l7 on modified210g lattice over Z[g], with separate nonzero characteristic-zero strict cyclic test.',
 'cubic':'Actual three retained cubic boundary paths, full e-saturated generic ideals and specified DVR specializations.',
 'mixed':'Actual16-block mixed slice,1184 second generators and18944 degree6 multiples.',
 'support':'Already admitted132 irreducible degree2 supports on the specified double-plane K3 and their complete degree1620 census.',
 'cm19':'Specified five new CM19 donor curves, good reductions and Q(zeta19) rank1 factor test.',
 'cm15':'Actual CM15 Picard bundle E_d via Fourier-Mukai on its specified hyperelliptic support.',
 'cm11':'Actual three extension-defined norm-one candidates and their repaired symbols {f,1-f}.',
 'conic':'Specified49/65 principal-phase conic intersection at -i sqrt2 in the attempted exact compositum.'}
records=[]
for rel in files:
 path='campaign-code/theory426/'+rel;raw=read(path)
 for i,original in enumerate(raw['records']):
  r=norm(copy.deepcopy(original));ident=r['id'];ns=sorted(set(r.get('consumed_test_ordinals',r.get('consumer_test_ordinals',[]))+extra.get(ident,[])))
  r['consumed_test_ordinals']=ns;r['consumer_test_ordinals']=ns
  r['parents']=sorted({p for n in ns for p in oldby[n]['parents']})
  r['historical_candidate_record']=dict(manifest=pin(path),json_pointer='/records/'+str(i),full_record_preserved=True)
  r.update(root_adjudicated=True,root_adoption_required=False,root_admission_required=False,semantic_executable=False,native_ports=0,native_composable=False,automatic_promotions=0,full_parent_closed=False,full_original_predicate_closed=False,broader_parent_closed=False,record_kind='scoped-result',authority_class='root-adjudicated-receiver-local-written-and-exact-computational',authority='Scoped proof/computation with independent review at the explicit named depth; no formal or native authority.')
  if ident.startswith('t426-geometry-'):r['actual_receiver']=receivers[ident.removeprefix('t426-geometry-')]
  if ident=='t426-analytic-pd':r['statement']='The PD de Rham module is ordinary Omega modulo cprime(t)d18dt, J^[3]=(c d18), J^[4]=0; ordinary differential compatibility holds exactly for c in F3[t^3]. '+pd
  if ident=='t426-root-receiver-projection':r['statement']='The versioned qualified view explicitly projects current actual and original receivers independently, retains historical fields and missing-field fallback, and passes14 root plus12 independent strictness controls. No marking map is inferred.';r['remaining_operand']='Public combined frontend registration and actual configuration tests are publication obligations; receiver-comparison discovery and conditional-output composition remain research questions.';r['next_exact_test']='Test verified receiver-comparison actions on unseen exact addresses; propagate conditional existence without promotion.'
  if ident=='t426-geometry-conic':r.update(record_kind='pending-question',authority_class='root-adjudicated-bounded-failed-attempt',construction_defined=False)
  r['construction']=r['statement'];r['changed_receiver_local_result']=r['statement'];r.setdefault('guards',[])
  if r.get('guard'):r['guards'].append(r['guard'])
  r['guards']+=['All exact original predicates and unavailable original comparison maps remain; the named actual receiver does not identify its consumers.','Root426 qualifications and explicit review depth govern this record; no native or formal authority follows.']
  r['evidence']=list({canonical(p):p for p in r['evidence']+[qp]+reviews}.values());r['root_decision_evidence']=qp
  for p in r['evidence']:assert pin(p['path'])==p,p
  records.append(r)
assert len(records)==32
admit=put('mathematical-adjudication-v1.json',dict(schema='Theory426RootMathematicalAdjudication-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,qualifications=qp,independent_reviews=reviews,decisions=[dict(record_id=r['id'],decision='ADMIT-BOUNDED-PENDING-QUESTION'if r['record_kind']=='pending-question'else'ADMIT-SCOPED-WITH-GUARDS',authority=r['authority_class'],full_parent_closed=False)for r in records],root_reasoning='Root read all four lane derivations and both mathematical reviews. Admit precisely the receiver-local claims above after the PD and full cable corrections. The independent frontend review supplies the software-only result. Native services and publication remain separate admissions.',selective_formalization='Evaluated: exact coefficient, period interval, domain and object-comparison boundaries dominate this campaign. No Lean shadow is promoted to a theorem. Stable kernels remain candidates for later reuse-driven formalization.'))
selected=put('selected-records-input-v1.json',dict(schema='Theory426RootSelectedRecords-v1',records=records,distinct_mathematical_results=31,pending_questions=1,test_handoffs=89,root_adjudicated=True,adjudicated_by='root',root_decision=admit,independent_reviews=reviews,automatic_promotions=0))
# A complete current test view is deliberately separate from the32 record library.
bytest={n:[r for r in records if n in r['consumed_test_ordinals']]for n in range(1,90)}
per={};sources={}
for file,key in [('root/per-test-results-v1.json','tests'),('analytic/per-test-results-v1.json','tests'),('integral-history/per-test-results-v1.json','rows'),('geometry/per-test-passes-v1.json.gz','rows')]:
 path='campaign-code/theory426/'+file
 for i,row in enumerate(read(path)[key]):
  n=row['ordinal'];assert n not in per;per[n]=norm(row);sources[n]=dict(manifest=pin(path),json_pointer='/'+key+'/'+str(i),full_record_preserved=True)
tests=[];overrides=[]
for n in range(1,90):
 row=per[n];rs=bytest[n];assert rs, n
 statement=' '.join(dict.fromkeys(r['statement']for r in rs))
 remaining=row.get('remaining_operand') or ' '.join(dict.fromkeys(r['remaining_operand']for r in rs))
 nxt=row.get('next_exact_test') or ' '.join(dict.fromkeys(r['next_exact_test']for r in rs))
 if n==88:
  remaining='Explicit equations/complex places and NS labels for the132 already unique supports; exact conic intersection equalities and multiplicities; full C49/octic marking and original134/18/84/Work2/cohomological/Chow comparison. '+remaining
  nxt='Solve one specified support from(Q2,V-B3) over its certified coefficient field, and reduce the undecided49/65 conic compositum by a smaller field or modular resultant with height bound. '+nxt
 if n==87:remaining=next(r['remaining_operand']for r in rs if r['id']=='t426-root-receiver-projection');nxt=next(r['next_exact_test']for r in rs if r['id']=='t426-root-receiver-projection')
 actual='Distinct current receivers: '+' | '.join(dict.fromkeys(r['actual_receiver']for r in rs))
 t=dict(ordinal=n,current_statement=statement,actual_receiver=actual,remaining_operand=remaining,next_exact_test=nxt,current_qualified_records=[dict(manifest=selected,json_pointer='/records/'+str(records.index(r)),full_record_preserved=True)for r in rs],actual_lane_pass=sources[n],exact_original_question=oldby[n].get('historical_candidate_record'),inherited_original_test_record=dict(manifest=pin('campaign-code/theory425/root/selected-records-input-v2.json'),json_pointer='/records/'+str(n-1),full_record_preserved=True),root_qualification=qp,all_original_uncompleted_facets_retained=True,full_parent_closed=False)
 tests.append(t);overrides.append({k:t[k]for k in ['ordinal','current_statement','actual_receiver','remaining_operand','next_exact_test']})
testpin=put('current-test-decisions-v1.json',dict(schema='Theory426RootCurrentTestDecisions-v1',tests=tests,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
ta=put('test-adjudication-v1.json',dict(schema='Theory426RootTestAdjudication-v1',test_overrides=overrides,root_test_decisions=testpin,selected_records=selected,qualifications=qp,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,decision='Explicit current receiver/result overrides supersede obsolete named subclauses only. Original predicates, guards and missing comparisons remain by exact references. Peer joins are substantive consumption, not new experiment credit.'))
# Follow explicit inherited projections, never equate receiver addresses implicitly.
cfg=read('theory425-search-current-v3.json');oldqp=cfg['reviewed_frontier']['current_receiver_qualifications'];oldq=read(oldqp['path']);qrows=[];mapped=0
for i,q0 in enumerate(oldq['qualifications']):
 q=copy.deepcopy(q0);projection=q.get('current_receiver_projection',{});ref=projection.get('selected_record',q.get('exact_selected_record'))
 if ref and ref.get('manifest',{}).get('path')=='campaign-code/theory425/root/selected-records-input-v2.json':
  m=re.fullmatch(r'/records/(\d+)',ref['json_pointer']);assert m
  n=int(m.group(1))+1;t=tests[n-1];mapped+=1
  q.update(current_statement=t['current_statement'],current_actual_receiver=t['actual_receiver'],current_remaining_operand=t['remaining_operand'],current_next_exact_test=t['next_exact_test'],retained_residual=t['remaining_operand'])
  q['current_guards']=list(dict.fromkeys(q.get('current_guards',[])+[g for r in bytest[n]for g in r['guards']]))
  q['current_receiver_projection']=dict(test_ordinal=n,test_handoff=dict(manifest=testpin,json_pointer='/tests/'+str(n-1),full_record_preserved=True),selected_records=t['current_qualified_records'],prior_projection_reference=dict(manifest=oldqp,json_pointer='/qualifications/'+str(i),full_record_preserved=True),root_adjudicated=True,automatic_promotions=0)
  q['evidence']=list({canonical(p):p for p in q.get('evidence',[])+[qp,testpin,selected]}.values());q['prior_exact_qualification']=dict(manifest=oldqp,json_pointer='/qualifications/'+str(i),full_record_preserved=True)
 qrows.append(q)
cq=read('campaign-code/theory426/integral-history/cable-qualification-v1.json');affected={r['id']for r in cq['affected_records']}
for q in qrows:
 if q['record_id']in affected:q['current_guards'].append(cable);q['mandatory_cable_qualification']=pin('campaign-code/theory426/integral-history/cable-qualification-v1.json');q['current_statement']+=' '+cable
assert affected<={q['record_id']for q in qrows}
for i,r in enumerate(records):
 qrows.append(dict(record_id=r['id'],historical_record_sha256=sha256(canonical(r)).hexdigest(),historical_record_manifest=selected,exact_selected_record=dict(manifest=selected,json_pointer='/records/'+str(i),full_record_preserved=True),current_statement=r['statement'],current_actual_receiver=r['actual_receiver'],current_guards=r['guards'],current_remaining_operand=r['remaining_operand'],current_next_exact_test=r['next_exact_test'],evidence=r['evidence'],native_execution=False,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,authority_boundary='Scoped written result or bounded pending question as specified by record_kind; no native or full-parent closure.'))
assert len(qrows)==846
qpin=put('reviewed-record-receiver-qualifications-v1.json',dict(schema='ReviewedRecordReceiverQualifications-v1',campaign=426,qualifications=qrows,previous_qualifications=oldqp,current_selection=selected,current_test_decisions=testpin,root_qualification=qp,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,mapped_historical_current_projections=mapped))
print(json.dumps(dict(selected=selected,qualifications=qpin,mathematical_adjudication=admit,test_adjudication=ta,historical_projections=mapped)))

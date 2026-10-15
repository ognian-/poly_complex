from pathlib import Path
import hashlib,json,gzip,subprocess,datetime,collections
D=Path(__file__).parent;G=Path('campaign-code/theory416/geometry')
def load(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save(name,x):(D/name).write_text(json.dumps(x,indent=2)+'\n')
seal=load(G/'seal-v1.json')
for r in seal['files']:assert pin(r['path'])==r
cache={}
def resolve(ref):
 path=ref['manifest']['path']
 if path not in cache:
  assert pin(path)==ref['manifest'];cache[path]=load(path)
 obj=cache[path]
 for part in ref['json_pointer'].split('/')[1:]:
  part=part.replace('~1','/').replace('~0','~');obj=obj[int(part)] if isinstance(obj,list) else obj[part]
 return obj
fam=load(G/'family-results-v1.json')['families']
own=[k for k,v in fam.items() if not v['peer_only']]
audits=[]
for name in ['complete-literal-passes-v1.json','source-consumer-passes-v1.json','discovery-consumer-passes-v1.json']:
 rows=load(G/name)['rows'];counts=collections.Counter()
 def scan(x):
  if isinstance(x,dict):
   for k,v in x.items():
    if k in ['full_parent_closed','broader_parent_closed','full_original_predicate_closed','original_parent_closed','native_composable','root_adjudicated']:
     assert v is False;counts[k]+=1
    if k in ['automatic_promotions','independent_execution_credit','native_ports']:
     assert v==0;counts[k]+=1
    scan(v)
  elif isinstance(x,list):
   for v in x:scan(v)
 scan(rows)
 samples=[]
 for family in own:
  found=False
  for idx,row in enumerate(rows):
   comps=row.get('current_receiver_comparisons',[row.get('receiver_comparison',{})])
   for comp in comps:
    if any(p['json_pointer']=='/families/'+family for p in comp.get('current_family_probes',[])):
     ref=comp['exact_inherited_question_or_argument_ref'];original=resolve(ref)
     txt=json.dumps(original,sort_keys=True,ensure_ascii=False)
     samples.append({'family':family,'row_index':idx,'original_ref':ref,
      'original_record_canonical_sha256':hashlib.sha256(txt.encode()).hexdigest(),
      'original_excerpt':txt[:700],'actual_receiver':comp['literal_receiver'],
      'disposition':'Family result is a bounded operand only; inherited original predicate remains pending.',
      'retained_family_guard':fam[family]['falsifier'],'independent_execution_credit':0})
     found=True;break
   if found:break
  assert found
 audits.append({'artifact':pin(G/name),'row_count':len(rows),'scope_flag_checks':dict(counts),'family_samples':samples})
records=load(G/'proposed-records-v1.json')['records']
for r in records:
 for k in ['full_parent_closed','broader_parent_closed','full_original_predicate_closed','native_composable','semantic_executable','root_adjudicated']:assert r[k] is False
 assert r['automatic_promotions']==r['native_ports']==0
 assert r['completed_results_are_inputs'] is True
save('consumer-scope-audit-v1.json',{'schema':'Theory416GeometryConsumerScopeAudit-v1','status':'PASS-WITH-CONTINUITY-RESERVATION','proposed_record_count':len(records),'audits':audits,
 'qualification':'This checks scope promotion and exact-reference preservation, not substantive per-commitment coverage. Generic family propagation earns no independent execution credit. Root owns continuity closure.','automatic_promotions':0})

sources=[]
for row in load(G/'source-read-pins-v1.json')['rows']:
 p=Path(row['path']);a,b=row['lines'];span='\n'.join(p.read_text().splitlines()[a-1:b]).encode()
 assert pin(p)['sha256']==row['canonical_body_sha256']
 assert hashlib.sha256(span).hexdigest()==row['span_sha256']
 sources.append({'source_id':row['source_id'],'body':pin(p),'lines':[a,b],'span_sha256':row['span_sha256'],'span_encoding':'UTF8 lines inclusive, joined LF, without final LF','review_read':True})
surprise=load(G/'orthogonal-surprise-output-v1.json')['source'];assert pin(surprise['path'])['sha256']==surprise['sha256']
sources.append({'source_id':'2609.21189v1','body':pin(surprise['path']),'lines':surprise['lines'],'review_read':True})

claim_specs=[
 ('CM11-correspondence-kernel','hermitian','Six direct columns, degree98 fibers and multiplicity7 origin; only eigenlines[1,4] vanish.','CM11-independent-output-v1.json','Inherited order49/isotropy gives equality. Actual 3P,3Q fibers and reversed j hostile checked. No embedded3-primary map.'),
 ('same-W-squareclasses-D4','w','Actual disjoint odd squareclasses produce the nonabelian order8 closure.','geometry-independent-output-v1.json','Geometric components over retained characteristic-zero field; descent not inferred.'),
 ('same-W-pair-normalization','w','Ordered offdiagonal normalization has degrees4+8, genera4+9; normalized pushforward rank12, degree-11, h0=2.','geometry-independent-output-v1.json','The normalized structure pushforward is not the Ext sheaf; no twelve global labels.'),
 ('same-W-ramification-Ext','w','Actual finite single-summand resolution has ranks2,4,2; Ext1=M^2+M/(B), Ext2=M+M/(B).','geometry-independent-output-v1.json','Local chosen formal/etale coordinates only; cross-summands, exceptional charts, global d2/Atiyah/semiregularity remain.'),
 ('same-W-transition','w','Reciprocal-slope equation transition determinant is -1/t.','geometry-independent-output-v1.json','Retain degree2 Koszul multiplier; global line extensions not constructed.'),
 ('mixed-fixedfield','mixed','Actual retained labels yield four independent invariant characters, degree16 over doubled product and degree4 quotient.','geometry-independent-output-v1.json','Normalization is actual smooth quotient; raw affine normality, projective saturation and original marks not inferred.'),
 ('mixed-polarization','mixed','2Theta has nontrivial graph commutator; 4Theta descends through factored multiplication2.','geometry-independent-output-v1.json','Does not transport coupled fivefold polarization(1,1,2,6,24).'),
 ('CM15-Kummer','cm15','Explicit invariant equation is birational to actual Km(J5).','geometry-independent-output-v1.json','No X15 correspondence or full projective marking.'),
 ('CM15-nodes-twoform','cm15','Ten affine ODPs and twoform character zeta5^3.','geometry-independent-output-v1.json','No substitution of compiler K3 or completion of remaining eight targets.'),
 ('CM19-equations','cm19','Actual family has two degree2 genus9 quotient equations, smooth outside0,1,infinity.','geometry-independent-output-v1.json','Characteristic zero; universal Dickson derivative identity and changed rational controls.'),
 ('CM19-isogeny','cm19','Complementary sigma eigenspaces give degree2^18 isogeny and twice-product pullback polarization.','geometry-independent-output-v1.json','No exceptional parameter, effective bound or selected cycle.'),
 ('CM19-Eguard','cm19','Neither quotient eigenspace is stable under retained E-action; symmetric deck sum gives RM receiver.','geometry-independent-output-v1.json','Cannot count quotient factor as required E-rank-one factor. Harmonic result is inherited.'),
 ('cubic-second-order','cubic','All eight actual directions and all28 mixed pairs lift through second order; rank55 Jacobian.','cubic-bockstein-independent-output-v1.json','Hilbert-Burch flatness over Artin base. Raw third errors of stored jets0,7 are not obstruction classes. No all-order or new H4 class.'),
 ('CM11-detector-range','cm11','Ten zero-sum triples constrain geometric range to dimension10; two Frobenius3 orbits.','geometry-independent-output-v1.json','Dimension2 conditional on actual F3 descent. No55 coordinates or arithmetic term identified.'),
 ('A5-scalar-return-separator','a5','Actual Cartier a=1 separates two polarized integral models with same F^4=-9 and a=1,2.','geometry-independent-output-v1.json','Surviving model is compatible, not identified original one-step marking. AS3 and C11 remain distinct.'),
 ('C11-Bocksteins','c11','Direct connecting maps have ranks0,2,1 for(1,1),(2,2),(2,1), independent of chosen lift.','cubic-bockstein-independent-output-v1.json','Original Cech unit gauge inherited; no full derived PD/syntomic/solid comparison.'),
 ('node-cusp-stability','conductor','Integral rank-one torsion-free sheaves are stable and simple on actual proper geometric fibers.','geometry-independent-output-v1.json','Written proof uses integral geometric fibers, ample polarization and retained smooth section; relative chart identification not proved.'),
 ('node-cusp-rigidification','conductor','Evaluation line cancels scalar weight; inverse determinant weight is1-degree.','geometry-independent-output-v1.json','Conditional on actual Gm-gerbe presentation. Theta base factor and nonsplit cusp jet retained.'),
 ('cellular-End-DGA','moment','Transported multiplication satisfies all graded associativity and Leibniz checks over Z.','geometry-independent-output-v1.json','Circle End local-system model only, no Floer/A-infinity/physical realization.'),
 ('cellular-trace-guard','moment','Traceless coefficients fail associative closure; graded01 commutator has explicit trace2g.','geometry-independent-output-v1.json','Trace homotopy/higher coherences required; no naive traceless cellular dg Lie closure.'),
 ('source-fixedring-transfer','w,mixed','2609.21287 finite equivariant descent is reconstructed on actual groups.','geometry-independent-output-v1.json','Source projective-bundle theorem is not transferred.'),
 ('source-branch-transfer','w','Actual derivative rank diagnostic is correct.','geometry-independent-output-v1.json','QUALIFY: source17139 conclusion is embedding in codimension one; this receiver fails at codimension two and is a different map. Guarded analogy, not source spectral constructor execution.'),
 ('source-inertia-transfer','conductor','2609.29011 inertia cancellation applies conditionally to actual gerbe.','geometry-independent-output-v1.json','No tame-stack Jacobian theorem transfer; old body new application, no new-body credit.'),
 ('source-splitting-guard','mixed','2609.23941 polarization sensitivity is correctly used as a guard.','geometry-independent-output-v1.json','No genus-two theorem on threefold.'),
 ('source-double-transitivity','w','2609.21189 double-transitivity guard is necessary; actual D4 falsifies omission.','geometry-independent-output-v1.json','No duplicate execution credit for D4 or new full-symmetric-group claim.')
]
claims=[{'id':a,'family':b,'disposition':'ACCEPT-WITH-QUALIFICATION' if a=='source-branch-transfer' else 'ACCEPT-WITH-STATED-GUARDS','claim':c,'independent_evidence':pin(D/d),'qualification':e,'authority':'Independent exact reconstruction plus written argument; root adoption required','automatic_promotions':0} for a,b,c,d,e in claim_specs]
save('claim-dispositions-v1.json',{'schema':'Theory416GeometryClaimDispositions-v1','claims':claims,
 'peer_families':[{'family':k,'disposition':'DEFER-TO-SEPARATE-FRESH-REVIEW','qualification':'Referenced current operand only; no independent approval here.'} for k in fam if fam[k]['peer_only']],
 'all_new_geometry_families_reviewed':own,'automatic_promotions':0})

effort={'unit':'Estimated substantive review task unit, not wall-clock minute; no exact time accounting claimed',
 'tasks':[{'task':'Independent actual CM11 divisor engine and hostile fibers','units':9},
          {'task':'same-W and mixed exact reconstruction','units':4},
          {'task':'CM15 and CM19 equations and guards','units':3},
          {'task':'Cubic jets and C11 connecting maps','units':3},
          {'task':'Categorical proofs and graded algebra','units':2},
          {'task':'A5 and detector interfaces','units':1},
          {'task':'Exact-source mechanism boundary audit','units':2}],
 'total_substantive_units':24,'protected_paper_to_execution_units_claimed':0,
 'reason':'Independent validation and already-conceived receiver algebra are not counted as new source-to-execution construction. Root must reconcile campaign effort; this review does not validate producer34/134 attribution.',
 'excluded':'Consumer reference propagation, assembly, pinning and seal administration',
 'source17139_protected_credit':0,'new_source_body_credit':0}
save('effort-v1.json',effort)
config=load('search-current.json')
inputpins=[pin(G/'seal-v1.json'),pin(G/'advisory-packet-v1.json'),pin('AGENTS.md'),pin('research-continuity-protocol.md'),pin('search-current.json')]
for p in ['campaign-code/theory415/geometry/CM11-named-seven-output-v1.json','campaign-code/theory413/root/marking/mixed-torsion-points-output-v1.json','campaign-code/theory414/geometry/mixed-K3-quotient-output-v1.json','campaign-code/theory415/geometry/cubic-normal-tangent-output-v1.json','campaign-code/theory400/geometry/remaining-junctions-v1.json','campaign-code/theory415/geometry/geometry-derivations-v1.md']:
 inputpins.append(pin(p))
save('review-packet-v1.json',{'schema':'Theory416IndependentGeometryReview-v1','status':'SEALED-PASS-WITH-QUALIFICATIONS','role':'fresh skeptical geometry review',
 'campaign_baseline':load(G/'advisory-packet-v1.json')['baseline_commit'],'review_git_head':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
 'geometry_seal_verified_files':len(seal['files']),'input_pins':inputpins,
 'search_versions':{k:config[k] for k in ['current_written_atlas','current_written_grammar','current_written_coordinates']},
 'source_reads':sources,'claim_dispositions':pin(D/'claim-dispositions-v1.json'),'derivations':pin(D/'review-derivations-v1.md'),
 'consumer_scope_audit':pin(D/'consumer-scope-audit-v1.json'),'effort':effort,
 'public_commands':[['./campaign-code/theory361/run-python.sh',str(D/n)] for n in ['check_cm11_v1.py','check_geometry_v1.py','check_cubic_bockstein_v1.py']],
 'successful_executions':[{'program':pin(D/n),'output':pin(D/o),'exit_code':0} for n,o in [('check_cm11_v1.py','CM11-independent-output-v1.json'),('check_geometry_v1.py','geometry-independent-output-v1.json'),('check_cubic_bockstein_v1.py','cubic-bockstein-independent-output-v1.json')]],
 'qualifications':['Source17139 is a guarded analogy/failed unguarded transfer, not execution of its full spectral map; zero protected-paper credit here.',
 'Generic family references are zero-credit consumer comparisons and cannot themselves certify substantive continuity coverage.',
 'Preserve old evidence but append precise operative supersessions for the seven-primary selection and graph quotient function-field subclauses.',
 'Peer conic/cofactor/analytic/integral claims require their separate reviews; no duplicate mathematics credit here.'],
 'mathematical_rejections':[],'broad_parent_closed':False,'root_adjudicated':False,'root_adoption_required':True,'native_ports':0,'new_Lean_theorems':0,'automatic_promotions':0})
files=[pin(p) for p in sorted(D.iterdir()) if p.is_file() and p.name!='seal-v1.json']
save('seal-v1.json',{'schema':'Theory416IndependentGeometryReviewSeal-v1','status':'SEALED','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'files':files,'aggregate_sha256':hashlib.sha256(json.dumps(files,sort_keys=True,separators=(',',':')).encode()).hexdigest(),'automatic_promotions':0,'root_adoption_required':True})
print('PASS sealed geometry review',len(claims),'claim dispositions;',len(files),'review artifacts')

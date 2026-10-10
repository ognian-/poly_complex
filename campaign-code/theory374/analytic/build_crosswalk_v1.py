"""Literal-source roles and new receiver-local guarded attempts. Advisory only."""
from pathlib import Path
import json,gzip,hashlib,runpy,sys,collections
sys.dont_write_bytecode=True
R=Path.cwd();O=R/'campaign-code/theory374/analytic'
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):
 p=O/n
 if n.endswith('.gz'):
  with gzip.open(p,'wt') as f:json.dump(x,f,sort_keys=True,ensure_ascii=False,separators=(',',':'))
 else:p.write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
 return pin(p)
I=json.load(gzip.open(O/'literal-binding-inputs-v1.json.gz','rt'));distinct=json.load(open(O/'distinct-receiver-inputs-v1.json'));A=json.load(open(O/'source-actions-primary-extracts-v1.json'));F=json.load(gzip.open(O/'questions-proposals-frozen-v1.json.gz','rt'));B=I['bindings'];assert len(distinct)==205
# Authored one-row-per-literal-facet table supersedes the broad preseal routing.
# Keep the latter as rejected evidence; no keyword role classifier is used.
old=O/'facet-source-role-plans-v1.json'
if old.exists() and not (O/'facet-source-role-plans-rejected-preseal-v1.json').exists():
 (O/'facet-source-role-plans-rejected-preseal-v1.json').write_bytes(old.read_bytes())
raw=(O/'literal-facet-tests-v2.tsv').read_text().splitlines();plans=[]
assert raw[0].split('\t')==['index','sections','action_roles','new_receiver_local_test','remaining_original_producer']
for i,line in enumerate(raw[1:]):
 fields=line.split('\t');assert len(fields)==5,(i,fields)
 n,sec,roles,test,residual=fields;assert int(n)==i
 plans.append(dict(facet_index=i,facet_id=distinct[i]['facet_id'],manual_role='literal-facet-'+str(i),proof_sections=sec,source_action_roles=[int(x) for x in roles.split(',')],NEW_source_premise=test,NEW_mathematical_probe=test,exact_changed_producer_boundary=residual,literal_guards=distinct[i]['guards'],literal_remaining_operand=distinct[i]['remaining'],full_prior_record_ref=distinct[i]['prior'],authorship='Individually authored literal facet row after root routing rejection; no inherited routing copied.',original_source_role_qualified=False,source_role_claim='Only source premises compatible with the actual literal coefficient/domain/action are used; inapplicable sources expose missing-producer boundaries.'))
assert len(plans)==205
pp=write('facet-source-role-plans-v1.json',dict(schema='Theory374AnalyticManual205FacetRoleCrosswalk-v2',plans=plans,authored_table=pin(O/'literal-facet-tests-v2.tsv'),supersedes='facet-source-role-plans-rejected-preseal-v1.json',classification='205 individually authored literal-facet tests; original receiver guards/remaining retained.',automatic_promotions=0))
facets={x['facet_id']:x for x in plans};m=runpy.run_path(str(R/'campaign-code/theory374/continuity-prep/read_inventory_v1.py'));reader=m['Adapter']();rows=[]
# Resolve every historical context and retain a pinned, bounded guard projection.
def decode(x):
 if isinstance(x,str):
  try:return json.loads(x)
  except ValueError:return x
 return x
def guards(x):
 x=decode(x);out=[]
 if isinstance(x,dict):
  for k,v in x.items():
   if k in ('local_receiver_guards','active','guards') and isinstance(decode(v),list):
    out.extend(y for y in decode(v) if isinstance(y,str) and len(y)<3000)
   elif k not in ('full_historical_record','manifest','full_old804_source_feedback'):out.extend(guards(v))
 elif isinstance(x,list):
  for v in x:out.extend(guards(v))
 return list(dict.fromkeys(out))
for b in B:
 plan=facets[b['facet_id']];contexts=[]
 for ref in b['all_context_refs']:
  c=reader.reader.resolve(ref,reader.documents);contexts.append(dict(full_context_ref=ref,canonical_sha256=hashlib.sha256(canon(c)).hexdigest(),literal_guard_projection=guards(c),NEW_source_role=plan['manual_role'],NEW_pass_boundary=plan['exact_changed_producer_boundary'],actual_original_receiver_completed=False))
 # Literal parent scope determines requested conclusion, without changing the source role.
 rows.append(dict(binding={k:b[k] for k in ('lane_ordinal','commitment_id','facet_id')},literal_parent_question=b['literal_parent_question'],literal_original_remaining_operand=b['literal_original_remaining_projection'],literal_original_guard_projection=b['literal_original_guard_projection'],full_literal_input_ref=dict(manifest=pin(O/'literal-binding-inputs-v1.json.gz'),json_pointer='/bindings/'+str(b['lane_ordinal']),canonical_sha256=hashlib.sha256(canon(b)).hexdigest()),source_first_query_ref=dict(manifest=pin(O/'questions-proposals-frozen-v1.json.gz'),json_pointer='/queries/'+str(17+b['lane_ordinal'])),manual_facet_plan_ref=dict(manifest=pp,json_pointer='/plans/'+str(next(i for i,x in enumerate(plans) if x['facet_id']==b['facet_id']))),NEW_source_premise=plan['NEW_source_premise'],NEW_receiver_local_mathematics=plan['NEW_mathematical_probe'],exact_missing_original_producer_operand=b['literal_original_remaining_projection'],guarded_prospective_next_test='Bind the marked producer for this literal remaining operand to the source-role interface in the facet plan, then test every literal original guard and preserved historical context below; reject any different coefficient/domain/state/action receiver. '+plan['exact_changed_producer_boundary'],complete_context_variant_passes=contexts,proof=pin(O/'proofs-v1.md'),proof_sections=plan['proof_sections'],disposition='guarded new source-mechanism/changed-producer/prospective pass; original receiver and full parent pending',automatic_promotions=0,source_theorem_imported=False))
reader.verify();rp=write('receiver-passes-v1.json.gz',dict(schema='Theory374Analytic645LiteralNewPasses-v1',receivers=rows,count=len(rows),all_context_count=sum(len(r['complete_context_variant_passes']) for r in rows),limits='New receiver-local source/guard/construction/prospective passes, not645 independent theorems. Root checks pertinence/coverage; every full parent remains pending.',automatic_promotions=0))
# Literal source actions: GLOBAL inventory ordinals are the authority, never local-index substitutions.
new=[
 ('A,B,F','Source top-b quotient remains smooth characteristic0 and has lower-module kernel; radial intrinsic form gives explicit nonsmooth marked seams, hence cannot supply the full global nonlinear ruledS transition.', 'Full actual nonlinear third-jet cocycle/lower-module/cotangent gluing and original operation law required.'),
 ('D,E','The new all-u T4 and changed freeword normal CP floors give complete entropy lower bounds relative to their exact B/scalar expectations. They do not evaluate the original noncommuting BKM finite defect or optimal constant.','Bind original positive channel, faithful sigma and dominationC on actual M3tensorM3 modes, then compute finite/tangent defect and modular realPSD graph relation.'),
 ('A,D,E','Full-B radial state/reference and oriented M2word states are concrete normal amplified producers. Their centered kernel is B for radial/torus clocks and scalars for the changed freeword base, so accessible originalN/M3tensorM3 corners cannot be silently reused.','Supply actual original accessible endpoint kernels/reference/corner action before source stabilization theorem.'),
 ('B,C,E','H1 radial images lie in all logGamma powers, but compressed clock is not a semigroup. Changed freeGamma normal complete floor has infinite Hilbert trace. Neither supplies uniform weakstar sector analyticity from spectralL2 bounds.','Test actual finiteFourier/resolvent norms u||Psi(H)Qu||infinity and a fixed complex sector through the exact weakstar core/E81; a missing uniform contour producer remains pending.'),
 ('H','Actual moving toral-conditioned n/m state is tight and has a whole weak limit; multiplicity/parameter gap/cusp guards survive. It supplies no Robin simplicity or global C1/concavity on contacth/time.','Bind an actual gap-separated native spectral parameter, simplicity and derivative partialsum domain; crossing retains one-sided guards.'),
 ('A,D,E','Actual new generators are unital Markov clocks and not the source halfdensity transport or prescribed forced kinetic evolution. The ALE boundary transposition has visible halfboundary flux, which the radial state kernel does not realize.','Compute weighted advective transposition and actual kinetic balance with prescribed force/allprismseams on the same original receiver.'),
 ('F','Continuous/distributional Euler now recovers the whole cusp transform; actual512 finite atom test bounds values and b1 damped Stein centers, but derivative discrepancy>33/8 persists. Original infinite firstmoment still excludes unrestricted source boundedtests.','Retain operatorfirst independentlegs and source integrability; supply characteristic/fullRKHS/native observer with whole tails and no C1/asymmetric inversion shortcut.'),
 ('F','Actual512 original/finite law differs at cusp derivatives despite positive atom parameters and value error certificate. Fusion/permutation chart directions and multivariate firstcoordinate ties remain native chart guards.','Constrained intrinsiclaw-versusrepresentative Hessian and actual density/score/TV/wholetest-domain map; value accuracy does not give nonsingular chart or law identity.'),
 ('H','Changed moving toral state supplies a spectral probability observer, not full heat coefficient tensors. The inherited gradRic/HessRic derivative components remain necessary inputs and uncomputed curvatureP3/P4 not replayed.','Compute exact fullP3/P4/externally imported heat constants on actual contact metric before allcoefficient/nativeperiod transfer.'),
 ('A,D,E','New wholeclock CP floors preserve their exact conditional reference and use extended relative entropy. OldBfixed and newscalar references differ; neither by itself supplies original finiteabsoluteentropy or integrated jumpenergy convergence.','On actual regularjump core establish endpoint entropy and integratednonlocalenergy separately through specified approximants, keeping E81; no diffusion chain rule substitute.'),
 ('H,E','New actual scaled toral-conditioned probability is a normal moving state with explicit whole tightness. Whole freeGamma Hilberttrace remainsinfinite despiteCP entropyfloor; neither supplies Kähler/RCD adapted density or fullcontact spectral normal limit.','Bind full two-sector contact mass/pushforward/tightness, geometric volume/period/core and actual adapted-density assumptions before native normalizedspectral map.'),
 ('A,B,C','Exact radial EJ identity and pulled-back closed form are genuine operator/state maps; ambient compressed Gamma fails composition and its Hilbert-positive defect is notpositive asmap. These cannot be the source two-sided commonLip heat/intertwiner.','Construct an actual originalfinite Fourier/operator-system pair/commonLip ball; testbothroundtrips, multiplication,E81 and compressedcomposition independently.')]
sa=[]
for i,s in enumerate(A['actions']):
 sec,probe,res=new[i];sa.append(dict(local_ordinal=i,global_source_inventory_index=s['global_inventory_ordinal'],commitment_id=s['commitment_id'],literal_action_ref=s['literal_action_ref'],primary_source_roles=s['literal_primary_ranges'],exact_new_receiver_source_pass=probe,remaining_registered_producer=res,proof_sections=sec,actual_original_action_closed=False,root_adjudication_required=True,automatic_promotions=0))
write('source-passes-v1.json',dict(schema='Theory374Analytic12GlobalLiteralActionPasses-v1',source_passes=sa,count=12,source_indices=[s['global_source_inventory_index'] for s in sa],automatic_promotions=0))
write('coverage-verification-v1.json',dict(schema='Theory374AnalyticCoverage-v1',status='PASS-STRUCTURE-ROOT-PERTINENCE-REVIEW-REQUIRED',bindings=len(rows),unique_bindings=len({(r['binding']['commitment_id'],r['binding']['facet_id']) for r in rows}),facets=len(plans),parents=len(set(r['binding']['commitment_id'] for r in rows)),contexts=sum(len(r['complete_context_variant_passes']) for r in rows),source_actions=12,context_canonical_hashes_resolved=True,all_original_questions_retained=True,source_roles_by_exact_facet=True,automatic_promotions=0))
print(json.dumps(dict(status='crosswalk-written',bindings=len(rows),facets=len(plans),contexts=sum(len(r['complete_context_variant_passes']) for r in rows))))

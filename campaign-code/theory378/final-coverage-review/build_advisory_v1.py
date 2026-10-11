"""Bounded independent continuity audit; writes only advisory artifacts here."""
import json,gzip,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3]; B=R/'campaign-code/theory378'; O=Path(__file__).resolve().parent

def load(p):
 f=R/p
 return json.loads(gzip.open(f,'rt').read() if str(p).endswith('.gz') else f.read_text())
def pin(p):
 f=R/p; z=f.read_bytes();return {'path':str(p),'bytes':len(z),'sha256':hashlib.sha256(z).hexdigest()}
def ref(p,pointer=''):
 return {'manifest':pin(p),'json_pointer':pointer,'full_record_preserved':True}
def put(n,x): (O/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
prefix='campaign-code/theory378/'
coverage_path=prefix+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz'
rows=load(coverage_path)['rows']; indexes={(r['commitment_id'],r['facet_id']):i for i,r in enumerate(rows)}
assert len(rows)==len(indexes)==2298
selected=load(prefix+'root/selected-records-draft-v2.json')['records'];assert len(selected)==30
geo=load(prefix+'review-geometry/coverage-qualifications-v1.json')['qualifications']
ana=load(prefix+'review-analytic/qualifications-v1.json')['qualifications']
flagged={r['facet_id'] for r in geo+ana}
geo_repair=load(prefix+'review-geometry/coverage-repair-advisory-v1.json')
geo_map={r['facet_id']:(i,r) for i,r in enumerate(geo_repair['rows'])}
targeted=load(prefix+'targeted-repairs/advisory-v1.json')
target_map={(r['commitment_id'],r['facet_id']):(i,r) for i,r in enumerate(targeted['bindings'])}
new_map={}
for r in selected[24:]:
 for f in r['watched_facets']:
  for p in r['parents']:
   assert (p,f) in indexes,(p,f)
   new_map[p,f]=r
assert len(target_map)==15 and len(new_map)==23
aug=[]
for i,r in enumerate(rows):
 key=r['commitment_id'],r['facet_id']
 if r['facet_id'] not in flagged:continue
 refs=list(r['supplemental_receiver_evidence'])
 comment='Existing cross-line evidence supplies a bounded receiver-specific construction or proposal/guard test; the literal remaining operand and every historical context stay pending.'
 if r['facet_id'] in geo_map:
  j,g=geo_map[r['facet_id']]
  refs += [ref(prefix+'review-geometry/coverage-repair-advisory-v1.json',f'/rows/{j}'),ref(prefix+'review-geometry/repair-proofs-v1.md')]
  comment=g['status']+'. This includes guard-rejected candidate tests where no compatible carrier/map was supplied; it must not be called a completed construction or full facet solution.'
 if key in target_map:
  j,t=target_map[key]
  refs += [ref(prefix+'targeted-repairs/advisory-v1.json',f'/bindings/{j}'),ref(prefix+'targeted-repairs/proofs-v1.md'),ref(prefix+'targeted-repairs/exact-probes-v1.json')]
  comment='Actual new literal receiver probe addresses the earlier evidence hole. '+t['remaining_operand']
 if key in new_map:
  s=new_map[key]
  refs += [ref(prefix+'root/selected-records-draft-v2.json',f'/records/{selected.index(s)}')]
  if 'Heisenberg' in s['id']:
   refs += [ref(prefix+'review-integral/repair/proof-v1.md'),ref(prefix+'review-integral/repair/receipt-v1.json')]
   comment='Actual 2-truncated rational complete free Lie construction, one named syzygy filler, and both interval endpoints. Full resolution/all matching lifts, integral/native and solid/metric adapters remain pending.'
  if 'sign-power-cone' in s['id']:
   refs += [ref(prefix+'review-integral/repair/character-cone-control-v1.json'),ref(prefix+'review-integral/repair/character_cone_control_v1.py')]
   comment='Actual q2 sign-to-trivial circle cochain cone retains the integral extension; naive strict commutative character DGCA fails Leibniz. The full sixteen-character original X3 diagram, totalization and lawful multiplicative model remain pending.'
 # Exact existing binding, never inferred from a keyword or copied to a new parent.
 assert refs
 aug.append({'commitment_id':r['commitment_id'],'facet_id':r['facet_id'],'normalized_binding_ref':ref(coverage_path,f'/rows/{i}'),'recommended_substantive_pass_status':'bounded-receiver-probe-with-literal-residual-retained','advisory_explanation':comment,'supplemental_receiver_evidence':refs,'new_late_record_id':new_map.get(key,{}).get('id'),'broader_parent_closed':False,'facet_closed':False,'root_adjudicated':False,'automatic_promotions':0})
assert len(aug)==273 and len({r['facet_id']for r in aug})==62
completed_path=prefix+'continuity-integration/completed-local-inputs-draft-v1.json'; completed=load(completed_path)
assert len(completed['rows'])==86 and completed['no_completed_theorem_reopened']
assert all(r['status']=='COMPLETED-LOCAL-INPUT-PRESERVED' and not r['replay_required'] for r in completed['rows'])
# Verify every final draft evidence pin; no authority promotion is implied by integrity.
mismatches=[];pins={}
for s in selected:
 assert not s.get('full_parent_closed') and s['original_completion_tests_pending']
 for p in s['evidence']:
  got=pin(p['path']);pins[p['path']]=got
  if got!=p:mismatches.append({'expected':p,'actual':got})
assert not mismatches,mismatches
new_reviews=[]
for s in selected[24:]:
 extra=[]
 if 'graph-presentation' in s['id']:extra=['Use a common rectangle contained in one smooth branch. The original unit-box wording is not itself justified by the branch size; root v2 corrects it.']
 if 'AST' in s['id']:extra=['Changed input belongs to the same mathematical family. It does not supply a whole-lineage holdout or learned ranking gain.']
 if 'Heisenberg' in s['id']:extra=['The word cylinder in the record id denotes the written interval coproduct only; no cylinder weak-equivalence or full resolution theorem is admitted.']
 new_reviews.append({'record_id':s['id'],'recommendation':'accept-only-the-written-bounded-claim-after-root-adjudication','evidence_pins_verified':True,'literal_existing_bindings':[{'commitment_id':p,'facet_id':f,'coverage_index':indexes[p,f]}for f in s['watched_facets']for p in s['parents']],'additional_qualifications':extra,'full_parent_closed':False})
put('coverage-augmentation-v1.json',{'schema':'Theory378SkepticalCoverageAugmentation-v1','status':'ADVISORY-READY-FOR-ROOT','scope':'62 previously qualified facets / 273 exact operative bindings; this is not independent reconstruction of all 2298 passes','counts':{'qualified_facets':62,'qualified_bindings':273,'targeted_repair_facets':4,'targeted_repair_bindings':15,'two_extra_literal_construction_bindings':8},'rows':aug,'root_adjudicated':False,'automatic_promotions':0})
put('review-v1.json',{'schema':'Theory378FinalCoverageSkepticalReview-v1','status':'PASS-BOUNDED-WITH-QUALIFICATIONS','selected_records':30,'draft':pin(prefix+'root/selected-records-draft-v2.json'),'coverage_augmentation':pin(str((O/'coverage-augmentation-v1.json').relative_to(R))),'new_six_records':new_reviews,'all_four_reported_coverage_holes_now_have_actual_receiver_probes':True,'two_literal_receipts_now_have_actual_constructions_beyond_unsupported_dispatch':True,'completed_inputs':{'ref':pin(completed_path),'count':86,'status':'preserve-as-completed-inputs','reopening_recommended':False},'broad_parent_closures_recommended':0,'facet_closures_recommended':0,'mathematical_blockers':[],'publication_requirements':['Integrate augmentation references rather than relying on frozen TARGETED-REPAIRS-PENDING advisory.','Preserve all original literals and 5307 historical contexts; do not use these bounded probes to close full parents.','Keep the full-resolution, full sixteen-character, native AST, original operator and prismatic/solid comparisons pending.','Do not relabel the geometry wrong-carrier tests as successful target constructions.'],'evidence_pin_mismatches':mismatches,'verified_unique_selected_evidence_pins':len(pins),'automatic_promotions':0,'root_adjudicated':False})
put('seal-v1.json',{'schema':'Theory378FinalCoverageReviewSeal-v1','files':[pin(str(p.relative_to(R)))for p in sorted(O.iterdir()) if p.is_file() and p.name!='seal-v1.json'],'root_adjudicated':False,'automatic_promotions':0})
print('PASS: 62 qualified facets, 273 exact bindings; 23 late repair binding augmentations; 86 completed inputs preserved; 30 draft records pins valid.')

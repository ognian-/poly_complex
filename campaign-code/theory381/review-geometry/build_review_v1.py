"""Freeze advisory metadata after independent mathematical review; no promotions."""
from pathlib import Path
from collections import defaultdict
import gzip, hashlib, json
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
GEOM=HERE.parent/'geometry'
def read(p):
    b=p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
    b=p.read_bytes()
    return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save(n,d): (HERE/n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
inputdata=read(GEOM/'full-assigned-inputs-v1.json.gz')
bindings=read(GEOM/'592-binding-coverage-v1.json.gz')['rows']
facets=read(GEOM/'200-individual-facet-passes-v1.json')['rows']
actions=read(GEOM/'12-literal-source-action-passes-v1.json')['rows']
candidates=read(GEOM/'candidate-records-v1.json')['scoped']
assert len(bindings)==len(inputdata['incidences'])==592 and len(facets)==200 and len(candidates)==10
binding_checks=[]
for i,r in enumerate(bindings):
    input_ordinal=int(r['full_input_ref']['json_pointer'].split('/')[-1])
    original=inputdata['incidences'][input_ordinal]
    for k in ['commitment_id','facet_id','literal_historical_question','literal_historical_completion_test','all_context_refs']:
        assert r[k]==original[k],(i,k)
    assert r['literal_original_operative_requirement']==original['original_operative_row']
    assert r['full_input_ref']['json_pointer']==f'/incidences/{input_ordinal}'
    assert not r['full_parent_closed'] and not r['facet_closed'] and r['automatic_promotions']==0
    assert r['all_historical_guards_preserved'] and r['completed_clauses_are_inputs']
    assert r['new_remaining_operand']['original_completion_test']==original['literal_historical_completion_test']
    assert r['new_remaining_operand']['unclosed_literal_prior_residual']==r['latest_root_residual_consumed']
    binding_checks.append({'binding_ordinal':i,'commitment_id':r['commitment_id'],'facet_id':r['facet_id'],
        'assigned_input_ordinal':input_ordinal,'facet_pass_ordinal':r['facet_pass_ordinal'],'family':r['probe_family'],'full_payload_pointer':f'/incidences/{input_ordinal}',
        'literal_operands_and_completion_test_preserved':True,'whole_binding_closed':False})
assert sorted(r['assigned_input_ordinal'] for r in binding_checks)==list(range(592))
for r in actions:
    original=next(a for a in inputdata['source_actions'] if a['inventory_ordinal']==r['inventory_ordinal'])
    assert r['literal_action']==original and not r['source_action_closed'] and r['automatic_promotions']==0
assert read(GEOM/'50-completed-input-receipt-v1.json')['rows']==inputdata['completed_local_inputs']
# The eight author receipt rows deliberately omit no input fields.
assert read(GEOM/'8-new-prior-clause-input-receipt-v1.json')['rows']==inputdata['new_completed_scoped_clause_inputs']

qualifications=[
 ['Full geometric End(A)=O_E, accepted Frobenius and principal Theta remain premises.',
  'Only the declared prime-to-p local polarization marking is identified; no physical/global simultaneous basis or all-power integral correspondence.',
  'Use inverse polarization bivector B=J^-1 in the retained H1 pullback convention.'],
 ['Etale continuity and Cartan-Leray are source imports; naturality is for the commuting pi on the actual multiplication tower.',
  '65->100 complex models H1 and H2 only, not the multiplicative or full derived algebra; full H3 has rank120.',
  'Z2^10 domain; binomial functions modulo m can require residues modulo2m.',
  'Scalar projection is a quotient of the homotopy equation; Frobenius does not automatically descend.',
  'No Cartier/prismatic/Nygaard/solid/native identification.'],
 ['Elliptic split asserted for first four-factor or common six-factor receiver, not second four-factor alone.',
  'New H1 is real but Albanese class remains divisor-generated, forcing all selected ordered cups to vanish.',
  'Bertini, weak Lefschetz and Abel-curve formula are explicit imports; no chosen numerical equations.',
  'Both switches,12directions,index625,isogeny2025 and integral5 gluing remain.'],
 ['Actual polarized ninefold and full CM type are inputs.',
  'Bertini-open existence and rational factor projector; no chosen equations, integral projector or deck automorphism.',
  'This construction is not excluded by the old rotation-family restrictions; it need not prove every member has no such automorphism.',
  'Product CxE still has zero mixed CH2 seed.'],
 ['Only regular levels and the original diagonal S1 action with stated areas/angle period.',
  'Bounding cochain existence is source-scoped with compatible spin/relative-spin data; bprime need not vanish.',
  'Disks are for the declared product almost complex structure; no Maslov index, regularity, signed counts or Floer rank computed.'],
 ['Fixed open (E minusP)xGm, reduced full boundary and smooth projective SNC compactifications.',
  'Log Kodaira invariance imported; different open/fractional boundary theories outside claim.',
  'No original crepant logCY common model or flat integral multi-Rees comparison constructed.'],
 ['Restriction [I;I] comes from the blowdown/projection Xtotal->X. Canonical specialization goes H1(X0)->H1(Xnearby) and sends(a,a)->a.',
  'These inverse isomorphisms must retain their different variance.',
  'New proper DNC family, not an identification of an unspecified original degeneration or all marked higher cycles.',
  'Normal degree-2 and section Gysin isomorphism are integral; four H1 cups still factor through the curve.'],
 ['Two distinct labelled loci occur only on the ordered cover; their image closures in the unlabelled receiver coincide.',
  'For the descended image cycle Z, q^*[Z]=[D1]+[D2] on the separating stratum and q_*([D1]+[D2])=2[Z].',
  'Fibre intersections0,0,1 are ordered-locus computations, not pairings of two distinct global unlabelled cycles.',
  'General source stability and actual induced PT multidegree retained; swap transports labels.',
  'Proper image closure gives CH2; open parameter map is not promoted to proper pushforward. No global independence,6/15basis or nonseparating/genus10 map.'],
 ['Actual SL3Z, its index7 subgroup and rational flag action; no original-group identification.',
  'Order7 class is integral augmentation cohomology; rational/real centering and propertyT do not remove its denominator.',
  'Scalar-character source2609.17506 is not literally applied to this permutation module.',
  'Rational spherical-building/real flag comparison is accepted; source33488 multiparameter extended-apartment and original metric/native inputs stay open.',
  'Metadata: bind primary result to discrete-lie-boundary-building and actual retained/integral-group facets; preserve historical compiler-CM source-action application separately.'],
 ['Same pinned complex cubic and rational Betti primitive comparison.',
  'No actual new divisor/fibration/Picard-rank claim.',
  'No integral inverse at2/3, Chow rational-equivalence conclusion, effectivity or Q descent.']]
rows=[]
for idx,(r,q) in enumerate(zip(candidates,qualifications)):
    rows.append({'record_id':r['id'],'decision':'accept-with-mandatory-qualifications',
      'accepted_authority':'independently reconstructed receiver-local deduction with explicitly retained source imports',
      'mandatory_qualifications':r['guards']+q,
      'corrected_statement':('On the ordered universal separating cover there are two three-dimensional loci with fibre pairings0,0,1; their two image closures in the unlabelled proper receiver are one common CH2 cycle, whose pullback is their invariant sum.' if idx==7 else r['statement']),
      'rejected_overread':('Two distinguishable unlabelled global closure cycles or transport of ordered fibre intersections to them.' if idx==7 else 'Any broader parent closure, automatic promotion, or unconstructed native/physical comparison.'),
      'remaining_operand':r['remaining_operand'],'proof_sections':r['proof_sections'],
      'review_reasoning':'review.md','independent_checks':'independent-checks-v1.json',
      'full_parent_closed':False,'root_adjudicated':False,'automatic_promotions':0})
services=[]
for name,stem,env in [('CM11-divisor-lattice','cm11_divisor_lattice','sage'),('CM11-etale-bar-homotopy','cm11_bar_cochains','python')]:
    services.append({'id':name,'decision':'accept-v2-guarded-entrypoint',
      'v1_math':'accepted on declared valid mathematical input; preserved sealed artifact',
      'v1_entrypoint_qualifications':['Relative cwd dependency loading','No direct10000-byte enforcement','No dependency hash verification','Duplicate JSON keys not rejected'],
      'implementation':pin(HERE/(stem+'_v2.py')),'supporting_dependency':pin(HERE/'service_guard_v2.py'),
      'environment':env,'arguments':['--input','{input}'],'max_input_bytes':10000,'timeout_seconds':30,
      'receipt':pin(HERE/'service-checks-v1.json'),'native_composable':False,'native_ports':0,
      'geometric_source_imports_independently_required':True,'automatic_promotions':0})
save('review-v1.json',{'schema':'Theory381GeometryReview-v1','baseline':'a049d86ac',
 'input_seals':[pin(GEOM/n) for n in ['primary-seal-v1.json','final-seal-v1.json','supplement-seal-v1.json']],
 'overall':'accept-scoped-results-with-mandatory-qualifications; use-reviewed-v2-service-entrypoints',
 'records':rows,'services':services,'major_qualifications':['G7 ordered-versus-unlabelled quotient','G6 cohomological specialization variance','G8 primary-parent metadata'],
 'independent_checks':pin(HERE/'independent-checks-v1.json'),'root_adjudicated':False,'automatic_promotions':0})

family_specs={
 'integral-boundary-and-original-marked-geometry':([0,1,5,6],[31],'Actual CM11 or genus2 DNC controls are useful new local operands; original full84/95 marked boundary chain comparison is still absent. Retain G6 map variance.'),
 'nontrivial-compact-moment-and-response':([4],[11],'Same original diagonalS1 response is now computed; brane identification and actual Floer/quilt/native maps remain.'),
 'all-order-original-ruled-invariant-jets':([5],[],'Same-open logKodaira obstruction is valid; no full original all-order jet/native/metric/spin construction follows.'),
 'CM11-full-Frobenius-and-rational-fatness':([0,1],[37],'Local divisor-to-Tate and cochain maps improve the actual receiver; physical marking, all-power integral comparison and original KS target remain.'),
 'CM15-Albanese-class-and-actual-map-test':([2],[10],'New nonample covers have extra H1, but ordered-cup zero is proved for their divisor-generated Albanese class. Keep broader nondivisor/ball/theta producer open.'),
 'native-fullrank-history-phase-and-retained-map':([1,6,8],[],'Actual coefficient/history controls and supplemental rationalflag map do not identify full original native operations, metric, history or forcing.'),
 'CM19-new-fivebranch-quotient-Prym':([3],[42],'New receiver is a Bertini Jacobian factor, not a newly certified fivebranch/Prym equation. Mixed CH2 seed and full marked maps remain absent.'),
 'order3-centering-retains-integral-choice':([8],[41],'Order7 augmentation example and rationalflags are accepted changed receivers; source scalar-character, original Laurent/harmonic/measure maps and integral marking remain.'),
 'cubic-Fano-incidence-and-index3':([9],[0,1],'Anisotropy gives a producer test, not an independently marked target outside AJ(V). Original target, equations and coefficient guards remain.'),
 'nonseparating-rigidified-gluing-and-extension':([7],[36],'Ordered separating loci and one common unlabelled image closure accepted with correction. Full6/15basis, nonseparating/genus10 comparison and global intersection remain.'),
 'full-derived-and-coefficient-map':([1],[9],'Actual etale tower/bar homotopy is supplied; Cartier/prismatic/Nygaard/twisted/solid target types remain unconstructed. Finite65/100 complex only H1/H2.'),
 'ordered-cover-exceptional-H1':([6],[2],'Actual proper DNC and integral Gysin maps accepted with variance correction; original global marked semistable square and every ordered/excess term remain.'),
 'new-moment-logCY-source-variance':([5,6],[35],'Same-open compactification escape is excluded; changed-open theory and exact source logCY/commonmodel/Rees/nearby comparison remain open.')}
grouped=defaultdict(list)
for i,r in enumerate(bindings):grouped[r['probe_family']].append(i)
assert set(grouped)==set(family_specs)
supp=read(GEOM/'cross-line-producer-feedback-v1.json')
suppmap={ (r['commitment_id'],r['facet_id']):r for r in supp['affected_binding_later_passes'] }
families=[]
for family,ordinals in grouped.items():
    candidates_idx,source_ids,assessment=family_specs[family]
    sf=[i for i in ordinals if (bindings[i]['commitment_id'],bindings[i]['facet_id']) in suppmap]
    families.append({'family':family,'decision':'accept-guarded-family-application-with-retained-residuals',
       'binding_count':len(ordinals),'binding_ordinals':ordinals,
       'facet_pass_ordinals':sorted(set(bindings[i]['facet_pass_ordinal'] for i in ordinals)),
       'facet_ids':sorted(set(bindings[i]['facet_id'] for i in ordinals)),
       'literal_source_action_ordinals':source_ids,'reviewed_record_ids':[candidates[i]['id'] for i in candidates_idx],
       'reviewed_receiver_application':assessment,
       'mandatory_qualifications':sum((qualifications[i] for i in candidates_idx),[]),
       'later_supplement_binding_ordinals':sf,
       'literal_prior_residuals_preserved':True,'all_affected_bindings_receive_family_qualifications':True,
       'independent_mathematical_families_not_binding_count':True,'full_parent_closed':False,'automatic_promotions':0})
actionreviews=[]
for r in actions:
    family=next(f for f,(_,ids,_) in family_specs.items() if r['inventory_ordinal'] in ids)
    actionreviews.append({'inventory_ordinal':r['inventory_ordinal'],'commitment_id':r['commitment_id'],
       'family':family,'literal_action':r['literal_action'],'receiver_pass':r['actual_source_receiver_test'],
       'decision':'guarded-partial-source-mechanism-application; original-action-remains-open',
       'mandatory_family_review':family,'remaining_operand':r['remaining_literal_source_action'],
       'source_action_closed':False,'automatic_promotions':0})
assert sum(len(f['binding_ordinals'])for f in families)==592
assert sorted(i for f in families for i in f['binding_ordinals'])==list(range(592))
assert len(set(i for f in families for i in f['facet_pass_ordinals']))==200
assert len(actionreviews)==12 and sum(len(f['later_supplement_binding_ordinals'])for f in families)==36
save('coverage-family-review-v1.json',{'schema':'Theory381GeometryCoverageFamilyReview-v1',
 'frozen_payload':pin(GEOM/'full-assigned-inputs-v1.json.gz'),
 'counts':{'families':13,'bindings':592,'facets':200,'parents':16,'literal_source_actions':12,'completed_binding_inputs':50,'new_completed_scoped_inputs':8,'later_flag_bindings':36},
 'families':families,'binding_reviews':binding_checks,'literal_source_action_reviews':actionreviews,
 'coverage_means':'Each binding retains its exact historical question, original operative row, completion test and latest residual; shared family results are bounded applications, not592 independent proofs or closures.',
 'whole_parent_closed':False,'automatic_promotions':0})

sourcepins=[]
for r in read(GEOM/'literal-source-reads-v1.json'):
    p=ROOT/r['path'];raw=p.read_bytes()
    assert len(raw)==r['bytes'] and hashlib.sha256(raw).hexdigest()==r['sha256']
    excerpt='\n'.join(p.read_text().splitlines()[r['start_line']-1:r['end_line']])
    assert excerpt.strip()==r['excerpt'].strip(),(r['path'],r['start_line'])
    sourcepins.append({k:r[k] for k in ['path','bytes','sha256','start_line','end_line','literal_action_ordinal']})
save('source-review-v1.json',{'schema':'Theory381GeometryExactSourceReview-v1','literal_source_anchors_verified':sourcepins,
 'additional_mirror_reads':[
  {'path':'../poly-assist/sources/arxiv/2609.12033/source/main.tex','anchors':['momentlagrangianunobstructed','twisted-groupoid','unobstructedness','example:shift-diagonal','bprime warning'],'finding':'Actual diagonal-circle inputs meet stated closed connected spin/free/embedded hypotheses; resulting bprime remains source-scoped.'},
  {'path':'../poly-assist/sources/arxiv/2610.01829/source/CohomologyJbar2_v2.tex','anchors':['L:prod','R:prod-equivariant','separating stratum lines599-632'],'finding':'Actual induced stability and S2 quotient required; ordered loci give equal unlabelled images.'}],
 'external_additional_anchors':[
  {'url':'https://stacks.math.columbia.edu/tag/03Q4','anchor':'Theorem59.51.3','accessed':'2026-10-11','finding':'Affine transitions and quasi-compact quasi-separated stages permit etale cohomology continuity.'},
  {'url':'https://www.jmilne.org/math/CourseNotes/LEC.pdf','anchor':'Theorem14.9; Remark14.10; Exercise6.5','accessed':'2026-10-11','finding':'Galois tower Cartan-Leray uses continuous cochains; Cech nerve gives inhomogeneous group cochains.'}],
 'source_types_preserved':True,'corpus_modified':False,'automatic_promotions':0})

print('PASS: 10 reviewed candidates,2 v2 entrypoints,13families/592bindings/200facets/12actions,36laterbindings; sources pinned')

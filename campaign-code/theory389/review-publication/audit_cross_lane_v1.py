"""Read-only cross-lane audit; writes advisory artifacts only beside this script."""
from pathlib import Path
from hashlib import sha256
import json
from collections import Counter

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
D = 'campaign-code/theory389/'

def read(path):
    return json.loads((ROOT / path).read_bytes())

def canon(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()

def pin(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    raw = p.read_bytes()
    return {'path': str(p.relative_to(ROOT)), 'bytes': len(raw), 'sha256': sha256(raw).hexdigest()}

def write(name, obj):
    (OUT / name).write_text(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + '\n')

catalogue_path = D + 'root/candidate-catalogue-v2.json'
catalogue = read(catalogue_path)['records']
review_paths = [D+'review-integral/per-record-review-v1.json',
                D+'review-geometry/per-record-review-v1.json',
                D+'review-analytic-scale/record-verdicts-v1.json']
review_ids = [r.get('id', r.get('record_id')) for p in review_paths for r in read(p)['records']]
review_ids.append(read(D+'review-geometry/root-orbit-norm-candidate-review-v1.json')['record_id'])
tests = sorted({t for r in catalogue for t in r['test_ordinals']})
consumed = sorted({x for r in catalogue for x in r['consumes_record_ids']})
old = read('atlas-deltas/theory388/reviewed-records-v1.json')['records']
assert len(catalogue) == len(review_ids) == 74
assert Counter(review_ids) == Counter(r['id'] for r in catalogue)
assert tests == list(range(1,68))
assert set(consumed) == {r['id'] for r in old} and len(consumed) == 62
assert all(r['automatic_promotions'] == 0 and r['full_parent_closed'] is False for r in catalogue)
seals = [D+'review-integral/manifest-v1.json', D+'review-geometry/manifest-v2.json',
         D+'review-analytic-scale/seal-v1.json']
pinchecks = []
for p in seals:
    for ref in read(p)['files']:
        actual = pin(ref['path'])
        ok = all(actual[k] == ref[k] for k in ('bytes', 'sha256'))
        pinchecks.append({'manifest': p, 'file': actual, 'matches': ok})
assert all(r['matches'] for r in pinchecks)

sources = []
ip = D+'review-integral/source-action-review-v1.json'
for r in read(ip)['rows']:
    executed = r['source_implementation_credit']
    sources.append({'source_action_ordinal': r['old_source_inventory_ordinal'],
                    'class': 'receiver-local-source-mechanism-execution' if executed else 'guard-investigation-or-adjacent-mathematics',
                    'source_mechanism_executed': executed, 'native_composable': False,
                    'reviewed_limit': r['reviewed_limit'], 'review': pin(ip),
                    'literal_action_closed': False, 'counts_as_independent_effort_unit': False})
gp = D+'review-geometry/source-action-review-v1.json'
for r in read(gp)['source_actions']:
    ordinal = r['source_action_ordinal']
    sources.append({'source_action_ordinal': ordinal, 'class': r['current_source_association_class'],
                    'source_mechanism_executed': ordinal in [2,36,37,42],
                    'native_composable': False, 'reviewed_limit': r['current_guards_and_residual'],
                    'review': pin(gp), 'literal_action_closed': False,
                    'counts_as_independent_effort_unit': False})
ap = D+'analytic/source-action-results-v1.json'
for r in read(ap)['rows']:
    ordinal = r['source_action_ordinal']
    cls = r['association_class']
    # The source39 spectral inequality is a written fixed-core argument; its
    # serialized bound is not a numerical execution of the source extension.
    if ordinal == 39:
        cls = 'source-informed-written-core-inequality-with-uniform-limit-guard'
    sources.append({'source_action_ordinal': ordinal, 'class': cls,
                    'source_mechanism_executed': ordinal in [4,5,28,29],
                    'native_composable': False, 'reviewed_limit': r['receiver_local_application'],
                    'primary': pin(ap), 'mathematical_review': pin(D+'review-analytic-scale/review-derivations-v1.md'),
                    'literal_action_closed': False, 'counts_as_independent_effort_unit': False})
sources.sort(key=lambda r:r['source_action_ordinal'])
assert [r['source_action_ordinal'] for r in sources] == list(range(46))
for r in sources:
    if r['source_action_ordinal'] == 31:
        r['original_receiver_test_ordinals'] = [3,39]
        r['receiver_record_ids'] = [x['id'] for x in catalogue if set(x['test_ordinals']) & {3,39}]
        r['forbidden_substitution'] = 'New genus-two Rees cover does not discharge original affine Pochhammer84/95 compactification, filtered cone or period maps.'
    if r['source_action_ordinal'] in [4,5]:
        r['shared_execution_family'] = 'actual-nonprimitive-conditional-entropy-comparison'
    if r['source_action_ordinal'] in [17,33]:
        r['shared_execution_family'] = 'exact-fine-graph-conditioning; action33 is not a second execution'
    if r['source_action_ordinal'] == 10:
        r['separately_callable_component'] = '513 exact scalar interpolation moments only'
        r['written_source_component'] = 'Prescribed-p K0 construction, eighteen-matrix commutant and Ext2 lower bound are source-scoped written mathematics.'
    if r['source_action_ordinal'] == 42:
        r['separately_callable_component'] = 'CM15 actual switched charts and changed Schwartz101 kernel'
        r['written_source_component'] = 'CM19 nonproduct surface, connectedness, Albanese and six zero cups are written proofs.'
write('source-association-proposal-v1.json', {'schema':'Theory389AdvisorySourceAssociations-v1',
      'advisory':True, 'root_adjudicated':False, 'automatic_promotions':0, 'rows':sources,
      'count':46, 'source_action_rows_are_not_effort_units':True,
      'native_Euler_registration_is_separate':True,
      'credit_note':'Executed is a bounded receiver label. Protected effort requires actual implementation blocks and estimates; citations, duplicate associations and written proofs are not implementation units.'})

historical = {}
for p in sorted((ROOT/'atlas-deltas').glob('theory*/reviewed-records-v1.json')):
    for r in read(str(p.relative_to(ROOT)))['records']:
        historical[r['id']] = (str(p.relative_to(ROOT)), r)
quals = []
def qualify(ident, statement, guards, residual, evidence):
    path, oldrow = historical[ident]
    quals.append({'record_id':ident, 'historical_record_manifest':pin(path),
                  'historical_record_sha256':sha256(canon(oldrow)).hexdigest(),
                  'historical_statement':oldrow['statement'], 'historical_guards':oldrow['guards'],
                  'current_statement':statement, 'current_guards':guards,
                  'retained_residual':residual, 'evidence':[pin(p) for p in evidence],
                  'native_execution':False, 'root_adjudicated':False, 'automatic_promotions':0,
                  'advisory':True, 'local_completion_not_asserted':True})
geomproof = D+'review-geometry/independent-geometry-derivations-v1.md'
intproof = D+'review-integral/independent-integral-review-v1.md'
for ident in ['t385-geometry-cm11-A2-33-integral','t385-geometry-cm11-A3-222-integral',
              't386-geometry-cm11-A2-42-integral','t388-cm11-first-new-A3-block-and-integral-straightening']:
    row = historical[ident][1]
    qualify(ident, row['statement']+' The product calculation is on the characteristic-zero CM11 Hodge receiver.',
            row['guards']+['Characteristic-zero NS rank5 and its ordinary integral exterior products; characteristic-three full NS rank25 is a separate receiver.',
                          'No characteristic-zero/special-fibre integral marking or Chow equality is supplied.'],
            row['remaining_operand'], [geomproof, D+'review-geometry/per-record-review-v1.json'])
ident='t388-marked-ghost-native-parallel-comparison-and-extension'; row=historical[ident][1]
qualify(ident,row['statement']+' The separate number2540 counts complement-torsor parameters on H3=Z84, not cells or a mapping fibre.',
        row['guards']+['Four retained H3 blocks have dimensions10,30,20,24; actual matrices use the lower-block row convention.',
        'Dense torsor/projector conjugacy is cohomological data; it is not a lift through the1215-cell ghost complex or a Cartier-derived-fibre comparison.'],
        'Construct an actual integral chain lift of the full2540-parameter retained complement torsor through the1215-cell receiver, with the coefficient-correct opposite-left formal-Lie arrow.',
        [geomproof,D+'geometry/actual-full2540-torsor-v1.json'])
ident='t388-brane-kernel-aware-determinant-and-disk-response';row=historical[ident][1]
qualify(ident,row['statement']+' The killed H2 class obstructs the source retraction route; it does not by itself disprove pi1-injectivity.',
        row['guards']+['The literal source derives pi1-injectivity from a retraction. Retain fixed-locus, spin and Floer hypotheses.',
                      'H2 noninjectivity only rules out a homological left inverse/retraction.'],
        row['remaining_operand'],[geomproof,D+'review-geometry/source-action-review-v1.json'])
ident='t388-tag-inverse-history-to-native-recorder-map';row=historical[ident][1]
qualify(ident,row['statement']+' This retained tag calculation does not identify literal initialized M1 with a tag-simulating machine.',
        row['guards']+['Initialized M1 clears one cell and moves right in1 or3 instructions; its stated work-tape encoder does not implement the nontrivial tag production.',
                      'Universality of some other Turing machine does not repair the literal transition square.'],
        'Supply a genuine tag-simulating instruction table, complete encoder, stop/time-change data and multi-instruction square; retain every literal floor/log seam.',
        [intproof,D+'review-integral/per-record-review-v1.json'])
for ident in ['t388-affine-log-local-model-full-period-columns','t388-flat-rees-integral-fibre-and-supported-nearby-map']:
    row=historical[ident][1]
    qualify(ident,row['statement'],row['guards']+[
        'Original affine Pochhammer84/95 compactification, all boundary maps and filtered period fibre remain source action31; the genus-two Rees cover is a different receiver.',
        'Integral tests3/39 supply addressed free faces and the rank84-to-rank2 local capacity obstruction, not the complete original filtered comparison.'],
        row['remaining_operand'],[geomproof,D+'review-geometry/source-action-review-v1.json',intproof])
write('receiver-qualification-proposals-v1.json',{'schema':'Theory389AdvisoryReceiverQualifications-v1',
      'advisory':True,'root_adjudicated':False,'automatic_promotions':0,
      'inherit_unchanged':pin('campaign-code/theory388/root/reviewed-record-receiver-qualifications-v3.json'),
      'qualifications':quals,'root_instruction':'Extend the eight inherited mandatory qualifications; root must adjudicate these proposed rows and bind exact current selection/source roles. Historical record bytes remain unchanged.'})
write('cross-lane-review-v1.json',{'schema':'Theory389CrossLaneIntegrationReview-v1','status':'PASS-ADVISORY-PREPUBLICATION',
      'root_adjudicated':False,'automatic_promotions':0,'catalogue':pin(catalogue_path),
      'review_seals':[pin(p) for p in seals], 'reviewed_record_count':74,'review_record_unique':True,
      'test_ordinals':tests,'all62_predecessor_record_ids_consumed':consumed,
      'review_current_file_pin_checks':pinchecks,'source_associations':pin(str((OUT/'source-association-proposal-v1.json').relative_to(ROOT))),
      'receiver_qualifications':pin(str((OUT/'receiver-qualification-proposals-v1.json').relative_to(ROOT))),
      'current_review_pin_exception':pin(D+'review-geometry/cm11-current-integration-supersession-v1.json'),
      'new_record_required_qualifications':[
          'Cylinder record6 incorporates the exact two corrected conditional probabilities from review-integral/cylinder-probability-correction-v1.json.',
          'B(F5) source20 has H_2(B;Z)=0 and H^2(B;Z)=Z/4; these variances cannot be conflated.',
          'PB pointwise constant Weyl asymptotic is excluded by log-periodic phases; quarter metric comparison is receiver-local.',
          'CM19 script serializes a written geometric argument; K3 scalar interpolation does not execute the eighteen-matrix commutant or Ext computation.',
          'Orbit-norm lemma has actual CM11 and Rees instantiations only; CM15/CM19 arithmetic and polarization receivers remain uninstantiated.'
      ],
      'publication_checks_pending':['Exact root role map, selected records, service registry, qualification document and publication contract',
          'Actual planned artifacts, current manual/configuration and activation public routes',
          'Complete commitment coverage/closure and successor binding guard rejection',
          'Final publication pins, coherent commits, successful push and clean worktree'],
      'not_a_campaign_closure':True})
print(json.dumps({'status':'PASS-ADVISORY-PREPUBLICATION','records':74,'tests':67,'predecessors':62,'source_actions':46,'qualification_proposals':len(quals),'review_files_checked':len(pinchecks)}))

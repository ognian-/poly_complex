"""Serialize explicit root decisions after the two fresh mathematical reviews."""
from pathlib import Path
from hashlib import sha256
import copy
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory392/'
H = D+'root/'
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    p = Path(p)
    p = p if p.is_absolute() else R/p
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())
def freeze(p, value):
    raw = (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False)+'\n').encode()
    target = R/p
    if target.exists() and target.read_bytes() != raw:
        raise ValueError('Root decision already frozen: '+p)
    target.write_bytes(raw)
def flat(x):
    if isinstance(x, list):
        return [z for y in x for z in flat(y)]
    return [x]

cat = read(D+'continuity-review/candidate-catalogue-v1.json')['records']
ar = read(D+'review-analytic-integral/advisory-review-v1.json')
a = {r['ordinal']: r for r in ar['rows']}
g = {r['ordinal']: r for r in read(D+'review-geometry-root/per-test-review-v1.json')['records']}
if set(a) & set(g) or set(a) | set(g) != set(range(1,72)):
    raise ValueError('Fresh review does not cover exactly71 clauses')
if ar['unresolved_fatal_defects_in_current_scoped_results']:
    raise ValueError('Unresolved mathematical review defect')
for path in ['review-analytic-integral/seal-v1.json','review-geometry-root/seal-v1.json',
             'review-geometry-root/identity-addendum-v1.json']:
    pin(D+path)
services = {2:['theory392-four-colour-conduche-section'],
            67:['theory392-four-colour-conduche-section'],
            60:['t392-periodic-cube-scale-gluing'],
            63:['t392-retained-cylinder-jones-tower'],
            62:['t392-quadratic-canonical-pb-checker'],
            70:['t392-quadratic-canonical-pb-checker']}
proofs = {'analytic':'primary-proofs-v1.md','integral-history':'integral-derivations-v1.md',
          'geometry':'geometry-derivations-v1.md','root':'root-derivations-v1.md'}
rows = []
for candidate in cat:
    r = copy.deepcopy(candidate)
    n = r['ordinal']
    lane = r['lane']
    review = a[n] if n in a else g[n]
    rp = D+('review-analytic-integral/advisory-review-v1.json' if n in a else
            'review-geometry-root/per-test-review-v1.json')
    if review.get('blocking_fault', False) or not review['verdict'].startswith('accept'):
        raise ValueError((n, review['verdict']))
    r.update(schema='ReviewedTypedMathematics-v1', record_kind='scoped-result', campaign='Theory392',
             integration_lane=lane, root_adjudicated=True, adjudicated_by='root',
             root_adjudication_required=False, independent_review_required=False,
             authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',
             semantic_executable=False, native_composable=False, native_ports=0,
             native_input_inferred=False, full_parent_closed=False, automatic_promotions=0,
             status='admitted-scoped-with-receiver-guards', original_completion_tests_pending=True,
             callable_services=services.get(n, []), reviewed_verdict=review['qualification'],
             independent_review_depth=review['review_depth'],
             no_global_formal_proof_inferred=True)
    r['guards'] = list(dict.fromkeys(flat(r.get('guards', []))+[review['qualification'],r['remaining_operand']]))
    if n == 4:
        r['statement'] += (' Separately, the literal source20 incoming-d2 target uses a cokernel: '
                           'the declared filtered differential2 has stable target Z/2 and incoming kernel0. '
                           'This is a typed proof-step defect, not a refutation of the source theorem.')
        r['remaining_operand'] += (' Reconstruct the original SL2 filtered complex and its natural E2 '
                                   'comparison square before applying the corrected cokernel argument.')
        r['separate_source_receiver'] = 'C3=Z in filtration3, C2=Z in filtration1, d3=2; homological variance.'
    if n == 23:
        r['authority_class'] = 'reviewed-exact-abstract-lattice-certificate-with-geometric-membership-candidate'
        r['geometric_membership_proved'] = False
    if n == 27:
        r['statement'] = ('On the specialized companion with distinct row h, fixed phase p and scalar j, '
                          'the nonzero alternating scalar differential3shift_j commutes with the row inverse '
                          'and yields a contracted finite-width completed cone. The separate Q3 diagonal '
                          'differential contracts on its graph domain; dropping that domain fails on x_j=3^j.')
        r['guards'].append('Parity p is fixed and is not the scalar coordinate shifted by the differential.')
    if n == 71:
        r['actual_receiver'] = ('Both the finite binary-prefix pair algebra and the separately constructed '
                                '307-prefix endpoint algebra of the actual two-colour Conduche phase graph.')
        r['guards'] = [q for q in r['guards'] if q !=
                       'Actual Conduche endpoints, colour degrees and Perron state require separate construction.']
        r['guards'].append('Actual endpoints, colour grades and PF state are now supplied; compatible graph-limit inclusions and original recorder/cup adapters remain missing.')
    extras = [pin(D+lane+'/'+proofs[lane]), pin(rp), pin(H+'mathematical-adjudication-v1.md')]
    if n == 27: extras += [pin(H+'roos-coordinate-qualification-v1.md')]
    if n == 71: extras += [pin(H+'phase-gauge-crossline-addendum-v1.json'),
                            pin(H+'phase-gauge-crossline-v1.md'),
                            pin(D+'review-geometry-root/identity-addendum-v1.json')]
    evidence = r.get('evidence', [])
    evidence = evidence if isinstance(evidence,list) else [evidence]
    r['evidence'] = []
    for item in evidence+review.get('evidence',[])+extras:
        ref = pin(item['path'] if isinstance(item,dict) else item)
        if ref not in r['evidence']: r['evidence'].append(ref)
    r['written_proof'] = pin(D+lane+'/'+proofs[lane])
    r['original_candidate'] = r['full_original_record_refs'][0]
    rows.append(r)
if [r['ordinal'] for r in rows] != list(range(1,72)) or len({r['id'] for r in rows}) != 71:
    raise ValueError('Selected identity/order mismatch')
freeze(H+'selected-records-input-v1.json',
       dict(schema='Theory392RootSelectedRecords-v1', root_adjudicated=True, adjudicated_by='root',
            automatic_promotions=0, records=rows, catalogue=pin(D+'continuity-review/candidate-catalogue-v1.json'),
            fresh_reviews=[pin(D+'review-analytic-integral/seal-v1.json'),
                           pin(D+'review-geometry-root/advisory-packet-v1.json'),
                           pin(D+'review-geometry-root/seal-addendum-v1.json')]))
print('Root selected71 scoped records, no broad closure, four separate checked-service links.')

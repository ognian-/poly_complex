"""Normalize sealed advisory records for root review, without conferring authority."""
from pathlib import Path
from hashlib import sha256
import copy
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory382/'

def read(p):
    return json.loads((R / p).read_bytes())

def pin(p):
    p = str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())

def norm(x):
    if isinstance(x, dict):
        if {'path', 'bytes', 'sha256'} <= x.keys():
            q = pin(x['path'])
            assert q['bytes'] == x['bytes'] and q['sha256'] == x['sha256'], x['path']
            return dict(x, **q)
        return {k: norm(v) for k, v in x.items()}
    if isinstance(x, list):
        return [norm(v) for v in x]
    return x

geometry_facets = {
    't382-CM11-square-integral-H4-divisor-products': [
        '369-frontier-CM11-good-prime-saturated-stabilizer',
        't370-CM11-all-power-Hodge-divisor-generation',
        't367-Hermitian-full-numerical-saturation'],
    't382-CM11-strict-Frobenius-stable-etale-quotient': [
        '369-frontier-CM11-physical-marking-and-target-bridge',
        't370-CM11-physical-integral-marking-and-four-kernel-support'],
    't382-CM15-CM19-product-dominated-surface-obstruction': [
        '370-geometry-CM15-nonproduct-surface-rational-maps',
        't372-frontier-CM15-product-dominated-surface-separator',
        't376-CM19-one-nontautological-proper-seed-question',
        't375-CM19-proper-elliptic-cross-cycle-producer-question'],
    't382-six-line-K3-semistable-integral-specialization': [
        't366-genus2-universal-boundary-monodromy',
        't364-joint-snc-all-conic-affine-lifts',
        't365-full-deck-same-affine-SNC-question'],
    't382-original-diagonal-circle-regular-Maslov-zero-disks': [
        't367-native-moment-receiver-composition',
        't365-closed-periodic-moment-Floer-question',
        't366-moment-relative-Maslov-common-potential',
        'actual-contact-algebraic-compact-moment-carrier'],
    't382-unlabelled-genus2-two-torsion-cycle-boundaries': [
        't366-genus2-universal-boundary-monodromy',
        't367-genus2-three-CH2-closure-maps',
        't374-genus2-actual-node-rigidified-sheaf-family-remaining-operand'],
    't382-logCY-surface-to-supported-open-dominance-obstruction': [
        '369-geometry-log-CY-Fano-negative-section-obstruction',
        't368-later-actual-ruled-surface-nonlinear-third-jet-quotient'],
    't382-cubic329-actual-tangent-scroll-residual-surface': [
        't365-standing-target-literal-operand-question',
        't366-literal329-vertical-plane-incidence',
        't367-cubic4-all-cycle-RR-parity'],
}

records = []
for lane, key, filename in [('geometry', 'scoped', 'candidate-records-v1.json'),
                            ('integral-history', None, 'candidate-records-v1.json'),
                            ('analytic', None, 'candidate-records-v1.json'),
                            ('root', 'records', 'candidate-records-v1.json'),
                            ('root', 'records', 'supplemental-candidate-records-v1.json')]:
    p = D + lane + '/' + filename
    doc = read(p)
    for old in doc[key] if key else doc:
        r = norm(copy.deepcopy(old))
        r['id'] = r.get('id', r.get('record_id'))
        r['parents'] = r.get('parents', r.get('parent_ids'))
        r['watched_facets'] = geometry_facets.get(
            r['id'], r.get('watched_facets', r.get('facet_ids', [])))
        r['integration_lane'] = lane
        if isinstance(r.get('proof'), dict):
            r['evidence'].append(r['proof'])
        r['evidence'].append(pin(p))
        if isinstance(r['remaining_operand'], list):
            r['remaining_operand'] = ' '.join(r['remaining_operand'])
        r.update(schema='ReviewedTypedMathematics-v1', campaign='Theory382',
                 record_kind='scoped-result', authority_class='root-review-pending',
                 status='candidate-awaiting-root-admission', root_adjudicated=False,
                 root_adjudication_required=True, semantic_executable=False,
                 native_ports=0, native_input_inferred=False,
                 receiver_scope_binding=False, full_parent_closed=False,
                 original_completion_tests_pending=True, automatic_promotions=0)
        r['guards'].append('Only the stated receiver-local clause may be completed; '
                           'all broader original completion tests and historical guards remain operative.')
        records.append(r)

assert len(records) == len({r['id'] for r in records}) == 27
inventory = read(D + 'continuity-prep/generated/operative-inventory-v1.json')['incidences']
pairs = {(r['commitment_id'], r['facet_id']) for r in inventory
         if r['operative_assignment_required']}
for r in records:
    assert any(c in r['parents'] and f in r['watched_facets'] for c, f in pairs), r['id']

p = R / D / 'root/selected-records-draft-v1.json'
p.write_text(json.dumps(dict(records=records, root_adjudicated=False,
                             automatic_promotions=0), sort_keys=True,
                        ensure_ascii=False, indent=2) + '\n')
print(json.dumps(dict(status='ROOT-SELECTION-DRAFT', records=len(records))))

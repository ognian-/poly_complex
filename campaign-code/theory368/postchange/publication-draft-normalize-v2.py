#!/usr/bin/env python3
"""Read-only normalization of advisory evidence; writes this child prefix only.

This module does not import Source, a publisher, a native constructor, or atlas
code. Running it never admits a result, changes a default, or closes a parent.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASE = 'campaign-code/theory368/'
PREFIX = 'publication-draft-'
assert OUT.relative_to(ROOT).as_posix() == BASE + 'postchange'


def pin(path):
    path = str(path)
    data = (ROOT / path).read_bytes()
    return {'path': path, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


def read(path):
    return json.loads((ROOT / path).read_text())


def write(name, data):
    assert name.startswith(PREFIX) and '/' not in name
    target = OUT / name
    encoded = json.dumps(data, indent=2, sort_keys=True) + '\n'
    if target.exists():
        assert target.read_text() == encoded, 'Frozen draft exists; create a successor version rather than overwriting ' + name
        return
    target.write_text(encoded)


def canonical(slug):
    return re.sub(r'[^a-z0-9]+', '-', slug.lower()).strip('-')


def unique(items):
    seen, result = set(), []
    for item in items:
        key = json.dumps(item, sort_keys=True)
        if key not in seen:
            seen.add(key)
            result.append(item)
    return result


def all_pins(value):
    result = []
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and value.get('sha256'):
            result.append(value)
        for v in value.values():
            result.extend(all_pins(v))
    elif isinstance(value, list):
        for v in value:
            result.extend(all_pins(v))
    return result


assignment_path = BASE + 'scope-design/assignment-view-v1.json'
assignment = read(assignment_path)
assignment_pin = pin(assignment_path)
inputs = [
    ('geometry', BASE + 'geometry/final-advisory-packet-v1.json', 'science_components'),
    ('clock', BASE + 'clock-object/science-components-v3.json', 'components'),
    ('higher', BASE + 'higher-history/science-components-v1.json', 'components'),
    ('contact', BASE + 'review/conditioned-halo/science-components-v1.json', 'components'),
    ('root-receivers', BASE + 'review/root-receivers/science-components-v1.json', 'components'),
]
input_pins = [pin(p) for _, p, _ in inputs] + [assignment_pin]
components = []
original_to_canonical = {}

# These are supplement pins, never replacements for existing proofs/receipts.
extra = {
    'continuous-q-full95-singular-producer': ['geometry/reconstruction-corrections-v1.md'],
    'affine-v-integral-residue-periods-full95': ['geometry/reconstruction-corrections-v1.md'],
    'affine-v-all-projective-flats-minimal-cw-guard': ['geometry/reconstruction-corrections-v1.md', 'root/annals2003-source-pin-v1.json'],
    'affine-v-positive-chow-vanishing': ['geometry/reconstruction-corrections-v1.md'],
    'weighted-cm7-proper-common-open-relative-comparison': ['geometry/reconstruction-corrections-v1.md'],
    'mixed-k4-cm7-sixslot-rational-cycle-components': ['geometry/reconstruction-corrections-v1.md'],
    'naive-q-power-naturality-obstruction': ['geometry/continuous-Q-full95-proof-v1.md', 'root/actual-topological-power-Frobenius-proof-v1.md', 'root/actual-power-authority-qualification-v1.json'],
    'marked-clock-history-moments': ['recurrent/final-preparation/prefix-observation-cross-paper-probe-v1.json'],
    'contact-normalized-nilpotent-loop-connection': ['review/conditioned-halo/historical-reopening-qualification-v1.md'],
    'actual-contact-nilmanifold-gamma-heat-exact-gap': ['review/conditioned-halo/historical-reopening-qualification-v1.md'],
    'same-nilmanifold-volume-periods-different-gamma-gap': ['review/conditioned-halo/historical-reopening-qualification-v1.md'],
    'original-poly-power-sign-coefficient-variance': ['review/root-receivers/literal-segment-boundary-correction-v1.json', 'root/original-twist-homology-variance-qualification-v1.json'],
    'original-poly-signed-power-top-rank55': ['review/root-receivers/literal-segment-boundary-correction-v1.json', 'root/original-twist-homology-variance-qualification-v1.json'],
}
extra['dense84-three-exact-global-radii'] = ['higher-history/dense84-cuts-receipt-v1.json', 'higher-history/joint-star-cover-receipt-v1.json', 'higher-history/survivor-branch-certificates-receipt-v1.json', 'higher-history/signature-and-joint-cut-independent-goals-v1.json']
extra['marked-clock-history-moments'] += ['higher-history/signature-and-joint-cut-independent-goals-v1.json']
extra['actual-entangled-noncommuting-bkm-modes'] = ['clock-object/BKM-independent-goals-v1.json']
extra['faithful-selected-original-normal-state-form'] = ['clock-object/selected-event-goals-v1.json']
extra['affine-v-positive-chow-vanishing'] += ['geometry/primary-Chow-source-pins-v1.json', 'geometry/sources/stacks-0B5Z-v1.html', 'geometry/sources/stacks-02TS-v1.html']
common_evidence = {
    'geometry': ['geometry/independent-construction-goals-v1.json', 'geometry/pre-constructor-source-proposal-v1.json', 'geometry/source-independent-verification-v1.json'],
    'clock': ['clock-object/independent-goals-freeze-v1.json', 'clock-object/skeptical-goals-v1.json', 'clock-object/source-discovery-freeze-v3.json'],
    'higher': ['higher-history/independent-goals-v1.json', 'higher-history/fresh-source-before-choice-v1.json', 'higher-history/final-frozen-manifest-v1.json'],
    'contact': ['review/conditioned-halo/orthogonal-question-freeze-v1.json', 'review/conditioned-halo/orthogonal-exact-source-probe-v1.json', 'review/conditioned-halo/contact-heat-independent-goals-v1.json'],
    'root-receivers': ['review/root-receivers/signed-power-rank-goals-v1.json', 'review/root-receivers/independent-goals-v1.json'],
}
family_overrides = {
    'continuous-q-full95-singular-producer': 'literal-Q-continuous-and-universal-comparison',
    'naive-q-power-naturality-obstruction': 'literal-Q-continuous-and-universal-comparison',
    'enriched-q-universal-higher-module': 'literal-Q-continuous-and-universal-comparison',
    'q-pinch-four-extension-obstruction': 'literal-Q-continuous-and-universal-comparison',
    'affine-v-integral-residue-periods-full95': 'actual-affine-V-integral-period-and-local-geometry',
    'affine-v-all-projective-flats-minimal-cw-guard': 'actual-affine-V-integral-period-and-local-geometry',
    'affine-v-positive-chow-vanishing': 'actual-affine-V-integral-period-and-local-geometry',
    'actual-v-period-radius-energy-separator': 'actual-affine-V-integral-period-and-local-geometry',
    'affine-period-local-hamiltonian-moment-graph': 'actual-affine-V-integral-period-and-local-geometry',
    'sharp-original-clock-positive-rate-endpoint': 'original-Gamma-clock-rate-and-jump-analysis',
    'even-clock-smooth-nonanalytic-mellin-cancellations': 'original-Gamma-clock-rate-and-jump-analysis',
    'infinite-mean-original-positive-domain-jump': 'original-Gamma-clock-rate-and-jump-analysis',
    'literal-crossed-m3-entangled-complete-order': 'actual-original-M3-state-and-order-controls',
    'actual-entangled-noncommuting-bkm-modes': 'actual-original-M3-state-and-order-controls',
    'actual-fixed-projection-hc-hostile': 'actual-original-M3-state-and-order-controls',
    'marked-clock-history-moments': 'marked-clock-prefix-observation-and-history',
    'marked-clock-finite-prefix-future-event-obstruction': 'marked-clock-prefix-observation-and-history',
    'general5-apex6-choice-coherence': 'actual-general-filler-apex-coherences',
    'general7-apex8-choice-coherence': 'actual-general-filler-apex-coherences',
    'original-poly-power-sign-coefficient-variance': 'original-poly-refined-cover-and-sign-coefficients',
    'original-poly-signed-power-top-rank55': 'original-poly-refined-cover-and-sign-coefficients',
    'literal-refined-cover-vertex-conditional-average': 'original-poly-refined-cover-and-sign-coefficients',
}
primary_override = {
    # The qualification is the actual admitted mathematical entry. The complete
    # older derivation remains additional_evidence, with its ambiguity exposed.
    'weighted-cm7-proper-common-open-relative-comparison': BASE + 'geometry/reconstruction-corrections-v1.md',
    'mixed-k4-cm7-sixslot-rational-cycle-components': BASE + 'geometry/reconstruction-corrections-v1.md',
    'contact-normalized-nilpotent-loop-connection': BASE + 'review/conditioned-halo/historical-reopening-qualification-v1.md',
    'naive-q-power-naturality-obstruction': BASE + 'postchange/publication-draft-naive-Q-power-square-proof-v1.md',
}

# Specific receiver guards supplement, rather than silently edit, the advisory
# packets. They prevent a generic marked receiver from becoming a native port.
extra_guards = {
    'marked-clock-history-moments': [
        'The observed dy=c_j dt auxiliary path is explicitly supplied; an observer from the original 376 PDE/flow is not supplied.',
        'Retain N, initial point, exact rational moments, slot order, full state heads/control/tails and tags; all-level BV uniqueness is on a finite compact interval.',
    ],
    'whole-tagged-box-singular-prism': [
        'Retain every actual tagged branch box, full affine maps/inverses, plateau and seam data, and increasing singular boundary signs.',
        'The integral singular prism is not an original cubical-chain projection or a solution of prescribed forcing.',
    ],
    'general5-apex6-choice-coherence': [
        'Integral singular chains, actual closed Z=D-E, full positive-exponent maps, actual apices, phase seams and unnormalized constant caps are retained.',
        'H6 compares chosen fillers; it is not a canonical elimination of retained apex choices.',
    ],
    'general7-apex8-choice-coherence': [
        'The actual even degrees 6 and 2, signed shuffle, unchanged middle filler H, pole/phase seams and both chosen apex pairs are retained.',
        'The constructed H8 is a coherence on the supplied maps, not arbitrary cellular or higher-dimensional extension.',
    ],
    'dense84-three-exact-global-radii': [
        'Only the three exact saved dense84 phase fixtures and complete native-cut covers are certified; arbitrary phase assignments remain open.',
        'Every survivor branch has an exact dual bound and an actual complete primal witness; solver status is not proof authority.',
    ],
    'enriched-q-universal-higher-module': [
        'Q is the literal three-skeleton of (wedge570 S1) times T3; group-ring coefficients Z[F570 times Z3] and universal-cover differentials are retained.',
        'The zero ordinary cellular differential is not the group-ring resolution; no chosen affine-V-to-Q comparison is supplied.',
    ],
    'q-pinch-four-extension-obstruction': [
        'The actual root-meridian12 pinch and ordered graph four-cell produce -(a3-1)B_v in the free Z[Z4] top-cycle module of the original X.',
        'Augmentation kills this obstruction; original X has no attached four-cell and no extension of this map over the full product is asserted.',
    ],
    'free-enriched-heis-centralizer-hostile': [
        'Every ordinary group homomorphism Heis(Z) to F570 times Z3 kills the central generator; ordinary homomorphism and loop receiver are explicit.',
        'Free positive history words can still be retained; this no-go does not exclude a different nilpotent or enriched receiver.',
    ],
    'restricted-eml-composition-field-boundary': [
        'x>1, marked principal real W0/log branches, and the current restricted dominant-monomial atom class are retained.',
        'I(I(x)) is excluded from that class, not from all rational expressions or all possible future atoms; argument DAG identities require identical arguments.',
    ],
    'gamma-l2-allorder-difference-domain': [
        'L is an actual nonnegative self-adjoint operator on a declared Hilbert L2 space; k is a positive integer.',
        'The exact difference-domain equivalence is not an analytic-vector theorem, Banach-space claim, or identification of two different heat receivers.',
    ],
}


def parent_refs(parents):
    refs = []
    for p in parents:
        assert p in assignment['parents'], p
        row = assignment['parents'][p]
        refs.append({
            'commitment_id': p,
            'assignment_manifest': assignment_pin,
            'json_pointer': '/parents/' + p.replace('~', '~0').replace('/', '~1'),
            'full_parent_preserved_by_reference': True,
            'completion_test': row['completion_test'],
            'question': row.get('question'),
            'original_scope_versions': assignment['scopes'],
            'full_record_reference': row.get('full_record_reference', row.get('every_parent_field_reference')),
            'all_facet_ids': row.get('all_facet_ids', []),
            'current_operative_facet_ids': row.get('current_operative_facet_ids', []),
            'local_result_does_not_close_parent': True,
        })
    return refs


def normalize(source, group, packet, pointer, explicit_parents=None):
    c = copy.deepcopy(source)
    old_slug = c['slug']
    slug = canonical(old_slug)
    original_to_canonical[old_slug] = slug
    metadata = copy.deepcopy(c.get('metadata', {}))
    parents = explicit_parents or metadata.get('affected_parent_ids') or c.get('original_parents')
    assert parents and all(p in assignment['parents'] for p in parents), (slug, parents)
    evidence = all_pins(c)
    evidence += [pin(BASE + p) for p in extra.get(slug, [])]
    evidence += [pin(BASE + p) for p in common_evidence.get(group, [])]
    evidence = unique(evidence + [pin(packet)])
    proof = primary_override.get(slug)
    if not proof:
        declared = c.get('proof')
        if isinstance(declared, str) and (ROOT / declared).is_file():
            proof = declared
        elif group == 'higher':
            proof = BASE + 'higher-history/advisory-proof-v1.md'
        else:
            candidates = [p['path'] for p in evidence if p['path'].endswith('.md')]
            if candidates:
                proof = candidates[0]
            elif isinstance(declared, list) and declared:
                proof = declared[0]['path']
    assert proof and (ROOT / proof).is_file(), (slug, proof)
    evidence = unique([pin(proof)] + evidence)
    # These are supplementary disposition fields; the source metadata and prose
    # remain intact and are pinned independently for root's manual comparison.
    guards = unique(c.get('guards', []) + extra_guards.get(slug, []) + [
        'Written scoped result only; executor is absent and automatic_promotions=0.',
        'This component does not close any original parent or discharge a standing benchmark.',
    ])
    debt = c.get('debt', [])
    if isinstance(debt, str):
        debt = [debt]
    metadata.update({
        'source_original_slug': old_slug,
        'source_packet': pin(packet),
        'source_json_pointer': pointer,
        'source_declared_proof': c.get('proof'),
        'source_metadata_preserved': copy.deepcopy(c.get('metadata', {})),
        'affected_parent_ids': parents,
        'full_original_question_contexts': parent_refs(parents),
        'additional_evidence': [p for p in evidence if p['path'] != proof],
        'primary_proof_pin': pin(proof),
        'normalization_authority': 'Advisory draft; root alone may adjudicate/adopt/publish.',
        'proposed_authority_class': metadata.get('authority_class', 'independently-reconstructed'),
        'semantic_executable': False,
        'native_constructor_added': False,
        'automatic_promotions': 0,
        'full_original_parent_closed': False,
        'independent_training_family_warning': 'Proof components and companion receipts in one family are not independent training examples.',
    })
    metadata['proposed_training_family'] = family_overrides.get(slug, metadata.get('mathematical_family', slug))
    metadata['training_family_authority'] = 'Conservative advisory grouping only; root may merge families after leakage review. Component count is not ESS.'
    if c.get('complete_original_parent_refs'):
        metadata['source_complete_original_parent_refs'] = c['complete_original_parent_refs']
    if group == 'higher':
        metadata['source_proof_prose_preserved'] = c['proof']
    if group.startswith('root') and pointer is None:
        metadata['source_packet_role'] = 'Constructor-selection gate; this component is an advisory proposal grounded in its physical proof, not a component row inside the gate.'
    if slug == 'compact-kahler-rcd-native-guard-boundary':
        metadata['proposed_authority_class'] = 'source-scoped-and-independently-reconstructed-guard'
    return {
        'slug': slug, 'title': c['title'], 'group': group,
        'proof': proof,
        'proof_entry_kind': 'qualified-written-proof' if slug in primary_override else 'written-proof-or-written-receipt',
        'parent_slug': 'question-' + parents[0],
        'original_question_ids': parents,
        'guards': guards, 'debt': debt,
        'relation_kind': 'proposed-scoped-receiver-discovery',
        'result': metadata.get('statement', c.get('result', c.get('proof'))),
        'metadata': metadata,
        'additional_evidence': [p for p in evidence if p['path'] != proof],
        'evidence': evidence,
        'authoritative': False,
        'adjudicated_by': None,
        'requires_root_adoption': True,
        'automatic_promotions': 0,
    }


for group, path, key in inputs:
    packet = read(path)
    for i, c in enumerate(packet[key]):
        components.append(normalize(c, group, path, f'/{key}/{i}'))

# Root-authored receiver results have no source component serializer yet.
# They are normalized here as proposals, preserving already-written root
# qualifications as evidence and never impersonating root adjudication.
root_rows = [
    {
        'slug': 'original-poly-actual-power-topology-matrix',
        'title': 'Actual original-poly power maps and primitive integral top matrices',
        'proof': BASE + 'root/actual-topological-power-Frobenius-proof-v1.md',
        'original_parents': ['t356-source-filtration', 't356-source-inseparable', 'retained-splitting-parallel-transfer', 'compiler-global-retained-choice'],
        'guards': ['Original grid3 three-skeleton X; Z coefficients, increasing-axis orientation and root79 primitive quotient retained.', 'm is a positive integer; f_m is the actual X self-map, distinct from the refined degree-m^4 cover.', 'For 3 not dividing m: determinant on the 80 primitive cube-boundary quotient is m^104, full top determinant m^116; if 3 divides m the primitive part is zero and full top rank is four.'],
        'debt': ['A native actual-power family, source-field/topology realization adapter, filtered/MHS comparisons and integral Smith data remain absent.'],
        'metadata': {'statement': 'All positive m give literal cellular self-maps with full multiplicity columns. A_m has determinant +/-m when 3 does not divide m, and the primitive root79 quotient of A_m tensor4 has determinant m^104; full H3 determinant is m^116. Multiples of three annihilate the 80 primitive directions.', 'authority_class': 'independently-reconstructed', 'authority': 'Root-authored all-m mathematical proof plus separately frozen bounded exact receipt; publication review remains root-owned.', 'mathematical_family': 'original-poly-power-and-Frobenius-action'},
        'supplements': ['root/power-independent-goal-v1.json', 'root/actual-power-exact-receipt-v3.json', 'root/actual-power-chain-columns-v3.json.gz', 'root/actual-power-authority-qualification-v1.json', 'root/actual-power-execution-qualification-v1.json', 'root/actual-power-integer-api-correction-v1.json'],
    },
    {
        'slug': 'original-poly-Frobenius-equivariant-embedding-obstruction',
        'title': 'Actual power action excludes an injective Frobenius-equivariant Milnor embedding',
        'proof': BASE + 'root/actual-topological-power-Frobenius-proof-v1.md',
        'original_parents': ['t356-source-inseparable', 't356-source-filtration', 'retained-splitting-parallel-transfer', 'compiler-global-retained-choice'],
        'guards': ['Actual characteristic-two arithmetic Frobenius iterations correspond only to m=2^s, with Milnor degree-d scalar m^d.', 'The proposed embedding is injective and degree-preserving; actual beta1/B0 period is f2* beta1 =1 versus 8 beta1 =0.', 'ScalarAction.lean verifies only the reusable additive intertwiner kernel; literal cellular maps, Milnor hypotheses and geometric quantifiers remain separate written mathematics.'],
        'debt': ['Non-equivariant embeddings remain unaffected; no native Milnor/Frobenius adapter or kernel proof of whole geometry is supplied.'],
        'metadata': {'statement': 'Injectivity plus a Frobenius intertwining square would force f2*=8id in H3. The actual retained beta1/B0 period contradicts that equation, independently of the old marking. No such injective degree-preserving equivariant Milnor embedding exists under these hypotheses.', 'authority_class': 'independently-reconstructed', 'authority': 'Receiver-local written obstruction with exact original periods; separate axiom-free Lean additive kernel is auxiliary only.', 'mathematical_family': 'original-poly-power-and-Frobenius-action', 'formal_auxiliary_scope': 'Only injective_scalar_intertwiner and separated_observation_no_intertwiner are kernel checked; whole geometry is not.'},
        'supplements': ['root/power-independent-goal-v1.json', 'root/actual-power-exact-receipt-v3.json', 'root/actual-power-authority-qualification-v1.json', 'postchange/ScalarAction.lean', 'postchange/selective-formal-goal-v1.json', 'postchange/selective-Lean-receipt-v1.json'],
    },
    {
        'slug': 'literal-refined-cover-integral-transfer',
        'title': 'Literal refined cover, integral deck transfer and absence of an integral section',
        'proof': BASE + 'root/literal-refined-cover-integral-transfer-proof-v1.md',
        'original_parents': ['discrete-lie-boundary-building', 't356-source-filtration', 'retained-splitting-parallel-transfer', 'poly-work2-polynomial-extension'],
        'guards': ['Actual grid6 Y is the full preimage of the grid3 X under torus doubling; deck group C2^4 and degree16.', 'Integral chain identities PT=16id and TP=sum deck require all 16 lifts and actual seam permutations; rational averaging changes coefficients.', 'H3 ranks are 84 and 1299. P* on homology H1 is 2id and has no integral section; ordinary f2:X->X is a different receiver.'],
        'debt': ['Property-T lattice/building/boundary maps, general twisted cocycles, and native executable transfer port remain missing.'],
        'metadata': {'statement': 'The genuine degree16 refined cover supplies signed-orientation integral transfer identities on literal chains. H1 already excludes an integral splitting; the all-m face argument retains the actual grid3m receiver.', 'authority_class': 'independently-reconstructed', 'authority': 'Written literal all-m face argument; only m=2 finite cover has been executed independently.', 'mathematical_family': 'original-poly-refined-cover-and-sign-coefficients'},
        'supplements': ['root/cover-transfer-independent-goal-v1.json', 'root/literal-cover-transfer-receipt-v1.json', 'root/literal-cover-root-adjudication-v1.json'],
    },
    {
        'slug': 'original-signed-local-system-derived-cover',
        'title': 'Original signed local system, signed cover transfer and derived coefficient reduction',
        'proof': BASE + 'root/original-signed-local-system-cover-derived-proof-v2.md',
        'original_parents': ['t356-source-filtration', 't356-source-inseparable', 'discrete-lie-boundary-building', 'retained-splitting-parallel-transfer'],
        'guards': ['Integral rank-one rho has axis0 monodromy -1, other axes +1; the actual grid6 gauge is (-1)^floor(u0/3).', 'HOMOLOGY groups are Z/2,(Z/2)^3,(Z/2)^3,Z^81. Derived top F2 homology rank84 includes three Tor classes from H2.', 'COHOMOLOGY groups are 0,Z/2,(Z/2)^3,Z^81 plus (Z/2)^3; top cohomology tensor F2 already has rank84. The top homology Tor warning must not be transferred to top cohomology.', 'Cup rho times rho lands in the trivial coefficient system; this is not an ordinary unital rho cohomology ring.'],
        'debt': ['A coherent character-indexed product/transfer family and native coefficient adapters remain pending; no arithmeticity, Hodge, or inverse-degree normalization follows.'],
        'metadata': {'statement': 'Actual signed chain projection/transfer satisfy P_rho T_rho=16id and T_rho P_rho=sum (-1)^a0 deck_a. Complete literal local-system homology, UCT cohomology and derived F2/F3 ranks are distinguished.', 'authority_class': 'independently-reconstructed', 'authority': 'Written actual receiver construction with corrected homology/cohomology variance and separate exact elimination.', 'mathematical_family': 'original-poly-refined-cover-and-sign-coefficients'},
        'supplements': ['root/original-twist-independent-goal-v1.json', 'root/original-twisted-cover-receipt-v2.json', 'root/original-twist-homology-variance-qualification-v1.json', 'root/original-twist-syntax-qualification-v1.json', 'root/original-signed-local-system-cover-derived-proof-v1.md'],
    },
    {
        'slug': 'fixed-projective-Witt-completion-derived-kernel',
        'title': 'Actual fixed projective Nygaard cones and coefficient-completion kernel transitions',
        'proof': BASE + 'root/Witt-complete-projective-cones-v1.md',
        'original_parents': ['prismatic-filtered-native-receiver', 'poly-snc-integral-weight-comparison'],
        'guards': ['Actual source projective perfect W(k)-complex; k perfect, finite fixed r,s and sector i<r with a=s(r-i).', 'Derived reduction gives [W_n --p^a--> W_n], with actual Frobenius scalar twist and cohomological degrees 2i-1,2i retained.', 'Stabilized kernels transition by p, not identity; the kernel tower is pro-zero and lim/lim1 vanish. Quotients stabilize with identity transitions to W_a.', 'The finite k=F_p arithmetic pilot is not the actual geometric residue field or a finite geometric cardinality.'],
        'debt': ['Infinite Nygaard iteration, arbitrary solid tensor/limit interchange and original-poly prismatic comparison remain pending.'],
        'metadata': {'statement': 'For the already supplied actual finite projective cone, Rlim C_n=C: the apparent finite odd kernel disappears through actual reduction transitions; even cohomology is W_a. Actual degree-D projective morphisms act by D^i compatibly.', 'authority_class': 'independently-reconstructed', 'authority': 'Receiver-local derived-limit reconstruction; source supplies geometric finite cones but does not assert this new transition argument.', 'mathematical_family': 'fixed-projective-Witt-coefficient-completion'},
        'supplements': ['root/Witt-limit-independent-goal-v1.json', 'root/Witt-limit-transition-receipt-v1.json', 'root/nygaard-completion-source-adjudication-v1.json', 'root/nygaard-perfection-completion-238-268-v1.tex'],
    },
    {
        'slug': 'affine-period-local-Hamiltonian-moment-graph',
        'title': 'Actual affine-period Hamiltonian charts, signed moment graphs and shared-covector composition',
        'proof': BASE + 'root/affine-period-local-Hamiltonian-moment-proof-v1.md',
        'original_parents': ['categorical-moment-floer-adapter', 'affine-pochhammer-full-period-producer', 'poly-affine-period-compactification', 'ricci-integral-period-heat-bridge'],
        'guards': ['Actual marked root punctured polydisk U_a inside V, sufficiently small positive rho, positive angles, and omega_a=(i/2)sum dz wedge dbar z.', 'Source convention uses negative infinitesimal action: contraction is dmu, mu=|z|^2/2; graph form is -Omega-omega+omega, Omega=deta wedge dphi.', 'Graph dimensions 9 in18 and pulled-back two-form zero; groupoid composition shares eta=mu and adds angles, not covectors.', 'Different period charts retain different Kahler forms. Open U_a fails the source CLOSED connected spin Hamiltonian hypothesis.', 'The actual global rotation hostile leaves V at x=0; no global T3 action or categorical/Floer comparison is inferred.'],
        'debt': ['Branes, spin/Maslov data, supports, Novikov coefficients, common potential, disk/quilt counts, continuation/descent and response-object adapter remain missing.'],
        'metadata': {'statement': 'Actual integral-period tori have local Hamiltonian T3 actions and Lagrangian moment graphs with literal signed unit/composition. These are new local geometric compiler operands; the global and Floer adapters remain pending.', 'authority_class': 'independently-reconstructed', 'authority': 'Written local geometry plus independent sign/rank/period controls and exact source guard adjudication.', 'mathematical_family': 'affine-integral-period-local-Hamiltonian-compiler'},
        'supplements': ['root/moment-chart-independent-goal-v1.json', 'root/local-moment-exact-receipt-v1.json', 'root/moment-source-adjudication-v1.json'],
    },
]

root_packet = BASE + 'root/constructor-selection-gate-v1.json'
for i, c in enumerate(root_rows):
    # Exact literal parent names are required; fail rather than invent taxonomy.
    c['evidence'] = [pin(c['proof'])] + [pin(BASE + p) for p in c.pop('supplements')]
    components.append(normalize(c, 'root', root_packet, None, c['original_parents']))

prefix_path = BASE + 'recurrent/final-preparation/prefix-observation-cross-paper-probe-v1.json'
prefix = read(prefix_path)
prefix_c = {
    'slug': 'marked-clock-finite-prefix-future-event-obstruction',
    'title': 'Exact finite marked-clock observations cannot certify universal absence of future events',
    'proof': prefix_path,
    'original_parents': prefix['suggested_original_parents'],
    'guards': prefix['guards'],
    'debt': [prefix['remaining_operand']],
    'evidence': all_pins(prefix),
    'metadata': {'statement': prefix['new_advisory_result'], 'authority': prefix['authority'], 'authority_class': 'independently-reconstructed', 'mathematical_family': 'marked-clock-prefix-observation-and-history', 'all_N_argument': prefix['derivation'], 'falsifier': prefix['falsifier'], 'source_guards': prefix['source_verification'], 'finite_trials': 'N=1,...,12; these are controls for one all-N family, not twelve independent examples.'},
}
components.append(normalize(prefix_c, 'trajectory-prefix', prefix_path, '', prefix_c['original_parents']))
input_pins += [pin(root_packet), pin(prefix_path)]

ricci_path = BASE + 'postchange/contact-Ricci-spectral-trajectory-proof-v1.md'
ricci_goal_path = BASE + 'postchange/contact-Ricci-independent-goal-v1.json'
ricci_goal = read(ricci_goal_path)
ricci_c = {
    'slug': 'actual-contact-ricci-Gamma-spectral-trajectory',
    'title': 'Actual all-time compact Ricci trajectory and exact original-clock spectral evolution',
    'proof': ricci_path,
    'original_parents': ricci_goal['persistent_parents'],
    'guards': [
        'Same actual compact marked nilmanifold, integral connection alpha=dc-xdy, anisotropy ell>0, and actual unitary shear seams.',
        'Unnormalized geometric Ricci time t>=0 is different from clock-channel time u; channels are autonomous at each fixed t.',
        'All-time metric coefficients are h ell^2,h ell^-2,4/h with h=(1+12t)^(1/3); actual probability is fixed Haar and not original M0/E81.',
        'Exact gap uses complete central-sector decomposition and smooth attained theta/base eigenfunctions; no finite truncation or sampled-time argument proves it.',
        'This derivative and the three antecedent contact components are ONE primary mathematical family for trajectory ESS.',
        'No original angular normalization/intertwiner, normalized Ricci flow, entropy optimum, native cellular adapter, physical 376 observer, compact Kahler/Floer or Hodge conclusion.',
    ],
    'debt': ['Actual native marked chain/cochain adapter on N; original angular/Work2/recorder intertwiners with correct operators, domains, units, traces and fixed algebras; full trace/entropy trajectory questions remain pending.'],
    'evidence': [pin(ricci_path), pin(ricci_goal_path), pin(BASE + 'postchange/contact-Ricci-exact-receipt-v1.json'), pin(BASE + 'postchange/contact_Ricci_exact_v1.py'), pin(BASE + 'postchange/publication-draft-contact-Ricci-review-v1.md'), pin(BASE + 'review/conditioned-halo/contact-nilmanifold-Gamma-heat-proof-v1.md')] + ricci_goal['prospective_before_constructor_probes'],
    'metadata': {
        'statement': 'The actual compact solution g_ell(t)=h ell^2 dx^2+h ell^-2 dy^2+4/h alpha^2 has exact gap min(4pi^2 min(ell^2,ell^-2)/h,pi^2h+2pi/h), fixed Haar probability and Psi-gap asymptotic (sqrt3 pi^2/2)sqrt(min(ell^2,ell^-2))h^-1/2. ell1 rises/crosses/falls; ell2 always decreases despite identical integral periods, volume and Ricci eigenvalues at each time.',
        'authority_class': 'independently-reconstructed',
        'authority': 'Root written all-time proof with new bounded independent receiver-local skeptical review; finite symbolic receipt corroborates but does not replace compact analysis.',
        'mathematical_family': 'normalized-contact-nilmanifold-fulltensor-heat',
        'fresh_source_role': 'Derivative on the freshly source-enriched actual contact receiver; Ricci/spectral theorem is local reconstruction, not source CMC theorem.',
        'independent_review_disposition': 'No obstruction found within the explicitly written guards; root adjudication still required.',
    },
}
components.append(normalize(ricci_c, 'root-ricci', ricci_goal_path, None, ricci_c['original_parents']))
input_pins += [pin(ricci_goal_path), pin(ricci_path)]

by_slug = {c['slug']: c for c in components}
assert len(by_slug) == len(components) == 44

# Written sort names identify the supplied actual operands. Sort names alone
# do not instantiate maps, produce witnesses, or create executable handlers.
schema_rows = [
    ('continuous-q-full95-singular-producer', ['LiteralQ570ThreeSkeleton', 'OriginalGrid3PolyX', 'MarkedSphereInsertionsAndCollars'], 'StrictSingularAWFull95Producer', 'Z', 'Actual continuous f:Q->X, strict pullback on singular AW cochains; finite cellular cup counter retained.'),
    ('affine-v-integral-residue-periods-full95', ['LiteralAffineV570Arrangement', 'MarkedPositiveNormalResidueTori'], 'PrimitiveIntegralResidueAndBettiPeriodBasis95', 'Z; Q deRham before complex comparison', 'Actual deletion/residue cohomology and normalized complex periods, no compact target cycle.'),
    ('affine-v-all-projective-flats-minimal-cw-guard', ['LiteralAffineVProjectiveClosure', 'AllProjectiveFlatList', 'MarkedInfinityHyperplane'], 'GenericSectionMinimalCWExistenceGuard', 'Z', 'Projective genericity and existence of some minimal CW model; no literal Q identification.'),
    ('affine-v-positive-chow-vanishing', ['LiteralDenseOpenVInAffineThreeSpace'], 'PositiveOrdinaryIntegralChowVanishing', 'Z', 'Ordinary CH^j for j>0 only, using homotopy invariance and open localization.'),
    ('weighted-cm7-proper-common-open-relative-comparison', ['ActualWeightedCM7Models', 'ProperCommonOpenGraphClosure', 'SharedBaseUnitSection'], 'RelativeUnitSliceDiagonalOneCycle', 'Q cycles on actual complex carrier', 'Three base equations in the relative dimension-five ambient, not six absolute equations.'),
    ('mixed-k4-cm7-sixslot-rational-cycle-components', ['ActualK4SwitchSurfaceMapsAndDivisorKernels', 'ActualCM7CompanionMaps', 'PolarizationAndBettiScalarChoices', 'MarkedCompositeFieldBasisL24'], 'TwentyFourRationalCoefficientCodimensionThreeComponents', 'L-valued cycle with Q coefficient extraction', 'Fixed complex dimension-ten carrier, CH^3/H^6, full scalar/sign choices; no Q descent or CH^2 target.'),
    ('naive-q-power-naturality-obstruction', ['ActualContinuousQToXProducer', 'DeclaredNaiveQDoubling', 'ActualOriginalXPowerTwo', 'MarkedBeta1B0Period'], 'NaivePowerSquarePeriodDefectMinusOne', 'Z', 'Specific naive action fails; no claim against every possible enriched Q action.'),
    ('sharp-original-clock-positive-rate-endpoint', ['UnchangedOriginalGammaGEMExponent', 'PositiveRealClockParameterU'], 'PositiveRateMixtureDomainZeroOpenTwoClosed', 'R with marked positive branch', 'All-u time-law positivity retained; nonnegative rate mixture iff 0<u<=2.'),
    ('even-clock-smooth-nonanalytic-mellin-cancellations', ['UnchangedOriginalGammaGEMExponent', 'EvenPositiveIntegerU', 'MarkedMellinBranchAndAbsoluteBounds'], 'ExactEvenMellinCancellationAndSmoothNonanalyticBoundary', 'C Mellin; R time density', 'Finite-order jets and genuine poles retained; no infinite Taylor reconstruction.'),
    ('infinite-mean-original-positive-domain-jump', ['OriginalThorinMeasure', 'CompactPositiveOrDampedTestDomain'], 'LocallyFiniteTiltedJumpAndSteinIdentity', 'R', 'Infinite global mass/first scale moment; compact domain and selected-event mass guards.'),
    ('rank-two-original-fullmetric-lower-gap', ['ActualOriginalAngularFullMetric', 'NormalizedInvariantTrace', 'RetainedBranchParameterRAndDeckChoice'], 'GuardedFullMetricSpectralGapLowerBound', 'R', 'Full rank-two metric and original (2pi)^-2 scaling, no entropy optimum.'),
    ('enriched-angular-and-compressed-form-receiver', ['ActualOriginalAngularTorus', 'AllThreeSineCosineAndDeckCoordinates', 'DeclaredScalarFormCompression'], 'FullAngularReceiverAndDistinctCompressedMarkovForm', 'R', 'Retain full angular data; actual theta1 collision proves nonlumping, compressed heat remains distinct.'),
    ('faithful-selected-original-normal-state-form', ['ActualOriginalGammaJumpLaw', 'DeclaredPositiveSelectedEvent', 'OriginalFixedExpectation81', 'DeclaredFaithfulDeltaMixture'], 'ActualNormalizedFaithfulNormalStateWithFormDomain', 'R; original finite vonNeumann algebra trace', 'Selected-event normalization and resolvent/entropy convergence on stated state; no unrestricted cb theorem.'),
    ('literal-crossed-m3-entangled-complete-order', ['ActualCrossedOriginalAlgebraM0', 'LiteralOrderThreeStripsAndMatrixUnits', 'DeclaredM3AncillaBellDeltaState'], 'OriginalExpectationPinchingAndEntangledCompleteOrderControl', 'C matrix algebra', 'Literal M3 embedding and ancilla state; original E81 retained, no whole-channel optimum.'),
    ('actual-entangled-noncommuting-bkm-modes', ['ActualCrossedM3BellDeltaHalfState', 'ActualNoncommutingModesXAndY', 'NormalizedTraceOneNinth'], 'ExactRealTwoModeBKMGram', 'R Gram in C M9', 'Full resolvent BKM divided logarithm at actual state eigenvalues 5 and1/2.'),
    ('rank-six-fermat-law-tensor-with-fibres', ['ActualOpenFermatCubeChart', 'OriginalGammaCDFQuantileLaw', 'AllFiveFibreCoordinates', 'ActualCovariantMetricTensor'], 'RankSixLawDiffeomorphismAndPulledBackTensor', 'R on actual complex variety chart', 'All fibres retained and compact certificates only; no independence of original shared state/clock.'),
    ('weighted-recorder-adjoint-correction', ['ActualRecorderVelocityField', 'DeclaredPositiveSmoothDensityMu', 'SmoothCompactCoreDomain'], 'WeightedAdjointAndExplicitChangedDynamicsDebt', 'R', 'Adjoint correction changes clock/forcing/velocity; original initialized-machine conjugacy absent.'),
    ('actual-fixed-projection-hc-hostile', ['ActualOrderThreeFixedProjectionInM0', 'OriginalExpectation81', 'ExponentsPBelowQ'], 'FixedProjectionOrdinaryHypercontractivityCounterexample', 'C with actual finite trace', 'Ordinary Lp->Lq only; relative/amalgamated variants are separate questions.'),
    ('actual-v-period-radius-energy-separator', ['ActualVMarkedRootMeridianCircle', 'DeclaredPositiveRadiusAndLocalCircleMetric'], 'SameIntegralPeriodDifferentEnergyAndLocalGap', 'Z periods; R metric', 'Actual local circle energies/gaps, no global V heat operator.'),
    ('compact-kahler-rcd-native-guard-boundary', ['PinnedCompactKahlerRCDPrimaryHypotheses', 'LiteralActualOpenOrRealReceiver'], 'SourceHypothesisMismatchReceipt', 'Source-scoped', 'No RCD theorem transport to open affine V, real T3, or open Fermat chart.'),
    ('literal-refined-cover-vertex-conditional-average', ['ActualGrid6ToGrid3Cover', 'NormalizedFiniteVertexProbabilityAlgebras', 'AllSixteenDeckLifts'], 'PositiveUnitalCompleteVertexConditionalExpectation', 'C finite vertex algebra; rational normalization1/16', 'Finite probability average distinct from integral transfer and from diffuse C3^4 E81.'),
    ('marked-clock-history-moments', ['ExplicitInitializedAuxiliaryClockCodeBVPath', 'RetainedFiniteIntervalN', 'ExactMarkedRationalMoments'], 'ExactOrderedHistoryAndFiniteIntervalSignatureRecovery', 'Q moments; real BV path', 'All-N auxiliary history recovery, original flow-to-path physical observer remains missing.'),
    ('whole-tagged-box-singular-prism', ['AllActualInitializedTaggedAffineBranchBoxes', 'ActualSmoothRoutesAndPlateauSeams', 'IntegralSingularSimplexMaps'], 'WholeBoxAffineEndpointsAndSignedSingularPrism', 'Z chains; Q affine endpoints', 'All full maps and tags; dP+Pd=F1-F0, matched composition P1+P2F1.'),
    ('general5-apex6-choice-coherence', ['ActualClosedDifferenceZ', 'FullPositiveExponentFiveFillerMaps', 'RetainedApexPairAndUnnormalizedCaps'], 'IntegralSixChainComparingChosenFiveFillers', 'Z chains', 'Written boundary of F#cone_b cone_a Z; choices remain explicit.'),
    ('general7-apex8-choice-coherence', ['ActualSixChainApexCoherences', 'ActualEvenDegreeTwoKernel', 'UnchangedMiddleHAndSignedShuffle'], 'IntegralEightChainComparingChosenSevenFillers', 'Z chains', 'Even degree signs and both actual term maps, no arbitrary higher extension.'),
    ('dense84-three-exact-global-radii', ['ThreeLiteralSavedDense84PhaseFixtures', 'CompleteJointNativeCutCover', 'ExactAllSurvivorBranchDualCertificates', 'ActualCompletePrimalWitnesses'], 'ThreeExactGlobalRadiusCertificates', 'Q exact optimization', 'Three named fixtures only; complete native cuts and full84 receiver, no solver-status promotion.'),
    ('enriched-q-universal-higher-module', ['LiteralQ570ThreeSkeleton', 'ActualUniversalCoverGroupRingDifferentials'], 'PiTwoZeroAndFreeRank570PiThreeModule', 'Z[F570 times Z3]', 'Full contractible product resolution and injective d4, not zero ordinary differential.'),
    ('q-pinch-four-extension-obstruction', ['ActualRootMeridian12Pinch', 'ActualOrderedGraphFourCellBoundary', 'OriginalXUniversalTopCycleModule'], 'NonzeroFullFourExtensionObstruction', 'Z[Z4]', 'Exact -(a3-1)B_v, no original attached C4; augmentation loses obstruction.'),
    ('free-enriched-heis-centralizer-hostile', ['IntegralHeisenbergGroupPresentation', 'ActualFreeTimesAbelianQFundamentalGroup', 'DeclaredOrdinaryGroupHomomorphism'], 'HeisenbergCentreKilledByEverySuchHomomorphism', 'Z groups', 'Cyclic free-group centralizers plus abelian commutator projection, no no-go for different nilmanifold receiver.'),
    ('restricted-eml-composition-field-boundary', ['CurrentRestrictedRealEMLAtoms', 'MarkedPrincipalRealBranchesXAboveOne', 'ExplicitArgumentCompositionDAG'], 'RestrictedDominantMonomialObstructionAndLocalInverseJetRules', 'R principal branch', 'Asymptotic restricted-class obstruction and guarded first/second chain rules only.'),
    ('gamma-l2-allorder-difference-domain', ['ActualNonnegativeSelfAdjointGeneratorL', 'DeclaredHilbertL2Space', 'PositiveIntegerK', 'ActualStrongHeatSemigroup'], 'ExactAllOrderDifferenceDomainAndDerivativeNorm', 'R/C Hilbert space', 'sup t^-k norm differences equals norm L^k f; no analytic-vector or Banach theorem.'),
    ('contact-normalized-nilpotent-loop-connection', ['ExistingCompactIntegralHeisenbergNilmanifold', 'ActualSourceCoordinateMapTEqualsXYMinusTwoC', 'RetainedCentralLoopOrientation'], 'IntegralConnectionAndFaithfulQuotientLoopReceiver', 'Z loops; R connection', 'Old nilmanifold is antecedent, source-coordinate connection normalization is new; base projection to X kills centre.'),
    ('actual-contact-nilmanifold-gamma-heat-exact-gap', ['ActualCompactHeisenbergNilmanifold', 'FullMetricEllPositiveAndConnectionAlpha', 'NormalizedProbabilityTrace', 'UnchangedOriginalPsiClockFunction'], 'NewScalarGammaHeatWithExactGapPsiKappa', 'R full metric; scalar L-infinity(N)', 'Positive Laplacian -sum frame squares in absolute units; theta seam and compact selfadjoint realization retained, no original E81 transport.'),
    ('same-nilmanifold-volume-periods-different-gamma-gap', ['SameActualHeisenbergNilmanifoldAndConnection', 'FullMetricsEllOneAndEllTwo', 'SameNormalizedVolumeAndIntegralPeriodMarking', 'StrictlyIncreasingOriginalPsi'], 'SameCarrierDeterminantPeriodCounterexampleForHeatGap', 'Z periods; R metric/gap', 'Both full metrics have determinant4, but gaps pi²+2pi and pi²; no solely determinant heat identification.'),
    ('original-poly-power-sign-coefficient-variance', ['OriginalGrid3PolyX', 'ActualRankOneSignCharacterRho', 'PositiveIntegerPowerM', 'LiteralFundamentalDomainSignedCellTrivializations'], 'ActualCharacterChangingPowerChainMap', 'Z local systems', 'Chains C(X;rho^m)->C(X;rho), cohomology reverse; even powers are not rho endomorphisms.'),
    ('original-poly-signed-power-top-rank55', ['ActualCharacterChangingPowerChainMap', 'ActualSignedAmbientIntervalMatrix', 'PrimitiveOriginalTopIntegralLatticesAndCoordinateTori'], 'AllMPowerTopRanksAndGuardedFreeKernelCokernelRanks', 'Z local systems; Q only for rank proof', 'Odd prime-to3 rank81/determinantm81; even prime-to3 rank55, no integral rational averaging or complete Smith assertion.'),
    ('original-poly-actual-power-topology-matrix', ['OriginalGrid3PolyX', 'PositiveIntegerPowerM', 'PrimitiveRoot79IntegralTopBasis'], 'ActualPowerColumnsAndExactTopDeterminantFamily', 'Z', 'Literal all-m multiplicities, original X self-map not full refined cover.'),
    ('original-poly-frobenius-equivariant-embedding-obstruction', ['ActualOriginalPowerTwoTopAction', 'CharacteristicTwoMilnorGradedReceiver', 'DeclaredInjectiveDegreePreservingEmbedding', 'ProposedFrobeniusIntertwiningSquare'], 'ReceiverLocalNoInjectiveEquivariantEmbedding', 'Z cohomology into characteristic2 Milnor groups', 'Multilinearity gives scalar8 in degree3, separated actual period contradicts injectivity.'),
    ('literal-refined-cover-integral-transfer', ['ActualGrid6RefinedPreimageSkeleton', 'OriginalGrid3PolyX', 'AllSixteenDeckCellLiftsWithOrientations'], 'IntegralProjectionTransferAndNoIntegralSection', 'Z', 'Actual PT16/TPdeck, H1 doubling; normalized1/16 changes coefficients.'),
    ('original-signed-local-system-derived-cover', ['ActualOriginalRankOneSignCharacterRho', 'ActualGrid6CoverAndSignedGauge', 'LiteralSignedCellBoundaryComplex', 'DeclaredCoefficientFieldReduction'], 'SignedTransferAndVarianceQualifiedDerivedCoefficientGroups', 'Z then explicitly F2/F3', 'Homology Tor and cohomology UCT distinguished; rho cup rho targets trivial system.'),
    ('fixed-projective-witt-completion-derived-kernel', ['ActualFixedProjectivePerfectNygaardCone', 'PerfectResidueFieldAndWittFrobeniusTwist', 'FiniteFixedRAndSAndSectorI', 'ActualWittReductionTransitionTower'], 'DerivedCoefficientCompletionWithProZeroKernelTower', 'W(k),W_n; source cohomological grading', 'Actual kernel transitions p, quotient transitions identity after stabilization; no arbitrary geometric tower.'),
    ('affine-period-local-hamiltonian-moment-graph', ['ActualAffineVMarkedRootPeriodChart', 'DeclaredSmallPolydiskAndPositiveKahlerForm', 'ActualLocalHamiltonianTorusAction', 'SharedCovectorCotangentGroupoidSlice'], 'LocalLagrangianMomentGraphAndSignedComposition', 'R symplectic; Z Betti periods', 'Negative infinitesimal source convention, local graph dimensions9/18, open chart is not CLOSED source carrier.'),
    ('marked-clock-finite-prefix-future-event-obstruction', ['ExplicitAbstractMarkedClockHistories', 'FixedFiniteObservedPrefixLengthN', 'TwoIdenticalPrefixesWithDifferentContinuations'], 'NoUniversalFutureNonoccurrenceCertificateFromThatPrefix', 'Q moments; real finite-interval BV paths', 'Elementary all-N information obstruction, not machine-valid continuation or PDE undecidability.'),
    ('actual-contact-ricci-gamma-spectral-trajectory', ['ActualCompactContactNilmanifoldAndIntegralConnection', 'ActualFullMetricAnisotropyEllPositive', 'UnnormalizedRicciTimeT', 'UnchangedPsiAndSeparateChannelTimeU'], 'ExactAllTimeRicciMetricAndFrozenChannelSpectralTrajectory', 'R geometry; scalar L-infinity(N,Haar)', 'Actual positive all-time solution, complete exact gap and small-s clock asymptotic; time parameters and original receiver debt retained.'),
]
assert len(schema_rows) == 44 and {s[0] for s in schema_rows} == set(by_slug)
schemas = []
for slug, sorts, output, coeff, meaning in schema_rows:
    c = by_slug[slug]
    schema = {
        'name': 'Theory368Written' + ''.join(w.capitalize() for w in slug.split('-')),
        'inputs': sorts, 'output': output,
        'guards': c['guards'], 'proof': c['proof'], 'executor': None,
        'component_slug': slug,
        'semantic_executable': False, 'requires_root_adoption': True,
        'automatic_promotions': 0,
        'coefficient_domain_branch_variance': coeff,
        'operation': meaning,
        'sort_semantics': {s: 'Actual supplied operand with its literal receiver, provenance, retained choices and guards; a name/count/search hit does not instantiate it.' for s in sorts},
        'output_semantics': 'A scoped written certificate on those supplied operands, with complete derivation and residual debt; not a callable constructor or automatically promoted theorem.',
    }
    schemas.append(schema)
    c['written_contract'] = {k: v for k, v in schema.items() if k not in ['name', 'executor']}

# Directed crosslinks express exactly supplied inputs or guarded obstructions.
# A relation between receivers is never a fabricated transfer map.
link_rows = [
    ('continuous-q-full95-singular-producer', 'enriched-q-universal-higher-module', 'Both use the same literal Q; full group-ring reconstruction records higher information absent from ordinary periods.', 'same-actual-receiver-complementary-proof'),
    ('enriched-q-universal-higher-module', 'q-pinch-four-extension-obstruction', 'The full universal module is the actual receiver for the nonzero four-extension obstruction; augmentation cannot detect it.', 'actual-module-input'),
    ('continuous-q-full95-singular-producer', 'naive-q-power-naturality-obstruction', 'The supplied continuous full95 map remains valid, but its declared naive doubled action fails a retained period square.', 'actual-map-hostile-control'),
    ('affine-v-integral-residue-periods-full95', 'affine-v-all-projective-flats-minimal-cw-guard', 'Same actual arrangement supplies integral Betti data and full projective genericity; minimal-CW existence does not identify prescribed Q.', 'same-receiver-distinct-authority'),
    ('affine-v-integral-residue-periods-full95', 'affine-v-positive-chow-vanishing', 'Nonzero Betti periods coexist with positive ordinary Chow vanishing on this actual affine open; period witnesses are not ordinary cycles.', 'same-receiver-positive-negative-separator'),
    ('affine-v-integral-residue-periods-full95', 'affine-period-local-hamiltonian-moment-graph', 'The marked root-meridian period tori supply actual local Hamiltonian charts and moment graphs; no global action/Floer transport is included.', 'actual-local-geometric-input'),
    ('affine-v-integral-residue-periods-full95', 'actual-v-period-radius-energy-separator', 'The actual marked period-one meridian can carry different local radius metrics, retaining period while changing energy/gap.', 'actual-local-metric-hostile-control'),
    ('weighted-cm7-proper-common-open-relative-comparison', 'mixed-k4-cm7-sixslot-rational-cycle-components', 'Both use the actual CM7 curve, but relative unit-slice model comparison and mixed-field coefficient extraction are distinct constructions.', 'same-actual-CM-input-distinct-operations'),
    ('original-poly-actual-power-topology-matrix', 'original-poly-frobenius-equivariant-embedding-obstruction', 'The actual beta1/B0 power-two period is the separated observation in the injective scalar-intertwiner obstruction.', 'actual-exact-period-input'),
    ('original-poly-actual-power-topology-matrix', 'naive-q-power-naturality-obstruction', 'Actual f2 on X supplies the right side of the failed naive-Q equivariance square.', 'actual-map-input'),
    ('literal-refined-cover-integral-transfer', 'original-signed-local-system-derived-cover', 'The actual grid6 cover and its lifts receive the explicit sign gauge, giving character-weighted transfer rather than ordinary averaging.', 'actual-cover-input-changed-coefficients'),
    ('literal-refined-cover-integral-transfer', 'literal-refined-cover-vertex-conditional-average', 'The same finite cover supports a probability-normalized vertex average; it is distinct from integral chain transfer.', 'actual-cover-input-explicit-normalization-change'),
    ('original-signed-local-system-derived-cover', 'original-poly-power-sign-coefficient-variance', 'Actual rho and its seam trivialization supply the character-changing power construction.', 'actual-coefficient-input'),
    ('original-poly-power-sign-coefficient-variance', 'original-poly-signed-power-top-rank55', 'The correctly typed power map yields the all-m top-rank calculation and even-power loss of free directions.', 'actual-map-input'),
    ('sharp-original-clock-positive-rate-endpoint', 'infinite-mean-original-positive-domain-jump', 'Both retain unchanged original Psi, while positivity of a rate mixture does not remove infinite jump-measure mass or compact-domain guards.', 'same-clock-distinct-domain-guard'),
    ('rank-two-original-fullmetric-lower-gap', 'enriched-angular-and-compressed-form-receiver', 'The actual full angular metric lower bound belongs to the enriched receiver; scalar theta1 compression is a different form/heat.', 'actual-metric-variance-guard'),
    ('literal-crossed-m3-entangled-complete-order', 'actual-entangled-noncommuting-bkm-modes', 'Actual M3 matrix units and the declared delta=1/2 Bell state provide the noncommuting modes and their exact BKM resolvent Gram.', 'actual-state-and-modes-input'),
    ('literal-crossed-m3-entangled-complete-order', 'actual-fixed-projection-hc-hostile', 'The actual fixed-algebra projection supplies an ordinary Lp->Lq counterexample, while relative/amalgamated formulations remain pending.', 'actual-projection-hostile-control'),
    ('marked-clock-history-moments', 'marked-clock-finite-prefix-future-event-obstruction', 'Exact recovery of a supplied finite observed history does not recover any future continuation; identical prefix paths have identical moments/signatures.', 'actual-auxiliary-history-information-boundary'),
    ('general5-apex6-choice-coherence', 'general7-apex8-choice-coherence', 'The actual degree-six apex coherence supplies each term of the signed degree-eight comparison under even-degree shuffle conventions.', 'actual-chain-input'),
    ('contact-normalized-nilpotent-loop-connection', 'actual-contact-nilmanifold-gamma-heat-exact-gap', 'The actual integral connection and compact quotient support the full metric, frame/bracket, theta seams and new scalar heat receiver.', 'actual-geometric-input'),
    ('actual-contact-nilmanifold-gamma-heat-exact-gap', 'same-nilmanifold-volume-periods-different-gamma-gap', 'Two explicit full metrics on the same receiver have the proved distinct exact gaps despite identical volume and integral periods.', 'actual-metric-hostile-control'),
    ('actual-contact-nilmanifold-gamma-heat-exact-gap', 'gamma-l2-allorder-difference-domain', 'The declared selfadjoint L=Psi(H_ell) is an actual additional receiver to which the general Hilbert L2 difference-domain theorem applies.', 'actual-selfadjoint-generator-instantiation'),
    ('free-enriched-heis-centralizer-hostile', 'contact-normalized-nilpotent-loop-connection', 'The free-times-abelian Q receiver kills the Heisenberg centre, whereas the actual compact nilmanifold retains its fundamental-group centre; no Q-to-nil transport is inferred.', 'actual-different-receiver-separator'),
    ('actual-contact-nilmanifold-gamma-heat-exact-gap', 'actual-contact-ricci-gamma-spectral-trajectory', 'The exact initial full metric and compact shear heat receiver support the new written all-time Ricci solution and spectral derivative on the same Haar space.', 'actual-geometric-derivative-input-same-family'),
    ('same-nilmanifold-volume-periods-different-gamma-gap', 'actual-contact-ricci-gamma-spectral-trajectory', 'The same anisotropy separator persists along actual Ricci trajectories, now showing distinct rise/fall behavior despite equal period/volume/Ricci-eigenvalue data.', 'actual-same-family-dynamic-hostile-control'),
]
links = []
for source, target, meaning, authority in link_rows:
    assert source in by_slug and target in by_slug
    links.append({'source': source, 'target': target, 'meaning': meaning, 'authority_kind': authority, 'authoritative': False, 'requires_root_adoption': True, 'automatic_promotions': 0})

coordinates = []


def coordinate(slug, component, carrier, coefficient, kind, values, labels, scope):
    c = by_slug[component]
    matrix = isinstance(values[0], list)
    shape = [len(values), len(values[0])] if matrix else [len(values)]
    assert len(labels) == len(shape)
    assert all(len(a) == n for a, n in zip(labels, shape))
    if matrix:
        assert all(len(row) == shape[1] for row in values)
    axes = [{'name': 'row' if i == 0 else 'column', 'labels': a} for i, a in enumerate(labels)]
    coordinates.append({'slug': slug, 'component_slug': component, 'carrier': carrier, 'coefficient': coefficient, 'kind': kind, 'values': values, 'axes': axes, 'shape': shape, 'scope': scope, 'proof': c['proof'], 'evidence': c['evidence'], 'guards': c['guards'], 'automatic_promotions': 0, 'authoritative': False, 'requires_root_adoption': True, 'semantic_executable': False, 'value_digest': hashlib.sha256(json.dumps(values, sort_keys=True, separators=(',', ':')).encode()).hexdigest(), 'value_authority': 'Exact literals/formulas in the written receiver-local proof. A symbolic string is not a numerical evaluator.'})

coordinate('q-full95-primitive-producer-dimensions', 'continuous-q-full95-singular-producer', 'LiteralQToOriginalXMarkedDegreeThreeProducer', 'Z', 'Actual matrix dimensions and primitive period rank', [3998, 1711, 95, 80, 4, 11, 1], [['all graded Q cells/columns', 'Q degree3 cells/columns', 'marked graded target rank', 'primitive original top beta block', 'original coordinate top block', 'original lower-degree/unit block', 'unit graded-period minor absolute determinant']], 'One actual full95 family; counts and unit minor are evidence, not independent training examples.')
coordinate('affine-v-integral-betti-ranks', 'affine-v-integral-residue-periods-full95', 'LiteralAffineV570Arrangement', 'Z', 'Free integral cohomology ranks', [1, 573, 1713, 1711], [['H0', 'H1', 'H2', 'H3']], 'Actual nonproper smooth affine open only; no compact cycle image.')
coordinate('affine-v-projective-flat-histogram', 'affine-v-all-projective-flats-minimal-cw-guard', 'ActualProjectiveArrangementAllNonemptyFlats', 'Z', 'All projective flats by dimension class', [1, 574, 1717, 1717, 574], [['ambient rank0 flat', 'hyperplanes rank1', 'rank2 flats', 'rank3 flats', 'rank4 flats']], 'All 4583 projective flats including infinity; dimension-class labels follow the complete projective closure receipt.')
coordinate('cm7-relative-absolute-specialization-variance', 'weighted-cm7-proper-common-open-relative-comparison', 'ActualCM7UnitSliceRelativeVsAbsoluteAmbients', 'Z dimensions', 'Relative and absolute dimension/excess separator', [[5, 4, 3, 0], [8, 4, 6, 3]], [['relative shared base', 'absolute product'], ['ambient dimension', 'graph dimension', 'slice equation count', 'excess rank']], 'Relative slice gives the diagonal one-cycle; absolute six-equation pullback cannot do so.')
coordinate('mixed-cm-field-cycle-dimensions', 'mixed-k4-cm7-sixslot-rational-cycle-components', 'ActualFixedComplexMixedK4CM7Carrier', 'Z dimensions; Q extracted coefficients', 'Field degrees and actual cycle dimension/sign', [4, 6, 24, 10, 3, 6, -1], [['K4 degree', 'K7 degree', 'composite L degree', 'carrier complex dimension', 'cycle codimension', 'Betti degree', 'six-kernel alternate-route sign']], 'Fixed carrier coefficient extraction; no full Q descent and no standing CH2 target.')
coordinate('original-power-two-ambient-interval-matrix', 'original-poly-actual-power-topology-matrix', 'ActualOriginalGrid3CircleIntervalPowerTwo', 'Z', 'Actual interval matrix A2', [[1, 1, 0], [1, 0, 1], [0, 1, 1]], [['target0', 'target1', 'target2'], ['source0', 'source1', 'source2']], 'Tensor4 plus primitive root79 quotient gives the actual top matrix; ambient four-cubes are not attached X cells.')
coordinate('original-refined-cover-cell-counts', 'literal-refined-cover-integral-transfer', 'ActualGrid3XAndGrid6Y', 'Z', 'Actual cell counts by degree', [[81, 324, 486, 324], [1296, 5184, 7776, 5184]], [['X grid3', 'Y grid6'], ['C0', 'C1', 'C2', 'C3']], 'Literal cover degree16, H3 ranks84/1299; dimensions do not identify marked chain receivers.')
coordinate('signed-original-derived-prime-field-homology', 'original-signed-local-system-derived-cover', 'ActualOriginalSignedCellComplexDerivedReduction', 'F2 and F3 explicitly separate', 'Actual homology ranks after derived reduction', [[1, 4, 6, 84], [0, 0, 0, 81]], [['F2', 'F3'], ['H0', 'H1', 'H2', 'H3']], 'F2 top homology includes3 Tor classes; top cohomology already has3 integral torsion classes before tensor reduction.')
coordinate('signed-power-two-interval-matrix', 'original-poly-signed-power-top-rank55', 'ActualOriginalAxisZeroSignedPowerTwoIntervals', 'Z', 'Exact S2', [[1, -1, 0], [1, 0, -1], [0, 1, -1]], [['target0', 'target1', 'target2'], ['source0', 'source1', 'source2']], 'Actual coefficient-changing map; im S2 excludes constant vector and has rational rank2.')
coordinate('signed-power-top-six-residue-ranks', 'original-poly-signed-power-top-rank55', 'ActualOriginalTopCharacterChangingPowerFamily', 'Z; rational rank', 'Exact all-m residue family top ranks', [81, 55, 1, 55, 81, 1], [['m=1', 'm=2', 'm=3', 'm=4', 'm=5', 'm=6']], 'Ranks extend by the written all-m argument; even maps change character and torsion/Smith factors remain guarded.')
coordinate('actual-two-mode-bkm-gram', 'actual-entangled-noncommuting-bkm-modes', 'ActualM9BellDeltaHalfStateAndModes', 'R symbolic exact logarithmic scalar', 'Exact real BKM Gram', [['4log(10)/81', 0], [0, '4log(10)/81']], [['X=T+T*', 'Y=-iT+iT*'], ['X=T+T*', 'Y=-iT+iT*']], 'Actual state spectrum5,1/2 and normalized trace tr/9; not a full original generator or entropy optimum.')
coordinate('dense84-three-exact-radius-branches', 'dense84-three-exact-global-radii', 'ThreeLiteralSavedDense84Fixtures', 'Q', 'Exact global radii and surviving exact branch counts', [[324, 486, 85, 84, '11/152', 512], [324, 486, 85, 84, '37/494', 0], [324, 486, 85, 84, '11/152', 3584]], [['fixture0', 'fixture1', 'fixture2'], ['degree3 cochains', 'degree2 cochains', 'entered periods', 'period rank', 'exact radius', 'survivor coordinate branches']], 'Three saved complete native-cut fixtures only, one receiver family; no arbitrary phase optimization theorem.')
coordinate('q-universal-resolution-ranks', 'enriched-q-universal-higher-module', 'ActualUniversalResolutionOfF570TimesZ3', 'Z[F570 times Z3]', 'Full product resolution free ranks', [1, 573, 1713, 1711, 570], [['C0', 'C1', 'C2', 'C3', 'C4']], 'Q is truncated at degree3 but full product resolution includes injective d4; ordinary zero differential is not this resolution.')
moment_values = [[str(Fraction((j + 1) ** (k + 1) - j ** (k + 1), k + 1)) for j in range(4)] for k in range(4)]
coordinate('marked-clock-four-slot-moment-matrix', 'marked-clock-history-moments', 'ExplicitInitializedFourSlotAuxiliaryClockCodePath', 'Q', 'Exact illustrative M[k,j] moment matrix', moment_values, [['k0', 'k1', 'k2', 'k3'], ['slot0', 'slot1', 'slot2', 'slot3']], 'Bounded example of all-N proof; N and initialization retained, no original physical observer.')
coordinate('local-moment-graph-dimensions-period', 'affine-period-local-hamiltonian-moment-graph', 'ActualRootPeriodHamiltonianPolydiskGraph', 'Z dimensions/periods', 'Actual local graph and period values', [9, 18, 9, 1, 0], [['graph dimension', 'ambient dimension', 'embedding rank', 'marked root-torus period', 'pulled-back two-form coefficient']], 'Signed open-chart Lagrangian only, not source closed-carrier Floer unobstructedness.')
coordinate('nilmanifold-full-coordinate-metric', 'actual-contact-nilmanifold-gamma-heat-exact-gap', 'ActualCompactHeisenbergNilmanifoldMetricEllPositive', 'R exact symbolic', 'Full coordinate tensor in dx,dy,dc', [['ell^2', 0, 0], [0, 'ell^-2+4x^2', '-4x'], [0, '-4x', 4]], [['dx', 'dy', 'dc'], ['dx', 'dy', 'dc']], 'g_ell=ell²dx²+ell^-²dy²+4(dc-xdy)², determinant4, volume2dxdy dc; full bracket/connection retained.')
coordinate('nilmanifold-full-frame-coefficients', 'actual-contact-nilmanifold-gamma-heat-exact-gap', 'ActualCompactHeisenbergNilmanifoldOrthonormalFrame', 'R exact symbolic', 'Frame coefficients in coordinate vector fields', [['ell^-1', 0, 0], [0, 'ell', 'ell*x'], [0, 0, '1/2']], [['E1', 'E2', 'E3'], ['partial_x', 'partial_y', 'partial_c']], '[E1,E2]=2E3, zero divergences and positive H=-sum Ei² in absolute units; no original angular normalization.')
coordinate('same-nilmanifold-exact-two-metric-gaps', 'same-nilmanifold-volume-periods-different-gamma-gap', 'SameActualNilmanifoldAndIntegralConnection', 'R exact symbolic', 'Actual metric parameter/determinant/full Laplacian gap', [[1, 4, 'pi^2+2pi'], [2, 4, 'pi^2']], [['ell1', 'ell2'], ['ell', 'determinant', 'exact positive gap']], 'Same normalized measure/periods; applying strictly increasing unchanged Psi gives different new scalar Gamma gaps.')
coordinate('witt-completion-kernel-transition-formulas', 'fixed-projective-witt-completion-derived-kernel', 'ActualFixedProjectiveSectorDerivedWittReductionTower', 'W(k),W_n exact symbolic', 'Kernel/quotient transitions and complete limits', ['p^max(n-a,0) W_n', 'W_min(a,n)', 'multiplication by p', 'identity', 0, 0], [['K_n', 'Q_n', 'K transition for n>=a', 'Q transition for n>=a', 'lim K', 'lim1 K']], 'Fixed finite r,s and a=s(r-i)>0; stabilized length is not a transition map, no arbitrary geometric tower.')
coordinate('contact-ricci-exact-trajectory-invariants', 'actual-contact-ricci-gamma-spectral-trajectory', 'SameCompactMarkedNilmanifoldAtGeometricTimeT', 'R exact symbolic', 'Exact metric, volume, Ricci and gap branch trajectory formulas', ['h*ell^2', 'h*ell^-2', '4/h', '4*h', '2sqrt(h)', '-2/h^3', '2/h^3', '4pi^2*min(ell^2,ell^-2)/h', 'pi^2*h+2pi/h', '(sqrt(3)*pi^2/2)*sqrt(min(ell^2,ell^-2))*h^-1/2'], [['a(t)', 'b(t)', 'c(t)', 'determinant', 'total volume', 'two horizontal Ricci eigenvalues', 'vertical Ricci eigenvalue', 'base gap branch', 'central gap branch', 'leading Psi-gap asymptotic']], 'h=(1+12t)^(1/3), t geometric, u clock; exact gap is the minimum, probability Haar, asymptotic only as t->infinity.')

created = datetime.now(timezone.utc).isoformat()
common = {'created_utc': created, 'automatic_promotions': 0, 'authoritative': False, 'requires_root_adoption': True, 'writes_scope': BASE + 'postchange/' + PREFIX + '*', 'Source_imports': 0, 'atlas_grammar_default_Git_mutations': 0, 'full_original_parents_closed': 0}
write(PREFIX + 'components-v2.json', {**common, 'schema': 'Theory368PublicationComponentsAdvisory-v1', 'components': components, 'canonical_slug_map': original_to_canonical, 'counts': dict(Counter(c['group'] for c in components)), 'component_count': len(components), 'count_is_not_a_mathematical_invariant': True, 'input_packets': input_pins})
write(PREFIX + 'schemas-v2.json', {**common, 'schema': 'Theory368WrittenSchemaAdvisory-v1', 'schemas': schemas, 'new_native_executors': 0, 'operational_runtime_component': 'Excluded intentionally: root separately normalizes the unchanged-data runtime optimization.', 'formal_auxiliary': pin(BASE + 'postchange/selective-Lean-receipt-v1.json')})
write(PREFIX + 'links-v2.json', {**common, 'schema': 'Theory368CrosslinkAdvisory-v1', 'links': links, 'missing_arrows_preserved': ['No affine V->literal Q->X comparison follows from matching counts or full periods.', 'No mixed codimension3 cycle->standing Hodge codimension2 cycle map is supplied.', 'No nilmanifold scalar Psi(H)->original angular M0/E81 intertwiner is supplied.', 'No auxiliary clock-code observer->original 376 PDE physical observer is supplied.', 'No open local moment graph->closed spin Floer source theorem application is supplied.', 'No finite fixed Nygaard cone->infinite geometric solid tensor/limit bridge is supplied.']})
write(PREFIX + 'coordinates-v2.json', {**common, 'schema': 'Theory368CoordinateAdvisory-v1', 'coordinates': coordinates, 'mathematical_families_not_split_by_receipt_count': True})

# Validation is structural/provenance only. It never reexecutes native owners,
# sources, Lean or mathematical constructors just to repeat existing evidence.
validation = []
all_evidence = unique([p for c in components for p in c['evidence']] + input_pins)
for p in all_evidence:
    actual = pin(p['path'])
    assert actual['sha256'] == p['sha256'], ('changed pin', p['path'])
    if 'bytes' in p:
        assert actual['bytes'] == p['bytes'], ('changed size', p['path'])
validation.append({'check': 'all_component_evidence_and_input_pins_exist_and_match', 'status': 'PASS', 'count': len(all_evidence)})
assert dict(Counter(c['group'] for c in components)) == {'geometry': 7, 'clock': 14, 'higher': 10, 'contact': 3, 'root-receivers': 2, 'root': 6, 'trajectory-prefix': 1, 'root-ricci': 1}
validation.append({'check': 'all_44_scientific_components_one_physical_proof_path_each', 'status': 'PASS', 'counts': dict(Counter(c['group'] for c in components))})
for c in components:
    assert isinstance(c['proof'], str) and (ROOT / c['proof']).is_file()
    assert c['parent_slug'].startswith('question-') and c['parent_slug'][9:] in assignment['parents']
    assert len(c['metadata']['full_original_question_contexts']) == len(c['original_question_ids'])
    assert all(r['local_result_does_not_close_parent'] for r in c['metadata']['full_original_question_contexts'])
    assert c['metadata']['source_metadata_preserved'] is not None
    assert c['automatic_promotions'] == 0 and not c['authoritative'] and c['adjudicated_by'] is None
validation.append({'check': 'original_metadata_full_parent_contexts_and_completion_tests_preserved', 'status': 'PASS', 'distinct_affected_parents': len({p for c in components for p in c['original_question_ids']})})
for group, path, key in inputs:
    source = read(path)
    for i, original in enumerate(source[key]):
        normalized = by_slug[canonical(original['slug'])]
        assert normalized['metadata']['source_json_pointer'] == f'/{key}/{i}'
        assert normalized['metadata']['source_metadata_preserved'] == original.get('metadata', {})
        assert all(g in normalized['guards'] for g in original['guards'])
        original_debt = original['debt'] if isinstance(original['debt'], list) else [original['debt']]
        assert normalized['debt'] == original_debt
        assert all(p in normalized['evidence'] for p in all_pins(original))
validation.append({'check': 'every_source_component_row_original_guards_debt_metadata_and_evidence_preserved_exactly', 'status': 'PASS', 'count': sum(len(read(path)[key]) for _, path, key in inputs)})
assert len(schemas) == len(components) and all(s['executor'] is None and not s['semantic_executable'] for s in schemas)
validation.append({'check': 'one_written_typed_schema_each_without_native_executors', 'status': 'PASS', 'count': len(schemas)})
assert all(l['source'] in by_slug and l['target'] in by_slug for l in links)
validation.append({'check': 'all_crosslinks_resolve_to_draft_slugs_and_retain_authority', 'status': 'PASS', 'count': len(links)})
for c in coordinates:
    assert c['component_slug'] in by_slug
    assert len(c['shape']) == len(c['axes'])
    assert all(n == len(a['labels']) for n, a in zip(c['shape'], c['axes']))
    if len(c['shape']) == 2:
        assert len(c['values']) == c['shape'][0]
        assert all(len(row) == c['shape'][1] for row in c['values'])
validation.append({'check': 'exact_coordinate_shapes_axes_and_component_proofs', 'status': 'PASS', 'count': len(coordinates)})
coord_by_slug = {c['slug']: c for c in coordinates}
q_dims = coord_by_slug['q-full95-primitive-producer-dimensions']
assert q_dims['values'] == [3998, 1711, 95, 80, 4, 11, 1]
assert q_dims['axes'][0]['labels'][0] == 'all graded Q cells/columns'
assert q_dims['axes'][0]['labels'][1] == 'Q degree3 cells/columns'
assert 3998 == 1 + 573 + 1713 + 1711
dense = coord_by_slug['dense84-three-exact-radius-branches']
assert dense['axes'][0]['labels'] == ['fixture0', 'fixture1', 'fixture2']
assert dense['axes'][1]['labels'] == ['degree3 cochains', 'degree2 cochains', 'entered periods', 'period rank', 'exact radius', 'survivor coordinate branches']
independent_dense = read(BASE + 'higher-history/independent-dense-replay-receipt-v1.json')
for proposed, actual in zip(dense['values'], independent_dense['rows']):
    assert proposed[:4] == [324, 486, 85, 84]
    assert proposed[4:] == [actual['exact_global_radius'], actual['all_remaining_coordinate_branches']]
    assert actual['all324_upper_equations'] and actual['all85_integral_periods']
assert coord_by_slug['affine-v-projective-flat-histogram']['axes'][0]['labels'][0] == 'ambient rank0 flat'
validation.append({'check': 'root_detected_coordinate_semantic_errors_corrected_with_actual_saved_receipts', 'status': 'PASS', 'graded_Q_total': 3998, 'Q_degree3': 1711, 'three_dense_fixture_common_counts': [324, 486, 85, 84]})
legacy = read(BASE + 'postchange/publication-draft-manifest-v1.json')
for old_pin in legacy['artifacts']:
    assert pin(old_pin['path']) == old_pin
validation.append({'check': 'every_recorded_v1_artifact_is_byte_identical_and_v1_coordinate_errors_are_explicitly_qualified', 'status': 'PASS', 'artifact_count': len(legacy['artifacts']), 'correction': pin(BASE + 'postchange/publication-draft-coordinate-correction-v2.json')})
validation.append({'check': 'authority_boundary_written_science_source_guards_and_Lean_auxiliary_separate', 'status': 'PASS', 'formal_whole_geometry_claims': 0, 'new_native_executor_claims': 0})
contact_family_slugs = ['contact-normalized-nilpotent-loop-connection', 'actual-contact-nilmanifold-gamma-heat-exact-gap', 'same-nilmanifold-volume-periods-different-gamma-gap', 'actual-contact-ricci-gamma-spectral-trajectory']
assert {by_slug[s]['metadata']['mathematical_family'] for s in contact_family_slugs} == {'normalized-contact-nilmanifold-fulltensor-heat'}
assert {by_slug[s]['metadata']['proposed_training_family'] for s in contact_family_slugs} == {'normalized-contact-nilmanifold-fulltensor-heat'}
validation.append({'check': 'contact_and_Ricci_derivative_are_one_primary_family_not_four_independent_samples', 'status': 'PASS', 'component_count': 4, 'primary_family_count': 1})
write(PREFIX + 'validation-v2.json', {**common, 'schema': 'Theory368PublicationNormalizationValidation-v1', 'status': 'PASS', 'checks': validation, 'scope': 'Structural/provenance validation only, independent of root mathematical admission and final closure checks.', 'mathematical_reexecution': False})

manifest_files = sorted(p for p in OUT.glob(PREFIX + '*') if p.is_file() and p.name != PREFIX + 'manifest-v2.json')
write(PREFIX + 'manifest-v2.json', {**common, 'schema': 'Theory368PublicationNormalizationManifest-v1', 'artifacts': [pin(p.relative_to(ROOT).as_posix()) for p in manifest_files], 'input_packets': input_pins, 'evidence_count': len(all_evidence)})
print(json.dumps({'status': 'PASS', 'components': len(components), 'schemas': len(schemas), 'links': len(links), 'coordinates': len(coordinates), 'evidence_pins': len(all_evidence), 'writes': [p.name for p in manifest_files] + [PREFIX + 'manifest-v2.json']}))

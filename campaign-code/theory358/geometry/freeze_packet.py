"""Freeze advisory coverage and source provenance; never changes an authority file."""
from hashlib import sha256
from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASE = '16952bedd1a1fac8336b15a09edff81786710b05'


def digest(path): return sha256(path.read_bytes()).hexdigest()
def save(name, value): (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


SOURCES = {
    'gale': ('../openai/math/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026/build/paper.tex', [(2758, 2878)],
        'Perfect Gale actual multiplication map, coordinate generality and Lagrange evaluation weights; full global Hodge arguments not audited.'),
    'KS': ('../openai/math/preprints/Algebraicity-of-Kuga-Satake-Correspondences-for-K3-Surfaces-October-3-2026/build/manuscript.tex', [(75, 121), (138, 186), (655, 663)],
        'Prescribed full Clifford tensor, historical special-family routes and asserted graph generator; actual marked CH2 correspondence and imported global proof not supplied.'),
    'multirees': ('../poly-assist/sources/arxiv/2609.22737v1/source/KV-affineCY.tex', [(945, 1021)],
        'Finitely generated geodesic simplex, geometrically integral fibres, Q-Cartier/base-change/vanishing hypotheses; changed bi-Rees has reducible centre and fails this guard.'),
    'Jacobian': ('../poly-assist/sources/arxiv/2610.01829/source/CohomologyJbar2_v2.tex', [(473, 510), (1096, 1115)],
        'Relative product gluing and universal CKgP imports; fixed compact-type product does not construct universal marked degree4 generators.'),
    'Hermitian': ('../poly-assist/sources/arxiv/2610.01731/source/HodgeStd-padic.tex', [(496, 507), (859, 871), (1910, 1950)],
        'Betti formula and p-index bounds with general integral saturation still open; actual q2 cubic line lattice reconstructed separately.'),
    'Floer': ('../poly-assist/sources/arxiv/2609.12033/source/main.tex', [(425, 454)],
        'Filtered Novikov A-infinity curvature and unobstructedness import; scalar m1-square identity must be checked against unit/curvature conventions.'),
    'prismatic': ('../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex', [(343, 380), (551, 567)],
        'Perfect acyclic complexes, minor-length mechanism and point Witt thickness; no positive-dimensional q-deRham/Frobenius/Nygaard comparison supplied.'),
    'definable': ('../poly-assist/sources/arxiv/2610.00335/source/jt.tex', [(619, 654)],
        'Survey statement of o-minimal Chow/GAGA; ambiguous fully-faithful wording does not supply equations or a primary proof audit.'),
    'CM': ('../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/02-tensors.tex', [(332, 398)],
        'All-Galois sign-function balance and switch reduction; numerical marking and actual primitive non-Lefschetz cycle not imported.'),
    'tree': ('../openai/math/preprints/The-Grothendieck-homotopy-hypothesis-via-elementary-expansions-September-24-2026/build/sections/02-cutoffs-trees.tex', [(335, 378)],
        'Contractible tree models and free weak globular structure; contractibility does not kill old homology in a mapping cylinder.'),
    'path': ('../openai/math/preprints/The-Grothendieck-homotopy-hypothesis-via-elementary-expansions-September-24-2026/build/sections/03-partial-cylinders.tex', [(279, 319)],
        'Full-model partial path and coherator arities; actual higher attaching maps are required.'),
    'thimble': ('../poly-assist/sources/arxiv/2609.26450/source/paper.tex', [(754, 785)],
        'Matching thimble/dual minus2 sphere on its own geometric receiver; no universal compiler thimble cast.'),
    'building': ('../openai/math/preprints/Arithmeticity-of-twisted-finite-correspondences-for-lattices-over-local-fields-September-23-2026/build/sections/00-models.tex', [(1, 100)],
        'Fixed multiplier/projective induction and ICC/normality/group scope; finite subgroup flag action does not extend the multiplier to a lattice.'),
    'isotopy': ('../poly-assist/sources/arxiv/2609.30700/source/cgmm.tex', [(886, 901)],
        'Measured-chain transport, not a smooth compiler isotopy with routed boxes and observer avoidance.'),
    'blowup': ('../poly-assist/sources/arxiv/2609.28489v1/source/blowups.tex', [(402, 433)],
        'Scheme centre/base-change affine covers; no generic nonlinear compiler inverse.'),
    'cubic-surface': ('../poly-assist/sources/arxiv/2609.34429/source/main.tex', [(827, 865)],
        'Cubic SURFACE relative Cartier and flat-cycle base change; wrong-dimensional receiver for the standing cubic FOURFOLD.'),
    'Weil': ('../openai/math/preprints/Weil-classes-and-Hodge-classes-on-abelian-powers-September-30-2026/build/paper.tex', [(263, 287)],
        'Actual correspondences asserted through imported whole CM theorem; source proximity gives no receiver-local primitive producer.')}


# id: (exact local result, missing input, selected source ids, proof section, receipts)
PASSES = {
 'hodge-cubic329-producer-growth': (
    'Complete1395 F2 Grassmannian census and all nine chart-variable lifts have counts6,8,7,2,0 through32; proper specialization excludes Q2-defined and Q-defined planes on the literal cubic.',
    'Extension-valued/complex plane or a different actual surface with marked intersection vector; no cycle enlarging Qh2+Q[S] is supplied.', ['cubic-surface', 'gale'], 'A', ['cubic-prime-power-lifts.json', 'independent-sage-cubic.json']),
 'hodge-cubic329-target-membership': (
    'The cubic obstruction excludes one producer class but produces no independently certified rational Hodge target outside the retained rank2 span; a complex cycle with Q coefficients need not descend to Q.',
    'Actual marked rational Betti target with independent Hodge certificate and complete pairing/square data.', ['cubic-surface', 'KS'], 'A', ['cubic-prime-power-lifts.json']),
 'compiler-global-retained-choice': (
    'Canonical blowup of x0x1+x2^2=t^2x3^2 has smooth total space and reduced SNC centre E=Q2 unionF2 over t; deck t->-t swaps E rulings, retaining both choices.',
    'Semistable model over original s=t^2, integral marked cycle specialization and descent; over s central multiplicity2 persists.', ['thimble'], 'D', ['changed-receiver-probes.json']),
 'compiler-general-higher-fillers': (
    'Changed total quadric families supply literal oriented integral5/7 ball chains with32/128 simplices, cancelling every seam and bounding S4/S6; each smooth-fibre sphere remains nonzero.',
    'Actual general ruling-triple or ambient marked5/7 boundary and coherent receiver maps; the local balls do not close their parent.', ['thimble', 'tree', 'path'], 'D', ['changed-receiver-probes.json']),
 'hodge-kuga-satake-tensor': (
    'Selected historical and full-Clifford source spans specify an actual marked K3/polarization/normalized CH2 tensor. New Gale K3 graphs land in Q4, and are not identified with that abelian Clifford target.',
    'Actual KS abelian receiver, Clifford marking, normalized correspondence and cup-product/variance comparison.', ['KS', 'gale'], 'B,F', ['gale-fourfold.json']),
 'categorical-moment-floer-adapter': (
    'Changed weight k2 gives exact full primitive cancellation2z*dtheta+z*dphi-z*(dphi+2*dtheta)=0. A curved matrix DGA has nonzero central curvature but zero differential square, exposing the convention guard on a scalar m1-square rule.',
    'Actual disks/Novikov operations, orientations, units, curvature conventions and the named same-carrier response.', ['Floer'], 'F', ['additional-controls.json']),
 'discrete-lie-boundary-building': (
    'Actual diagonal C2xC2 subgroup of SL3(Z) acts on rational flags; sigma((a,b),(c,d))=(-1)^(bc) passes all64 cocycle identities and is not a scalar coboundary by asymmetric commutator.',
    'Extension of multiplier/action to the specified lattice/building, finite-index correspondence and rigidity comparison.', ['building'], 'F', ['additional-controls.json']),
 'prismatic-filtered-native-receiver': (
    'Positive-dimensional torus attempt retains d_q(T^p)=[p]_q*T^p*dlogT. Selected source perfectness/acyclicity and point-thickness arguments do not construct its prismatic/Frobenius/Nygaard complex.',
    'Actual prism and q-deRham model with comparison maps, Frobenius and Nygaard guards; infinite/solid tensor bridge.', ['prismatic'], 'F', ['additional-controls.json']),
 '376-compiler-swept-prism': (
    'Actual affine volume-preserving shear H_t has determinant1; triangulated4-prism with5 simplices satisfies exact integral dP+Pd=top-bottom including all side seams.',
    'Full routed source isotopy, marked boxes, support, observer avoidance and smooth receiver comparison.', ['isotopy'], 'F', ['additional-controls.json']),
 't356-source-affine-preimage': (
    'Changed rank-deficient map(x,y)->(x+y,2x+2y) has empty fibre over(1,3), and exact affine line(s,1-s) over(1,2); source centre/base-change passages give no generic inverse.',
    'Actual nonlinear preimage equations, admissible centre and compiler-local smooth/global boundary data.', ['blowup'], 'F', ['additional-controls.json']),
 'openai312-elementary-expansion': (
    'Selected mapping cylinder admits literal deformation retraction(x,t)->(x,(1-s)t); complete prism identities in dimensions4and6 preserve old homology rather than kill a missing marked boundary.',
    'Actual full-model higher attaching maps and coherator arities on the retained receiver.', ['tree', 'path'], 'F', ['additional-controls.json']),
 'compiler-general-five-fillers': (
    'Changed dimension5 total quadric ball has32 integral cone simplices and literal S4 boundary with every seam checked; fibre retracts onto S4 and cannot fill its generator.',
    'General prescribed5 boundary, retained-choice routing, orientations and gluing on the standing receiver.', ['thimble', 'path'], 'D', ['changed-receiver-probes.json']),
 'compiler-general-seven-fillers': (
    'Changed dimension7 total quadric ball has128 integral cone simplices and literal S6 boundary with every seam checked; fibre retracts onto S6 and cannot fill its generator.',
    'General prescribed7 boundary, retained-choice routing, orientations and gluing on the standing receiver.', ['thimble', 'path'], 'D', ['changed-receiver-probes.json']),
 'compiler-multi-rees-degeneration': (
    'Actual ord_conic/ord_line extended bi-Rees algebra of SNC anticanonical P2 pair is xy-t1U1-t2^2U2^2=0 with free graded base modules; general fibreP2 and reducible centre establish nonconstancy.',
    'Geodesic/integral-fibre guard fails, so source theorem does not apply; compiler-specific cycle specialization and general degeneration remain missing.', ['multirees'], 'C', ['changed-receiver-probes.json']),
 'compiler-genus2-jacobian-gluing': (
    'Changed compact-type E unionE with exchange-compatible stability has product Picard torsor, actual exchange of H1 rank2 blocks, H2 dimension6 and H4 dimension1 with top exchange+1.',
    'Universal chamber/gluing family and the six marked degree4 cycle generators with their class maps; fixed-fibre dimension is not universal rank.', ['Jacobian'], 'F', ['additional-controls.json']),
 'compiler-definable-algebraization': (
    'Changed proper cubic-power P1 map has literal saturated graph equationY0X1^3-Y1X0^3=0; selected survey Chow/GAGA statement supplies no equations of an unspecified period map.',
    'Actual definable family/map with proper graph and native equations or a primary theorem adapter satisfying exact hypotheses.', ['definable'], 'F', ['additional-controls.json']),
 'hermitian-integral-saturation': (
    'Complete357 Gr(2,4)(F4) census produces27 actual Hermitian cubic lines; six skew plus one meeting two give rank7 integral Gram determinant1. With standard cubic-surface rank bound this actual numerical lattice is saturated.',
    'Higher Hermitian dimension/parameters and arbitrary finite-cover integral descent; source p-index bounds do not close general saturation.', ['Hermitian'], 'E', ['changed-receiver-probes.json']),
 'compiler-gale-higher-target-cycle-producer': (
    'Six rational nodes yield exact orthogonal Gale planes and smooth K3 triple-quadric surfaces. Their actual product map to Q4 is finite of degree192; two graph cycles of opposite square-root signs push with degree32 onto both ruling planes and span full rational middle target.',
    'Receiver adapter to retained cubic/octic/KS target or generalized non-Lefschetz higher target; radicals overC and Q Chow coefficients do not assert Q descent.', ['gale', 'KS', 'Weil'], 'B', ['gale-fourfold.json']),
 'compiler-cm-primitive-field-extension': (
    'Actual B=Jac(y^2=x^7-1) has six physical action labels and full all-Galois sign functions; complete1296 four-slot enumeration gives90 balanced quadruples, all opposite-label divisor-paired and none unpaired.',
    'Other primitive fields/types/arities and an actual marked non-Lefschetz cycle with numeric coefficients; source switch balance is not that producer.', ['CM', 'Weil'], 'F', ['additional-controls.json']),
 'cubic329-planes-away-directrix': (
    'Complete local Grassmannian attack allows all planes, including those away from the directrix. No lift modulo32 remains, independently reconstructed by Sage; modulo3 has one chart through243 and is recorded as a contrasting local route.',
    'Extension-valued planes/traces or other surfaces; no complex-plane exhaustion follows from Q2 obstruction.', ['cubic-surface'], 'A', ['cubic-finite-plane-census.json', 'cubic-prime-power-lifts.json', 'independent-sage-cubic.json'])}


def main():
    questions = json.loads((OUT / 'questions-before-source.json').read_text())
    frozen = json.loads((OUT / 'question-freeze.json').read_text())
    assert digest(OUT / 'questions-before-source.json') == frozen['sha256']
    assert set(PASSES) == {q['commitment_id'] for q in questions['questions']}
    source_rows = {}
    for key, (path, spans, limitation) in SOURCES.items():
        file = ROOT / path
        lines = file.read_bytes().splitlines(keepends=True)
        source_rows[key] = {'path': path, 'sha256': digest(file), 'reading_depth': 'selected-span; incomplete',
            'actually_read_spans': [{'start_line': a, 'end_line': b,
                'span_sha256': sha256(b''.join(lines[a-1:b])).hexdigest()} for a, b in spans],
            'scope_and_unread_boundary': limitation, 'mirror_read_only': True,
            'proof_status': 'source-scoped assertion; local reconstruction separately identified',
            'automatic_promotions': 0}
    save('source-ledger.json', {'sources': source_rows, 'selected_source_files': len(source_rows),
        'whole_source_proofs_audited': 0, 'automatic_promotions': 0})
    attempts = []
    retrieval = []
    for q in questions['questions']:
        cid = q['commitment_id']; result, remaining, anchors, section, receipts = PASSES[cid]
        path = OUT / 'retrieval' / (cid + '.json')
        record = json.loads(path.read_text())
        cards = [m for lib in record['libraries'] for m in lib['mechanisms']['matches']]
        retrieval.append({'commitment_id': cid, 'query': q['query_plan']['query'],
            'path': str(path.relative_to(ROOT)), 'sha256': digest(path),
            'returned_cards': len(cards), 'candidate_ids': [c['mechanism_id'] for c in cards],
            'source_to_native_cast': False, 'automatic_promotions': 0})
        attempts.append({'commitment_id': cid, 'question_id': q['question_id'],
            'question_sha256': sha256(json.dumps(q, sort_keys=True).encode()).hexdigest(),
            'original_question': q['registered_question'], 'own_before_source_question': q['own_exact_receiver_question'],
            'status': 'partial-pending', 'full_parent_closed': False,
            'exact_bounded_conclusion': result, 'current_remaining_inputs': [remaining],
            'source_anchor_ids': anchors, 'source_unread_boundary': 'Only source-ledger spans read; imported global producers and proof dependencies not audited.',
            'proof_ref': 'derivations.md:section' + section, 'probe_receipts': receipts,
            'guards': q['retained_guards'] + ['Exact declared receiver and coefficient field',
                'Source card is not a native constructor input', 'Root performs receiver-local authority adjudication'],
            'falsifier': 'Failure of the literal equations, complete enumerations, stated standard rank input or exact boundary/variance guard invalidates this local conclusion.',
            'reopening_condition': remaining,
            'missing_producer_obligations': [{'producer_id': cid + ':remaining-producer',
                'research_sort': 'ReceiverLocalProducerOrComparison', 'description': remaining,
                'status': 'pending-after-substantive-changed-parameter-pass'}],
            'authority': 'advisory exact computation plus written local derivation; source claims remain source-scoped',
            'automatic_promotions': 0})
    save('retrieval-ledger.json', {'backend': 'actual current theory357_literature.federate, plus actual theory357_search CLI cubic query',
        'queries': retrieval, 'query_count': len(retrieval), 'all_expected_counted_from_actual_libraries_matches': True,
        'wrong_receiver_control': '2609.34429 is a cubic SURFACE, whereas Theory329 standing receiver is a cubic FOURFOLD.',
        'automatic_promotions': 0})
    packet = {'schema': 'Theory358IndependentGeometryAdvisory-v1', 'baseline_commit': BASE,
        'assigned_count': len(attempts), 'attempts': attempts,
        'sources': source_rows, 'question_freeze_sha256': frozen['sha256'],
        'automatic_promotions': 0, 'root_adjudication_required': True,
        'standing_client_hard_discharges': 0, 'authority_files_mutated': [],
        'new_exact_producer': 'six-coordinate Gale graph-cycle preimages for full H4_Q of actual Q4',
        'independent_attack': 'complete local cubic-plane obstruction through32 with independent Sage reconstruction',
        'cross_paper_surprise': ['Hermitian cubic actual unimodular line lattice',
            'Nonconstant bi-Rees fails integral geodesic-centre guard',
            'Curved A-infinity scalar-curvature convention control',
            'Primitive seventh-root CM four-factor all-Galois pairing obstruction'],
        'native_code': {'path': 'apoly/theory358_geometry.py',
            'input_sort': 'Theory358GeometricReceiverInput', 'output_sort': 'Theory358GeometricReceiverConstruction',
            'modes': ['gale-fourfold', 'cubic-plane-local', 'semistable-quadric', 'nonconstant-multirees', 'hermitian-cubic', 'five-thimble', 'seven-thimble'],
            'activation': 'Root-owned; no service or grammar activation by this lane',
            'bounded_parameters': 'six distinct rational nodes |numerator|,denominator<=10000; fixed guarded parameters for other modes'}}
    save('attempt-packet.json', packet)
    baseline_receiver = subprocess.check_output(['git', 'show', BASE + ':theory329-scroll-receiver.json'], cwd=ROOT)
    receiver_pin = {'path': 'theory329-scroll-receiver.json', 'baseline_sha256': sha256(baseline_receiver).hexdigest(),
        'actual_sha256': digest(ROOT / 'theory329-scroll-receiver.json')}
    assert receiver_pin['baseline_sha256'] == receiver_pin['actual_sha256']
    files = sorted(p for p in OUT.rglob('*') if p.is_file() and p.name != 'manifest.json')
    files += [ROOT / 'apoly/theory358_geometry.py', ROOT / 'tests/test_theory358_geometry.py']
    save('manifest.json', {'schema': 'Theory358GeometryFreeze-v1', 'baseline_commit': BASE,
        'question_freeze_sha256': frozen['sha256'], 'receiver_pin': receiver_pin,
        'packet_sha256': digest(OUT / 'attempt-packet.json'), 'files': [
            {'path': str(p.relative_to(ROOT)), 'sha256': digest(p), 'bytes': p.stat().st_size} for p in files],
        'automatic_promotions': 0, 'full_parent_closures': 0,
        'reproduction': 'PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory358/geometry/run_probes.py; PYTHONPATH=apoly:tests python3 -m unittest test_theory358_geometry -v',
        'independent_reconstruction': 'independent_sage_cubic.py uses standalone Sage polynomial substitution and GF2 solve/kernel; requires pinned Sage/glibc loader',
        'source_mirrors_mutated': False})
    print(json.dumps({'packet_sha256': digest(OUT / 'attempt-packet.json'),
        'manifest_sha256': digest(OUT / 'manifest.json'), 'commitments': len(attempts),
        'sources': len(source_rows), 'automatic_promotions': 0}))


if __name__ == '__main__': main()

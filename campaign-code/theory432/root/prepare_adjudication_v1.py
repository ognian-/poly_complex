"""Transcribe the root's reviewed receiver decisions; publication is separate.

No search result, vote, or script supplies mathematical authority. These literal
decisions were made after reading the frozen derivations and independent reviews.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / 'campaign-code/theory432'
sys.path.insert(0, str(D / 'publication-engineering'))
from campaign_config_v1 import FILES

def read(p):
    return json.loads((ROOT / p).read_text())

def pin(p):
    p = Path(p)
    if not p.is_absolute():
        p = ROOT / p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def put(name, value):
    p = D / 'root' / name
    assert not p.exists(), str(p)
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    return pin(p)

def authority(value):
    return dict(value, root_adjudicated=True, adjudicated_by='root', automatic_promotions=0)

QUALIFICATIONS = [
 ('Pham-geometric-mark', ['root-Pham-marked-integral-cycle-constructor', 'root-fixed-plane-geometric-primitivity'],
  'The constructor uses the actual central signed Fermat octic, the explicit coordinate permutation and eta scaling, the oriented Degtyarev–Shimada Pham simplex, all 16807 affine intersections, and degree. Its exact augmented marking Smith form is 1^343,8, with kernel rank168. The source primitivity theorem separately identifies the fixed512 plane image as a primitive rank344 sublattice of actual integral H4 on the smooth separated-binary family. Gram discriminant and marking-image torsion are distinct. Explicit intersection reconstruction is central-fiber only; no original24 cochain adapter, all15-pairing primitivity, arbitrary Hodge algebraicity, effectivity or Chow equivalence is supplied. The apparent printed barred-ring index issue remains qualified; the explicit affine presentation and oriented geometric intersection theorem are the inputs.'),
 ('literal-Q8-cover', ['root-C49-literal-Q8-and-full144-cover', 'geometry-prym'],
  'The literal rational maps on the smooth compact normalization give Q8 and all144 geometric deck transformations over u=s^3, with branch indices (3,3,2,6). The old phase is h_old=i*h_current. The free central order4 quotient has genus13 and differs from the ramified cubic genus13 quotient. Inherited connected-tower and unramified-cover proofs are explicit inputs. Neither arithmetic Galois descent nor the original98 integral ribbon/Work2 action is identified. In particular phi alone is not the order2 inertia at u=-1.'),
 ('CM15-actual-graph', ['root-CM15-explicit-order-minus60-graph', 'geometry-cm15'],
  'The chosen donor has multiplier order Z[sqrt(-15)] of discriminant -60. The actual 3-then-5 isogeny and return isomorphism, with all differential factors, yield the degree15 endomorphism with multiplier i sqrt15 and square [-15]. Rational coordinate maps and a denominator-saturation/projective-closure recipe are supplied; a global saturated Groebner ideal was not computed. This realizes the formerly implicit donor graph, but the tensor still has h22=0, the character index2 remains, and there is no comparison with the original CM15 target cycle or ordered nonzero four-cup.'),
 ('pipeline-retained-output', ['root-Pham-equations-pairing-trajectory'],
  'The two-checker pipeline retains the first integral signed cycle expression and then the second rational pairing expression. Budget1 and unsupported effectivity return useful partial constructions. The direct baseline has the same checker budget. Temporal and whole-lineage holdouts are refusals, one construction family supplies zero independent training samples, and there is no learned gain, native Source composition, trained model or reinforcement readiness.'),
 ('DGR-same-surface', ['analytic-cm'],
  'On the two named fibers the literal inverse, adjugate divisor polarization, ordinary triple point and connected Jacobian quotient identify the source DGR abelian surface and boundary divisor. The degree argument uses the inherited source compactification and primitive quotient; it is not a new existence theorem for all surfaces. The correct original marking is GU, not U alone. Six explicit projective coordinate functions of the surface isomorphism, full old Jacobian coordinates and the original dynamics/deleted-divisor/clock remain missing. The bounded written source-to-surface argument has now been independently reviewed.'),
 ('theta-finite-trace', ['geometry-theta'],
  'The actual degree8 psi and degree9 nu with their differential normalizations and zero kernel sums give div(R)=h2*D-9H-9V. The finite etale algebra trace Tr(bij/R)/9 is a written coefficient-field construction of 81 spanning expressions for H0(D). These traces have not been expanded or evaluated, a nine-element basis and multiplication constants have not been selected, and the analytic-to-algebraic scalar is not fixed. No new public geometry service is registered.'),
 ('octic-character-language', ['geometry-octic'],
  'The all15-pairing plane span has rational rank3302 including the ambient class, leaving2580 primitive Hodge characters in645 Galois orbits. The age criterion is derived from Griffiths residue grading in the source section3.1 and Galois descent, not attributed solely to the later plane-character pages. For the actual e=f=1 S± objects, coordinate-swap symmetry kills six of14 possible coefficients; the remaining eight characters are only possible supports. Nonzero primitive class, individual marked coefficients, global stabilized matrix factorization, self-intersection/excess and all15-pairing integral saturation remain open. The bounded timeout and vanishing localized Jacobian ring do not prove a negative global statement.'),
 ('conic-ampleness', ['geometry-conic', 'geometry-support'],
  'The actual smooth double sextic S is finite over P2 and h=pi*O(1) is ample: squarefreeness of the binary branch sextic excludes singular branch points. The complete12 degree1 classes and K3 Riemann–Roch prove F-C116 is a unique reduced smooth conic, the fifth reducible fiber of the same pencil. The equation, definition field, I2 versus III contact and full relative pencil are still missing. The ideal1 computation excludes only the declared ten-coefficient lmc-nonzero support slice, not all mixed conics.'),
 ('same-object-residue', ['geometry-conductor-resolution'],
  'The finite eight-point etale algebra has a nondegenerate weighted trace pairing of rank8; even-k numerators cancel. It is not a field and is not identified with the global Atiyah numerator. Global conductor/ramification/nonfree Cech gluing, global d2 and semiregularity on all16 directions of the same nonzero object remain.'),
 ('mixed-exact-bound', ['geometry-mixed'],
  'Component0 has exact number-field rank952 and216 kernel witnesses multiplied back by the author checker; the independent reviewer read the algorithm and did not repeat those216 products. The all128 proportional-column scan excludes only that two-column language. The remaining127 exact kernels, higher relations and original134/Work2/Brauer comparisons remain open.'),
 ('CM11-language', ['geometry-cm11'],
  'Within the entire66-symbol graph-unit sum language, unramifiedness forces all A-symbol coefficients to vanish and twice the class descends to K2(constants). The45-dimensional necessary residue kernel is not asserted to be unramified. This excludes a nonconstant rational regulator in this language only; torsion, constants, new units and general higher Chow cycles are not excluded.'),
 ('CM19-divisor-language', ['geometry-cm19'],
  'Given the inherited Hom vanishing between the actual CM19 donor and original RM-only target, their product NS has rank18 split into the two factors. Divisor-generated correspondences kill odd cohomology and have divisor-generated even images. This is not an exclusion of arbitrary higher correspondences or Hodge classes.'),
 ('finite-filtered-lattice', ['geometry-filtered-crystal', 'analytic-pd'],
  'The rank6 determinant valuation62 obstructs scalar Q3 rescaling to the chosen unimodular lattice, not every nonscalar repair. The finite upper-triangular extensions exhibit different Fitting/cohomology/Tor data at equal determinant and thickness. Nonexistence of an F-isomorphism concerns the declared T-to-T^3 lift. No actual singular crystalline/Nygaard or infinite solid tensor/limit bridge follows.'),
 ('torsion-and-cubic-boundaries', ['geometry-moment', 'geometry-moment-homotopy', 'geometry-cubic'],
  'The upper/lower shear test preserves or fails the actual Z/g plus Z/2g relation lattice for g=2,3,6; unimodularity of a free map alone is insufficient. It supplies no linking-compatible integral all-arity/Floer adapter. The cubic saturation agreement is for the four displayed paths, not arbitrary jets or the full eight-parameter flattening.'),
 ('Gysin-two-markings', ['integral-localization', 'integral-postnikov'],
  'The actual259-basis rational Gysin CDGA, original marked chain map and A2 correction are supplied. Reversing the first compact orientation gives the geometric residue sign and determinant-minus-one full84 period map. The separate integral seam/top-dual map is unimodular modulo81 but differs from the fixed Hodge map by denominator3 on H3. It is not chain-homotopic to that fixed map. Morgan rational Gysin theory and its correction do not give integral geometric E-infinity, global filtered logarithmic Cech gluing, all higher operations or P3/k4/Sq2 data.'),
 ('central-cover-integral', ['integral-marking'],
  'The actual free central double cover supplies an adapted integral98 marking with primitive anti-rank48, polarization2^24, invariant type(1,2^24), and orthogonal-sum index2^48. The adapter to the original98 ribbon marking and fullQ8 matrices is not supplied. Dense real-torus deletions, the order-minus60 carrier and H3rank216 versus56 cannot be silently replaced by a different algebraic complement.'),
 ('Work2-wall', ['integral-work2'],
  'The exact first wall and successor primary interval are proved with all576 sector certificates on the original324-coordinate receiver. Decimal values are displays of exact rational data. The old lexicographic winner persists at the wall. The new secondary winner is proved at3/5; an arbitrary affine primary optimizer is not a secondary optimizer throughout the interval. The full secondary successor branch and later fan remain.'),
 ('all-arity-localization', ['integral-cup'],
  'The actual initialized-history recursion has denominators dividing D^n: f2 uses at most two denominator-bearing factors and each later recursion adds one. Minimal prime localization is already witnessed by f1. The degree-zero determinant obstruction excludes preservation of a nondegenerate degree-zero bilinear form by this fixed map, not all cyclic pairings across degrees or other representatives.'),
 ('integral-carries-and-curvature', ['integral-unit', 'integral-connection'],
  'The centered lift has an explicit additive-defect coboundary and triple carry coherence, but no additive Q-to-Z retraction or uniform module-linear resolution follows. Projectivizing the actual curved rank8 connection gives a compact RP7 metric and controlled Cayley increments while losing radial data. Curvature obstructs a positive parallel metric; full sewing profiles and original period/state/Floer intertwiners remain separate.'),
 ('boundary-fixed-point', ['integral-boundary'],
  'The determinant-zero subgroup still contains an infinite-order unipotent fixing e3, so free countable source orbits exclude an invariant point-defined probability kernel there. This does not exclude a.e. kernels omitting e3, nonfree source actions or other stabilizers.'),
 ('entropy-domain', ['analytic-entropy'],
  'The faithful bounded density on the actual tracial M81/UHF/weighted-ancilla receiver lies in the closed generator domain and has finite entropy but infinite entropy production. Faithfulness and zero kernel leakage do not control logarithmic tails. The declared trace weights, conditional marginal and EP conventions are retained; no arbitrary typeIII extension or maximal-domain classification follows.'),
 ('period-and-cable', ['analytic-period', 'analytic-af'],
  'Outward value and derivative bounds certify the declared complex inverse through strict Rouche inequalities; Newton alone is only a candidate. No actual marked Euler-to-curve/operator adapter follows. Cable memory derivative estimates hold at positive time on the actual form domain; retained constants fail the operator endpoint-flux domain. No bounded QHP block, integrable near-zero kernel, Volterra theorem or original energy/clock intertwiner is supplied.'),
 ('Gamma-runtime-correction', ['analytic-gamma'],
  'The full selected one-dimensional location Fisher score is finite exactly when alpha+a>2 in the declared domain. This is not an original81 observer/Fisher chart. A requested normalizer lower bound too strong for the available estimate now returns typed rejection; rejection means this estimate cannot certify the request, not that the true bound is false. The append-only corrected runtime preserves original and changed valid outputs and supersedes only the v1 assertion failure.'),
 ('recorder-alphabet', ['analytic-bits', 'integral-machine'],
  'The actual rational Gamma/Beta register interpreter is consumed by the source376 seven-rule recorder with exact N^2+7N overhead and retained nested REFINE. Rational registers form an unbounded alphabet; this is not finite native syntax, a physical iid clock or execution of a merely carried law register. Full arithmetic cost and finite-alphabet lowering remain.'),
 ('bounded-analytic-families', ['analytic-physical', 'analytic-npt'],
  'The curl contradictions concern two complete declared quadratic-y analytic families, not all nonconstant coefficients or higher-degree fields. The global NPT infimum is for the declared product family, not unrestricted M54 strict-NPT states. All original clock, geometry and conditional-marginal guards remain.')
]

GEOMETRY_RECEIVERS = {
 'conductor-resolution': 'The actual same-object eight-point residue etale algebra with its delta-weighted trace and the retained16 local Ext directions.',
 'theta': 'The actual intermediate degree9 cover h2(u,v)=(nu(u),v-psi(u)), degree8 psi, retained degree16 coefficient field and DGR boundary line bundle O(D).',
 'filtered-crystal': 'The actual transported rank6 Q3 lattice with determinant valuation62, original F,V data and chosen unimodular target lattice.',
 'moment': 'The actual torsion-retaining cotangent double with relation lattice diag(g,2g) for g=2,3,6.',
 'moment-homotopy': 'The same cotangent-double integral homotopy receiver and its diag(g,2g) torsion relation lattice.',
 'cubic': 'The inherited cubic flattening matrix along four specified tangential paths, with a4 orders2,3,5 and retained original marking.',
 'mixed': 'Component0 of the actual128-component degree6 number-field matrix with1168 columns, and the all128 two-column support scan.',
 'support': 'The actual double-sextic support slice Q=u^2+(l t+m z)u+c tz, B=uP2+B3 with lmc nonzero.',
 'cm19': 'The actual CM19 donor times the original RM-only target, with inherited Hom=0 and rank9 Neron-Severi factors.',
 'cm15': 'The chosen order-minus60 elliptic CM15 donor and the retained four-donor tensor with h22=0 and target character index2.',
 'cm11': 'The actual CM11 product of curves and the66-symbol language generated by L0,...,L10 and A=yP-yQ.',
 'conic': 'The smooth finite double sextic V^2+u^6=tz(t^2-z^2)(t^2-4z^2), its ample h, fiber class F and catalog curve116.',
 'prym': 'The literal Theory421 C49 radical function field and its compact normalization over u=s^3, with retained original98 ribbon obligations.',
 'octic': 'The central signed Fermat octic, all15 coordinate-pairing plane languages, and the actual e=f=1 non-complete-intersection cycles S±.'
}

def main():
    assert sys.argv[1:] == ['--admit-reviewed-root-decisions']
    reviews = [pin(D / p) for p in ['review-root-geometry/advisory-v1.json', 'review-analytic-ih/review-v1.json']]
    correction = pin(D / 'root/runtime-corrections/gamma-validation-v1.json')
    qual = put('receiver-qualifications-v1.json', authority(dict(
        schema='Theory432RootReceiverQualifications-v1',
        decisions=[dict(id=i, record_ids=['t432-'+r for r in ids], tests=[], decision=d) for i,ids,d in QUALIFICATIONS],
        independent_reviews=reviews, runtime_correction=correction)))
    rows = []
    for role, fs in FILES.items():
        p = pin(D / fs['records'])
        for i, r in enumerate(read(p['path'])['records']):
            rows.append(dict(id=r['id'], decision='ADMIT-SCOPED-WITH-RECEIVER-QUALIFICATIONS', historical_candidate=dict(manifest=p, json_pointer='/records/'+str(i), full_record_preserved=True)))
    assert len(rows) == 37
    math = put('mathematical-adjudication-v1.json', authority(dict(
        schema='Theory432MathematicalAdjudication-v1', status='ADMITTED-WITH-EXPLICIT-QUALIFICATIONS',
        method='Root receiver-local review of the frozen derivations, actual source hypotheses, independent changed reconstructions, hostile controls and retained residuals; advisory agreement itself confers no authority.',
        records=rows, receiver_qualifications=qual, independent_reviews=reviews, runtime_correction=correction,
        full_original_parent_closures=0, new_native_rules=0, new_native_interfaces=0, new_formal_proofs=0,
        source_novelty='Receiver-local constructions, source theorems, bounded computations and written proofs remain distinct. No external priority certification or general Hodge algebraicity claim.')))
    a = read('campaign-code/theory432/publication-engineering/root-inputs-v1/normalization-admission-template.json')
    a.update(root_adjudicated=True, adjudicated_by='root', receiver_qualifications=qual, mathematical_adjudication=math, independent_reviews=reviews)
    for r in rows:
        ident = r['id']
        a['record_families'][ident] = dict(id=ident, kind='software' if ident=='t432-root-Pham-equations-pairing-trajectory' else 'mathematical')
    groups = [
      (['root-Pham-marked-integral-cycle-constructor','root-fixed-plane-geometric-primitivity'], 'Pham-geometric-integral-constructor'),
      (['root-C49-literal-Q8-and-full144-cover','geometry-prym'], 'C49-literal-Q8-cover'),
      (['root-CM15-explicit-order-minus60-graph','geometry-cm15'], 'CM15-explicit-order-minus60-graph'),
      (['geometry-moment','geometry-moment-homotopy'], 'cotangent-torsion-relation-lattice'),
      (['integral-localization','integral-postnikov'], 'Gysin-marked-chain-A2-comparisons')]
    for ids,name in groups:
        for ident in ids:
            a['record_families']['t432-'+ident] = dict(id='t432-'+name, kind='mathematical')
    a['record_overrides'] = {r['id']: dict(callable_services=[]) for r in rows}
    services = {
      't432-root-Pham-marked-integral-cycle-constructor': ['t432-Pham-integral-cycle-constructor-checked-v1'],
      't432-root-CM15-explicit-order-minus60-graph': ['t432-CM15-explicit-donor-graph-checked-v1'],
      't432-root-Pham-equations-pairing-trajectory': ['t432-Pham-equations-pairing-pipeline-checked-v1']}
    for short in ['period','cm','entropy','af','gamma','pd','physical','bits','npt']:
        services['t432-analytic-'+short] = ['t432-'+short+'-checked-v1']
    actual = [r['id'] for p in ['root/candidate-contracts-v1.json','root/analytic-service-contracts-v3.json'] for r in read(str((D/p).relative_to(ROOT)))['contracts']]
    assert sorted(v for ids in services.values() for v in ids) == sorted(actual)
    for ident,ids in services.items():
        a['record_overrides'][ident]['callable_services'] = ids
    for short,receiver in GEOMETRY_RECEIVERS.items():
        a['record_overrides']['t432-geometry-'+short]['actual_receiver'] = receiver
    a['record_overrides']['t432-analytic-cm']['remaining_operand'] = 'The reviewed quotient and divisor identification is now a completed local input. Six explicit rational projective surface coordinates, original deleted-divisor/dynamics/clock and the full old Jacobian basis remain. The completed original CM3-to-Prym U and corrected divisor marking GU are retained; CM15 order-minus60 and character index2 remain separate.'
    for k in ['remaining_operand','next_exact_test']:
        a['record_overrides']['t432-geometry-cm15'][k] = 'Use the independently reviewed actual CM15 donor graph to address the character index2, primitive target cycle, ordered nonzero four-cup and original markings; h22=0 of the retained tensor is unchanged.'
    a['record_overrides']['t432-analytic-gamma']['additional_evidence'] = [correction, pin(D/'root/analytic-service-contracts-v3.json')]
    a['record_overrides']['t432-geometry-octic']['additional_evidence'] = [reviews[0]]
    put('normalization-admission-v1.json', a)
    families = set(x['id'] for x in a['record_families'].values())
    assert len(families)==32
    print(json.dumps(dict(status='ROOT-ADJUDICATED', records=37, canonical_families=32, mathematical_families=31, software_families=1, independent_reviews=reviews), indent=2))

if __name__ == '__main__':
    main()

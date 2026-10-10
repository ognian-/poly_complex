"""Serialize root-reviewed coverage and mathematical phase records.

The selected receiver conclusions are root decisions. This script only checks
conservation and writes append-only evidence; it never promotes search output.
"""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]


def read(p):
    return json.loads((R / p).read_bytes())


def pin(p):
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())


def freeze(p, x):
    b = (json.dumps(x, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()
    f = R / p
    f.parent.mkdir(parents=True, exist_ok=True)
    if f.exists():
        assert f.read_bytes() == b, p
    else:
        f.write_bytes(b)
    return pin(p)


inventory_path = 'campaign-code/theory369/root/operative-inventory-v1.json'
inv = read(inventory_path)
original = {(x['commitment_id'], x['facet_id']): i
            for i, x in enumerate(inv['incidences'])}
assert len(original) == 1035
ap = 'campaign-code/theory369/analytic/coverage-addendum/individual-coverage-feedback-v1.json'
ip = 'campaign-code/theory369/integral-history/coverage-addendum/operative-parent-facet-feedback-v1.json'
gp = 'campaign-code/theory369/geometry/coverage-addendum/individual-coverage-feedback-v1.json'
a, inte, g = read(ap), read(ip), read(gp)
repairs = pin('campaign-code/theory369/review/continuity/mathematical-qualifications-v1.md')
rows = []
for i, x in enumerate(a['operative_parent_facet_feedback']):
    key = x['commitment_id'], x['facet_id']
    assert x['full_inherited_binding'] == inv['incidences'][original[key]]
    individual = a['individual_facets'][x['individual_facet_pass_index']]
    rows.append(dict(commitment_id=key[0], facet_id=key[1], lane='analytic',
        actual_feedback=dict(manifest=pin(ap), json_pointer=f'/operative_parent_facet_feedback/{i}'),
        individual_question=individual['literal_current_question'],
        receiver_local_result=x['receiver_local_feedback'],
        next_probe=individual['individual_changed_input_argument_or_prospective_probe'],
        missing_operand=individual['exact_missing_registered_producer'],
        original_binding_pointer=f'/incidences/{original[key]}',
        root_disposition='accepted guarded investigation; target/native bridge remains pending',
        append_only_qualifications=repairs, full_parent_closed=False,
        native_execution_inferred=False, automatic_promotions=0))
for i, x in enumerate(inte['records']):
    key = x['parent'], x['facet_id']
    assert x['full_original_operative_incidence'] == inv['incidences'][original[key]]
    rows.append(dict(commitment_id=key[0], facet_id=key[1], lane='integral-history',
        actual_feedback=dict(manifest=pin(ip), json_pointer=f'/records/{i}'),
        individual_feedback=x['individual_substantive_facet_pass_ref'],
        receiver_local_result=x['specific_feedback'], next_probe=x['specific_new_probe'],
        original_binding_pointer=f'/incidences/{original[key]}',
        root_disposition='accepted guarded source/receiver investigation; local constructor flags do not close targets',
        append_only_qualifications=repairs, full_parent_closed=False,
        native_execution_inferred=False, automatic_promotions=0))
for i, f in enumerate(g['facets']):
    for j, x in enumerate(f['bindings']):
        key = x['commitment_id'], f['facet_id']
        old = inv['incidences'][original[key]]
        try:
            guards = json.loads(old['guards']) if isinstance(old['guards'], str) else old['guards']
        except ValueError:
            guards = old['guards']
        assert x['exact_full_operative_guard'] == guards
        assert x['exact_full_operative_remaining_operand'] == old['remaining_operand']
        rows.append(dict(commitment_id=key[0], facet_id=key[1], lane='geometry',
            actual_feedback=dict(manifest=pin(gp), json_pointer=f'/facets/{i}/bindings/{j}'),
            individual_question=f['current_individual_mathematical_question'],
            receiver_local_result=f['relevant_new_source_or_changed_input_investigation'],
            next_probe=f['prospective_exact_probe'],
            missing_operand=f['concrete_missing_registered_producer'],
            original_binding_pointer=f'/incidences/{original[key]}',
            root_disposition='accepted changed-input investigation; the named target probe is prospective',
            append_only_qualifications=repairs, full_parent_closed=False,
            native_execution_inferred=False, automatic_promotions=0))
assert len(rows) == 1035 and {(x['commitment_id'], x['facet_id']) for x in rows} == set(original)
assert len({x['commitment_id'] for x in rows}) == 63
assert len({x['facet_id'] for x in rows}) == 228
rows.sort(key=lambda x: (x['commitment_id'], x['facet_id']))
coverage = freeze('campaign-code/theory369/root/complete-receiver-coverage-v1.json', dict(
    schema='Theory369RootCompleteReceiverCoverage-v1', adjudicated_by='root',
    status='ACCEPTED-WITH-APPEND-ONLY-QUALIFICATIONS',
    original_inventory=pin(inventory_path), original_scope=pin('campaign-code/theory369/execution-scope-v1.json'),
    independent_review=pin('campaign-code/theory369/review/continuity/advisory-v1.json'),
    admitted_records_manifest=pin('atlas-deltas/theory369/reviewed-frontier-manifest-v3.json'),
    authority='Individual guarded mathematical/source investigations accepted; broad target probes are not claimed executed.',
    counts=dict(parents=63, facets=228, bindings=1035, individual_authored_passes=319,
                historical_variants_preserved=1508, source_actions_retained=46),
    all_original_completion_tests_pending=True, broad_parent_closures=0,
    automatic_promotions=0, rows=rows))

halos = [pin('campaign-code/theory369/review/geometry/conditioned-Hodge-Kahler-halo-v1.json'),
         pin('campaign-code/theory369/review/integral/discrete-lie-conditioned-halo-v1.json'),
         pin('campaign-code/theory369/review/integral/condensed-perfectoid-conditioned-halo-v1.json')]
freeze('halo-deltas/theory369/manifest.json', dict(schema='Theory369RootBenchmarkHalo-v1',
    blind=pin('campaign-code/theory369/blind/advisory-v1.json'),
    blind_root_adjudication=pin('campaign-code/theory369/blind/root-adjudication-v1.json'),
    conditioned_advisories=halos, adjudicated_by='root', automatic_promotions=0,
    clients=['Hodge', 'categorical-Kahler', 'discrete-Lie', 'condensed-perfectoid'],
    hard_gates=15, hard_gates_closed=0,
    benchmark_registry_unchanged='benchmark-registry-v31.json',
    root_conclusions=[
      'Hodge: actual CM11 cycle and seven full-chart first-order seeds are producers/targets to investigate, not marked standing target cycles.',
      'Categorical Kahler: actual spin moment graph has Maslov4 and a guarded source b0 lead; quilt/disk/response maps remain absent.',
      'Discrete Lie: signed finite rank7 UCP twirl is actual but supplies neither characteristic-zero arithmeticity nor boundary/building maps.',
      'Condensed perfectoid: finite filtered nonsplit example and specialization are exact; no geometric Nygaard or solid-limit bridge.'],
    typed_deep_trigger='Actual spin graph topology corrects Maslov premise; original analytic/Floer obligations remain guarded.',
    residual_asts_preserved_in_advisories=True))

groups = [
 ('Full group, signed finite twirl and normal-state RDIC',
  ['campaign-code/theory369/analytic/proof-v1.md', 'campaign-code/theory369/review/integral/twirl/finite-UCP-Gamma-entropy-proof-v1.md', 'campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md'],
  'The actual full free-group/torus receiver retains its noncommuting fixed algebra. The signed rank7 finite representation instead gives a scalar UCP twirl and exact literal-Gamma decay. Fejer relative entropy converges for every normal finite-tracial density; upper-bounded states admit an explicit modulus allowing zeros.',
  'Construct actual original81/group/finite state and expectation CP correspondences. No faithful Mat81 embedding follows; no unrestricted unbounded stopping rate is supplied.'),
 ('Gamma laws, contact spectrum and Mellin interfaces',
  ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/review/continuity/finite-Gamma-sum-Mellin-qualification-v1.md'],
  'The literal Gamma clock has infinite mean; its independent damped Stein model and tilted-jump sampler are distinct. Contact heat has a joint spectral crossover and strict cusp threshold. Finite independent Gamma sums have product Laplace transforms and a Dirichlet-weighted Mellin factorization.',
  'Bind the original density/CDF/score/Mellin and effective approximation certificates. Compact Laplace control cannot bound tails or moments. Arithmetic EulerGamma remains separate from the clock.'),
 ('Theta, ruled jets and the spin moment correspondence',
  ['campaign-code/theory369/geometry/nielsen-square-spin-and-integral-fibre-proof-v2.md','campaign-code/theory369/analytic/proof-v1.md'],
  'The actual normalized Nielsen isomorphism transports a square line while changing its preferred root by a base2torsion choice. Full fibre-square jets retain lower branch terms, determinant3R and cokernel O/(w)+O/(w²). The spin moment graph has Maslov4 and the declared signed symplectic form.',
  'Supply global retained-choice and categorical/Floer response maps. Smooth circle gauges are not proper elliptic algebraic units; negative ruled degrees exclude the proposed logCY premise.'),
 ('CM11 cycle producer and literal cubic successor seeds',
  ['campaign-code/theory369/geometry/pure-CM11-four-kernel-cycle-proof-v1.md','campaign-code/theory369/review/geometry/reconstruction-v1.md','campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json'],
  'Actual CM11 surface maps and divisor kernels give a proper codimension2 cycle with paired tensor support. The literal cubic full open Grassmann chart supplies three outside-directrix seeds mod4 and four mod9. The compact genus10 vertex swap retains the same stability chamber.',
  'Compute the CM11 Hodge group and saturated good-prime stabilizers; continue all seven exact Hensel seeds and test actual marked standing-target pairings. Source results and finite residues do not supply them.'),
 ('Integral power cones, bar chains and filtered Lie matching',
  ['campaign-code/theory369/integral-history/advisory-proof-v2.md','campaign-code/theory369/review/integral/filtered-Lie-reconstruction-v1.md'],
  'All-m signed power Smith formulas distinguish parity and3-divisibility. Explicit integral Koszul-to-bar maps split additively through degree4 and give1713 commuting tori. The corrected completed-Lie adjunction is positive-filtered with all monotone labels, admitting mixed weights.',
  'Construct original full95 naturality/homotopy/higher operations, actual fourth-cell extensions and equivariant comparisons. The additive contraction is not ZG-linear; filtered is not graded.'),
 ('Fold, EML, graph metrics, Work2 and filtered density guards',
  ['campaign-code/theory369/integral-history/advisory-proof-v2.md','campaign-code/theory369/root/real-algebraic-derivative-graph-metric-v1.md','campaign-code/theory369/review/graph/independent-reconstruction-v1.md','campaign-code/theory369/review/continuity/mathematical-qualifications-v1.md'],
  'Fine recorder histories separate old lumped states; actual one-step initialized arithmetic is bounded. Cubic-inverse derivative DAGs have smooth/Nash graphs of input dimension, with an induced positive metric dependent on retained presentation. Work2 has exact radius continuity witnesses. Nonconstant densities expose nested-bracket terms; weighted PDE forces have a true adjoint obstruction.',
  'Build presentation-aware metric/observer/state maps, actual forcing norms and corrected volume/connection brackets, sharp nonuniform Work2 and native recorder-chain comparisons. Horizontal lengths2,3 differ from generic vertical support0 and specialized length5.')]
# Preserve a missing optional named CM proof as an exact actual source packet reference.
for title, refs, result, debt in groups:
    for i,p in enumerate(refs):
        if not (R/p).exists():
            assert 'pure-CM11' in p, p
            refs[i]='campaign-code/theory369/geometry/advisory-candidates-v1.json'
works=[]
for i,(title,refs,result,debt) in enumerate(groups):
    wid=41899+i
    evidence=freeze(f'evidence/Theory369-work-{wid}-v1.json',dict(
        schema='Theory369MathematicalPhaseEvidence-v1', work_id=wid, title=title,
        root_result=result, remaining_operand=debt, evidence=[pin(p) for p in refs],
        complete_coverage=coverage, automatic_promotions=0,
        full_parent_closed=False, native_execution_added=False))
    md=f'# Work {wid}: {title}\n\nTheory369 root-adjudicated mathematical phase.\n\n{result}\n\n{debt}\n\nThe written result, exact receipt, imported source foundation and native construction authorities remain distinct. All original broader completion tests remain pending. Evidence: [{evidence["path"]}]({evidence["path"]}).\n'
    f=R/f'work-{wid}.md'
    if f.exists():assert f.read_text()==md
    else:f.write_text(md)
    works.append(dict(work=pin(f'work-{wid}.md'), evidence=evidence))
freeze('evidence/Theory369-campaign-checkpoint-manifest-v1.json',dict(
    schema='Theory369CampaignCheckpointManifest-v1', works=works,
    previous=pin('theory369-scoped-math-publication-v2.json'),
    current_publication=pin('theory369-scoped-math-publication-v3.json'),
    automatic_promotions=0, original_parents_pending=63))
print(json.dumps(dict(status='PASS',bindings=1035,works=len(works))))

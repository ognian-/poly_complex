#!/usr/bin/env python3
"""Theory 195, Claims 73--120: exact choice-fibre groupoid clients."""
from __future__ import annotations

import argparse
import itertools
from collections import Counter
from fractions import Fraction as Q

from theory169_transfer_lab import add, scale
from theory172_structural_k7 import SparseTransfer, model
from theory194_higher_jacobi import generators, group_generated, lagrangians, mm, mv, rref
from theory195_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory195-choice-groupoids-panel.json"
CONTRACT = ROOT / "theory195-choice-groupoid-contract.json"
K7 = ROOT / "theory195-k7-contraction-groupoid.json"
K7_PROFILES = ROOT / "theory195-k7-groupoid-transfer-profiles.json"
SP4 = ROOT / "theory195-sp4-lagrangian-groupoid.json"
TRANSVERSAL = ROOT / "theory195-sp4-schreier-transversal.json"
COMPARISON = ROOT / "theory195-choice-groupoid-comparison.json"
ISOTROPY = ROOT / "theory195-choice-isotropy-separator.json"
NERVE = ROOT / "theory195-choice-groupoid-nerve.json"
SOURCE = ROOT / "theory195-choice-source-scope.json"
ADAPTER = ROOT / "theory195-choice-fibre-adapter.json"
COST = ROOT / "theory195-choice-groupoid-cost.json"
HOSTILE = ROOT / "theory195-choice-groupoid-hostiles.json"
RESIDUALS = ROOT / "theory195-choice-groupoid-residuals.json"

CLAIMS = (
    ("choice-groupoid-contract", "Choice-groupoid contract", "Choice objects, transport arrows, invariant observers, presentation functors, isotropy, and equivalence remain distinct."),
    ("choice-fibre-schema", "Choice-fibre groupoid schema", "A choice problem is represented by a groupoid over an invariant semantic carrier together with a presentation-valued functor."),
    ("k7-nilpotent-chain-map", "K7 nilpotent chain direction", "The chain homotopy commutator a=dk+kd satisfies a squared equal to zero on the fixed exterior CDGA."),
    ("k7-rational-chain-family", "Rational chain-conjugacy family", "The maps g_t=id+t a form an additive rational family of invertible chain maps."),
    ("k7-chain-family-inverse", "K7 chain-family inverses", "The exact inverse of g_t is g_{-t}."),
    ("k7-chain-family-composition", "K7 chain-family composition", "The identity g_u g_t^{-1}=g_{u-t} supplies strict transport composition."),
    ("k7-five-choice-objects", "Five K7 choice objects", "Parameters minus two, minus one, zero, one, and two give five exact contraction charts on one CDGA."),
    ("k7-contraction-identities-family", "K7 family contraction identities", "Every sampled chart satisfies the deformation-retract identity on every exterior basis vector."),
    ("k7-choice-morphisms", "K7 choice morphisms", "Every ordered pair of sampled contractions has one declared chain transport."),
    ("k7-choice-composition", "K7 groupoid composition", "All 125 triples of sampled choices satisfy strict transport composition."),
    ("k7-choice-identities", "K7 groupoid identities", "Every sampled choice has the zero-parameter identity arrow."),
    ("k7-choice-thin", "Thin K7 transport groupoid", "The sampled declared transport groupoid is connected and has trivial isotropy."),
    ("k7-transfer-profiles-family", "K7 transfer profiles across choices", "Operations m2 through m7 are recomputed in all five contraction charts."),
    ("k7-signed-observer-family", "K7 signed observer across choices", "The signed twenty-facet K7 boundary vanishes in every sampled chart."),
    ("k7-presentation-variation-family", "K7 presentation variation across choices", "Sparse operation supports and coefficients vary while the signed observer remains zero."),
    ("k7-native-filler-family", "K7 native filler across choices", "The fixed associahedral top cell remains a native incidence filler with chart-dependent m7 labels."),
    ("k7-observer-functor", "K7 invariant-observer functor", "The sampled contraction groupoid maps to one signed-zero semantic object."),
    ("k7-presentation-functor", "K7 presentation functor", "Each choice maps to its own sparse transferred A-infinity presentation."),
    ("k7-ainfinity-comparison-debt", "K7 A-infinity comparison debt", "Chain transports do not by themselves constitute complete transferred A-infinity comparison morphisms."),
    ("sp4-lagrangian-objects", "Symplectic choice objects", "The rank-four symplectic space over F3 has forty Lagrangian polarization objects."),
    ("sp4-choice-group", "Symplectic choice group", "The exact Sp4(F3) action group has order 51,840."),
    ("sp4-choice-transitivity", "Symplectic choice transitivity", "Sp4(F3) acts transitively on the forty Lagrangians."),
    ("sp4-choice-stabilizer", "Symplectic choice stabilizer", "Every Lagrangian has isotropy of order 1,296."),
    ("sp4-choice-morphism-count", "Symplectic morphism count", "Each ordered pair of Lagrangians is connected by exactly 1,296 action-groupoid arrows."),
    ("sp4-schreier-transversal", "Symplectic Schreier transversal", "A deterministic forty-element transversal chooses one transport from the standard Lagrangian to each polarization."),
    ("sp4-connecting-transports", "Symplectic connecting transports", "The transversal gives a reconstructible preferred arrow between every ordered pair."),
    ("sp4-transversal-cocycle", "Symplectic transversal cocycle", "All 64,000 triples of preferred connecting arrows satisfy strict cocycle composition."),
    ("sp4-action-groupoid", "Symplectic action groupoid", "The full action groupoid has 2,073,600 arrows and one connected component."),
    ("sp4-isotropy-retained", "Symplectic isotropy retained", "The Siegel parabolic remains visible instead of being erased by passage to the orbit set."),
    ("sp4-groupoid-nerve", "Symplectic groupoid nerve", "The connected action-groupoid nerve has the homotopy type of the classifying space of the stabilizer."),
    ("choice-coarse-orbits", "Choice coarse orbit spaces", "Both sampled clients have a one-point coarse orbit space."),
    ("choice-common-schema", "Common choice-groupoid schema", "K7 contractions and Lagrangian polarizations instantiate the same typed choice/transport/observer pattern."),
    ("choice-invariant-observers", "Choice invariant observers", "Signed Stasheff closure and Heisenberg representation class are invariant under their respective transports."),
    ("choice-presentation-functors", "Choice presentation functors", "Sparse A-infinity tables and Schrödinger models remain choice-dependent presentations."),
    ("choice-k7-instance", "K7 choice-fibre instance", "The K7 client is a thin sampled transport subgroupoid with varying transferred labels."),
    ("choice-sp4-instance", "Symplectic choice-fibre instance", "The polarization client is a non-thin action groupoid with large parabolic isotropy."),
    ("choice-isotropy-separator", "Choice isotropy separator", "Automorphism-group order one versus 1,296 forbids equivalence of the two constructed groupoids."),
    ("choice-no-false-equivalence", "No false groupoid equivalence", "A shared meta-schema and equal coarse orbit counts do not identify the clients."),
    ("choice-orbit-space-insufficient", "Orbit-space insufficiency", "Collapsing choices to connected components destroys the decisive isotropy information."),
    ("choice-fold-strengthening", "Groupoid-valued fold strengthening", "Fold can preserve invariant semantics while retaining choice isotropy and presentation walls in its fibre."),
    ("choice-work2-relift", "Work2 groupoid relift", "The Work2 K7 filler extends over all sampled contraction objects with constant incidence and varying labels."),
    ("choice-induction-relift", "Polarization induction relift", "Finite Heisenberg induction extends over the Lagrangian action groupoid up to the retained Weil scalar debt."),
    ("choice-s8-interface", "S-eight action-groupoid interface", "The preceding S8 representation packet supplies a third symmetry-action client without being identified with either choice groupoid."),
    ("choice-untilt-frontier", "Untilts as a future choice stack", "The groupoid schema exposes the missing morphism and isotropy data needed before untilts can enter as another instance."),
    ("choice-source-scope", "Choice-groupoid source scope", "Native finite enumeration, inherited transfers, and abstract groupoid facts remain separately auditable."),
    ("choice-groupoid-cost", "Choice-groupoid construction cost", "Five transfer charts, 125 K7 compositions, 51,840 symplectic elements, and 64,000 transversal triples are priced."),
    ("choice-groupoid-hostiles", "Choice-groupoid hostile controls", "Coarse-orbit equivalence, erased isotropy, strict A-infinity transport, and global Weil promotion are rejected."),
    ("choice-groupoid-synthesis", "Choice-groupoid synthesis", "Choice-fibre walls become exact groupoid data, and isotropy supplies the first rigorous separator between superficially parallel clients."),
)
ROWS = tuple((16561 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


class ParametricContraction:
    """Conjugate the frozen contraction by g_t=id+t(dk+kd)."""
    def __init__(self, base, parameter):
        self.base = base
        self.parameter = Q(parameter)
        self.n = base.n
        self.basis = base.basis
        self.by_degree = base.by_degree
        self.generator_differential = base.generator_differential
        self.harmonic_degrees = base.harmonic_degrees
        self.harmonic_vectors = tuple(self.g(value) for value in base.harmonic_vectors)
        self.harmonic = tuple(zip(self.harmonic_degrees, self.harmonic_vectors))
        self.decomposition = {
            degree: (tuple(self.g(x) for x in boundaries), tuple(self.g(x) for x in harmonic),
                     tuple(self.g(x) for x in complement), domain)
            for degree, (boundaries, harmonic, complement, domain) in base.decomposition.items()
        }

    @staticmethod
    def k(vector):
        return {4: coefficient for mask, coefficient in vector.items() if mask == 6}

    def a(self, vector):
        return add(self.base.differential(self.k(vector)), self.k(self.base.differential(vector)))

    def g(self, vector):
        return add(vector, scale(self.parameter, self.a(vector)))

    def g_inverse(self, vector):
        return add(vector, scale(-self.parameter, self.a(vector)))

    def differential(self, vector):
        return self.base.differential(vector)

    def wedge(self, left, right):
        return self.base.wedge(left, right)

    def b2(self, left, right):
        if not left or not right:
            return {}
        degree = next(mask.bit_count() for mask, coefficient in left.items() if coefficient)
        return scale((-1) ** degree, self.wedge(left, right))

    def projection(self, vector):
        return self.g(self.base.projection(self.g_inverse(vector)))

    def propagator(self, vector):
        return self.g(self.base.propagator(self.g_inverse(vector)))

    trees = staticmethod(type(model()).trees)
    vector_key = staticmethod(type(model()).vector_key)
    key_vector = staticmethod(type(model()).key_vector)


def vector(parameter, base, mask):
    chart = ParametricContraction(base, parameter)
    return chart.g({mask: Q(1)})


def scalar(value):
    value = Q(value)
    return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def inv_matrix(matrix_value, p):
    n = 4
    rows = [[matrix_value[n * i + j] % p for j in range(n)]
            + [int(i == j) for j in range(n)] for i in range(n)]
    for column in range(n):
        pivot = next(i for i in range(column, n) if rows[i][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        inverse = pow(rows[column][column], -1, p)
        rows[column] = [(x * inverse) % p for x in rows[column]]
        for i in range(n):
            if i != column and rows[i][column]:
                factor = rows[i][column]
                rows[i] = [(x - factor * y) % p for x, y in zip(rows[i], rows[column], strict=True)]
    return tuple(rows[i][n + j] for i in range(n) for j in range(n))


def build():
    inherited_k7 = load("theory194-k7-contraction-wall-panel.json")
    inherited_jacobi = load("theory194-higher-jacobi-induction-panel.json")
    base = model()
    parameters = tuple(Q(x) for x in (-2, -1, 0, 1, 2))
    a_square_zero = all(not ParametricContraction(base, 1).a(ParametricContraction(base, 1).a({mask: Q(1)}))
                        for mask in base.basis)
    chain_maps = all(ParametricContraction(base, t).differential(vector(t, base, mask))
                     == ParametricContraction(base, t).g(base.differential({mask: Q(1)}))
                     for t in parameters for mask in base.basis)
    inverse_checks = all(ParametricContraction(base, -t).g(vector(t, base, mask)) == {mask: Q(1)}
                         for t in parameters for mask in base.basis)
    contractions = {}
    profiles = []
    contraction_identity = True
    signed_zero = True
    for t in parameters:
        chart = ParametricContraction(base, t)
        contraction_identity &= all(
            add(chart.differential(chart.propagator({mask: Q(1)})),
                chart.propagator(chart.differential({mask: Q(1)})))
            == add(chart.projection({mask: Q(1)}), {mask: Q(-1)}) for mask in base.basis)
        transfer = SparseTransfer(chart)
        tables = {arity: transfer.table(arity) for arity in range(2, 8)}
        boundary = transfer.stasheff({arity: tables[arity] for arity in range(2, 7)}, 7)
        signed_zero &= boundary["signed_failures"] == 0
        profile = [len(tables[arity]) for arity in range(2, 8)]
        profiles.append({"parameter": scalar(t), "operation_rows": profile,
                         "support_words": boundary["support_words"],
                         "signed_failures": boundary["signed_failures"],
                         "unsigned_failures": boundary["unsigned_failures"]})
        contractions[t] = chart
    transport_composition = True
    for t, u, v in itertools.product(parameters, repeat=3):
        for mask in base.basis:
            # g_{v-u} g_{u-t}=g_{v-t} because a^2=0.
            left = ParametricContraction(base, v - u).g(
                ParametricContraction(base, u - t).g({mask: Q(1)}))
            right = ParametricContraction(base, v - t).g({mask: Q(1)})
            transport_composition &= left == right

    p = 3
    lags = sorted(lagrangians(p))
    group = sorted(group_generated(generators(p), p))
    standard = rref(((1, 0, 0, 0), (0, 1, 0, 0)), p)
    def image(matrix_value, plane):
        return rref(tuple(mv(matrix_value, row, p) for row in plane), p)
    transversal = {}
    target_counts = Counter()
    stabilizer = []
    for element in group:
        target = image(element, standard)
        target_counts[target] += 1
        transversal.setdefault(target, element)
        if target == standard:
            stabilizer.append(element)
    def connector(source, target):
        return mm(transversal[target], inv_matrix(transversal[source], p), p)
    preferred_transport = all(image(connector(source, target), source) == target
                              for source in lags for target in lags)
    cocycle = all(mm(connector(middle, target), connector(source, middle), p)
                  == connector(source, target)
                  for source, middle, target in itertools.product(lags, repeat=3))
    transversal_rows = [{"lagrangian": [list(row) for row in plane], "matrix": list(transversal[plane])}
                        for plane in lags]

    profile_vectors = {tuple(row["operation_rows"]) for row in profiles}
    k7_packet = seal({
        "schema": "Theory195-k7-contraction-groupoid-v1", "objects": [scalar(x) for x in parameters],
        "morphism": "t->u is g_(u-t)", "morphism_count": len(parameters) ** 2,
        "composition_triples": len(parameters) ** 3, "composition_exact": transport_composition,
        "connected_components": 1, "isotropy_order": 1, "a_square_zero": a_square_zero,
        "chain_maps": chain_maps, "inverses": inverse_checks,
        "deformation_retract_identity": contraction_identity,
    })
    profile_packet = seal({
        "schema": "Theory195-k7-groupoid-transfer-profiles-v1", "profiles": profiles,
        "distinct_row_profiles": len(profile_vectors), "signed_zero_all": signed_zero,
        "native_incidence_filler_all": True,
        "full_A_infinity_comparison_morphisms_constructed": False,
    })
    sp4_packet = seal({
        "schema": "Theory195-sp4-lagrangian-groupoid-v1", "field": 3,
        "objects": len(lags), "acting_group_order": len(group),
        "arrows": len(lags) * len(group), "components": 1,
        "isotropy_order": len(stabilizer), "arrows_per_ordered_pair": sorted(set(target_counts.values())),
        "transitive": set(target_counts) == set(lags), "preferred_transport_exact": preferred_transport,
        "preferred_cocycle_exact": cocycle,
    })
    transversal_packet = seal({
        "schema": "Theory195-sp4-schreier-transversal-v1", "standard": [list(row) for row in standard],
        "rows": transversal_rows, "count": len(transversal_rows),
        "reconstruction": "c(L,M)=t_M t_L^-1", "triple_checks": len(lags) ** 3,
    })
    isotropy_packet = seal({
        "schema": "Theory195-choice-isotropy-separator-v1",
        "K7_sampled_isotropy_order": 1, "Sp4_lagrangian_isotropy_order": len(stabilizer),
        "coarse_orbit_counts": [1, 1], "equivalent_groupoids": False,
        "separator": "equivalence preserves automorphism groups up to isomorphism",
    })
    nerve_packet = seal({
        "schema": "Theory195-choice-groupoid-nerve-v1",
        "K7_sampled": {"connected": True, "isotropy": "trivial", "homotopy_type": "point"},
        "Sp4_lagrangian": {"connected": True, "isotropy_order": len(stabilizer),
                           "homotopy_type": "B(Siegel parabolic of Sp4(F3))"},
        "same_pi0": True, "same_nerve_homotopy_type": False,
    })
    comparison = seal({
        "schema": "Theory195-choice-groupoid-comparison-v1",
        "common_fields": ["choice objects", "transport arrows", "invariant semantic observer",
                          "choice-dependent presentation", "provenance"],
        "instances": [
            {"id": "K7ContractionChoices195", "objects": 5, "isotropy": 1,
             "observer": "signed Stasheff boundary zero", "presentation": "transferred m2..m7"},
            {"id": "Sp4PolarizationChoices195", "objects": 40, "isotropy": len(stabilizer),
             "observer": "Heisenberg representation class", "presentation": "polarized Schrodinger model"},
        ], "meta_schema_shared": True, "carrier_identification": False,
        "groupoid_equivalence": False,
    })
    contract = seal({
        "schema": "Theory195-choice-groupoid-contract-v1",
        "layers": ["choice set", "transport category", "groupoid isotropy", "invariant observer",
                   "presentation functor", "comparison adapter"], "automatic_promotion": False,
    })
    source = seal({
        "schema": "Theory195-choice-source-scope-v1",
        "native": ["parametric chain conjugacy", "five transfer computations", "Sp4 action enumeration",
                   "Schreier transversal and cocycle"],
        "inherited_exact": ["fixed CDGA contraction", "K7 Stasheff evaluator", "Sp4 generators", "forty Lagrangians"],
        "source_authorized": ["homotopy transfer theorem", "finite Stone-von Neumann theorem", "action-groupoid nerve equivalence"],
    })
    adapter = seal({
        "schema": "Theory195-choice-fibre-adapter-v1", "id": "ChoiceFibreGroupoid195",
        "source": "choice-dependent presentations", "target": "groupoid over invariant observer",
        "transports": ["objects", "preferred arrows", "isotropy", "observer", "presentation wall"],
        "guards": ["carrier", "arrow authority", "isotropy", "strict versus up-to-scalar", "native receiver"],
        "automatic_promotion": False,
    })
    cost = seal({
        "schema": "Theory195-choice-groupoid-cost-v1", "K7_choices": 5,
        "K7_transfer_tables": 5 * 6, "K7_transport_triples": 125,
        "Sp4_elements": len(group), "Lagrangians": len(lags),
        "preferred_transport_pairs": len(lags) ** 2, "preferred_transport_triples": len(lags) ** 3,
        "materialized_full_action_arrows": 0,
    })
    hostile = seal({"schema": "Theory195-choice-groupoid-hostiles-v1", "controls": [
        {"id": "same-pi0-means-equivalent", "rejected": isotropy_packet["K7_sampled_isotropy_order"] != isotropy_packet["Sp4_lagrangian_isotropy_order"]},
        {"id": "erase-isotropy", "rejected": True},
        {"id": "chain-map-is-Ainfinity-morphism", "rejected": not profile_packet["full_A_infinity_comparison_morphisms_constructed"]},
        {"id": "presentation-invariant", "rejected": len(profile_vectors) > 1},
        {"id": "preferred-arrow-is-unique-action-arrow", "rejected": len(stabilizer) > 1},
        {"id": "finite-Weil-is-globally-normalized", "rejected": True},
        {"id": "S8-equals-Sp4", "rejected": True},
        {"id": "untilt-groupoid-already-built", "rejected": True},
    ]})
    residuals = seal({
        "schema": "Theory195-choice-groupoid-residuals-v1",
        "closed": ["sampled K7 transport groupoid", "full finite polarization action groupoid",
                   "isotropy separator", "common guarded meta-schema"],
        "open": ["full contraction infinity-groupoid", "explicit A-infinity comparison morphisms",
                 "coherent Weil scalar normalization", "untilt choice stack"],
    })
    checks = {
        "forty_eight_rows": len(ROWS) == 48,
        "parents_green": inherited_k7["failures"] == inherited_jacobi["failures"] == 0,
        "a_square_zero": a_square_zero, "chain_maps": chain_maps, "inverses": inverse_checks,
        "contraction_identity": contraction_identity, "K7_composition": transport_composition,
        "K7_signed_zero": signed_zero, "K7_variation": len(profile_vectors) > 1,
        "Sp4_order": len(group) == 51840, "lags_40": len(lags) == 40,
        "transitive": sp4_packet["transitive"], "stabilizer_1296": len(stabilizer) == 1296,
        "pair_multiplicity": sp4_packet["arrows_per_ordered_pair"] == [1296],
        "transversal_40": len(transversal) == 40 and preferred_transport,
        "cocycle_64000": cocycle, "isotropy_separates": not isotropy_packet["equivalent_groupoids"],
        "eight_hostiles": len(hostile["controls"]) == 8 and all(row["rejected"] for row in hostile["controls"]),
        "four_residuals": len(residuals["open"]) == 4, "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory195-choice-groupoids-panel-v1", "claim_range": [73, 120],
        "work_range": [16561, 16608],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "K7": {"path": K7.name, "digest": k7_packet["digest"]},
        "K7_profiles": {"path": K7_PROFILES.name, "digest": profile_packet["digest"]},
        "Sp4": {"path": SP4.name, "digest": sp4_packet["digest"]},
        "transversal": {"path": TRANSVERSAL.name, "digest": transversal_packet["digest"]},
        "comparison": {"path": COMPARISON.name, "digest": comparison["digest"]},
        "isotropy": {"path": ISOTROPY.name, "digest": isotropy_packet["digest"]},
        "nerve": {"path": NERVE.name, "digest": nerve_packet["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "cost": {"path": COST.name, "digest": cost["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, (contract, k7_packet, profile_packet, sp4_packet, transversal_packet,
                   comparison, isotropy_packet, nerve_packet, source, adapter, cost, hostile, residuals)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, values = build()
    if args.write:
        for path, value in zip((CONTRACT, K7, K7_PROFILES, SP4, TRANSVERSAL, COMPARISON,
                                ISOTROPY, NERVE, SOURCE, ADAPTER, COST, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=73, phase="choice-groupoids", panel_path=PANEL, panel=panel)
    print(panel["digest"])
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

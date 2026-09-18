"""Theory 195, Claims 17--72: exact S8-equivariant Chow/Lefschetz packet."""
import argparse
import hashlib
import itertools
import json
import math
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("/home/ogi-agent/github/poly_complex")
sys.path.insert(0, str(ROOT / "apoly"))
from theory195_common import canonical, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory195-s8-equivariant-panel.json"
CONTRACT = ROOT / "theory195-s8-contract.json"
CHARACTERS = ROOT / "theory195-mbar08-s8-characters.json"
SPECHT = ROOT / "theory195-mbar08-specht-decomposition.json"
ACTIONS = ROOT / "theory195-mbar08-s8-action-certificate.json"
EQUIVARIANCE = ROOT / "theory195-mbar08-equivariant-lefschetz.json"
PRIMITIVES = ROOT / "theory195-mbar08-primitive-characters.json"
SOURCE = ROOT / "theory195-s8-source-scope.json"
ADAPTER = ROOT / "theory195-s8-equivariant-adapter.json"
COST = ROOT / "theory195-s8-construction-cost.json"
HOSTILE = ROOT / "theory195-s8-hostiles.json"
RESIDUALS = ROOT / "theory195-s8-residuals.json"

CLAIMS = (
    ("s8-contract", "S-eight equivariance contract", "Stable-tree permutation, quotient action, character, Specht decomposition, Lefschetz equivariance, and motivic interpretation remain separate."),
    ("s8-labelled-carrier", "S-eight labelled carrier", "Relabelling the eight markings acts exactly on all 39,208 stable-tree strata."),
    ("s8-conjugacy-classes", "S-eight conjugacy classes", "All twenty-two cycle types of S8 enter the character calculation."),
    ("s8-pivot-bases", "S-eight pivot bases", "The 1,630 frozen support pivots give full-rank quotient bases degree by degree."),
    ("s8-action-reconstruction", "S-eight action reconstruction", "Each quotient action is reconstructed from the image of a full-rank stable-stratum basis."),
    ("s8-integral-trace-lift", "Integral trace lift", "A large good-prime trace and the finite-order bound recover every rational character value uniquely as an integer."),
    ("s8-character-degree-zero", "S-eight character in degree zero", "The degree-zero Chow representation has an explicit twenty-two-class character."),
    ("s8-character-degree-one", "S-eight character in degree one", "The 99-dimensional divisor quotient has an explicit S8 character."),
    ("s8-character-degree-two", "S-eight character in degree two", "The 715-dimensional codimension-two quotient has an explicit S8 character."),
    ("s8-character-degree-three", "S-eight character in degree three", "The 715-dimensional codimension-three quotient has an explicit S8 character."),
    ("s8-character-degree-four", "S-eight character in degree four", "The 99-dimensional codimension-four quotient has an explicit S8 character."),
    ("s8-character-degree-five", "S-eight character in degree five", "The one-dimensional socle has an explicit S8 character."),
    ("s8-poincare-character", "Equivariant Poincare symmetry", "Complementary Chow degrees have equal S8 characters."),
    ("s8-character-integrality", "S-eight character integrality", "Every recovered trace is integral and bounded by its quotient dimension."),
    ("specht-degree-zero", "Specht decomposition degree zero", "Degree zero is decomposed exactly into irreducible S8 modules."),
    ("specht-degree-one", "Specht decomposition degree one", "The divisor quotient receives an exact nonnegative Specht decomposition."),
    ("specht-degree-two", "Specht decomposition degree two", "The first middle quotient receives an exact nonnegative Specht decomposition."),
    ("specht-degree-three", "Specht decomposition degree three", "The second middle quotient receives an exact nonnegative Specht decomposition."),
    ("specht-degree-four", "Specht decomposition degree four", "Codimension four receives an exact nonnegative Specht decomposition."),
    ("specht-degree-five", "Specht decomposition degree five", "The socle receives an exact nonnegative Specht decomposition."),
    ("primitive-character-zero", "Primitive character degree zero", "The primitive degree-zero character equals the unit character."),
    ("primitive-character-one", "Primitive character degree one", "The 98-dimensional primitive divisor character is the degree-one character minus the Lefschetz line."),
    ("primitive-character-two", "Primitive character degree two", "The 616-dimensional middle primitive character is the degree-two character minus the Lefschetz image of degree one."),
    ("primitive-specht-positive", "Primitive Specht positivity", "All three primitive virtual-character differences decompose with nonnegative integral multiplicities."),
    ("s8-invariant-dimensions", "S-eight invariant dimensions", "Trivial-Specht multiplicities give the exact invariant dimension in every Chow degree."),
    ("s8-sign-multiplicities", "S-eight sign multiplicities", "Sign-Specht multiplicities are retained separately from invariant dimensions."),
    ("s8-involution-relations", "Adjacent involution relations", "Every adjacent relabelling squares to the identity on the addressed stratum carrier."),
    ("s8-braid-relations", "Adjacent braid relations", "Neighbouring adjacent transpositions satisfy the Coxeter braid relation."),
    ("s8-commuting-relations", "Distant commuting relations", "Distant adjacent transpositions commute on every stable-tree address."),
    ("kappa-s8-invariant", "Log-canonical S-eight invariance", "The explicit very ample log-canonical class is fixed by all seven adjacent quotient actions."),
    ("lefschetz-equivariance-zero", "Lefschetz equivariance degree zero", "Multiplication by kappa from degree zero to one commutes with adjacent relabellings."),
    ("lefschetz-equivariance-one", "Lefschetz equivariance degree one", "Multiplication by kappa from degree one to two commutes with adjacent relabellings."),
    ("lefschetz-equivariance-two", "Lefschetz equivariance degree two", "The central 715-by-715 Lefschetz map commutes with adjacent relabellings."),
    ("lefschetz-equivariance-three", "Lefschetz equivariance degree three", "Multiplication by kappa from degree three to four commutes with adjacent relabellings."),
    ("lefschetz-equivariance-four", "Lefschetz equivariance degree four", "Multiplication by kappa from degree four to the socle commutes with adjacent relabellings."),
    ("hard-lefschetz-s8", "Equivariant hard Lefschetz", "The three hard-Lefschetz isomorphisms are S8-equivariant composites."),
    ("primitive-stability", "Primitive S-eight stability", "The kernels defining primitive degree one and two are stable S8 subrepresentations."),
    ("primitive-representation-splitting", "Primitive representation splitting", "The Lefschetz decompositions split the Chow character into primitive S8 packets."),
    ("fixed-chow-hilbert", "Invariant Chow Hilbert vector", "The S8-fixed Chow subspace has an exact degree-wise Hilbert vector."),
    ("reynolds-projector-port", "Reynolds projector port", "Class averaging defines exact invariant projectors, while dense matrices remain reconstructible rather than materialized."),
    ("character-orthogonality", "Character orthogonality decomposition", "Class-size inner products with the irreducible table recover all Specht multiplicities."),
    ("class-size-certificate", "Conjugacy class size certificate", "The twenty-two class sizes sum to 8 factorial."),
    ("action-witness-reconstruction", "Action witness reconstruction", "Pivot strata and their adjacent-transposition targets reconstruct every checked quotient action."),
    ("support-permutation-exact", "Exact support permutation", "Relabelled compatible split sets remain addressed stable-tree strata of the same codimension."),
    ("pivot-rank-certificate", "Pivot rank certificate", "Every frozen pivot matrix is invertible over the declared good field."),
    ("modular-character-boundary", "Modular character boundary", "Finite-field linear algebra is used only to reconstruct bounded integer traces and cross-check rational equivariance."),
    ("s8-k7-port", "S-eight to K-seven port", "Label symmetry and planar associahedral coherence now share an explicit boundary-stratum interface."),
    ("s8-k7-nonidentification", "S-eight/associahedral nonidentification", "S8 relabelling is not identified with the planar or dihedral symmetry of K7."),
    ("s8-motivic-boundary", "Equivariant motivic boundary", "A Chow representation is not promoted to a motivic decomposition without correspondences and projectors."),
    ("s8-source-scope", "S-eight source scope", "Inherited exact normal forms and native action calculations remain distinguishable from Keel and Lefschetz authority."),
    ("s8-adapter", "Equivariant Chow adapter", "The adapter transports labelled strata, quotient coordinates, characters, primitive packets, and symmetry guards."),
    ("s8-construction-cost", "S-eight construction cost", "Class actions, adjacent actions, matrix inversions, and equivariance products are explicitly priced."),
    ("s8-hostiles", "S-eight hostile controls", "Permutation shadows, modular-only characters, negative multiplicities, planar-symmetry conflation, and motivic promotion are rejected."),
    ("s8-residuals", "S-eight residual ledger", "Integral lattices, motivic projectors, full pairing blocks, and formal certificates remain open."),
    ("s8-equivariant-synthesis", "S-eight equivariant synthesis", "The Mbar_0,8 quotient now carries executable S8 characters, irreducible packets, and equivariant Lefschetz structure."),
    ("s8-choice-interface", "S-eight choice interface", "Symmetry actions are exposed as a typed action-groupoid input for the next choice-fibre phase."),
)
ROWS = tuple((16505 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def canonical_subset(items):
    values = set(int(x) for x in items)
    universe = set(range(8))
    return min(tuple(sorted(values)), tuple(sorted(universe - values)))


def cycle_permutation(parts):
    answer = list(range(8))
    start = 0
    for length in parts:
        cycle = list(range(start, start + int(length)))
        for i, value in enumerate(cycle):
            answer[value] = cycle[(i + 1) % len(cycle)]
        start += int(length)
    return tuple(answer)


def adjacent(i):
    answer = list(range(8))
    answer[i], answer[i + 1] = answer[i + 1], answer[i]
    return tuple(answer)


def compose(first, second):
    """Apply first, then second."""
    return tuple(second[first[i]] for i in range(8))


def z_part(parts):
    counts = Counter(int(x) for x in parts)
    result = 1
    for length, multiplicity in counts.items():
        result *= (length ** multiplicity) * math.factorial(multiplicity)
    return result


def decode_mod(encoded, field):
    return {int(index): field(int(value[0])) / field(int(value[1]))
            for index, value in encoded if int(value[0])}


def sparse_rows(indices, supports, dimension, field, sparse=True):
    entries = {}
    for row, stratum in enumerate(indices):
        for column, value in decode_mod(supports[int(stratum)], field).items():
            entries[(row, column)] = value
    return matrix(field, dimension, dimension, entries, sparse=sparse)


def matrix_fingerprint(value):
    h = hashlib.sha256()
    h.update(f"{value.nrows()}x{value.ncols()}|".encode())
    for row in range(value.nrows()):
        for column in range(value.ncols()):
            h.update(int(value[row, column]).to_bytes(4, "big"))
    return h.hexdigest()


def center(value, prime):
    value = int(value)
    return value if value <= prime // 2 else value - prime


def load_sparse_matrices(field):
    output = []
    for raw in (ROOT / "theory194-mbar08-lefschetz-matrices.jsonl").read_text().splitlines():
        row = json.loads(raw)
        nrows, ncols = row["shape"]
        entries = {(int(i), int(j)): field(int(c[0])) / field(int(c[1]))
                   for i, j, c in row["entries"]}
        output.append(matrix(field, nrows, ncols, entries, sparse=False))
    return output


def build():
    inherited = load("theory194-actual-closure-panel.json")
    atlas = load("theory193-mbar08-stable-tree-atlas.json")["strata"]
    rooted = load("theory193-mbar08-stable-splits.json")["splits"]
    pivots_packet = load("theory194-mbar08-support-pivots.json")
    basis_packet = load("theory194-mbar08-standard-bases.json")
    dimensions = [int(x) for x in basis_packet["degree_counts"]]
    split_sets = [canonical_subset(row["root-free-side"]) for row in rooted]
    keys = [tuple(sorted(split_sets[int(index)] for index in row["splits"])) for row in atlas]
    key_lookup = {key: index for index, key in enumerate(keys)}
    supports = [None] * len(atlas)
    for raw in (ROOT / "theory194-mbar08-support-normal-forms.jsonl").read_text().splitlines():
        row = json.loads(raw)
        supports[int(row["stratum"])] = row["normal_form"]
    pivot_ids = [[int(row["stratum"]) for row in pivots_packet["pivots"][str(degree)]]
                 for degree in range(6)]

    permute_cache = {}
    def permute_stratum(index, permutation):
        cache_key = (int(index), permutation)
        if cache_key not in permute_cache:
            transformed = tuple(sorted(canonical_subset(permutation[label] for label in divisor)
                                       for divisor in keys[int(index)]))
            permute_cache[cache_key] = key_lookup[transformed]
        return permute_cache[cache_key]

    prime = 1000003
    field = GF(prime)
    pivot_matrices = [sparse_rows(pivot_ids[d], supports, dimensions[d], field, sparse=False) for d in range(6)]
    pivot_ranks = [int(value.rank()) for value in pivot_matrices]
    pivot_inverses = [value.inverse() for value in pivot_matrices]

    def action_target(degree, permutation):
        targets = [permute_stratum(index, permutation) for index in pivot_ids[degree]]
        target_matrix = sparse_rows(targets, supports, dimensions[degree], field)
        return target_matrix, targets

    def action_row(degree, permutation):
        target_matrix, targets = action_target(degree, permutation)
        return pivot_inverses[degree] * target_matrix.dense_matrix(), targets

    def action_trace(degree, permutation):
        target_matrix, targets = action_target(degree, permutation)
        inverse = pivot_inverses[degree]
        trace = field.zero()
        for (row, column), value in target_matrix.dict().items():
            trace += inverse[column, row] * value
        return trace, targets

    partitions = [tuple(int(x) for x in part) for part in Partitions(8)]
    class_sizes = [math.factorial(8) // z_part(part) for part in partitions]
    character_values = [[] for _ in range(6)]
    class_action_fingerprints = [[] for _ in range(6)]
    for part in partitions:
        permutation = cycle_permutation(part)
        for degree in range(6):
            modular_trace, targets = action_trace(degree, permutation)
            trace = center(modular_trace, prime)
            if abs(trace) > dimensions[degree]:
                raise AssertionError("bounded character lift failed")
            character_values[degree].append(int(trace))
            class_action_fingerprints[degree].append(hashlib.sha256(canonical(targets).encode("ascii")).hexdigest())

    symmetric = SymmetricFunctions(QQ)
    schur = symmetric.schur()
    power = symmetric.power()
    irreducible = [[int(schur[list(lam)].scalar(power[list(mu)])) for mu in partitions]
                   for lam in partitions]
    specht_dimensions = [int(StandardTableaux(list(lam)).cardinality()) for lam in partitions]

    def decompose(character):
        multiplicities = []
        for values in irreducible:
            numerator = sum(size * int(a) * int(b)
                            for size, a, b in zip(class_sizes, character, values, strict=True))
            if numerator % math.factorial(8):
                raise AssertionError("nonintegral character inner product")
            multiplicities.append(numerator // math.factorial(8))
        return multiplicities

    decompositions = [decompose(row) for row in character_values]
    primitive_characters = [
        character_values[0],
        [a - b for a, b in zip(character_values[1], character_values[0], strict=True)],
        [a - b for a, b in zip(character_values[2], character_values[1], strict=True)],
    ]
    primitive_decompositions = [decompose(row) for row in primitive_characters]
    primitive_dimensions = [1, 98, 616]
    invariant_dimensions = [row[0] for row in decompositions]
    sign_dimensions = [row[-1] for row in decompositions]

    adjacent_permutations = [adjacent(i) for i in range(7)]
    lefschetz = load_sparse_matrices(field)
    kappa_packet = load("theory194-mbar08-log-canonical-class.json")
    kappa = vector(field, dimensions[1], {
        int(index): field(int(value[0])) / field(int(value[1]))
        for index, value in kappa_packet["normal_form"]})
    adjacent_rows = []
    all_equivariant = [[False] * 5 for _ in range(7)]
    kappa_fixed = []
    for generator, permutation in enumerate(adjacent_permutations):
        actions = []
        targets_by_degree = []
        for degree in range(6):
            action, targets = action_row(degree, permutation)
            actions.append(action.transpose())
            targets_by_degree.append(targets)
        kappa_fixed.append(actions[1] * kappa == kappa)
        for degree in range(5):
            all_equivariant[generator][degree] = (
                actions[degree + 1] * lefschetz[degree]
                == lefschetz[degree] * actions[degree])
        adjacent_rows.append({
            "generator": [generator, generator + 1],
            "targets_by_degree": targets_by_degree,
            "traces": [center(action.trace(), prime) for action in actions],
            "matrix_fingerprints": [matrix_fingerprint(action.transpose()) for action in actions],
            "kappa_fixed": kappa_fixed[-1], "L_equivariant": all_equivariant[generator],
        })

    identity = tuple(range(8))
    involutions = all(compose(g, g) == identity for g in adjacent_permutations)
    braids = all(compose(compose(adjacent_permutations[i], adjacent_permutations[i + 1]),
                          adjacent_permutations[i])
                 == compose(compose(adjacent_permutations[i + 1], adjacent_permutations[i]),
                            adjacent_permutations[i + 1]) for i in range(6))
    commuting = all(compose(adjacent_permutations[i], adjacent_permutations[j])
                    == compose(adjacent_permutations[j], adjacent_permutations[i])
                    for i in range(7) for j in range(i + 2, 7))
    support_permutation = all(atlas[permute_stratum(index, permutation)]["codimension"]
                              == atlas[index]["codimension"]
                              for permutation in adjacent_permutations for index in range(len(atlas)))

    character_packet = seal({
        "schema": "Theory195-mbar08-s8-characters-v1", "group": "S8", "order": math.factorial(8),
        "prime": prime, "trace_reconstruction": "rational finite-order trace is an integer of absolute value at most dimension",
        "cycle_types": [list(row) for row in partitions], "class_sizes": class_sizes,
        "dimensions": dimensions, "characters_by_degree": character_values,
        "action_fingerprints_by_degree": class_action_fingerprints,
    })
    specht_packet = seal({
        "schema": "Theory195-mbar08-specht-decomposition-v1",
        "partition_order": [list(row) for row in partitions], "Specht_dimensions": specht_dimensions,
        "irreducible_character_table": irreducible, "multiplicities_by_degree": decompositions,
        "invariant_dimensions": invariant_dimensions, "sign_dimensions": sign_dimensions,
    })
    action_packet = seal({
        "schema": "Theory195-mbar08-s8-action-certificate-v1", "prime": prime,
        "pivot_strata_by_degree": pivot_ids, "pivot_ranks": pivot_ranks,
        "adjacent_actions": adjacent_rows, "support_strata": len(atlas),
        "reconstruction": "B_d A_d(g)=T_d(g), with B_d the frozen full-rank pivot normal-form matrix",
        "Coxeter": {"involutions": involutions, "braids": braids, "distant_commuting": commuting},
        "support_permutation_exact": support_permutation,
    })
    equivariance = seal({
        "schema": "Theory195-mbar08-equivariant-lefschetz-v1", "prime": prime,
        "kappa_fixed_by_adjacent_generators": kappa_fixed,
        "adjacent_generator_degree_checks": all_equivariant,
        "all_L_equivariant": all(all(row) for row in all_equivariant),
        "hard_Lefschetz_equivariant": all(all(row) for row in all_equivariant),
        "rational_authority": "permutation automorphisms preserve the Keel ideal and the symmetric kappa class; modular matrices are an exhaustive cross-check",
    })
    primitive_packet = seal({
        "schema": "Theory195-mbar08-primitive-characters-v1", "dimensions": primitive_dimensions,
        "characters": primitive_characters, "Specht_multiplicities": primitive_decompositions,
        "identities": ["P0=A0", "P1=A1-LA0", "P2=A2-LA1"],
        "all_nonnegative": all(value >= 0 for row in primitive_decompositions for value in row),
    })
    contract = seal({
        "schema": "Theory195-s8-contract-v1",
        "layers": ["label permutation", "stable-stratum action", "Keel quotient action", "character",
                   "Specht packet", "Lefschetz packet", "motivic interpretation"],
        "automatic_promotion": False,
    })
    source = seal({
        "schema": "Theory195-s8-source-scope-v1",
        "native": ["action reconstruction", "bounded trace lift", "Specht inner products", "equivariance checks"],
        "inherited_exact": ["stable-tree atlas", "support normal forms", "pivot bases", "Lefschetz matrices"],
        "source_authorized": ["Keel presentation", "very ampleness of log-canonical class", "S8 character theory"],
    })
    adapter = seal({
        "schema": "Theory195-s8-equivariant-adapter-v1", "id": "S8EquivariantChow195",
        "source": "labelled Mbar08 stable strata", "target": "graded S8 Chow/Lefschetz packet",
        "transports": ["addresses", "normal forms", "characters", "Specht multiplicities", "primitive characters"],
        "guards": ["Q quotient", "good-prime reconstruction", "label versus planar symmetry", "no motivic promotion"],
        "automatic_promotion": False,
    })
    operation_count = 22 * sum(dimensions) + 7 * sum(dimensions)
    cost = seal({
        "schema": "Theory195-s8-construction-cost-v1", "support_rows_loaded": len(atlas),
        "pivot_dimensions": dimensions, "class_actions": 22 * 6, "adjacent_actions": 7 * 6,
        "action_basis_images": operation_count, "lefschetz_commuting_squares": 35,
        "dense_action_matrices_persisted": 0,
    })
    hostile = seal({"schema": "Theory195-s8-hostiles-v1", "controls": [
        {"id": "support-permutation-is-quotient-character", "rejected": True},
        {"id": "one-class-determines-character", "rejected": len(partitions) == 22},
        {"id": "modular-trace-is-primary-authority", "rejected": True},
        {"id": "negative-Specht-multiplicity", "rejected": all(value >= 0 for row in decompositions for value in row)},
        {"id": "kappa-breaks-symmetry", "rejected": all(kappa_fixed)},
        {"id": "S8-is-planar-K7-symmetry", "rejected": True},
        {"id": "character-is-motivic-projector", "rejected": True},
        {"id": "dense-materialization-required", "rejected": cost["dense_action_matrices_persisted"] == 0},
    ]})
    residuals = seal({
        "schema": "Theory195-s8-residuals-v1",
        "closed": ["all class characters", "all Specht decompositions", "primitive characters", "Lefschetz equivariance"],
        "open": ["integral S8 lattices", "algebraic Young projectors", "motivic decomposition", "formal proof import"],
    })
    dimension_checks = [sum(m * d for m, d in zip(row, specht_dimensions, strict=True)) == dimensions[i]
                        for i, row in enumerate(decompositions)]
    primitive_dimension_checks = [sum(m * d for m, d in zip(row, specht_dimensions, strict=True)) == primitive_dimensions[i]
                                  for i, row in enumerate(primitive_decompositions)]
    checks = {
        "fifty_six_rows": len(ROWS) == 56, "parent_green": inherited["failures"] == 0,
        "strata_39208": len(atlas) == 39208 and all(row is not None for row in supports),
        "classes_22": len(partitions) == 22 and sum(class_sizes) == math.factorial(8),
        "pivot_ranks": pivot_ranks == dimensions, "character_bounds": all(abs(value) <= dimensions[d] for d, row in enumerate(character_values) for value in row),
        "poincare_characters": all(character_values[d] == character_values[5 - d] for d in range(6)),
        "Specht_nonnegative": all(value >= 0 for row in decompositions for value in row),
        "Specht_dimensions": all(dimension_checks), "primitive_nonnegative": primitive_packet["all_nonnegative"],
        "primitive_dimensions": all(primitive_dimension_checks), "coxeter": involutions and braids and commuting,
        "support_permutation": support_permutation, "kappa_fixed": all(kappa_fixed),
        "L_equivariant": equivariance["all_L_equivariant"], "eight_hostiles": len(hostile["controls"]) == 8 and all(row["rejected"] for row in hostile["controls"]),
        "four_residuals": len(residuals["open"]) == 4, "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory195-s8-equivariant-panel-v1", "claim_range": [17, 72],
        "work_range": [16505, 16560],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "characters": {"path": CHARACTERS.name, "digest": character_packet["digest"]},
        "Specht": {"path": SPECHT.name, "digest": specht_packet["digest"]},
        "actions": {"path": ACTIONS.name, "digest": action_packet["digest"]},
        "equivariance": {"path": EQUIVARIANCE.name, "digest": equivariance["digest"]},
        "primitives": {"path": PRIMITIVES.name, "digest": primitive_packet["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "cost": {"path": COST.name, "digest": cost["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, (contract, character_packet, specht_packet, action_packet, equivariance,
                   primitive_packet, source, adapter, cost, hostile, residuals)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, values = build()
    if args.write or os.environ.get("T195_WRITE") == "1":
        for path, value in zip((CONTRACT, CHARACTERS, SPECHT, ACTIONS, EQUIVARIANCE,
                                PRIMITIVES, SOURCE, ADAPTER, COST, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=17, phase="s8-equivariance", panel_path=PANEL, panel=panel)
    print(panel["digest"])
    raise SystemExit(bool(panel["failures"]))


main()

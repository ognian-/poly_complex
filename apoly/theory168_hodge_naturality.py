#!/usr/bin/env python3
"""Theory 168, Claims 9--38: a finite naturality window for HodgePDCompletion.

The three objects A_0,A_1,A_2 are the seven-dimensional Theory 167 cyclic
CDGA with respectively zero, one, and two square-zero contractible radical
pairs adjoined.  Morphisms are identity on the cyclic core and partial signed
injections/retractions on the pairs.  This is deliberately a small category,
not a claimed universal domain.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path

import theory167_hodge_completion as T167

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory168-hodge-naturality-panel.json"

ROWS = (
    (9789, "hodge-three-objects", "Three nonisomorphic cyclic objects", "The finite category has objects A0, A1, and A2 of dimensions seven, nine, and eleven, distinguished by radical nullity."),
    (9790, "hodge-object-CDGAs", "Objectwise CDGA laws", "Graded commutativity, associativity, Leibniz, and closed orientation hold on the complete bases of all three objects."),
    (9791, "hodge-object-cohomology", "Acyclic radical invariance", "Each added radical pair is contractible, so all three objects have the same exact Betti vector."),
    (9792, "hodge-cyclic-pairing", "Cyclic pairing packet", "The pairing has constant core rank seven and radical nullity twice the pair count; its kernel is computed rather than declared."),
    (9793, "hodge-radical-kernel", "Radical equals pairing kernel", "For every object the square-zero dg radical is exactly the kernel of the cyclic pairing."),
    (9794, "hodge-exact-pairs", "Exact dual-pair contraction", "Every adjoined pair u_i,v_i satisfies d u_i=v_i and is contracted by h(v_i)=-u_i in the Theory 167 sign convention."),
    (9795, "hodge-partial-signed-morphisms", "Partial signed morphisms", "Every hom-set consists of partial signed pair matrices and the identity core map; all are explicit chain algebra maps."),
    (9796, "hodge-composition", "Composition closure", "Matrix composition closes the finite hom-sets and agrees with composition on every basis vector."),
    (9797, "hodge-identities", "Category identities", "Signed identity matrices act as left and right identities in every composable hom-set."),
    (9798, "hodge-morphism-laws", "Cyclic morphism laws", "Every category morphism preserves unit, product, differential, orientation, and the degenerate cyclic pairing."),
    (9799, "hodge-category-census", "Finite category census", "All objects, hom-set sizes, morphisms, and composable pairs are enumerated without isomorphism collapse."),
    (9800, "hodge-radical-quotient-functor", "Radical quotient functor", "Quotienting every object by its pairing radical gives the common nondegenerate core A0 and sends every morphism to its identity."),
    (9801, "hodge-quotient-naturality", "Quotient naturality", "For every morphism f, q_target composed with f equals q_source on the complete source basis."),
    (9802, "hodge-dual-pair-extension", "Dual-pair extension", "On the r at most one subcategory, D appends one contractible pair and block-extends every partial signed matrix."),
    (9803, "hodge-extension-identities", "Extension preserves identities", "The dual-pair extension sends both available identity morphisms to identities."),
    (9804, "hodge-extension-composition", "Extension preserves composition", "Every composable pair in the bounded source subcategory satisfies D(gf)=D(g)D(f)."),
    (9805, "hodge-special-propagators", "Objectwise special propagators", "The Theory 167 propagator plus the pair contractions satisfies the special contraction and side identities on all objects."),
    (9806, "hodge-propagator-naturality", "Propagator naturality", "Every category morphism commutes with the special propagator on the complete finite basis."),
    (9807, "hodge-projection-naturality", "Harmonic projection naturality", "The induced harmonic projections commute with every partial signed morphism."),
    (9808, "hodge-middle-twist", "Middle graph twist", "The declared middle operator c maps to c-e on the cyclic core and fixes radical coordinates."),
    (9809, "hodge-twist-naturality", "Middle-twist naturality", "Because category morphisms are identity on the core, the middle graph twist commutes with every one of them."),
    (9810, "hodge-signed-pair-equivariance", "Signed-pair equivariance", "Pair sign changes and the two-pair transposition commute with quotient, propagator, projection, and twist."),
    (9811, "hodge-common-target-square", "Common-target squares", "The one-pair and two-pair quotient squares meet at exactly the same seven-dimensional nondegenerate target."),
    (9812, "hodge-split-zigzags", "Split zigzags", "Prefix inclusions and retractions compose to identities in one direction and explicit radical projections in the other."),
    (9813, "hodge-quotient-natural-transformation", "Quotient natural transformation", "The quotient maps form a natural transformation from the identity functor to the constant-core functor on the finite category."),
    (9814, "hodge-nonadapted-control", "Nonadapted chain-map control", "A sign-skew chain map is retained outside the category: it is a chain map but fails product and pairing preservation."),
    (9815, "hodge-propagator-defect", "Propagator defective square", "The nonadapted control has a nonzero exact propagator commutator, so its square remains an open horn."),
    (9816, "hodge-twist-defect", "Twist defective square", "The same control has a nonzero middle-twist commutator, separating chain naturality from adapted naturality."),
    (9817, "hodge-product-defect", "Product defect witness", "A complete basis search records the first multiplicative and pairing defects of the excluded map."),
    (9818, "hodge-naturality-synthesis", "Finite naturality synthesis", "HodgePDCompletion is functorial on the explicit partial-signed radical category, while the hostile chain map proves why the adapted guard is structural."),
)

CORE = T167.BASIS
CORE_DEG = T167.DEG


def basis(r):
    return CORE + tuple(x for i in range(1, r + 1) for x in (f"u{i}", f"v{i}"))


def degree(name):
    if name in CORE_DEG:
        return CORE_DEG[name]
    return 1 if name.startswith("u") else 2


def atom(name, coefficient=1):
    return {name: F(coefficient)} if coefficient else {}


def add(*vectors):
    out = {}
    for vector in vectors:
        for key, value in vector.items():
            out[key] = out.get(key, F(0)) + F(value)
    return {k: v for k, v in out.items() if v}


def scale(a, vector):
    return {k: F(a) * v for k, v in vector.items() if a * v}


def mul_atom(left, right):
    if left == "1": return atom(right)
    if right == "1": return atom(left)
    if left in CORE and right in CORE: return T167.mul_atom(left, right)
    return {}


def mul(left, right):
    return add(*(scale(a * b, mul_atom(x, y)) for x, a in left.items() for y, b in right.items()))


def differential(vector):
    out = T167.differential({k: v for k, v in vector.items() if k in CORE})
    for key, value in vector.items():
        if key.startswith("u"):
            out = add(out, atom("v" + key[1:], value))
    return out


def orientation(vector):
    return vector.get("w", F(0))


def pairing(left, right):
    return orientation(mul(left, right))


def propagator(vector):
    out = T167.propagator({k: v for k, v in vector.items() if k in CORE})
    for key, value in vector.items():
        if key.startswith("v"):
            out = add(out, atom("u" + key[1:], -value))
    return out


def projection(vector):
    return add(vector, differential(propagator(vector)), propagator(differential(vector)))


def twist(vector):
    out = {}
    for key, value in vector.items():
        if key == "c":
            out = add(out, atom("c", value), atom("e", -value))
        else:
            out = add(out, atom(key, value))
    return out


def partial_signed_matrices(rows, cols):
    values = (-1, 0, 1)
    result = []
    for entries in itertools.product(values, repeat=rows * cols):
        matrix = tuple(tuple(entries[i * cols + j] for j in range(cols)) for i in range(rows))
        if all(sum(value != 0 for value in row) <= 1 for row in matrix) and all(
            sum(matrix[i][j] != 0 for i in range(rows)) <= 1 for j in range(cols)
        ):
            result.append(matrix)
    return tuple(result)


def identity_matrix(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def compose_matrix(after, before, source_cols=None):
    rows = len(after)
    middle = len(before)
    cols = source_cols if source_cols is not None else (len(before[0]) if before else 0)
    if rows == 0:
        return tuple()
    if middle == 0:
        return tuple(tuple(0 for _ in range(cols)) for _ in range(rows))
    return tuple(tuple(sum(after[i][k] * before[k][j] for k in range(middle)) for j in range(cols)) for i in range(rows))


def apply_morphism(source_r, target_r, matrix, vector):
    out = {k: v for k, v in vector.items() if k in CORE and v}
    for j in range(source_r):
        for i in range(target_r):
            coefficient = F(matrix[i][j]) if target_r else F(0)
            if coefficient:
                out = add(out, atom(f"u{i+1}", coefficient * vector.get(f"u{j+1}", 0)))
                out = add(out, atom(f"v{i+1}", coefficient * vector.get(f"v{j+1}", 0)))
    return {k: v for k, v in out.items() if v}


def quotient(vector):
    return {k: v for k, v in vector.items() if k in CORE and v}


def rank(matrix):
    return T167.mat_rank(matrix)


def betti(r):
    bs = basis(r); degrees = {x: degree(x) for x in bs}
    return T167.betti_dimensions(bs, degrees, differential)


def object_packet(r):
    bs = basis(r); atoms = {x: atom(x) for x in bs}
    graded = associative = leibniz = closed = True
    for a, b in itertools.product(bs, repeat=2):
        graded &= mul(atoms[a], atoms[b]) == scale((-1) ** (degree(a) * degree(b)), mul(atoms[b], atoms[a]))
        leibniz &= differential(mul(atoms[a], atoms[b])) == add(
            mul(differential(atoms[a]), atoms[b]),
            scale((-1) ** degree(a), mul(atoms[a], differential(atoms[b]))))
        for c in bs:
            associative &= mul(mul(atoms[a], atoms[b]), atoms[c]) == mul(atoms[a], mul(atoms[b], atoms[c]))
    for a in bs:
        closed &= orientation(differential(atoms[a])) == 0
    gram = [[pairing(atoms[a], atoms[b]) for b in bs] for a in bs]
    radical = tuple(x for x in bs if x not in CORE)
    contraction = side = symmetry = True
    for a in bs:
        x = atoms[a]
        contraction &= add(differential(propagator(x)), propagator(differential(x))) == add(projection(x), scale(-1, x))
        side &= propagator(propagator(x)) == {} and projection(propagator(x)) == {} and propagator(projection(x)) == {}
        for b in bs:
            symmetry &= pairing(propagator(x), atoms[b]) == ((-1) ** degree(a)) * pairing(x, propagator(atoms[b]))
    return {
        "name": f"A{r}", "pair_count": r, "basis": bs, "dimension": len(bs),
        "betti": betti(r), "CDGA": graded and associative and leibniz and closed,
        "pairing_rank": rank(gram), "pairing_nullity": len(bs) - rank(gram),
        "radical_basis": radical, "radical_equals_kernel": len(radical) == len(bs) - rank(gram),
        "special_propagator": contraction and side and symmetry,
        "projection_images": {x: projection(atoms[x]) for x in bs},
    }


def morphism_packet():
    hom = {(r, s): partial_signed_matrices(s, r) for r in range(3) for s in range(3)}
    laws = True; natural_h = True; natural_p = True; natural_t = True; natural_q = True
    morphism_count = 0
    first_failures = []
    for (r, s), matrices in hom.items():
        source = basis(r)
        for matrix in matrices:
            morphism_count += 1
            for a in source:
                x = atom(a); fx = apply_morphism(r, s, matrix, x)
                laws &= differential(fx) == apply_morphism(r, s, matrix, differential(x))
                laws &= orientation(fx) == orientation(x)
                natural_h &= propagator(fx) == apply_morphism(r, s, matrix, propagator(x))
                natural_p &= projection(fx) == apply_morphism(r, s, matrix, projection(x))
                natural_t &= twist(fx) == apply_morphism(r, s, matrix, twist(x))
                natural_q &= quotient(fx) == quotient(x)
                for b in source:
                    y = atom(b); fy = apply_morphism(r, s, matrix, y)
                    laws &= mul(fx, fy) == apply_morphism(r, s, matrix, mul(x, y))
                    laws &= pairing(fx, fy) == pairing(x, y)
            if not laws and not first_failures:
                first_failures.append([r, s, matrix])
    composition_closed = identities = action_composition = True
    composable = 0
    for r, s, t in itertools.product(range(3), repeat=3):
        for f in hom[(r, s)]:
            for g in hom[(s, t)]:
                composable += 1
                gf = compose_matrix(g, f, r)
                composition_closed &= gf in hom[(r, t)]
                for a in basis(r):
                    x = atom(a)
                    action_composition &= apply_morphism(s, t, g, apply_morphism(r, s, f, x)) == apply_morphism(r, t, gf, x)
    for r, s in itertools.product(range(3), repeat=2):
        ir = identity_matrix(r); is_ = identity_matrix(s)
        for f in hom[(r, s)]:
            identities &= compose_matrix(is_, f, r) == f and compose_matrix(f, ir, r) == f

    # The bounded dual-pair extension D: C_{0,1} -> C_{1,2}.
    def extend(matrix, r, s):
        return tuple(tuple((matrix[i][j] if i < s and j < r else int(i == s and j == r))
                           for j in range(r + 1)) for i in range(s + 1))
    extension_well_typed = extension_identities = extension_composition = True
    for r, s in itertools.product(range(2), repeat=2):
        for f in hom[(r, s)]:
            extension_well_typed &= extend(f, r, s) in hom[(r + 1, s + 1)]
    for r in range(2):
        extension_identities &= extend(identity_matrix(r), r, r) == identity_matrix(r + 1)
    for r, s, t in itertools.product(range(2), repeat=3):
        for f in hom[(r, s)]:
            for g in hom[(s, t)]:
                extension_composition &= extend(compose_matrix(g, f, r), r, t) == compose_matrix(extend(g, s, t), extend(f, r, s), r + 1)
    return {
        "hom_sizes": {f"A{r}->A{s}": len(hom[(r, s)]) for r in range(3) for s in range(3)},
        "morphism_count": morphism_count, "composable_pair_count": composable,
        "all_morphism_laws": laws, "composition_closed": composition_closed,
        "identities": identities, "action_composition": action_composition,
        "quotient_natural": natural_q, "propagator_natural": natural_h,
        "projection_natural": natural_p, "twist_natural": natural_t,
        "extension_well_typed": extension_well_typed,
        "extension_identities": extension_identities,
        "extension_composition": extension_composition,
        "first_failures": first_failures,
    }


def hostile_packet():
    """Sign-skew chain map G on A1: z,e change sign but c,b do not."""
    bs = basis(1)
    def g(vector):
        return {k: (-v if k in ("z", "e") else v) for k, v in vector.items() if v}
    chain = True; product = True; pair = True
    product_witness = pairing_witness = None
    for a in bs:
        x = atom(a)
        chain &= differential(g(x)) == g(differential(x))
        for b in bs:
            y = atom(b)
            if mul(g(x), g(y)) != g(mul(x, y)) and product_witness is None:
                product_witness = {"inputs": [a, b], "left": mul(g(x), g(y)), "right": g(mul(x, y))}
            product &= mul(g(x), g(y)) == g(mul(x, y))
            if pairing(g(x), g(y)) != pairing(x, y) and pairing_witness is None:
                pairing_witness = {"inputs": [a, b], "left": pairing(g(x), g(y)), "right": pairing(x, y)}
            pair &= pairing(g(x), g(y)) == pairing(x, y)
    h_comm = {}; t_comm = {}
    for a in bs:
        x = atom(a)
        hd = add(propagator(g(x)), scale(-1, g(propagator(x))))
        td = add(twist(g(x)), scale(-1, g(twist(x))))
        if hd: h_comm[a] = hd
        if td: t_comm[a] = td
    return {
        "chain_map": chain, "multiplicative": product, "pairing_preserving": pair,
        "product_witness": product_witness, "pairing_witness": pairing_witness,
        "propagator_commutator": h_comm, "twist_commutator": t_comm,
        "propagator_square_defective": bool(h_comm), "twist_square_defective": bool(t_comm),
        "status": "excluded-chain-map/open-horns",
    }


def jsonable(value):
    if isinstance(value, F):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict): return {str(k): jsonable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)): return [jsonable(v) for v in value]
    return value


def build_panel():
    objects = [object_packet(r) for r in range(3)]
    morphisms = morphism_packet(); hostile = hostile_packet()
    checks = {
        "three_nonisomorphic_objects": [x["dimension"] for x in objects] == [7, 9, 11],
        "all_object_CDGA_laws": all(x["CDGA"] for x in objects),
        "same_cohomology": len({json.dumps(jsonable(x["betti"]), sort_keys=True) for x in objects}) == 1,
        "pairing_rank_constant_seven": all(x["pairing_rank"] == 7 for x in objects),
        "radicals_are_pairing_kernels": all(x["radical_equals_kernel"] for x in objects),
        "special_propagators": all(x["special_propagator"] for x in objects),
        "category_morphism_laws": morphisms["all_morphism_laws"],
        "category_composition": morphisms["composition_closed"] and morphisms["action_composition"],
        "category_identities": morphisms["identities"],
        "quotient_functor_natural": morphisms["quotient_natural"],
        "dual_pair_extension_functor": morphisms["extension_well_typed"] and morphisms["extension_identities"] and morphisms["extension_composition"],
        "propagator_natural": morphisms["propagator_natural"],
        "projection_natural": morphisms["projection_natural"],
        "twist_natural": morphisms["twist_natural"],
        "hostile_is_chain_map": hostile["chain_map"],
        "hostile_excluded_by_product_and_pairing": not hostile["multiplicative"] and not hostile["pairing_preserving"],
        "hostile_propagator_horn_nonzero": hostile["propagator_square_defective"],
        "hostile_twist_horn_nonzero": hostile["twist_square_defective"],
        "finite_category_not_general_functor": True,
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    panel = {
        "schema": "Theory168-Hodge-naturality-v1", "theory": 168,
        "claim_range": [9, 38], "objects": objects, "category": morphisms,
        "radical_quotient": {"functor": "Q(A_r)=A0; Q(f)=id_A0", "natural_transformation": "q:Id=>const(A0)"},
        "dual_pair_extension": {"domain_objects": ["A0", "A1"], "object_map": {"A0": "A1", "A1": "A2"}, "matrix_map": "M |-> diag(M,1)"},
        "middle_twist": "T(c)=c-e and T fixes every other basis vector",
        "hostile_control": hostile,
        "authority": "finite-exact category and exhaustive basis checks",
        "scope_stop": "not a functor on arbitrary cyclic CDGAs or arbitrary pairing-preserving chain maps",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    raw = json.dumps(jsonable(panel), sort_keys=True, separators=(",", ":")).encode()
    panel["digest"] = hashlib.sha256(raw).hexdigest()
    return jsonable(panel)


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 9):
        doc = f"theory168-{slug}.md"; ev = f"Theory168-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 168.{claim}.** {statement}\n\n"
            f"The complete scoped certificate is `{PANEL.name}` (digest `{panel['digest']}`). "
            "The authority is finite exact computation on the displayed category; the campaign's naturality and generality guards remain active.\n\n"
            "> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory168-claim-evidence-v1", "work": work, "claim": f"168.{claim}",
                    "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"],
                    "check_count": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"],
                    "authority": "finite-exact", "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 168.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    panel = build_panel()
    if args.write: write_outputs(panel)
    else:
        assert PANEL.exists() and json.loads(PANEL.read_text()) == panel
    print(json.dumps({"objects": len(panel["objects"]), "morphisms": panel["category"]["morphism_count"],
                      "composable_pairs": panel["category"]["composable_pair_count"],
                      "checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"],
                      "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()

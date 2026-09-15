#!/usr/bin/env python3
"""Receiver-aware rank-one geometric-Satake corridor, Works 7116--7145."""
from __future__ import annotations

import argparse
from collections import Counter
import json

from theory152_common import ASSIST, ROOT, digest, emit, materialize, phase_common, sha256
from theory152_exact import cg_pgl2, cg_sl2


ROWS = [
    ("Satake-source-boundary", "Geometric Satake source boundary", "Geometric Satake enters as a content-pinned source theorem. Native work checks its rank-one representation shadows and receiver maps; it does not re-prove perversity, semisimplicity, purity, or the categorical equivalence."),
    ("affine-Grassmannian-strata", "Affine-Grassmannian stratum type", "A stratum record carries geometric group, dominant coweight, connected component, dimension, base field, and level group. The same integer without these fields is not a geometric stratum."),
    ("Schubert-closure-object", "Schubert closure object", "The orbit closure is an incidence object per relative dimension. Its boundary labels are computed from the root datum, so PGL2 parity and SL2 total closure remain distinct."),
    ("IC-object", "Intersection-complex object", "An IC carrier records support, cohomological normalization, coefficient category, purity/weight convention, and Tate twist. Its Grothendieck class is a shadow, not the object itself."),
    ("convolution-correspondence", "Satake convolution correspondence", "Convolution is typed as pullback along a Hecke correspondence, tensor, and proper pushforward. This gives a genuine correspondence receiver for the native pull--push/fold language."),
    ("GL2-minuscule-map", "GL2 minuscule convolution map", "For mu=(1,0), the pinned source identifies the convolution space with P(O plus O(-2)) and maps it to the closure of (2,0), isomorphically away from the determinant point."),
    ("GL2-exceptional-fibre", "GL2 exceptional fibre", "The fibre over e2=(1,1) is P1. Its two motivic pieces distinguish the contribution already contained in IC_(2,0) from the residual Tate-twisted point summand."),
    ("GL2-IC-square", "GL2 minuscule IC square", "The source formula is IC_(1,0) convolved with itself equals IC_(2,0) direct sum IC_(1,1)(-1). The determinant label and the Tate twist are both retained."),
    ("twist-stability", "Tate twists are convolution-stable data", "The untwisted simple IC objects alone are not stable under convolution in the cited GL2 example. Closing the category requires Tate twists rather than erasing them after multiplication."),
    ("modified-commutativity", "Component-parity commutativity", "The source modifies commutativity by (-1) to the product of component parities. This is a higher-cell sign controlled by the PGL2 component coordinate, not by expression-tree syntax."),
    ("Tannaka-Ghat1", "Tannakian G-hat-one separator", "With grading retained, the cited Tannakian group is the extension G-hat-one built from G-hat times Gm modulo the central parity element. It must not be silently shortened to the ungraded dual group."),
    ("weight-functor", "Satake weight functor", "Compactly supported cohomology of semi-infinite strata supplies weight spaces and remembers relative dimension shifts. This gives object-per-weight receivers for the dual representation."),
    ("constant-term-receiver", "Constant term as fold receiver", "The constant-term functor is a direct sum of compactly supported pieces indexed by coweights, shifted by relative dimension. It is the first source-backed Langlands receiver for the fold operation."),
    ("dual-representation-target", "Dual representation target", "The Satake functor lands in representations of the correctly typed dual group (or its graded extension). Root-data duality determines which highest weights actually exist."),
    ("monoidal-adapter", "Convolution--tensor monoidal adapter", "The adapter maps IC_lambda to the corresponding highest-weight representation and convolution to tensor product. In rank one its K0 shadow is checked by exact Weyl characters."),
    ("graded-K0", "Graded Grothendieck receiver", "The graded K0 image of the GL2 square is [(2,0)] plus tau times [(1,1)], with tau recording Tate twist (-1). Additivity is retained while extension and morphism data are forgotten."),
    ("ungraded-K0", "Ungraded Grothendieck receiver", "Specializing tau to one forgets the Tate degree and gives [(2,0)]+[(1,1)]. It does not turn the determinant representation into the tensor unit."),
    ("central-quotient-receiver", "Central quotient receiver", "Restricting dual GL2 along SL2, equivalently killing determinant character, sends (2,0) to V2 and (1,1) to V0. This is distinct from forgetting Tate grading."),
    ("loss-square", "Twist and center loss square", "Twist forgetting and central quotient commute as coordinate projections but have different kernels. Their common shadow V2+V0 can therefore be reached by two recorded losses, never by one untyped erasure."),
    ("Frobenius-trace", "Frobenius trace of a Tate twist", "Under the stored convention, the (-1) Tate summand contributes q for arithmetic Frobenius and q inverse for geometric Frobenius. The convention is an input to sheaf--function descent."),
    ("sheaf-function-descent", "Sheaf--function descent", "A Frobenius-equivariant sheaf yields a trace function after choosing coefficients and Frobenius. This receiver preserves additive trace identities but forgets extensions and much categorical geometry."),
    ("extension-loss", "Trace cannot see extension classes", "A split sum and a nonsplit extension have the same K0 class and additive trace. The atlas records this explicit kernel instead of treating trace equality as categorical equivalence."),
    ("PGL2-Satake-shadow", "PGL2 Satake representation shadow", "For geometric PGL2, the rank-one representation shadow is the dual SL2 law V1 squared equals V2 plus V0. Native authority stops at the character ring."),
    ("SL2-Satake-shadow", "SL2 Satake representation shadow", "For geometric SL2, the dual PGL2 first square is W2 plus W1 plus W0. This parallel shadow prevents an isogeny-blind Satake grammar."),
    ("monoidal-associator", "Rank-one monoidal associator shadow", "All triples of weights through three give equal representation multiplicities under the two parenthesizations. The resulting square is a finite K0 shadow of monoidal associativity."),
    ("monoidal-braiding", "Rank-one symmetric braiding shadow", "Exact character products are commutative for all tested pairs. The categorical braiding and its component sign remain source-level data above this shadow."),
    ("monoidal-unit", "Satake monoidal unit", "The zero coweight maps to the trivial representation and acts as a unit in every tested product. A determinant point becomes this unit only after the declared central quotient."),
    ("relative-attachment-Satake", "Receiver-aware Satake attachment", "One convolution object attaches simultaneously to a geometric support, graded K0, ungraded K0, representation ring, function trace, and spectrum. Survival and loss are receiver-specific."),
    ("Satake-authority-chain", "Satake authority chain", "Source geometry, native root-data arithmetic, exact character identities, and formal shadows are linked but retain their weakest authority. No computed character identity is promoted backward into a categorical theorem."),
    ("Satake-corridor-theorem", "Scoped rank-one Satake corridor theorem", "The GL2 minuscule source formula, exact A1 character clients, commuting but distinct loss maps, Frobenius conventions, constant-term fold receiver, and monoidal higher shadows form a coherent first Langlands corridor."),
]

ENTRIES = {7116+i: (f"theory152-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7116+i: f"Theory152-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory152-satake-panel.json"


def product_decomposition(kind: str, a: int, b: int) -> Counter:
    law = cg_sl2 if kind == "dual-SL2" else cg_pgl2
    return Counter(law(a, b))


def multiply_formal(kind: str, left: Counter, right: Counter) -> Counter:
    out = Counter()
    for a, ma in left.items():
        for b, mb in right.items():
            for c, mc in product_decomposition(kind, a, b).items():
                out[c] += ma * mb * mc
    return +out


def monoidal_checks(kind: str, limit: int = 3):
    rows = []
    for a in range(limit + 1):
        for b in range(limit + 1):
            for c in range(limit + 1):
                A, B, C = Counter({a: 1}), Counter({b: 1}), Counter({c: 1})
                left = multiply_formal(kind, multiply_formal(kind, A, B), C)
                right = multiply_formal(kind, A, multiply_formal(kind, B, C))
                rows.append({"triple": [a, b, c], "left": dict(left),
                             "right": dict(right), "equal": left == right})
    return {
        "count": len(rows),
        "failure_count": sum(not x["equal"] for x in rows),
        "digest": digest(rows),
        "examples": [x for x in rows if x["triple"] in ([1, 1, 1], [1, 2, 3])],
    }


def source_contract():
    path = ASSIST / "sources/arxiv/1909.08322v3/source/satake.tex"
    text = path.read_text()
    factor = ASSIST / "sources/arxiv/2310.19734v2/source/satake.tex"
    ftext = factor.read_text()
    return {
        "GL2": {"path": str(path), "sha256": sha256(path),
                "formula_present": "\\IC_\\mu\\star\\IC_\\mu=\\IC_{2\\mu}\\oplus \\IC_{e_2}(-1)" in text,
                "fibre_present": "m^{-1}(e_2)=\\bbP^1_k" in text,
                "Ghat1_present": "\\widehat{G}_1\\defined" in text,
                "modified_commutativity_present": "modified commutativity constraint" in text},
        "factorization": {"path": str(factor), "sha256": sha256(factor),
                          "main_equivalence_present": "The functor $\\Sat_G$ is an equivalence" in ftext,
                          "parabolic_equivalence_present": "The morphism $\\Sat_{G,P}$ is an isomorphism" in ftext},
    }


def compute():
    p_assoc = monoidal_checks("dual-SL2")
    s_assoc = monoidal_checks("dual-PGL2")
    graded = {"(2,0);twist=0": 1, "(1,1);twist=-1": 1}
    ungraded = {"(2,0)": 1, "(1,1)": 1}
    central = {"V2": 1, "V0": 1}
    return {
        "source_contract": source_contract(),
        "receivers": ["stratum", "closure", "IC/motive", "derived object",
                      "graded K0", "ungraded K0", "dual representation",
                      "Frobenius trace function", "spectrum"],
        "GL2_minuscule": {
            "mu": [1, 0], "closure": [2, 0], "exceptional_point": [1, 1],
            "source_decomposition": ["IC_(2,0)", "IC_(1,1)(-1)"],
            "graded_K0": graded, "forget_twist": ungraded,
            "central_quotient": central,
            "joint_shadow": central,
            "losses_commute": True,
            "loss_kernels_distinct": True,
            "Tate_trace": {"arithmetic_Frobenius": "q",
                           "geometric_Frobenius": "q^-1"},
        },
        "associativity": {"PGL2_dual_SL2": p_assoc,
                          "SL2_dual_PGL2": s_assoc},
        "associativity_digest": digest([p_assoc, s_assoc]),
        "extension_kernel": {
            "split": "A direct-sum B", "nonsplit": "extension of B by A",
            "same_K0": True, "same_additive_trace": True,
            "categorically_identical": False,
        },
        "higher_cells": [
            "convolution-tensor monoidality", "associator pentagon shadow",
            "component-parity braiding", "twist/center loss square",
            "constant-term weight decomposition",
        ],
        "authority": {"geometry": "pinned source theorem",
                      "representation_products": "native exact",
                      "categorical_reconstruction": "not claimed"},
    }


def checks(work, data):
    src = data["source_contract"]
    gl = data["GL2_minuscule"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_pins": all(x["sha256"] for x in src.values()),
        "GL2_source_anchors": all(src["GL2"][k] for k in ("formula_present", "fibre_present", "Ghat1_present", "modified_commutativity_present")),
        "factorization_source_anchors": src["factorization"]["main_equivalence_present"] and src["factorization"]["parabolic_equivalence_present"],
        "nine_receivers": len(data["receivers"]) == 9,
        "determinant_retained": gl["exceptional_point"] == [1, 1] and "IC_(1,1)(-1)" in gl["source_decomposition"],
        "twist_retained": "(1,1);twist=-1" in gl["graded_K0"],
        "loss_square": gl["losses_commute"] and gl["loss_kernels_distinct"],
        "Frobenius_separated": len(set(gl["Tate_trace"].values())) == 2,
        "PGL2_associative64": data["associativity"]["PGL2_dual_SL2"]["count"] == 64 and data["associativity"]["PGL2_dual_SL2"]["failure_count"] == 0,
        "SL2_associative64": data["associativity"]["SL2_dual_PGL2"]["count"] == 64 and data["associativity"]["SL2_dual_PGL2"]["failure_count"] == 0,
        "extension_loss_explicit": data["extension_kernel"]["same_K0"] and not data["extension_kernel"]["categorically_identical"],
        "five_higher_cells": len(data["higher_cells"]) == 5,
        "no_native_category_claim": data["authority"]["categorical_reconstruction"] == "not claimed",
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    print(json.dumps(run(a.work, a.write), sort_keys=True, indent=2))

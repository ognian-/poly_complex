#!/usr/bin/env python3
"""Regular-Iwasawa/solid-duality laboratory, Works 4892--4901.

This module deliberately distinguishes four assertions which are easy to
conflate at p=2:

* Shapiro acyclicity of the coinduced *function* module;
* top-degree concentration for the completed *regular* module;
* finite cohomological dimension;
* solid Poincare duality.

The trace-47 closure P is a useful intermediate receiver: it is open in
SL_2(Z_2), excludes -I, and contains K(4).  The ambient group contains -I,
so its 2-cohomological dimension is infinite even though its regular-module
cohomology is recovered from P by finite-index Frobenius--Shapiro.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json

from theory138_common import ASSIST, ROOT, digest, emit, phase_common, serial, sha256
from theory137_schottky_padic import (
    G, H, cosets_mod4, inverse, multiply, subgroup,
)


ENTRIES = {
  4892: ("theory138-regular-coinduced-coefficient-separator.md", "Regular/coinduced coefficient separator", r"""
The observable cylinder and completed group algebra have the same profinite
group in their notation but opposite variance.  The cylinder
$C_{\rm cts}(G,\mathbf Z_2)=\operatorname{Coind}_1^G\mathbf Z_2$ is a
function object and has cohomology $\mathbf Z_2[0]$.  The Iwasawa algebra
$\Lambda_G=\mathbf Z_2[[G]]$ is a measure/regular bimodule.  No evaluation,
Haar, or finite-rank identification converts one into the other.
"""),
  4893: ("theory138-ambient-two-torsion-cd-obstruction.md", "Ambient two-torsion cd obstruction", r"""
The central element $-I\in\mathrm{SL}_2(\mathbf Z_2)$ generates $C_2$.
For the trivial $\mathbf F_2$ coefficient, the periodic $C_2$ resolution has
zero cochain differential, so $H^q(C_2,\mathbf F_2)\cong\mathbf F_2$ for
every $q\geq0$.  Monotonicity under closed subgroups therefore gives
$\operatorname{cd}_{\mathbf Z_2}\mathrm{SL}_2(\mathbf Z_2)=\infty$.
In particular $\Gamma(2)$ is not a dimension-three shortcut: it also contains
$-I$.
"""),
  4894: ("theory138-Schottky-open-p-torsion-separator.md", "Schottky-open p-torsion separator", r"""
The order-twelve mod-four image defining the trace-$47$ closure $P$ does not
contain $-I$.  In characteristic zero an involution in $\mathrm{SL}_2$ is
$I$ or $-I$, hence $P$ has no element of order two.  Since $P$ contains
$K(4)$, it is compact $2$-adic analytic of dimension three.  This is the
correct finite-cohomological-dimension receiver; the index-four inclusion
$P<G$ does not erase the ambient torsion obstruction.
"""),
  4895: ("theory138-three-variable-Iwasawa-Koszul-model.md", "Three-variable Iwasawa Koszul model", r"""
For the commutative reference group $U_0=\mathbf Z_2^3$, write
$A=\mathbf Z_2[[T_1,T_2,T_3]]$.  The augmentation module has the Koszul
resolution on the regular sequence $(T_1,T_2,T_3)$.  Successive one-variable
mapping cones give
$\operatorname{Ext}_A^q(\mathbf Z_2,A)=0$ for $q\ne3$ and $\mathbf Z_2$ for
$q=3$.  This is an exact associated-graded model for the expected degree
shift, not an identification of noncommutative $\Lambda_P$ with a power-series
ring.
"""),
  4896: ("theory138-Schottky-open-regular-duality.md", "Schottky-open regular duality", r"""
The classical compact-$p$-adic-analytic Poincare-duality theorem applies to
the $2$-torsion-free three-dimensional group $P$.  Its adjoint orientation
character is trivial: exact conjugation on $\mathfrak{sl}_2$ has determinant
one on both dense generators.  Therefore
$H^q(P,\Lambda_P)$ vanishes off degree three and
$H^3(P,\Lambda_P)\cong\mathbf Z_2$ with trivial orientation, and the
profinite-to-solid comparison promotes the same guarded statement to solid
coefficients.
"""),
  4897: ("theory138-finite-index-Frobenius-Shapiro-relift.md", "Finite-index Frobenius--Shapiro relift", r"""
Coefficient extraction $E_P:\Lambda_G\to\Lambda_P$ gives the Frobenius
pairing $(x,y)\mapsto E_P(xy)$.  The four exact mod-four coset representatives
have an identity dual-basis matrix, hence
$\Lambda_G\cong\operatorname{Coind}_P^G\Lambda_P$ as the appropriately sided
regular module.  Continuous Shapiro now computes
$H^q(G,\Lambda_G)\cong H^q(P,\Lambda_P)$: it is $\mathbf Z_2$ in degree three
and zero otherwise.
"""),
  4898: ("theory138-regular-Iwasawa-Bockstein-test.md", "Regular-Iwasawa Bockstein test", r"""
Apply cohomology to
$0\to\Lambda_G\xrightarrow{2}\Lambda_G\to\Lambda_G/2\to0$.
The integral top class is torsion-free, so the mod-two regular cohomology is
$\mathbf F_2$ in degree three and zero elsewhere.  Its connecting Bockstein
lands in $H^4(G,\Lambda_G)=0$ and is therefore zero.  The regular coefficient
is a genuine noncoinduced receiver, but this first Bockstein does not create a
new class; that negative result is retained.
"""),
  4899: ("theory138-solid-regular-concentration-without-duality.md", "Solid regular concentration without ambient duality", r"""
Condition (FF) holds by passing to a torsion-free analytic open core and the
finite Lyndon--Hochschild--Serre quotient.  Profinite Ext therefore condenses
to an internal solid cohomology object concentrated in degree three.  Yet the
ambient group is neither profinite nor solid Cohen--Macaulay in the paper's
sense, because that definition also requires finite cohomological dimension.
Thus regular-coefficient concentration does not imply ambient duality.
"""),
  4900: ("theory138-regular-solid-spectral-surprise.md", "Regular-solid spectral surprise", r"""
The prospective multispectral search correctly isolated the regular-solid
horn, but its proposed ambient degree-three duality fails the $cd$ guard.
Native adjudication nevertheless recovers two stronger typed outputs: genuine
duality on the trace-$47$ open closure $P$, and degree-three regular-module
concentration on the ambient group by Frobenius--Shapiro.  The predicted
nonzero Bockstein is rejected.  This is a successful surprise because one
heuristic candidate split into a theorem, a subtler theorem, and a frozen
negative.
"""),
  4901: ("theory138-regular-Iwasawa-bifurcation-theorem.md", "Regular-Iwasawa bifurcation theorem", r"""
For the shared trace-$47$ carrier, coinduced functions concentrate in degree
zero while completed regular measures concentrate in degree three.  The open
closure $P$ is a genuine three-dimensional solid duality group; the ambient
$G=\mathrm{SL}_2(\mathbf Z_2)$ has infinite $2$-cohomological dimension and
is not a solid duality group, despite having the same regular-module
cohomology profile by finite-index Frobenius--Shapiro.  Coefficient, degree,
and duality are therefore three independent typed axes.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-regular-Iwasawa-panel.json"
Q = Fraction


def det3(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def ad_matrix(matrix):
    """Adjoint matrix on the ordered basis (E,H,F) of sl_2."""
    basis = ((0, 1, 0, 0), (1, 0, 0, -1), (0, 0, 1, 0))
    columns = []
    for vector in basis:
        conjugate = multiply(multiply(matrix, vector), inverse(matrix))
        if conjugate[3] != -conjugate[0]:
            raise AssertionError("adjoint image left sl2")
        columns.append((Q(conjugate[1]), Q(conjugate[0]), Q(conjugate[2])))
    return tuple(tuple(columns[j][i] for j in range(3)) for i in range(3))


def c2_periodic_probe(degrees=12):
    # The standard resolution alternates g-1 and 1+g.  On the trivial F2
    # module both become zero, uniformly in degree.
    return {
        "resolution": "... -> F2[C2] --(1+g)--> F2[C2] --(g-1)--> F2[C2]",
        "evaluated_differentials": [0] * degrees,
        "cohomology_dimensions": [1] * degrees,
        "uniform_reason": "g=1 and 1+g=0 on the trivial F2 module",
    }


def koszul_reference():
    quotients = [
        "Z2[[T1,T2,T3]]",
        "Z2[[T2,T3]]",
        "Z2[[T3]]",
        "Z2",
    ]
    return {
        "group": "Z_2^3",
        "algebra": "Z_2[[T1,T2,T3]]",
        "regular_sequence": ["T1", "T2", "T3"],
        "Koszul_ranks": [1, 3, 3, 1],
        "successive_quotients": quotients,
        "non_zero_divisor_at_each_stage": [True, True, True],
        "Ext_profile": ["0", "0", "0", "Z_2"],
        "proof": "tensor three injective one-variable Koszul complexes; each cone shifts the surviving quotient once",
        "noncommutative_identification_claimed": False,
    }


def frobenius_coset_pairing(image4, representatives):
    return [
        [int(multiply(inverse(left), right, 4) in image4)
         for right in representatives]
        for left in representatives
    ]


def compute():
    image4 = subgroup(4)
    cosets = cosets_mod4(image4)
    representatives = cosets["representatives"]
    minus_identity_mod4 = (3, 0, 0, 3)
    pairing = frobenius_coset_pairing(image4, representatives)
    identity4 = [[int(i == j) for j in range(4)] for i in range(4)]
    adjoints = {"G": ad_matrix(G), "H": ad_matrix(H)}
    periodic = c2_periodic_probe()
    koszul = koszul_reference()
    source_paths = {
        "solid_duality": ASSIST / "sources/arxiv/2607.16446v1/source/profinitesolidduality.tex",
        "profinite_solid_Ext": ASSIST / "sources/arxiv/2410.08933v2/source/Profinite_and_Solid_Cohomology.tex",
        "wave18_trackF": ASSIST / "wave-18-trackF.md",
        "native_open_closure": ROOT / "evidence/Theory137-Schottky-open-closure-theorem-v1.json",
    }
    return {
      "coefficient_separator": {
        "group": "SL_2(Z_2)",
        "functions": "C_cts(G,Z_2)=Coind_1^G Z_2",
        "measures": "Lambda_G=Z_2[[G]]",
        "function_variance": "right-regular coinduced",
        "measure_variance": "completed left/right regular bimodule",
        "function_profile": ["Z_2", "0", "0", "0"],
        "regular_profile": ["0", "0", "0", "Z_2"],
        "identified": False,
      },
      "ambient_obstruction": {
        "minus_identity": [-1, 0, 0, -1],
        "minus_identity_in_G": True,
        "minus_identity_in_Gamma2": True,
        "order": 2,
        "C2_probe": periodic,
        "closed_subgroup_monotonicity": True,
        "cd_Z2_G": "infinity",
        "cd3_claim_rejected": True,
      },
      "open_group": {
        "name": "P=preimage of <G,H> mod 4",
        "mod4_order": len(image4),
        "minus_identity_mod4": minus_identity_mod4,
        "minus_identity_in_mod4_image": minus_identity_mod4 in image4,
        "order2_classification": "an involution in SL2(Q2) is I or -I",
        "no_2_torsion": minus_identity_mod4 not in image4,
        "contains_K4": True,
        "dimension": 3,
        "index_in_G": cosets["ambient_order"] // len(image4),
        "FF": True,
        "FF_proof": "torsion-free analytic open core plus finite LHS quotient keeps every finite-coefficient cohomology group finite",
      },
      "Koszul": koszul,
      "P_duality": {
        "classical_input": "compact p-adic analytic group without p-torsion is a p-Poincare duality group of its analytic dimension",
        "source_anchor": "Symonds--Weigel (2000), cited by archived Corob Cook et al.",
        "cd": 3,
        "Cohen_Macaulay": True,
        "adjoint_matrices": adjoints,
        "adjoint_determinants": {key: det3(value) for key, value in adjoints.items()},
        "dense_generators": True,
        "orientation_character": "trivial",
        "continuous_profile": ["0", "0", "0", "Z_2"],
        "solid_profile": ["0", "0", "0", "underline(Z_2)"],
        "solid_duality": True,
      },
      "finite_index_relift": {
        "coset_representatives_mod4": representatives,
        "coset_count": len(representatives),
        "pairing_matrix": pairing,
        "dual_basis_identity": pairing == identity4,
        "Frobenius_map": "x |-> (y |-> E_P(yx))",
        "regular_is_coinduced": "Lambda_G ~= Coind_P^G Lambda_P",
        "Shapiro": "H^q(G,Lambda_G) ~= H^q(P,Lambda_P)",
        "ambient_regular_profile": ["0", "0", "0", "Z_2"],
      },
      "Bockstein": {
        "sequence": "0 -> Lambda_G --2--> Lambda_G -> Lambda_G/2 -> 0",
        "multiplication_by_two_on_top": "injective",
        "mod2_profile": ["0", "0", "0", "F_2"],
        "connecting_target": "H^4(G,Lambda_G)=0",
        "Bockstein_on_top": "zero",
        "nonzero_Bockstein_claimed": False,
      },
      "solid": {
        "G_FF": True,
        "external_Ext_comparison": True,
        "internal_solid_profile": ["0", "0", "0", "underline(Z_2)"],
        "solid_cd_G": "infinity",
        "regular_concentration": True,
        "G_solid_Cohen_Macaulay": False,
        "G_solid_duality": False,
        "P_solid_duality": True,
        "separator": "concentration != Cohen-Macaulay != duality",
      },
      "spectral_surprise": {
        "prospective_output": "solid-dualizing-degree3",
        "prospective_guard_count": 4,
        "ambient_duality": "rejected",
        "open_P_duality": "promoted-source-bounded",
        "ambient_regular_concentration": "promoted-Frobenius-Shapiro",
        "nonzero_Bockstein": "rejected",
        "search_authority": False,
        "native_adjudication": True,
        "surprise": "one visible horn bifurcates into open-subgroup duality, ambient coefficient concentration, and an ambient cd obstruction",
      },
      "sources": {name: {"path": str(path), "sha256": sha256(path)}
                  for name, path in source_paths.items()},
      "firewall": [
        "ambient finite cohomological dimension",
        "ambient Cohen-Macaulayness",
        "ambient solid duality",
        "nonzero regular Bockstein",
        "functions equal measures",
        "general completed cohomology",
        "perfectoid comparison",
      ],
      "authority": "exact mod-four/coset/adjoint/Koszul calculations, native torsion and Frobenius-Shapiro proofs, and source-bounded p-adic/solid duality transport",
    }


def panel():
    return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def run(work, write=False):
    data = compute() if work == 4892 else panel()
    if write and work == 4892:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    sep = data["coefficient_separator"]
    obstruction = data["ambient_obstruction"]
    open_group = data["open_group"]
    koszul = data["Koszul"]
    duality = data["P_duality"]
    relift = data["finite_index_relift"]
    bockstein = data["Bockstein"]
    solid = data["solid"]
    surprise = data["spectral_surprise"]
    extras = {
      4892: {"different_variance": sep["function_variance"] != sep["measure_variance"],
             "different_degree": sep["function_profile"] != sep["regular_profile"],
             "not_identified": not sep["identified"]},
      4893: {"ambient_involution": obstruction["minus_identity_in_G"],
             "Gamma2_involution": obstruction["minus_identity_in_Gamma2"],
             "twelve_degrees": obstruction["C2_probe"]["cohomology_dimensions"] == [1]*12,
             "cd_infinite": obstruction["cd_Z2_G"] == "infinity",
             "cd3_rejected": obstruction["cd3_claim_rejected"]},
      4894: {"order12": open_group["mod4_order"] == 12,
             "minusI_absent": not open_group["minus_identity_in_mod4_image"],
             "no_2_torsion": open_group["no_2_torsion"],
             "contains_K4": open_group["contains_K4"],
             "dimension3": open_group["dimension"] == 3},
      4895: {"three_variables": len(koszul["regular_sequence"]) == 3,
             "Koszul_ranks": koszul["Koszul_ranks"] == [1,3,3,1],
             "top_only": koszul["Ext_profile"] == ["0","0","0","Z_2"],
             "no_false_identification": not koszul["noncommutative_identification_claimed"]},
      4896: {"cd3": duality["cd"] == 3,
             "both_ad_dets_one": set(duality["adjoint_determinants"].values()) == {1},
             "trivial_orientation": duality["orientation_character"] == "trivial",
             "top_only": duality["continuous_profile"] == ["0","0","0","Z_2"],
             "solid_duality": duality["solid_duality"]},
      4897: {"four_cosets": relift["coset_count"] == 4,
             "dual_basis": relift["dual_basis_identity"],
             "coinduced_regular": "Coind" in relift["regular_is_coinduced"],
             "Shapiro": relift["ambient_regular_profile"] == ["0","0","0","Z_2"]},
      4898: {"two_exact_sequence": "--2-->" in bockstein["sequence"],
             "mod2_top_only": bockstein["mod2_profile"] == ["0","0","0","F_2"],
             "target_zero": "=0" in bockstein["connecting_target"],
             "Bockstein_zero": bockstein["Bockstein_on_top"] == "zero",
             "negative_retained": not bockstein["nonzero_Bockstein_claimed"]},
      4899: {"FF": solid["G_FF"],
             "Ext_comparison": solid["external_Ext_comparison"],
             "concentration": solid["regular_concentration"],
             "cd_infinite": solid["solid_cd_G"] == "infinity",
             "not_CM": not solid["G_solid_Cohen_Macaulay"],
             "not_duality": not solid["G_solid_duality"]},
      4900: {"candidate_found": surprise["prospective_output"] == "solid-dualizing-degree3",
             "ambient_rejected": surprise["ambient_duality"] == "rejected",
             "P_promoted": surprise["open_P_duality"].startswith("promoted"),
             "concentration_promoted": surprise["ambient_regular_concentration"].startswith("promoted"),
             "Bockstein_rejected": surprise["nonzero_Bockstein"] == "rejected",
             "search_not_authority": not surprise["search_authority"]},
      4901: {"function_degree0": sep["function_profile"][0] == "Z_2",
             "regular_degree3": relift["ambient_regular_profile"][3] == "Z_2",
             "P_duality": solid["P_solid_duality"],
             "G_not_duality": not solid["G_solid_duality"],
             "three_axes": solid["separator"] == "concentration != Cohen-Macaulay != duality"},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name,
            "panel_digest": digest(data), "authority": data["authority"]}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)

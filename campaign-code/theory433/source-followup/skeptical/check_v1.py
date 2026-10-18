"""New bounded receiver checks; no replay of the old 144-group computation."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def pin(path):
    p = ROOT / path
    return {"path": path, "sha256": sha256(p.read_bytes()).hexdigest()}


factor_path = "campaign-code/theory433/root/cover-rational-factors-output-v1.json"
data = json.loads((ROOT / factor_path).read_text())
active = [{k: f[k] for k in ["id", "minimal_factor_dimension", "power",
                            "isotypic_abelian_dimension"]}
          for f in data["factors"] if f["minimal_factor_dimension"]]
assert len(active) == 12
assert sum(f["isotypic_abelian_dimension"] for f in active) == 49
assert all(f["minimal_factor_dimension"] * f["power"] ==
           f["isotypic_abelian_dimension"] for f in active)
assert max(f["minimal_factor_dimension"] for f in active) == 4

targets = []
for p in [11, 19]:
    b = (p - 1) // 2
    typ = set(range(1, b + 1))
    stabilizer = [a for a in range(1, p)
                  if {a * x % p for x in typ} == typ]
    assert stabilizer == [1]
    channels = []
    for i in [1, 97]:
        for j in [1, 2 * b - 1]:
            r = 49 + (j - i) // 2
            assert i + 2 * r - 98 == j
            assert (2 * b - j) + 2 * r - 2 * b == 98 - i
            channels.append({"codimension_r": r, "A_input_degree": i,
                             "B_output_degree": j, "target_Tate_twist": r - 49,
                             "transpose_B_input_degree": 2 * b - j,
                             "transpose_A_output_degree": 98 - i})
    assert all(c["codimension_r"] >= 0 for c in channels)
    assert all(v ** p != 1 for v in [0, -2, -1])
    double_branch_count = 144 * p
    genus_from_double_cover = (2 * (2 * 49 - 2) + double_branch_count + 2) // 2
    cp_ramification = [2 * 144 * (e - 1) // e for e in [3, 3, 2]] + [48 * 2]
    assert cp_ramification == [192, 192, 144, 96]
    genus_from_cp = (144 * (2 * b - 2) + sum(cp_ramification) + 2) // 2
    assert genus_from_double_cover == genus_from_cp == 97 + 72 * p
    targets.append({
        "p": p, "dimension": b, "H10_type": sorted(typ),
        "multiplicative_type_stabilizer": stabilizer,
        "all_corners_strictly_smaller": all(f["minimal_factor_dimension"] < b for f in active),
        "endpoint_channels_killed_for_arbitrary_cycles": channels,
        "finite_correspondence_a1": {
            "equation_over_C49": f"y^2 = u^{p} - 1 = s^{3*p} - 1",
            "degrees_to_C49_and_Cp": [2, 144],
            "quadratic_branch_count": double_branch_count,
            "infinity_points_on_C49": 24,
            "infinity_polynomial_valuation": -6 * p,
            "infinity_points_on_normalization": 48,
            "ramification_to_Cp_at_0_minus2_minus1_infinity": cp_ramification,
            "total_ramification_to_Cp": sum(cp_ramification),
            "normalization_genus": genus_from_cp,
            "arithmetic_genus_in_curve_product": 72 * p + 169,
            "infinity_local_model": "z^2=t^6, up to analytic units and coordinates",
            "infinity_delta_total": 24 * 3,
            "cohomology_class_pt_times_Cp_and_C49_times_pt": [144, 2],
            "both_H1_actions_zero": True,
            "connectedness_reason": "144p simple zeros give odd valuations, so u^p-1 is not a square in C(C49)."
        }
    })

out = {
    "schema": "Theory433IndependentHigherCorrespondenceGuard-v1",
    "authority": "advisory-exact-arithmetic-plus-written-receiver-local-reconstruction",
    "automatic_promotions": 0,
    "baseline_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    "source_pins": [pin(factor_path), pin("campaign-code/theory429/geometry/sources/Milne-abelian-varieties.pdf")],
    "source_locators": [
        {"result": "Milne I.1.2: pointed maps of abelian varieties are homomorphisms", "pdf_page": 15, "printed_page": 9},
        {"result": "Milne I.2.9: full faithfulness over C", "pdf_page": 20, "printed_page": 14},
        {"result": "Milne I.8.7(c): dual/Poincare universal property; normalized divisorial correspondences", "pdf_page": 43, "printed_page": 37},
        {"result": "Milne I.10.1: Poincare reducibility", "pdf_page": 48, "printed_page": 42}
    ],
    "active_corners_consumed_without_replay": active,
    "targets": targets,
    "guards": [
        "Complex smooth projective normalizations, rational Betti cohomology, algebraic cycles with rational coefficients.",
        "The corners are group-algebra matrix corners up to isogeny; no corner simplicity is required or asserted.",
        "CM19 hyperelliptic type {1,...,9} is distinct from the inherited rank7 exceptional CM19 type.",
        "The explicit finite-correspondence branch counts use a=1. All nonzero a are complex-isomorphic after choosing roots, without a canonical marking.",
        "Cohomological divisor algebra is a tensor product; a tensor-product isomorphism of Chow divisor subalgebras is not asserted.",
        "No higher-cycle, all-odd arbitrary-cycle, Chow-zero, integral-marking, or native-composition conclusion."
    ],
    "protected_effort": {
        "substantive_minutes_conservative": 6,
        "protected_paper_to_execution_minutes_conservative": 2,
        "uncertainty_minutes": [5, 8],
        "protected_uncertainty_minutes": [1.5, 3],
        "basis": "Retrospective attention estimate; source-hypothesis adaptation, variance reconstruction and new finite-correspondence challenge. No reading-only, waiting, packaging, old-group replay or independent-family credit.",
        "realization": "separately_callable_checker_and_written_receiver_local_arguments",
        "native_composition": False
    }
}
(HERE / "advisory-v1.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({"status": "PASS", "active_corners": len(active),
                  "target_stabilizers": [t["multiplicative_type_stabilizer"] for t in targets],
                  "normalization_genera": [t["finite_correspondence_a1"]["normalization_genus"] for t in targets],
                  "automatic_promotions": 0}))

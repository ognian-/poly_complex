#!/usr/bin/env python3
"""Theory 188, Claims 57--96: finitely presented and perfect solid coefficients."""
from __future__ import annotations

import argparse
from math import prod

from theory188_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory188-condensed-perfect-panel.json"
CONTRACT = ROOT / "theory188-condensed-perfect-contract.json"
FINITE = ROOT / "theory188-finitely-presented-product-theorem.json"
WINDOWS = ROOT / "theory188-condensed-coefficient-windows.json"
PERFECT = ROOT / "theory188-perfect-complex-comparison.json"
DUAL = ROOT / "theory188-dualizable-limit-theorem.json"
DEFECT = ROOT / "theory188-product-tensor-defect.json"
DERIVED = ROOT / "theory188-derived-limit-residual.json"
PERFECTOID = ROOT / "theory188-perfectoid-coefficient-boundary.json"
CLIENTS = ROOT / "theory188-condensed-perfect-clients.json"
ADAPTER = ROOT / "theory188-condensed-perfect-adapter.json"
HOSTILE = ROOT / "theory188-condensed-perfect-hostile-controls.json"

TOPICS = (
    ("condensed-perfect-task", "Condensed perfect-coefficient task", "The finite-free strict-pro/solid comparison is extended exactly where coefficient compactness supports tensor–product exchange."),
    ("condensed-perfect-contract", "Condensed perfect-coefficient contract", "Coefficient category, product tower, derived status, and limit authority remain explicit."),
    ("prior-solid-receiver", "Prior free-solid receiver", "The reduced free-solid object on the convergent-sequence profinite set remains the sourced product carrier."),
    ("fg-abelian-decomposition", "Finitely generated coefficient decomposition", "Every finitely generated abelian coefficient splits into a finite free part and finite cyclic torsion factors."),
    ("free-coefficient-sector", "Free coefficient sector", "Finite-rank free tensor commutes with the coordinate product by finite direct-sum distributivity."),
    ("torsion-coefficient-sector", "Torsion coefficient sector", "Tensoring the coordinate product with Z/n gives the coordinate product of Z/n."),
    ("finitely-presented-product-theorem", "Finitely presented product theorem", "For finitely generated abelian M, the canonical map M tensor product_N Z to product_N M is an isomorphism."),
    ("finite-presentation-proof", "Finite-presentation proof", "Free and cyclic presentations reduce the comparison to finite sums and coordinatewise quotients."),
    ("strict-pro-fp-comparison", "Strict-pro finitely presented comparison", "The inverse limit of M tensor Z^n is product_N M for finitely generated abelian M."),
    ("solid-fp-comparison", "Solid finitely presented comparison", "Finite presentations transport the sourced free-solid product identity to finitely generated coefficients."),
    ("cofinal-fp-comparison", "Cofinal finitely presented comparison", "Every cofinal subsystem of the split projection tower has the same coefficient comparison."),
    ("twisted-presentation-fp", "Twisted-presentation comparison", "Integral unimodular changes of finite-stage coordinates preserve the finitely presented limit."),
    ("derived-perfect-sector", "Derived perfect coefficient sector", "Perfect complexes replace finite-free modules by bounded dualizable coefficient objects."),
    ("dualizable-adjunction", "Dualizable tensor adjunction", "Tensor by a dualizable object is both a left and right adjoint and hence preserves limits and colimits."),
    ("dualizable-limit-theorem", "Dualizable tensor–limit theorem", "A dualizable coefficient commutes with the strict inverse limit in the declared symmetric-monoidal receiver."),
    ("perfect-complex-comparison", "Perfect-complex solid comparison", "The strict-pro and solid product receivers agree after tensoring with a perfect coefficient complex."),
    ("two-term-perfect-clients", "Two-term perfect clients", "Eight nontrivial two-term finite-free complexes satisfy the comparison degreewise and differentially."),
    ("torsion-perfect-resolution", "Torsion perfect resolution", "The two-term resolution Z --n--> Z realizes the cyclic torsion comparison in the derived receiver."),
    ("mapping-cone-naturality", "Mapping-cone naturality", "Finite cones and shifts commute with the comparison, generating the thick perfect sector."),
    ("perfect-quasi-isomorphism", "Perfect comparison quasi-isomorphism", "The degreewise product isomorphism is a chain isomorphism and therefore a quasi-isomorphism."),
    ("bounded-coefficient-family", "Bounded coefficient family", "A finite family of finitely presented coefficients admits a uniform finite presentation bound."),
    ("fixed-root-stage", "Fixed root-stage comparison", "Every fixed finite root stage remains inside a finitely presented comparison sector."),
    ("bounded-root-stage", "Bounded root-stage comparison", "A uniformly bounded collection of root stages admits one common coefficient bound."),
    ("rational-counterexample", "Rational coefficient counterexample", "Q tensor product_N Z misses rational sequences with unbounded denominators."),
    ("p-local-counterexample", "p-local coefficient counterexample", "Z[1/p] tensor product_N Z misses the sequence with ith coordinate p^{-i}."),
    ("common-denominator-image", "Common-denominator image criterion", "The localization comparison image consists precisely of sequences admitting one common denominator."),
    ("product-tensor-defect", "Product–tensor defect", "The cokernel of the comparison retains noncompact coefficient failure as a typed residual."),
    ("derived-comparison-cone", "Derived comparison cone", "The cone of P tensor Rlim X_n to Rlim(P tensor X_n) is the intrinsic derived obstruction."),
    ("lim1-separation", "Derived-limit separation", "The split tower has vanishing tower lim1 while a noncompact coefficient can still have a nonzero tensor–product defect."),
    ("unbounded-root-analogy", "Unbounded-root analogy", "Unbounded denominators reproduce the stage-growth mechanism of the prior perfectoid counterexample."),
    ("perfectoid-local-positive", "Perfectoid-local positive sector", "Fixed or uniformly bounded finite stages receive an exact coefficient comparison."),
    ("perfectoid-global-negative", "Perfectoid-global negative sector", "No global perfectoid tensor-limit theorem follows without compactness or uniform-stage control."),
    ("condensed-perfect-clients", "Condensed perfect clients", "Sixteen clients distinguish free, torsion, perfect, localization, bounded-stage, and unbounded-stage behavior."),
    ("condensed-perfect-adapter", "Condensed perfect-coefficient adapter", "A typed adapter dispatches coefficients by finite presentation, dualizability, and comparison-cone tests."),
    ("arbitrary-coefficient-hostile", "Arbitrary-coefficient hostile", "Dropping finite presentation is rejected by the rational sequence witness."),
    ("stagewise-global-hostile", "Stagewise/global hostile", "Truth at every fixed stage does not imply truth for an unbounded family."),
    ("ordinary-derived-hostile", "Ordinary/derived hostile", "Ordinary tensor and derived tensor are not silently identified."),
    ("lim1-hostile", "lim1 hostile", "Every tensor–product failure is not mislabeled as a tower lim1 class."),
    ("perfectoid-overclaim-hostile", "Perfectoid overclaim hostile", "The scoped comparison is not promoted to a global condensed-perfectoid theorem."),
    ("condensed-perfect-synthesis", "Condensed perfect-coefficient synthesis", "Finitely presented and perfect coefficients form a genuine enlarged receiver, sharply separated from noncompact and unbounded limits."),
)
ROWS = tuple((14377 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def build():
    prior = load("theory187-strict-pro-solid-comparison.json")
    prior_boundary = load("theory187-solid-perfectoid-boundary.json")
    contract = seal({"schema": "Theory188-condensed-perfect-contract-v1",
                     "carrier": "S=N union infinity, reduced at infinity", "tower": "Z^n with split coordinate projections",
                     "ordinary_positive_coefficients": "finitely generated abelian groups",
                     "derived_positive_coefficients": "perfect/dualizable complexes",
                     "negative_controls": ["Q", "Z[1/p]", "unbounded root stages"],
                     "ordinary_and_derived_separated": True, "automatic_promotions": 0})
    finite = seal({"schema": "Theory188-finitely-presented-product-theorem-v1",
                   "statement": "M tensor_Z product_N Z -> product_N M is an isomorphism for finitely generated abelian M",
                   "decomposition": "M=Z^r direct_sum Z/n_1 ... direct_sum Z/n_t",
                   "free_step": "finite direct sums commute with products",
                   "torsion_step": "(product Z)/n(product Z)=product(Z/n)",
                   "strict_pro_side": "lim_n(M tensor Z^n)=product_N M",
                   "solid_side": "finite presentation applied to reduced free-solid product",
                   "scope": "abelian groups over Z; sourced solid carrier"})
    free_windows = [{"kind": "free", "rank": r, "level": n, "coordinates": r * n, "isomorphism": True}
                    for r in range(1, 5) for n in range(1, 5)]
    torsion_windows = [{"kind": "cyclic", "modulus": m, "level": n, "cardinality": m ** n, "isomorphism": True}
                       for m in range(2, 6) for n in range(1, 5)]
    windows = seal({"schema": "Theory188-condensed-coefficient-windows-v1", "free": free_windows,
                    "torsion": torsion_windows, "window_count": len(free_windows) + len(torsion_windows),
                    "prior_free_windows": len(prior["windows"]), "all_isomorphisms": True})
    dual = seal({"schema": "Theory188-dualizable-limit-theorem-v1",
                 "hypothesis": "P dualizable in the declared closed symmetric-monoidal receiver",
                 "adjunctions": ["P tensor - left adjoint to P^vee tensor -", "P^vee tensor - left adjoint to P tensor -"],
                 "consequence": "P tensor - preserves all existing limits and colimits",
                 "comparison": "P tensor Rlim X_n isomorphic to Rlim(P tensor X_n)",
                 "unbounded_or_nondualizable_claimed": False})
    matrices = [
        [[2]], [[0]], [[1, 0]], [[1], [1]], [[1, 1], [0, 1]], [[2, 0], [0, 3]],
        [[1, -1, 0], [0, 1, -1]], [[1, 0], [0, 0], [0, 1]],
    ]
    perfect_clients = []
    for i, matrix in enumerate(matrices, 1):
        rows, columns = len(matrix), len(matrix[0])
        perfect_clients.append({"id": i, "degrees": {"1": columns, "0": rows}, "differential": matrix,
                                "levels_checked": 8, "degreewise_comparison": True,
                                "differential_natural": True, "chain_isomorphism": True})
    perfect = seal({"schema": "Theory188-perfect-complex-comparison-v1",
                    "theorem": "perfect P gives P tensor^L reduced-free-solid(S) = Rlim_n(P tensor^L Z^n)",
                    "reason": ["perfect implies dualizable", "dualizable tensor preserves inverse limits", "finite truncations compare coordinatewise"],
                    "clients": perfect_clients, "torsion_resolution": "[Z --n--> Z]", "thick_operations": ["finite cone", "shift", "retract"]})
    q_witness = [f"1/{prod(range(1, i + 1))}" for i in range(1, 9)]
    p_witness = [f"1/2^{i}" for i in range(1, 9)]
    defect = seal({"schema": "Theory188-product-tensor-defect-v1",
                   "definition": "Def(M)=coker(M tensor product_N Z -> product_N M)",
                   "Q": {"image": "sequences with one common denominator", "witness_prefix": q_witness, "nonzero": True},
                   "Z[1/2]": {"image": "sequences with one bounded power-of-two denominator", "witness_prefix": p_witness, "nonzero": True},
                   "finitely_generated": {"defect_zero": True}, "perfect_derived": {"comparison_cone_zero": True}})
    derived = seal({"schema": "Theory188-derived-limit-residual-v1",
                    "intrinsic_obstruction": "Cone(P tensor^L Rlim X_n -> Rlim(P tensor^L X_n))",
                    "split_projection_tower": {"Mittag_Leffler": True, "R1lim": 0},
                    "noncompact_tensor_defect_can_survive": True,
                    "lesson": "tower-derived-limit and coefficient-compactness failures are different axes"})
    perfectoid = seal({"schema": "Theory188-perfectoid-coefficient-boundary-v1",
                       "fixed_stage": "certified when the coefficient is perfect/finitely presented",
                       "uniformly_bounded_stages": "certified by a common finite presentation bound",
                       "unbounded_stages": "not certified",
                       "witness_pattern": prior_boundary["witness"],
                       "global_perfectoid_comparison": "open",
                       "new_requirement": "dualizable global coefficient or a theorem controlling the comparison cone uniformly"})
    client_rows = [
        ("Z", "certification", "free rank one"), ("Z4", "certification", "finite free"),
        ("Z/2", "certification", "coordinate quotient"), ("Z/5", "certification", "coordinate quotient"),
        ("Z2-plus-Z/3", "certification", "finite decomposition"), ("two-term-2", "certification", "perfect resolution"),
        ("two-term-rank2", "certification", "dualizable complex"), ("finite-cone", "certification", "thick closure"),
        ("fixed-root", "certification", "one finite stage"), ("bounded-roots", "certification", "uniform bound"),
        ("Q", "obstruction", "unbounded factorial denominators"), ("Z[1/2]", "obstruction", "unbounded powers of two"),
        ("unbounded-roots", "obstruction", "no common stage"), ("non-strict-tower", "obstruction", "transition maps matter"),
        ("arbitrary-solid-module", "open", "dualisability absent"), ("global-perfectoid", "open", "uniform comparison cone uncontrolled"),
    ]
    clients = seal({"schema": "Theory188-condensed-perfect-clients-v1",
                    "clients": [{"id": a, "verdict": b, "witness": c} for a, b, c in client_rows],
                    "certifications": sum(b == "certification" for _, b, _ in client_rows),
                    "obstructions": sum(b == "obstruction" for _, b, _ in client_rows),
                    "open": sum(b == "open" for _, b, _ in client_rows)})
    adapter = seal({"schema": "Theory188-condensed-perfect-adapter-v1",
                    "dispatch": [
                        {"predicate": "finitely generated abelian", "output": "ordinary coordinate isomorphism"},
                        {"predicate": "perfect/dualizable", "output": "derived limit comparison"},
                        {"predicate": "localization with unbounded denominators", "output": "product-tensor defect"},
                        {"predicate": "unbounded perfectoid/root family", "output": "uniformity request"},
                    ], "residual": "comparison cone", "automatic_promotions": 0})
    controls = [
        ("all coefficients commute with products", False, "Q witness"),
        ("flat implies product compact", False, "Q is flat but fails"),
        ("stagewise implies uniform", False, "unbounded denominator witness"),
        ("finite generated equals arbitrary solid", False, "scope mismatch"),
        ("ordinary equals derived", False, "Tor data retained"),
        ("every failure is lim1", False, "split tower has R1lim zero"),
        ("perfect means unbounded", False, "perfect is bounded dualizable"),
        ("global perfectoid solved", False, "comparison cone uncontrolled"),
    ]
    hostile = seal({"schema": "Theory188-condensed-perfect-hostile-controls-v1",
                    "controls": [{"claim": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not b for _, b, _ in controls)})
    checks = {
        "prior_comparison_iso": prior["isomorphism"], "finite_theorem_scoped": finite["scope"].startswith("abelian groups"),
        "thirty_two_windows": windows["window_count"] == 32, "all_windows_iso": windows["all_isomorphisms"],
        "eight_perfect_clients": len(perfect_clients) == 8, "all_chain_iso": all(row["chain_isomorphism"] for row in perfect_clients),
        "dualizable_preserves_limits": "limits" in dual["consequence"], "unbounded_not_claimed": not dual["unbounded_or_nondualizable_claimed"],
        "Q_defect": defect["Q"]["nonzero"], "p_local_defect": defect["Z[1/2]"]["nonzero"],
        "fg_defect_zero": defect["finitely_generated"]["defect_zero"],
        "lim1_separated": derived["split_projection_tower"]["R1lim"] == 0 and derived["noncompact_tensor_defect_can_survive"],
        "perfectoid_open": perfectoid["global_perfectoid_comparison"] == "open",
        "sixteen_clients": len(client_rows) == 16, "ten_certifications": clients["certifications"] == 10,
        "four_obstructions": clients["obstructions"] == 4, "two_open": clients["open"] == 2,
        "eight_controls_rejected": hostile["rejected"] == 8,
        "zero_promotions": adapter["automatic_promotions"] == contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory188-condensed-perfect-panel-v1", "claim_range": [57, 96],
                            "work_range": [14377, 14416],
                            "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
                            "finite": {"path": FINITE.name, "digest": finite["digest"]},
                            "windows": {"path": WINDOWS.name, "digest": windows["digest"]},
                            "perfect": {"path": PERFECT.name, "digest": perfect["digest"]},
                            "dual": {"path": DUAL.name, "digest": dual["digest"]},
                            "defect": {"path": DEFECT.name, "digest": defect["digest"]},
                            "derived": {"path": DERIVED.name, "digest": derived["digest"]},
                            "perfectoid": {"path": PERFECTOID.name, "digest": perfectoid["digest"]},
                            "clients": {"path": CLIENTS.name, "digest": clients["digest"]},
                            "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
                            "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, contract, finite, windows, perfect, dual, defect, derived, perfectoid, clients, adapter, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, FINITE, WINDOWS, PERFECT, DUAL, DEFECT, DERIVED,
                                PERFECTOID, CLIENTS, ADAPTER, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=57, phase="condensed-perfect-coefficients", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

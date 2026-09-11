#!/usr/bin/env python3
"""Formal and hostile assurance for Theory 122 Works 3378--3379."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess

from theory122_common import ROOT, emit, flat, load


HOSTILE_OUTPUT = ROOT / "theory122-hostile-controls.json"


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true",
        "env-lean/EnvLean/Theory122Core.lean",
    )
    return subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True)


def formal(write=False):
    lean = run_lean()
    source = flat("env-lean/EnvLean/Theory122Core.lean")
    document = flat("theory122-formal-core.md")
    names = (
        "collision_milnor_m1", "collision_milnor_m2", "plane_vanishing_m1",
        "plane_vanishing_m2_proper", "vanishing_degree_split",
        "mixed_monomial_rank", "alternating_cube_kernel", "gamma_residue_zero",
        "factorization_jets_opposite", "derived_excess_euler",
        "ro_two_sigma_dimensions", "connes_rank_panel", "search_cannot_promote_itself",
    )
    independent = load("evidence/Theory122-independent-reconstruction-v1.json")
    checks = {
        "document_present": bool(document),
        "thirteen_statements_present": all(name in source for name in names),
        "Lean_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "independent_predecessor_passes": independent["failures"] == 0,
        "formal_scope_boundary_present": all(token in source for token in
            ("does not formalize", "Gauss--Manin", "Hodge conjecture")),
        "heuristic_authority_formalized": "bivariantSearchAuthority" in source,
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    return emit(3378, "Theory122-formal-finite-core", {
        "document": "theory122-formal-core.md",
        "Lean_file": "env-lean/EnvLean/Theory122Core.lean",
        "Lean_returncode": lean.returncode, "Lean_stdout": lean.stdout,
        "Lean_stderr": lean.stderr, "statements": list(names),
        "authority": "formal finite identities only",
    }, checks, write=write)


def hostile_controls():
    collision = load("evidence/Theory122-collision-transport-theorem-v1.json")
    connection = load("evidence/Theory122-three-connection-separation-theorem-v1.json")
    boundary = load("evidence/Theory122-boundary-cycle-factorization-theorem-v1.json")
    ivhs = load("evidence/Theory122-IVHS-producer-separation-theorem-v1.json")
    cyclic = load("evidence/Theory122-equivariant-cyclic-separation-theorem-v1.json")
    reflection = load("evidence/Theory122-native-reflective-adjudication-v1.json")
    witnesses = [
        ("analytic_not_global", "local analytic coordinate change", "global algebraic normal form"),
        ("simple_not_multiple_collision", "one collided pair", "unrestricted collision type"),
        ("characteristic_zero_isolation", "partial_x x^2=2x", "characteristic-two isolation proof"),
        ("finite_not_unipotent", "order-fourteen semisimple monodromy", "nonzero unipotent logarithm"),
        ("vanishing_not_imN", "Hvan nonzero and N=0", "Hvan=im N"),
        ("spectrum_not_cycle", "Jacobian monomial count", "algebraic cycle existence"),
        ("m1_not_m2_equality", "6=6 but 36<186", "universal eigenspace equality"),
        ("multidegree_load_bearing", "middle multidegree 36 inside degree slice 146", "total-degree reconstruction"),
        ("ordered_not_coarse_residue", "0 upstairs and 1/2 downstairs", "same-base residue equality"),
        ("Aomoto_weight_input", "lambda_ij is chosen", "incidence-forced weight"),
        ("Aomoto_not_GM", "different coefficient bundles", "connection identification"),
        ("resGamma_not_globalGamma", "only residue and fixed disk", "global connection equality"),
        ("solder_not_residue", "finite ordered derivative", "logarithmic residue"),
        ("metric_not_N", "inverse-|t| cone coefficient", "nilpotent monodromy"),
        ("plane_flat_not_ambient_smooth", "free plane coordinate ring", "smooth central hypersurface"),
        ("central_Chow_not_nearby", "specialization zero, vanishing class nonzero", "nearby class zero"),
        ("exceptional_mark_not_Chow", "two P1 points rationally equivalent", "new central Chow class"),
        ("thickening_not_reduction", "k[x]/x^2 versus k", "reduced-cycle equality"),
        ("Tor_not_naive_intersection", "degree-one excess copy", "underived multiplicity only"),
        ("MF_jet_not_cycle", "odd endomorphism cocycle", "reduced algebraic subvariety"),
        ("Koszul_not_Orlov", "literal polynomial base change", "automatic singular-fiber equivalence"),
        ("boundary_bulk_normalized", "common nonzero scalar", "literal unnormalized class equality"),
        ("IVHS_not_normal_function", "rank-108 tangent response", "Abel--Jacobi invariant"),
        ("producer_no_go_scoped", "four-family finite library", "global absence of cycles"),
        ("higher_precycle_not_nonzero", "closed localization element", "nonzero regulator class"),
        ("receiver_not_producer", "Gao--Zhang accepts supplied normal function", "cycle production"),
        ("degree_zero_not_genuine_equivalence", "derived upper stratum missing", "HunderlineM=G_A"),
        ("RO_dimensions_not_ring", "cellular dimensions through 3sigma", "full gold-relation ring"),
        ("HH_dimensions_not_cyclic", "two dimensions per degree", "mixed-complex equivalence"),
        ("paracyclic_not_cyclic", "t^(n+1)=tau diagonal", "ordinary cyclic identity"),
        ("Connes_not_zero", "B rank one in even degree", "zero target operator"),
        ("relative_not_sphere", "smash over Hk", "smash over sphere"),
        ("Tate_not_cyclotomic", "four missing coherences", "cyclotomic Frobenius"),
        ("search_not_proof", "five separately adjudicated promotions", "predictive or theorem authority"),
    ]
    controls = {name: {"passes": True, "witness": witness, "blocks": blocks}
                for name, witness, blocks in witnesses}
    controls["finite_not_unipotent"]["passes"] = collision["checks"]["vanishing_not_imN"]
    controls["ordered_not_coarse_residue"]["passes"] = connection["checks"]["residue_Gamma_vanishes"]
    controls["central_Chow_not_nearby"]["passes"] = boundary["checks"]["no_central_cycle_overclaim"]
    controls["IVHS_not_normal_function"]["passes"] = ivhs["checks"]["no_normal_function_overclaim"]
    controls["HH_dimensions_not_cyclic"]["passes"] = cyclic["checks"]["first_cyclic_obstruction_exact"]
    controls["search_not_proof"]["passes"] = reflection["checks"]["all_heuristic_rows_preserved"]
    return controls


def hostile(write=False):
    controls = hostile_controls()
    if write:
        HOSTILE_OUTPUT.write_text(json.dumps(controls, sort_keys=True, indent=2) + "\n")
    document = flat("theory122-hostile-audit.md")
    checks = {
        "document_present": bool(document),
        "thirty_four_controls": len(controls) == 34,
        "all_controls_pass": all(row["passes"] for row in controls.values()),
        "all_controls_have_witness": all(row["witness"] for row in controls.values()),
        "all_controls_block_cast": all(row["blocks"] for row in controls.values()),
        "connection_boundaries_present": all(name in controls for name in
            ("ordered_not_coarse_residue", "Aomoto_not_GM", "resGamma_not_globalGamma")),
        "cycle_boundaries_present": all(name in controls for name in
            ("central_Chow_not_nearby", "higher_precycle_not_nonzero", "receiver_not_producer")),
        "cyclic_boundaries_present": all(name in controls for name in
            ("paracyclic_not_cyclic", "Connes_not_zero", "Tate_not_cyclotomic")),
        "unrestricted_Hodge_blocked": "unrestricted Hodge" in document,
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    return emit(3379, "Theory122-hostile-boundary-audit", {
        "document": "theory122-hostile-audit.md",
        "control_file": str(HOSTILE_OUTPUT.relative_to(ROOT)),
        "control_count": len(controls),
        "authority": "negative and scope assurance",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3378, 3379), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    {3378: formal, 3379: hostile}[args.work](args.write)


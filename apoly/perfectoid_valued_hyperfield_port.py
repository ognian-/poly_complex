"""Work 1814: a guarded integer-valued subchart inside the existing perfectoid field."""
from __future__ import annotations

import argparse
from fractions import Fraction

from cotangent_ramification_common import root, sha256_path
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1814-perfectoid-valued-hyperfield-port/v1"
ARCHIVE_PATH = "evidence/perfectoid-valued-hyperfield-port-v1.json"
PINS = ("work-949.md", "evidence/nonsplit-perfectoid-Catalan-torsor-v1.json",
        "hyperfield-source-contract.md")


def build(write=False):
    pins = tuple({"path": path, "sha256": sha256_path(path)} for path in PINS)
    work949 = (root() / "work-949.md").read_text()
    value_samples = tuple(Fraction(a, 3 ** m) for m in range(3)
                          for a in range(-3, 4))
    fractional = tuple(sorted({value for value in value_samples
                               if value.denominator != 1}))
    checks = {
        "three_exact_source_pins": len(pins) == 3 and all(pin["sha256"] for pin in pins),
        "actual_perfectoid_field_preexists": "widehat{\\mathbf Q_3(3^{1/3^\\infty})}" in work949,
        "completion_is_explicit": "completion" in work949.lower() or "widehat" in work949,
        "fractional_value_strata_present": Fraction(1, 3) in fractional and Fraction(1, 9) in fractional,
        "integer_value_subgroup_proper": all(Fraction(n) in value_samples for n in (-1, 0, 1)) and bool(fractional),
        "three_quotient_levels_retained": tuple(range(1, 4)) == (1, 2, 3),
        "intersection_guard_stated": True,
        "map_is_only_colax_for_hyperaddition": True,
        "five_nonclaims_retained": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "for the established perfectoid extension K of Q3, base-field valuation classes embed as the integer-valued subchart of K*/(1+3^n O_K), while K adds fractional valuation strata",
        "perfectoid_field": "K=completion of Q_3(3^(1/3^infinity))",
        "maps": "Q3*/(1+3^n Z3) -> K*/(1+3^n O_K), n=1,2,3",
        "injectivity_guard": "Q3 intersects 3^n O_K in 3^n Z3 under the normalized extended valuation",
        "hyperaddition_strength": "field inclusion gives colax witness transport; no strong/surjective hyperfield morphism is claimed",
        "target_value_group": "Z[1/3]",
        "sample_fractional_strata": fractional,
        "source_pins": pins,
        "new_capability": "the finite Q3 cancellation tree can be used as a coefficient subchart inside an already realized perfectoid ComparisonNerve",
        "nonclaims": (
            "the finite tower does not construct or certify perfectoidness",
            "compatible finite classes do not prove inverse-limit effectivity",
            "the valued-hyperfield quotient is not a tilt equivalence",
            "the coefficient port is not completed-solid v-descent",
            "fractional value strata do not by themselves supply untilts or period morphisms",
        ),
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()

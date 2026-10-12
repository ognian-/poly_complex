"""Expose frozen integral checkers with independently reviewed output semantics.

The primary programs remain immutable. This transport does not upgrade finite
checks to native constructions or certify their written geometric premises.
"""
from pathlib import Path
import argparse
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
PRIMARY = ROOT / "campaign-code/theory385/integral-history"
PROGRAMS = {
    "local": "local_coefficients_v1.py",
    "law": "source_law_prism_v1.py",
    "jets": "jets_v1.py",
    "exterior": "exterior_nonunimodular_v1.py",
    "transpose": "transpose_framing_v1.py",
    "sevenary": "sevenary_v1.py",
}
OUTPUT_SCHEMA = "Theory385IntegralReviewedOutput-v1"


def qualify(service, result):
    corrections = []
    if result.get("status") != "checked":
        return corrections
    if service == "law":
        result["physical_flow"]["forcing_integral"] = (
            "The planar parameterized prism is a singular 3-chain. For a smooth "
            "2-form beta, its signed 2-face integrals sum to integral_P d beta=0. "
            "A smooth 1-form instead satisfies Stokes on each 2-face and its "
            "1-dimensional boundary. On the uncut tube, i_v(dx wedge dy)=dH."
        )
        corrections.append("Replaced the primary's dimensionally invalid 1-form/3-chain Stokes sentence.")
    elif service == "local":
        character = result["character"]
        negative = [i for i, value in enumerate(character) if value == -1]
        result["coefficient_local_contraction"] = dict(
            negative_axes=negative,
            selected_axis=negative[0] if negative else None,
            coefficient="-1/2" if negative else None,
            statement=(
                "On the one-cell Koszul model, after inverting 2 use h=-e_i wedge/2 "
                "on the selected negative character axis. This is not an integral contraction."
                if negative else
                "All characters are trivial. No negative-axis contraction is supplied; "
                "the ordinary torus cohomology persists."
            ),
        )
        corrections.append("Selected an actual negative character axis; no contraction asserted for a trivial character.")
    elif service == "transpose":
        result["cyclic_coefficient_kernel"] = result.pop("transpose_kernel")
        result["cyclic_coefficient_image"] = result.pop("transpose_image")
        result["cyclic_coefficient_cokernel_order"] = result.pop("transpose_cokernel_order")
        result["cyclic_coefficient_scope"] = (
            "These groups are for multiplication by 7 on the supplied cyclic Z/n "
            "coefficient. No full building-chain coinvariant module or homology is computed."
        )
        result["valued_functor"]["required_retained_data"] = [
            "cocharacter diag(z,z^-1,1)", "punctured frame", "reference C[[t]] lattice",
        ]
        result["valued_functor"]["functor"] = (
            "The declared cocharacter modification of the retained reference lattice "
            "along z=t^n gives diag(t^n,t^-n,1)C[[t]]^3. Pullback of a bare trivial "
            "bundle does not select this modified lattice."
        )
        corrections.append("Separated cyclic coefficient torsion from full coinvariants and made the lattice modification data explicit.")
    return corrections


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--service", choices=PROGRAMS, required=True)
    parser.add_argument("--input", required=True)
    arguments = parser.parse_args()
    try:
        path = Path(arguments.input).resolve()
        if path.stat().st_size > 5000:
            raise ValueError("input exceeds 5000 bytes")
        command = [str(ROOT / "campaign-code/theory361/run-python.sh"),
                   str(PRIMARY / PROGRAMS[arguments.service]), "--input", str(path)]
        completed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
                                   timeout=190 if arguments.service == "sevenary" else 130)
        if len(completed.stdout.encode()) > 4_000_000:
            raise ValueError("output exceeds 4000000 bytes")
        result = json.loads(completed.stdout)
        if type(result) is not dict or result.get("status") not in {
            "checked", "guard-rejected", "bounded-resource-stop",
        }:
            raise ValueError("invalid primary result")
        if completed.returncode not in (0, 2, 3):
            raise ValueError("unexpected primary exit code")
        corrections = qualify(arguments.service, result)
        output = dict(schema=OUTPUT_SCHEMA, status=result["status"], result=result,
                      current_output_qualifications=corrections,
                      written_mathematical_authority="Root admission and independent review remain separate.",
                      native_ports=0, automatic_promotions=0)
        code = completed.returncode
    except subprocess.TimeoutExpired:
        output = dict(schema=OUTPUT_SCHEMA, status="bounded-resource-stop",
                      reason="declared subprocess time bound", automatic_promotions=0)
        code = 3
    except (ValueError, TypeError, KeyError, OSError, UnicodeError, RecursionError) as error:
        output = dict(schema=OUTPUT_SCHEMA, status="guard-rejected",
                      reason=str(error), automatic_promotions=0)
        code = 2
    print(json.dumps(output, sort_keys=True))
    raise SystemExit(code)


if __name__ == "__main__":
    main()

"""Work 1801: the complex-modulus quotient and its triangle hyperaddition."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1801-modulus-quotient-hyperfield/v1"
ARCHIVE_PATH = "evidence/modulus-quotient-hyperfield-v1.json"


def interval(left, right):
    return (abs(left - right), left + right)


def cosine_for_output(left, right, output):
    if left == 0 or right == 0:
        return None
    return (output * output - left * left - right * right) / (2 * left * right)


def panel(left, right, output):
    lower, upper = interval(left, right)
    cosine = cosine_for_output(left, right, output)
    return {
        "inputs": (left, right), "output": output, "interval": (lower, upper),
        "admissible": lower <= output <= upper,
        "relative_phase_cosine": cosine,
        "law_of_cosines_exact": cosine is None or
            left * left + right * right + 2 * left * right * cosine == output * output,
        "phase_regime": "degenerate" if cosine is None else
            ("endpoint" if abs(cosine) == 1 else "interior"),
    }


def build(write=False):
    panels = (
        panel(Fraction(2), Fraction(1), Fraction(3)),
        panel(Fraction(2), Fraction(1), Fraction(1)),
        panel(Fraction(2), Fraction(1), Fraction(2)),
        panel(Fraction(1), Fraction(1), Fraction(0)),
        panel(Fraction(0), Fraction(3), Fraction(3)),
    )
    checks = {
        "five_exact_panels": len(panels) == 5,
        "every_panel_admissible": all(row["admissible"] for row in panels),
        "law_of_cosines_constructs_witness": all(row["law_of_cosines_exact"] for row in panels),
        "interior_cosine_is_minus_quarter": panels[2]["relative_phase_cosine"] == Fraction(-1, 4),
        "outer_endpoint_is_parallel": panels[0]["relative_phase_cosine"] == 1,
        "inner_endpoint_is_antiparallel": panels[1]["relative_phase_cosine"] == -1,
        "zero_output_requires_equal_radii_in_panel": panels[3]["inputs"] == (1, 1) and panels[3]["relative_phase_cosine"] == -1,
        "zero_input_addition_is_singleton": panels[4]["interval"] == (3, 3),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "the quotient C/U(1) is the nonnegative-radius carrier and its quotient addition is the full triangle interval [|r-s|,r+s]",
        "quotient_map": "q(z)=|z|",
        "carrier_fibres": {"r_positive": "circle U(1)", "r_zero": "point"},
        "hyperaddition": "r boxplus s = [abs(r-s), r+s]",
        "proof": "triangle inequality gives necessity; the law of cosines chooses a relative phase with cosine (t^2-r^2-s^2)/(2rs) for every point of the interval",
        "panels": panels,
        "geometric_boundary": "positive-radius quotient fibres are circles and hence are not cell-like; quotient hyperfield validity does not imply Bing shrinkability",
        "source_boundary": "the identification with the triangle/modulus hyperfield is standard; the exact rational panels are campaign evidence",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()

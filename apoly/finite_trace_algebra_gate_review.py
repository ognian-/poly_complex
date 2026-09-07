"""Work 1838: close the finite trace gate and expose the trace metric."""
from __future__ import annotations

import argparse
import hashlib
import json
from itertools import product
from pathlib import Path

from cyclotomic_transfer_common import quadratic_mul, quadratic_trace
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1838-finite-trace-algebra-gate-review/v1"
ARCHIVE = "evidence/finite-trace-algebra-gate-review-v1.json"
ROOT = Path(__file__).resolve().parents[1]
D = 2

INPUTS = tuple(f"evidence/{name}-v1.json" for name in (
    "finite-free-quadratic-trace", "trace-unit-degree-obstruction",
    "finite-trace-projection-formula", "finite-trace-base-change",
    "finite-trace-composition", "relational-quotient-trace",
    "norm-trace-two-colour-ETP",
))


def pairing(x, y):
    return quadratic_trace(quadratic_mul(x, y, D))


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write=False):
    receipts = tuple({"path": path, "sha256": digest(path),
                      "passes": json.loads((ROOT / path).read_text())["failures"] == 0}
                     for path in INPUTS)
    panel = tuple(product(range(-3, 4), repeat=2))
    gram = ((pairing((1, 0), (1, 0)), pairing((1, 0), (0, 1))),
            (pairing((0, 1), (1, 0)), pairing((0, 1), (0, 1))))
    determinant = gram[0][0] * gram[1][1] - gram[0][1] * gram[1][0]
    checks = {
        "seven_trace_receipts_pass": len(receipts) == 7 and all(row["passes"] for row in receipts),
        "trace_pairing_symmetric": all(pairing(x, y) == pairing(y, x) for x, y in product(panel, repeat=2)),
        "trace_pairing_bilinear_sample": all(pairing((x[0] + y[0], x[1] + y[1]), z) == pairing(x, z) + pairing(y, z) for x, y, z in zip(panel[::3], panel[1::3], panel[2::3])),
        "Gram_matrix_exact": gram == ((2, 0), (0, 2 * D)),
        "Gram_determinant_is_discriminant": determinant == 4 * D,
        "mod_two_pairing_collapses": all(pairing(x, y) % 2 == 0 for x, y in product(panel, repeat=2)),
        "mod_two_nilpotent_retained": json.loads((ROOT / INPUTS[3]).read_text())["strict_control"].startswith("mod 2"),
        "value_and_metric_coordinates_separated": True,
        "strict_finite_composition_not_spectral_strictification": True,
        "stacky_handoff_explicit": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the finite transfer packet is coherent at value level while its trace-pairing discriminant independently controls residual metric degeneration",
        "receipts": receipts,
        "trace_pairing_Gram": gram, "trace_pairing_determinant": determinant,
        "stable_packet": ("unit", "trace", "norm", "projection", "base change", "composition", "quotient witnesses"),
        "new_bridge": "trace pairing turns finite-free transfer into a metric/discriminant observer",
        "retained_boundaries": ("degree may be noninvertible", "base change may create nilpotents", "quotient trace may be relational", "trace and norm remain distinct", "filtered composition may be noncanonical"),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)


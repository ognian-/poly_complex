"""Append exact Smith and hyperplane-enlargement witnesses for a finite service."""
from pathlib import Path
import json
from sage.all import ZZ, matrix, vector
P = Path(__file__).resolve().parent
data = json.loads((P / "partition-arithmetic-output-v1.json").read_text())
out = {"schema": "Theory441PartitionRuntimeData-v1", "cases": []}
def ints(M):
    return [list(map(int, r)) for r in M.rows()]
for case in data["cases"]:
    F = matrix(ZZ, case["fixed_basis"])
    C = matrix(ZZ, case["orbit_coordinates_in_fixed_basis"])
    hc = vector(ZZ, F.transpose().solve_right(vector(ZZ, [0] * 343 + [1])))
    for include_h in (False, True):
        A = C.stack(matrix(ZZ, [hc])) if include_h else C
        H, U = A.hermite_form(transformation=True, include_zero_rows=False)
        D, L, R = H.smith_form()
        assert L * H * R == D and abs(L.det()) == abs(R.det()) == 1
        out["cases"].append({
            "partition": case["partition"], "include_h_squared": include_h,
            "target_rank": F.nrows(), "generators": ints(A),
            "image_hnf": ints(H), "image_hnf_lifts": ints(U),
            "smith_D": ints(D), "smith_left": ints(L), "smith_right": ints(R),
        })
(P / "runtime-data-v1.json").write_text(json.dumps(out, indent=2) + "\n")
print("PASS: four exact integral image certificates")

"""Determine which orbit-image obstruction survives adjoining h^2."""
from pathlib import Path
import json
from sage.all import ZZ, QQ, matrix, vector, prod
P = Path(__file__).resolve().parent
data = json.loads((P / "partition-arithmetic-output-v1.json").read_text())
rows = []
for case in data["cases"]:
    F = matrix(ZZ, case["fixed_basis"])
    C = matrix(ZZ, case["orbit_coordinates_in_fixed_basis"])
    H = matrix(ZZ, case["orbit_image_basis"])
    h = vector(ZZ, [0] * 343 + [1])
    hc = F.transpose().solve_right(h)
    assert hc in ZZ ** F.nrows()
    hcoords = vector(ZZ, hc)
    Hinv = H.change_ring(QQ).inverse()
    h_image_coordinates = hcoords * Hinv
    order = h_image_coordinates.denominator()
    enlarged = C.stack(matrix(ZZ, [hcoords])).row_module().basis_matrix()
    factors = [int(n) for n in enlarged.elementary_divisors() if n]
    rows.append({
        "partition": case["partition"],
        "h_squared_fixed_coordinates": list(map(int, hcoords)),
        "order_of_h_squared_mod_orbit_image": int(order),
        "orbit_plus_h_squared_image_smith_factors": factors,
        "orbit_plus_h_squared_index": int(prod(factors)),
    })
out = {"schema": "Theory441OcticPartitionWitness-v1", "status": "PASS",
       "automatic_promotions": 0, "cases": rows,
       "limitation": "Even orbit-plus-h index does not determine all integral Chow descent."}
(P / "partition-witness-output-v1.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out))

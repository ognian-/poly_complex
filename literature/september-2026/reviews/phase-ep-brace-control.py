"""Exact n=4 source separator; not a general brace theorem or atlas adapter."""
from itertools import product
import json


def main():
    modulus, s, t = 16, 3, -1

    def multiply(a, b):
        return ((a[0] + b[0]) % modulus,
                (a[1] + b[1]) % modulus,
                (a[2] + b[2] + a[0] * b[1]) % modulus)

    def defect(i, b):
        si, ti = pow(s, i, modulus), pow(t, i, modulus)
        return ((si - 1) * b[0] % modulus,
                (ti - 1) * b[1] % modulus,
                ((si * ti - 1) * b[2]
                 - (si - 1) * b[0] * b[1]) % modulus)

    def in_u(b):
        return b[0] % 4 == 0 and b[1] % 4 == 0 and b[2] == 0

    period = next(k for k in range(1, modulus + 1)
                  if pow(s, k, modulus) == pow(t, k, modulus) == 1)
    assert period == 4
    base = list(product(range(modulus), repeat=3))
    images, checks = set(), 0
    for i, j in product(range(period), repeat=2):
        for b in base:
            value = defect(i, defect(j, b))
            assert in_u(value)
            images.add(value)
            checks += 1
    u = [b for b in base if in_u(b)]
    assert images == set(u)
    assert all(in_u(multiply(a, b)) for a, b in product(u, repeat=2))
    first = multiply(multiply(defect(1, (1, 1, 0)),
                              defect(1, (0, 15, 0))),
                     defect(1, (15, 0, 0)))
    witness = defect(1, first)
    assert first == (0, 0, 2)
    assert witness == (0, 0, 8) and not in_u(witness)
    print(json.dumps({
        "schema": "SeptemberBoundedSourceControl-v1",
        "paper_id": "2609.22683v1",
        "phase": "PhaseEP",
        "parameters": {"n": 4, "ell": 0, "s": s, "t": t},
        "automorphism_period": period,
        "base_elements": len(base),
        "nested_checks": checks,
        "nested_image_count": len(images),
        "U_size": len(u),
        "U_product_checks": len(u)**2,
        "first_product": first,
        "closure_first_witness": witness,
        "witness_outside_U": True,
        "claim": "Exact finite separator only; all-parameter proof remains source-asserted.",
        "automatic_promotions": 0,
        "native_checker_calls": 0,
    }, indent=2))


if __name__ == "__main__":
    main()

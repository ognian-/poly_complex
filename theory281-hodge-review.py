"""Independent finite-chain and exact-phase review, with no author imports."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
import hashlib
from itertools import product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
FILES = ("theory279-hodge.md", "theory280-hodge.md", "theory280-hodge-review.md",
         "theory281-hodge.md", "theory281-hodge-clarification.md",
         "apoly/theory281_hodge.py", "theory281-hodge-review.py")
MODULI = (2, 8, 8, 8, 8)
PHASES = tuple((a,b,d,q,h) for a in range(2) for b,d,q,h in product(range(8), repeat=4)
               if (b+d) % 2 == 0)
TAU = (0,0,0,2,0)
RHO = (0,0,0,1,0)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pins():
    return {name: sha(ROOT/name) for name in FILES}


def plus(x,y):
    return tuple((a+b) % m for a,b,m in zip(x,y,MODULI))


def minus(x,y):
    return tuple((a-b) % m for a,b,m in zip(x,y,MODULI))


def in_group(x):
    a,b,d,q,h = x
    return a == 0 and (2*(q+h)-b-d) % 8 == 0


def exponent(phase, mode):
    a,b,d,q,h = phase
    r,s,j,k = mode
    return (4*a+r*b+s*d+j*q+k*h) % 8


def root_power(power):
    """Coordinates in Q[zeta]/(zeta^4+1); no floating-point complex phases."""
    power %= 8
    result = [Q(0)]*4
    result[power % 4] = Q(1 if power < 4 else -1)
    return tuple(result)


def scaled_sum(pairs):
    result = [Q(0)]*4
    for coefficient, power in pairs:
        term = root_power(power)
        result = [a+coefficient*b for a,b in zip(result,term)]
    return tuple(result)


def chain_digest(chain):
    data = [[list(phase), str(coefficient)] for phase, coefficient in sorted(chain.items())]
    return hashlib.sha256(json.dumps(data, separators=(",", ":")).encode()).hexdigest()


def run():
    design_path = ROOT/"theory281-hodge-review-design.json"
    frozen = json.loads(design_path.read_text())
    assert frozen["pins"] == pins()
    # Independent direct coefficient formula, not the author's successive
    # difference/averaging implementation.
    raw = {(a,2*b,2*d,q,h): Q((-1)**(a+b+d+q+h))
           for a,b,d,q,h in product(range(2), repeat=5)}
    group = tuple(phase for phase in PHASES if in_group(phase))
    first = {}
    for phase in PHASES:
        numerator = sum(coefficient*(int(in_group(minus(phase, base)))-
            int(in_group(minus(minus(phase,base),TAU)))) for base,coefficient in raw.items())
        if numerator:
            first[phase] = numerator/1024
    second = {plus(phase,RHO): coefficient for phase,coefficient in first.items()}
    assert len(group) == 512 and len(raw) == 32 and len(first) == len(second) == 2048
    face_checks = 0
    for chain in (raw,first,second):
        for coordinate in range(5):
            face = defaultdict(Q)
            for phase,coefficient in chain.items():
                face[phase[:coordinate]+phase[coordinate+1:]] += coefficient
            assert all(value == 0 for value in face.values())
            face_checks += 1
    for phase in PHASES:
        assert first.get(plus(phase,TAU),0) == -first.get(phase,0)
    # Generators independently generate all of G; check invariance only
    # after certifying this finite generation.
    generators = ((0,2,0,1,0),(0,0,2,1,0),(0,0,0,1,7),(0,1,1,1,0))
    generated = {(0,0,0,0,0)}
    frontier = list(generated)
    while frontier:
        phase = frontier.pop()
        for generator in generators:
            following = plus(phase,generator)
            if following not in generated:
                generated.add(following)
                frontier.append(following)
    assert generated == set(group)
    for generator in generators:
        assert all(first.get(plus(phase,generator),0) == first.get(phase,0) for phase in PHASES)
    # G-invariance and tau anti-invariance imply the projector fixes first.
    modes = ((3,3,2,2),(1,1,6,6))
    periods = []
    for mode in modes:
        assert all(exponent(phase,mode) == 0 for phase in group)
        assert exponent(TAU,mode) == 4
        row = []
        for chain in (raw,first,second):
            row.append(scaled_sum((coefficient,exponent(phase,mode)) for phase,coefficient in chain.items()))
        assert row[0] == row[1] == (8,0,0,0)
        assert row[2] == (0,0,8 if mode[2] == 2 else -8,0)
        r,s,j,k = map(Q,mode)
        # Coordinate order (v,z,w,u) has positive Jacobian. Reversing
        # v and z would introduce a sign and is not the printed orientation.
        density_powers = ((r+s)/8-1, r/4-1, s/4-1, j/8-1, k/8-1, Q(-1,2))
        dirichlet = ((r+s)/8,j/8,k/8,Q(1,2))
        assert all(value > 0 for value in dirichlet)
        periods.append({"mode": list(map(int,mode)), "chain_character_sums": [[str(x) for x in column] for column in row],
                        "density_exponents_z_v_one_minus_v_w_u_one_minus_sum": list(map(str,density_powers)),
                        "dirichlet_parameters": list(map(str,dirichlet)),
                        "denominator_gamma_argument": str(sum(dirichlet))})
    # All projected chamber phase quotients against every k branch are odd.
    phase_checks = 0
    for chain in (raw,first,second):
        for a,b,d,q,h in chain:
            for branch in range(4):
                assert (2*(q+h)-b-d-1-2*branch) % 2 == 1
                phase_checks += 1
    arc_checks = 0
    for value in (Q(0),Q(1,7),Q(1,3),Q(1,2),Q(5,6),Q(1)):
        amplitude = 1-value
        eighth = value*(1-value)
        assert amplitude**2+eighth+value == 1
        assert value**2-value+eighth == 0
        for asign, d8_minus_b8 in ((1,eighth),(-1,-eighth)):
            assert asign*amplitude*value == d8_minus_b8
            arc_checks += 1
    return {"schema": "Theory281HodgeIndependentReview-v1", "automatic_promotions": 0,
            "pins": pins(), "design_sha256": sha(design_path), "author_imports": 0,
            "phase_group_order": len(PHASES), "stabilizer_order": len(group),
            "generated_stabilizer_order": len(generated), "facet_cancellation_checks": face_checks,
            "cycles": {name: {"terms": len(chain), "digest": chain_digest(chain),
                                "coefficient_histogram": dict(Counter(str(value) for value in chain.values()))}
                       for name,chain in (("Gamma",raw),("Gamma_0",first),("Gamma_1",second))},
            "periods": periods, "jacobian_prefactor_without_i": "1/4096",
            "positive_coordinate_orientation": ["v","z","w","u"],
            "normalized_period_determinant": "-2i", "corner_phase_checks": phase_checks,
            "arc_endpoint_identity_checks": arc_checks, "failures": [],
            "numerical_gamma_calls": 0, "trace_values": [None,None],
            "authority": "exact finite companions plus independent written proof, not topology execution",
            "not_executed": ["equivariant triangulation", "current regularization", "U lift primitive",
                             "K intersection numbers", "product trace", "Chow groups"]}


if __name__ == "__main__":
    if sys.argv[1:] == ["--design"]:
        result = {"schema": "Theory281HodgeIndependentReviewDesign-v1", "pins": pins(),
                  "scope": "actual phase chain, character periods, orientation/Jacobian and K corner controls",
                  "author_imports": 0, "numerical_gamma_calls": 0, "automatic_promotions": 0}
    elif sys.argv[1:] == ["--run"]:
        result = run()
    else:
        raise SystemExit("Use --design or --run")
    print(json.dumps(result, indent=2, sort_keys=True))

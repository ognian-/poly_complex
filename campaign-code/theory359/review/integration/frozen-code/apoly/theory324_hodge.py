"""Exact nearby-divisor projection and marked/equivariant product retractions.

The receiver never accepts asserted analytic bounds or certifies a numeric
regulator. Geometric and analytic authority is documented separately.
"""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


BASELINE = "2788d9a7daa350fe35cee007c260806c3a6a4238"
RECEIVERS = {
    "projection": "Kummer-I2-I4-specialized-nearby-divisor-projection",
    "splitting": "Kummer-quadric-marked-equivariant-specialization",
    "regulator": "Kummer-projected-real-logarithm-residual",
}
ORDER = ["E_old", "C_plus", "E_new", "C_minus"]
G = [[F(-2 if i == j else 1 if (i-j) % 4 in (1, 3) else 0)
      for j in range(4)] for i in range(4)]
BETA = [F(0), F(1), F(0), F(-1)]
# Columns: E_old, d=C_plus+E_new+C_minus, n=E_new.
SP = [[F(x) for x in row] for row in
      [[1, 0, 0], [0, 1, 0], [0, 1, 1], [0, 1, 0]]]


def rational(value):
    if type(value) is not str or len(value) > 64:
        raise ValueError("bounded canonical rational string required")
    try:
        q = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("canonical rational required") from None
    if str(q) != value or max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > 128:
        raise ValueError("canonical rational within 128-bit budget required")
    return q


def integer(value):
    if type(value) is not int or abs(value) > 10**6:
        raise ValueError("literal integer within multiplicity budget required")
    return value


def mm(a, b):
    return [[sum((x*y for x, y in zip(row, col)), F(0))
             for col in zip(*b)] for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def pairing(a, b):
    return dot(a, [dot(row, b) for row in G])


def enc(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, (list, tuple)):
        return [enc(x) for x in value]
    if isinstance(value, dict):
        return {k: enc(v) for k, v in value.items()}
    return value


def determinant(matrix):
    a, out = deepcopy(matrix), F(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            out = -out
        d = a[i][i]
        out *= d
        for j in range(i+1, len(a)):
            ratio = a[j][i]/d
            a[j] = [u-ratio*v for u, v in zip(a[j], a[i])]
    return out


def root_gram(n, edges):
    a = [[F(-2 if i == j else 0) for j in range(n)] for i in range(n)]
    for i, j in edges:
        a[i][j] = a[j][i] = F(1)
    return a


def block_sum(blocks):
    size = sum(len(x) for x in blocks)
    out = [[F(0)]*size for _ in range(size)]
    offset = 0
    for block in blocks:
        for i, row in enumerate(block):
            for j, x in enumerate(row):
                out[offset+i][offset+j] = x
        offset += len(block)
    return out


def kron(a, b):
    return [[x*y for x in ar for y in br] for ar in a for br in b]


def fixture(mode="projection"):
    if mode not in RECEIVERS:
        raise ValueError("projection, splitting or regulator fixture required")
    common = {
        "receiver": RECEIVERS[mode], "coefficient": "Q",
        "field": "Q(i,a) embedded in C; rational cycle coefficients",
        "family": "smooth resolved Km(E_a x E_a), E_a:w^2=x*(x-1)*(x-a)",
        "base_coordinate": "epsilon=a+1", "central_parameter": "-1",
        "component_order": deepcopy(ORDER), "loop_multiplicity": 1,
        "quotient": "specialized nearby NF_Q; full NS only under nonCM a!=-1 guard",
    }
    if mode == "projection":
        common.update({
            "central_class": ["0", "1", "0", "-1"],
            "specialization_columns": enc(SP),
            "section_attachment": "O meets E_old at v=infinity, away from C_plus and C_minus",
            "requested_claim": "exact nearby-divisor residual; no numeric regulator",
        })
    elif mode == "splitting":
        common.update({
            "coefficient": "Z", "quadric": "x0*x3+x1*x4+x2*x5=0",
            "primitive_class": "eta=A-B; A*B=0; A^2=B^2=point",
            "splitting": "marked", "marked_k": 1,
            "source_grading": "CH^2(S_a,1)", "target_grading": "CH^4(S_a x Q,1)",
            "symmetry": "swap A and B; sign action on source",
            "requested_claim": "split correspondence and localization; conditional regulator transport",
        })
    else:
        common.update({
            "parameter": "3", "log_normalization": "Asakura real quotient: log|epsilon|/pi",
            "hodge_projection": "real (1,1) projection for the positive K3 Hodge plane",
            "membrane_convention": "KLM arg in (-pi,pi); negative-real cuts; minus membrane",
            "requested_claim": "coefficient lower bound one; remainder and effective radius unresolved",
        })
    return common


def validate(spec, mode, variable):
    expected = fixture(mode)
    if type(spec) is not dict or set(spec) != set(expected):
        raise ValueError("exact literal native fixture fields required")
    for key in set(expected)-set(variable):
        if type(spec[key]) is not type(expected[key]) or spec[key] != expected[key]:
            raise ValueError("named receiver, coefficient, field, grading and quotient required")
    integer(spec["loop_multiplicity"])


def projection(spec):
    validate(spec, "projection", {"central_class", "loop_multiplicity"})
    if type(spec["central_class"]) is not list or len(spec["central_class"]) != 4:
        raise ValueError("four rational central coefficients required")
    w = list(map(rational, spec["central_class"]))
    m = integer(spec["loop_multiplicity"])
    b, d = (w[1]-w[3])/2, (w[1]+w[3])/2
    old_coeff = [w[0], d, w[2]-d]
    old_part = [dot(row, old_coeff) for row in SP]
    residual = [b*x for x in BETA]
    old_pairings = [pairing(BETA, col) for col in zip(*SP)]
    if old_pairings != [0, 0, 0] or any(x+y != z for x, y, z in zip(old_part, residual, w)):
        raise ArithmeticError("specialization/projection identity failed")
    d6 = root_gram(6, [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5)])
    a3 = root_gram(3, [(0, 1), (1, 2)])
    nf = block_sum([[[F(0), F(1)], [F(1), F(-2)]], d6, d6, a3,
                    [[F(-2)]], [[F(-2)]]])
    extension = [row+[BETA[i]] for i, row in enumerate(SP)]
    nf_det = determinant(nf)
    index = abs(determinant(extension))
    if nf_det != 256 or index != 2 or pairing(BETA, BETA) != -4:
        raise ArithmeticError("native lattice invariant failed")
    return {
        "central_intersection": enc(G), "specialization_columns": enc(SP),
        "beta_nearby_pairings": enc(old_pairings), "section_beta_pairing": "0",
        "other_fibres_beta_pairing": "0", "nearby_NF_rank": len(nf),
        "nearby_NF_Gram_determinant": str(nf_det),
        "nearby_NS_equality": "generic or nonCM fibres only; source-scoped",
        "old_coefficients": enc(old_coeff), "projected_beta_coefficient": str(b),
        "projected_class": enc(residual), "projected_square": str(pairing(residual, residual)),
        "local_root_extension_index": str(index),
        "literal_cycle_projected_boundary": enc([m*x for x in BETA]),
        "literal_cycle_projected_square": -4*m*m,
        "literal_cycle_boundary_nonzero_mod_nearby_N": m != 0,
        "full_central_NS_quotient_of_beta": "0; different receiver",
        "full_integral_NS_saturation_computed": False,
    }


def splitting(spec):
    validate(spec, "splitting", {"coefficient", "splitting", "marked_k", "loop_multiplicity"})
    if type(spec["splitting"]) is not str or spec["splitting"] not in ("marked", "symmetric"):
        raise ValueError("marked or symmetric splitting required")
    if type(spec["coefficient"]) is not str or spec["coefficient"] not in ("Z", "Q"):
        raise ValueError("Z or Q coefficient required")
    k = integer(spec["marked_k"])
    if spec["splitting"] == "symmetric" and (spec["coefficient"] != "Q" or k != 0):
        raise ValueError("symmetric projector needs Q and neutral marked_k=0")
    m = spec["loop_multiplicity"]
    inc = [[F(1)], [F(-1)]]
    row = [[F(k), F(k-1)]] if spec["splitting"] == "marked" else [[F(1, 2), F(-1, 2)]]
    swap = [[F(0), F(1)], [F(1), F(0)]]
    p = mm(inc, row)
    if mm(row, inc) != [[1]] or mm(p, p) != p:
        raise ArithmeticError("retraction or idempotence failed")
    # All 3 nearby local divisor generators, not just one sampled boundary.
    id3 = [[F(i == j) for j in range(3)] for i in range(3)]
    id4 = [[F(i == j) for j in range(4)] for i in range(4)]
    id2 = [[F(i == j) for j in range(2)] for i in range(2)]
    sp_y = kron(SP, id2)
    forward_defect = mm(sp_y, kron(id3, inc)) != mm(kron(id4, inc), SP)
    backward_defect = mm(kron(id4, row), sp_y) != mm(SP, kron(id3, row))
    if forward_defect or backward_defect:
        raise ArithmeticError("specialization naturality square failed")
    lifted = [m*x*y for x in BETA for y in (1, -1)]
    retracted = mm(kron(id4, row), [[x] for x in lifted])
    if retracted != [[m*x] for x in BETA]:
        raise ArithmeticError("localization boundary retraction failed")
    conjugate = mm(mm(swap, p), swap)
    return {
        "inclusion": enc(inc), "retraction": enc(row), "projector": enc(p),
        "retract_after_inclusion": "1", "projector_idempotent": True,
        "swap_conjugate_projector": enc(conjugate), "swap_invariant": conjugate == p,
        "source_symmetry_action": "sign", "self_adjoint": transpose(p) == p,
        "integral_retraction": all(x.denominator == 1 for x in row[0]),
        "equivariant_integral_middle_factor_retraction_exists": False,
        "equivariant_equations": ["u-v=1", "v=-u", "2*u=1"],
        "specialization_forward_defect": [], "specialization_retraction_defect": [],
        "lifted_localization_boundary": enc(lifted),
        "lifted_boundary_square": -8*m*m, "boundary_retracted": enc(retracted),
        "integral_decomposable_quotient_split": spec["splitting"] == "marked",
        "quotient_scope": "ordinary codimension-(p-1) cycles times constant units",
        "regulator_transport": "conditional source functoriality; no source nonzero certificate produced",
    }


def regulator(spec):
    validate(spec, "regulator", {"parameter", "loop_multiplicity"})
    a = rational(spec["parameter"])
    if a in (0, 1, -1):
        raise ValueError("smooth nearby I2 fibre parameter outside {0,1,-1} required")
    m = spec["loop_multiplicity"]
    j = 256*(1-a+a*a)**3/(a*a*(1-a)**2)
    return {
        "elliptic_j_invariant": str(j),
        "nonCM_witness_from_nonintegral_rational_j": j.denominator != 1,
        "nonCM_is_not_regulator_certificate": True,
        "coefficient_identity": "c=1+abs((beta,Omega))^2/(2*(Omega,barOmega))",
        "coefficient_lower_bound": "1",
        "coefficient_bound_authority": "written K3 Hodge-positivity proof; not finite period computation",
        "scalar_expansion": "m*c(a)*log|a+1|/pi+r_m(a)",
        "zero_cycle": m == 0,
        "remaining_effective_inputs": ["certified bound M_m on projected remainder", "certified domain radius rho"],
        "conditional_sufficient_test": "0<|a+1|<min(rho,1), |m|*|log|a+1||>pi*M_m",
        "numeric_remainder_bound_certified": False, "effective_neighborhood_certified": False,
        "membrane_evaluated": False, "period_lattice_quotient_decided": False,
        "full_NS_quotient_guard": "NS_Q=NF_Q; not automatic at CM parameters",
        "bounds_accepted_from_input": False,
    }


def analysis(spec):
    if type(spec) is not dict or type(spec.get("receiver")) is not str:
        raise ValueError("literal native receiver dictionary required")
    mode = next((k for k, v in RECEIVERS.items() if v == spec["receiver"]), None)
    if mode is None:
        raise ValueError("unknown native receiver")
    result = {"projection": projection, "splitting": splitting, "regulator": regulator}[mode](spec)
    return {
        "schema": "Theory324HodgeNative-v1", "mode": mode, "input": deepcopy(spec),
        **result, "regulator_nonzero_at_supplied_parameter_certified": False,
        "regulator_indec_at_supplied_parameter_certified": False,
        "native_octic_map_supplied": False, "standing_hard_gates_discharged": [],
        "automatic_promotions": 0,
    }


receive_packet = analysis


def evidence():
    cases = [fixture(mode) for mode in RECEIVERS]
    p = fixture("projection"); p["central_class"] = ["0", "1", "0", "0"]
    cases.append(p)
    p = fixture("splitting"); p.update({"coefficient": "Q", "splitting": "symmetric", "marked_k": 0})
    cases.append(p)
    p = fixture("splitting"); p["marked_k"] = 0
    cases.append(p)
    p = fixture("regulator"); p["parameter"] = "2"
    cases.append(p)
    root = Path(__file__).resolve().parents[1]
    paths = ["theory324-hodge.md", "apoly/theory324_hodge.py", "tests/test_theory324_hodge.py",
             "theory324-corpus-hodge.md", "theory324-corpus-hodge.json", "theory323-hodge.md"]
    return {
        "schema": "Theory324HodgeEvidence-v1", "baseline_commit": BASELINE,
        "cases": [analysis(p) for p in cases],
        "source_pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()} for p in paths],
        "authority": "receiver-local written proofs plus finite exact companions; analytic source theorem remains source-scoped",
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))

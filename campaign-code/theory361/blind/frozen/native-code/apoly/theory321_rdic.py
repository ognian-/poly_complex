"""Exact actual-trace relation guards; analytic/spectral authority is written.

No numerical singular-domain sampling or automatic theorem promotion occurs.
"""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

from theory318_rdic import (J, S, V, H, add, constant_complex, encode,
    identity, inverse, matrix, multiply, rank, rational, scale, subtract,
    transpose, zeros)

SCHEMA = "Theory321RDICInput-v1"
RECEIVER = "actual-trace-relation-and-harmonic-dirac"
COEFFICIENT = "L2((-1,0) union (0,1); pM_n(C))"
DIMS = (3, 4, 1)


def block_diagonal(a, b):
    return ([row + [F(0)] * len(b[0]) for row in a]
            + [[F(0)] * len(a[0]) + row for row in b])


def join(a, b):
    return [x + y for x, y in zip(a, b)]


def included(a, b):
    """Column span(a) is contained in column span(b)."""
    return rank(join(b, a)) == rank(b)


def canonical_columns(a):
    """Unique column-space encoding, including the zero subspace."""
    if not a[0]:
        return zeros(len(a), 0)
    rows = [[F(x) for x in row] for row in transpose(a)]
    pivot_row = 0
    for j in range(len(a)):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        divisor = rows[pivot_row][j]
        rows[pivot_row] = [x / divisor for x in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row:
                factor = rows[i][j]
                rows[i] = [x - factor*y for x, y in zip(rows[i], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return transpose(rows[:pivot_row]) if pivot_row else zeros(len(a), 0)


def coordinates(target_basis, images):
    """Unique exact transition matrix into an independent target basis."""
    if not target_basis[0]:
        return []
    bt = transpose(target_basis)
    return multiply(multiply(inverse(multiply(bt, target_basis)), bt), images)


def graph(t):
    return identity(len(t)) + t


def fixture(kind="power", exponent="1/4", scales=("2", "3"), spectral=True):
    _, _, p0, p1, _, _ = constant_complex()
    rho0, rho1 = map(rational, scales)
    relations = [graph(scale(p0, rho0)),
                 graph(add(scale(p1, rho1), subtract(identity(4), p1))),
                 graph(identity(1))]
    return {
        "schema": SCHEMA, "receiver": RECEIVER, "coefficient": COEFFICIENT,
        "handedness": "right", "metric": "fixed-standard",
        "spatial_orientation": "left-to-right", "totalization_sign": "(-1)^q",
        "interval_lengths": ["1", "1"], "outer_boundary": "free-primal",
        "weight_kind": kind, "weight_exponent": exponent, "weight_amplitude": "1",
        "projection": [["1", "0"], ["0", "0"]],
        "d0": encode(J), "d1": encode(S), "relation_bases": [encode(r) for r in relations],
        "spectral_request": {"kind": "reducing-P0-P1-harmonic-dirac",
                             "scales": list(scales), "mode_index": "1"} if spectral else None,
    }


def restricted_identity_fixture(kind="power", exponent="1/2"):
    """Identity presentation intersected with the actual right trace image."""
    packet = fixture(kind, exponent, ("1", "1"))
    packet["relation_bases"][0] = encode(V + V)
    return packet


def receive_packet(packet):
    keys = {"schema", "receiver", "coefficient", "handedness", "metric",
            "spatial_orientation", "totalization_sign", "interval_lengths",
            "outer_boundary", "weight_kind", "weight_exponent", "weight_amplitude",
            "projection", "d0", "d1", "relation_bases", "spectral_request"}
    if type(packet) is not dict or set(packet) != keys:
        raise ValueError("exact actual-trace relation fields required")
    for key, value in [("schema", SCHEMA), ("receiver", RECEIVER),
                       ("coefficient", COEFFICIENT), ("handedness", "right"),
                       ("metric", "fixed-standard"), ("spatial_orientation", "left-to-right"),
                       ("totalization_sign", "(-1)^q"),
                       ("interval_lengths", ["1", "1"]),
                       ("outer_boundary", "free-primal")]:
        if packet[key] != value or type(packet[key]) is not type(value):
            raise ValueError("literal coefficient, metric, orientation and endpoint receiver required")
    kind = packet["weight_kind"]
    a, c = rational(packet["weight_exponent"]), rational(packet["weight_amplitude"])
    if kind not in ("power", "flat") or a <= 0 or c <= 0:
        raise ValueError("positive singular power/flat weight required")
    rawp = packet["projection"]
    if type(rawp) is not list or not 1 <= len(rawp) <= 4:
        raise ValueError("actual nonzero rational orthogonal projection, 1<=n<=4")
    n = len(rawp)
    p = matrix(rawp, n, n)
    if multiply(p, p) != p or transpose(p) != p or rank(p) == 0:
        raise ValueError("actual nonzero rational orthogonal projection required")
    if matrix(packet["d0"], 4, 3) != J or matrix(packet["d1"], 1, 4) != S:
        raise ValueError("literal inherited differential arrows required")
    _, _, p0, p1, _, _ = constant_complex()
    subcritical = kind == "power" and a < F(1, 2)
    actual_projectors = [block_diagonal(identity(3), identity(3) if subcritical else p0),
                         identity(8), identity(2)]
    actual_dimensions = [6 if subcritical else 4, 8, 2]
    boundary_arrows = [block_diagonal(zeros(4, 3), J), block_diagonal(S, S)]
    rawrs = packet["relation_bases"]
    if type(rawrs) is not list or len(rawrs) != 3:
        raise ValueError("three degreewise actual trace relation bases required")
    relations = []
    for q, d in enumerate(DIMS):
        raw = rawrs[q]
        if type(raw) is not list or len(raw) != 2*d or type(raw[0]) is not list:
            raise ValueError("literal ambient relation row count required")
        cols = len(raw[0])
        if cols > actual_dimensions[q]:
            raise ValueError("relation dimension exceeds actual trace image")
        rel = matrix(raw, 2*d, cols)
        if rank(rel) != cols:
            raise ValueError("independent relation basis required")
        if multiply(actual_projectors[q], rel) != rel:
            raise ValueError("relation contains unrealizable trace data")
        relations.append(rel)
    transitions = []
    for q in (0, 1):
        image = multiply(boundary_arrows[q], relations[q])
        if not included(image, relations[q+1]):
            raise ValueError(f"actual trace relation not invariant in degree {q}")
        transitions.append(coordinates(relations[q+1], image))
    normalized = [encode(canonical_columns(r)) for r in relations]
    relation_digest = hashlib.sha256(json.dumps(normalized, sort_keys=True,
                                                separators=(",", ":")).encode()).hexdigest()
    fibre_dimension = rank(p)*n
    spectral = None
    request = packet["spectral_request"]
    if request is not None:
        if type(request) is not dict or set(request) != {"kind", "scales", "mode_index"}:
            raise ValueError("literal harmonic spectral request required")
        if request["kind"] != "reducing-P0-P1-harmonic-dirac":
            raise ValueError("only the named harmonic spectral receiver is implemented")
        if type(request["scales"]) is not list or len(request["scales"]) != 2:
            raise ValueError("two literal harmonic transmission scales required")
        rhos = [rational(x) for x in request["scales"]]
        index = rational(request["mode_index"])
        if any(rho <= 0 for rho in rhos) or index.denominator != 1 or not 1 <= index <= 10**6:
            raise ValueError("positive harmonic scales and integer mode 1..1000000 required")
        for q, (projector, vector, rho) in enumerate(zip((p0, p1), (V, H), rhos)):
            hr = multiply(block_diagonal(projector, projector), relations[q])
            if not included(hr, relations[q]):
                raise ValueError("harmonic projection does not preserve the actual relation")
            expected = vector + scale(vector, rho)
            if canonical_columns(hr) != canonical_columns(expected):
                raise ValueError("actual harmonic trace relation differs from requested scale")
        k = int(index)
        # At k*pi/2, sin and cos are exact 0,+1,-1; no float spectral sampling.
        sin, cos = ((0, 1), (1, 0), (0, -1), (-1, 0))[k % 4]
        modes = []
        for rho in rhos:
            right = rho if k % 2 == 0 else -1/rho
            assert right*cos == rho*cos
            assert -sin == rho*right*sin
            modes.append({"left_cosine_amplitude": "1", "right_cosine_amplitude": str(right),
                          "secular_nonzero_factor": str(rho + 1/rho)})
        spectral = {
            "receiver": "orthogonal reducing P0/P1 harmonic subcomplex only",
            "operator": "H_q=(0,(-1)^q A_rho^*;(-1)^q A_rho,0)",
            "primal_domain": "piecewise H1; u_plus(0)=rho*u_minus(0); free outer traces",
            "adjoint_domain": "piecewise H1; v_minus(0)=rho*v_plus(0); v_minus(-1)=v_plus(1)=0",
            "fixed_metric": True, "isometric_matching_required": False,
            "selfadjoint_written_proof": True, "compact_resolvent_written_proof": True,
            "spectrum": "{0} union {+/- k*pi/2: k=1,2,...}",
            "zero_complex_multiplicity_two_channels": 2*fibre_dimension,
            "each_nonzero_signed_complex_multiplicity_two_channels": 2*fibre_dimension,
            "laplacian_spectrum": "{(k*pi/2)^2: k=0,1,2,...}",
            "laplacian_zero_complex_multiplicity": 2*fibre_dimension,
            "laplacian_each_positive_complex_multiplicity": 4*fibre_dimension,
            "dirac_gap_on_kernel_perp": "pi/2", "laplacian_gap_on_kernel_perp": "pi^2/4",
            "checked_mode_index": str(k), "checked_mode_pi_multiple": str(F(k, 2)),
            "checked_modes": modes, "all_mode_authority": "written ODE and compact-resolvent proof",
            "full_singular_total_spectrum_claimed": False,
        }
    return {
        "schema": "NativeActualTraceRelationRDIC-v1", "input": deepcopy(packet),
        "parameters": {"kind": kind, "a": str(a), "c": str(c)},
        "status": "actual-trace-relations-exactly-invariant",
        "actual_trace_dimensions_before_coefficient_fibre": actual_dimensions,
        "relation_dimensions_before_coefficient_fibre": [len(r[0]) for r in relations],
        "relation_codimensions_in_actual_trace_image": [d-len(r[0]) for d, r in zip(actual_dimensions, relations)],
        "coefficient_fibre_complex_dimension": fibre_dimension,
        "coefficient_projection_normalized_trace": str(F(rank(p), n)),
        "spatial_Hilbert_dimension_is_coefficient_trace": False,
        "right_Q0_residue_available": subcritical,
        "normalized_relation_bases": normalized, "relation_subspace_sha256": relation_digest,
        "boundary_arrows": [encode(b) for b in boundary_arrows],
        "relation_transition_matrices": [encode(t) for t in transitions],
        "relation_invariance_necessary_and_sufficient": "for this trace-defined domain; trace surjectivity is proved in the written theorem",
        "closed_dense_domain_written_proof": True, "signed_square_zero_with_domain_written_proof": True,
        "one_form_domain": "all L2; no derivative or trace condition",
        "adjoint_derivative_domain": "maximal formal adjoint; outer traces zero; signed dual trace annihilates each actual relation",
        "right_Q0_dual_trace": "lim(v/w)" if subcritical else "no right-Q0 boundary coordinate; Green pairing vanishes automatically",
        "singular_adjoint_written_proof": True,
        "harmonic_spectral_certificate": spectral,
        "native_lattice_action_supplied": False, "solid_or_perfectoid_adapter_supplied": False,
        "full_singular_total_cohomology_computed": False,
        "authority": "exact finite relation checks plus written analytic/domain/spectral proofs; no formal domain verification",
        "automatic_promotions": 0,
    }


def certificate():
    root = Path(__file__).resolve().parents[1]
    paths = ["theory321-blind-rdic.md", "theory320-rdic.md", "theory320-rdic-clarification.md",
             "apoly/theory318_rdic.py", "theory321-rdic.md", "apoly/theory321_rdic.py",
             "tests/test_theory321_rdic.py"]
    examples = [fixture(), fixture("power", "1/2"), fixture("flat", "2"),
                restricted_identity_fixture(), restricted_identity_fixture("flat", "1")]
    examples[1]["spectral_request"]["mode_index"] = "2"
    examples[2]["weight_amplitude"] = "7/3"
    return {
        "schema": "Theory321RDICCertificate-v1",
        "baseline": "fcf101acfacfe528f40b330af5794ca3fd3308a5",
        "cases": [receive_packet(p) for p in examples],
        "source_pins": [{"path": path, "sha256": hashlib.sha256((root/path).read_bytes()).hexdigest()}
                        for path in paths],
        "corpus_read": False, "proof_style": "direct receiver-local reconstruction; no external theorem transfer",
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))

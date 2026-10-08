"""Exact boundary-chain guards for a written closed-transmission theorem.

This finite receiver checks rational matrices and weight regimes. It does not
sample or formally verify unbounded operator domains.
"""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

from theory318_rdic import (J, S, add, constant_complex, encode, identity,
    matrix, multiply, rank, rational, scale, subtract, transpose, zeros)

SCHEMA = "Theory320RDICInput-v1"
RECEIVER = "closed-ruler-transmission-totalization"
COEFFICIENT = "L2((-1,0) union (0,1); pM_n(C))"


def fixture(mode="singular", kind="power", exponent="1/4"):
    """A genuine rank-changing match, or an invertible regular match."""
    _, _, p0, _, _, _ = constant_complex()
    q0 = subtract(identity(3), p0)
    regular = mode == "regular"
    t0 = add(p0, scale(q0, F(1, 2))) if regular else p0
    return {
        "schema": SCHEMA, "receiver": RECEIVER, "coefficient": COEFFICIENT,
        "handedness": "right", "metric": "fixed-standard",
        "outer_boundary": "free-maximal", "spatial_orientation": "left-to-right",
        "totalization_sign": "(-1)^q", "mode": mode,
        "weight_kind": "constant" if regular else kind,
        "weight_exponent": "0" if regular else exponent,
        "left_amplitude": "1" if regular else "0",
        "right_amplitude": "2" if regular else "1",
        "projection": [["1", "0"], ["0", "0"]],
        "d0": encode(J), "d1": encode(S),
        "interface_maps": [encode(t0), encode(identity(4)), encode(identity(1))],
    }


def receive_packet(packet):
    keys = {"schema", "receiver", "coefficient", "handedness", "metric",
            "outer_boundary", "spatial_orientation", "totalization_sign", "mode",
            "weight_kind", "weight_exponent", "left_amplitude", "right_amplitude",
            "projection", "d0", "d1", "interface_maps"}
    if type(packet) is not dict or set(packet) != keys:
        raise ValueError("exact transmission literal fields required")
    for key, value in [("schema", SCHEMA), ("receiver", RECEIVER),
                       ("coefficient", COEFFICIENT), ("handedness", "right"),
                       ("metric", "fixed-standard"), ("outer_boundary", "free-maximal"),
                       ("spatial_orientation", "left-to-right"),
                       ("totalization_sign", "(-1)^q")]:
        if packet[key] != value:
            raise ValueError("named coefficient, metric, orientation and domain required")
    raw = packet["projection"]
    if type(raw) is not list or not 1 <= len(raw) <= 4:
        raise ValueError("actual projection with 1<=n<=4 required")
    n = len(raw)
    p = matrix(raw, n, n)
    if multiply(p, p) != p or transpose(p) != p or rank(p) == 0:
        raise ValueError("actual nonzero rational orthogonal projection required")
    j, s = matrix(packet["d0"], 4, 3), matrix(packet["d1"], 1, 4)
    if j != J or s != S or multiply(s, j) != zeros(1, 3):
        raise ValueError("literal inherited cochain arrows required")
    mode, kind = packet["mode"], packet["weight_kind"]
    a, cm, cp = [rational(packet[k]) for k in
                 ["weight_exponent", "left_amplitude", "right_amplitude"]]
    if mode not in ("regular", "singular") or cp <= 0:
        raise ValueError("regular or singular mode and positive right amplitude required")
    if mode == "regular":
        if kind != "constant" or a != 0 or cm <= 0:
            raise ValueError("regular constant positive weights and exponent zero required")
    elif kind not in ("power", "flat") or a <= 0 or cm != 0:
        raise ValueError("singular power/flat exponent positive and zero left weight required")
    ts = packet["interface_maps"]
    if type(ts) is not list or len(ts) != 3:
        raise ValueError("three degreewise literal interface matrices required")
    ts = [matrix(ts[q], dim, dim) for q, dim in enumerate((3, 4, 1))]
    bm = scale(j, cm)
    # Singular gamma_0 uses the weighted residue: its boundary arrow is J,
    # regardless of the positive amplitude inside w.
    bp = scale(j, cp) if mode == "regular" else j
    defect0 = subtract(multiply(bp, ts[0]), multiply(ts[1], bm))
    defect1 = subtract(multiply(s, ts[1]), multiply(ts[2], s))
    if defect0 != zeros(4, 3):
        raise ValueError("degree-zero boundary chain defect")
    if defect1 != zeros(1, 4):
        raise ValueError("degree-one boundary chain defect")
    _, _, p0, p1, contraction, section = constant_complex()
    q0 = subtract(identity(3), p0)
    q1 = multiply(j, contraction)
    r1 = multiply(section, s)
    assert add(add(p1, q1), r1) == identity(4)
    assert multiply(j, p0) == zeros(4, 3)
    residue_available = mode == "singular" and kind == "power" and a < F(1, 2)
    canonical = ts == [p0, identity(4), identity(1)] if mode == "singular" else False
    if mode == "singular":
        assert multiply(q0, ts[0]) == zeros(3, 3)
        assert rank(ts[0]) <= 1
    return {
        "schema": "NativeClosedTransmissionRDIC-v1", "input": deepcopy(packet),
        "status": "boundary-chain-checked-closed-transmission-domain",
        "parameters": {"mode": mode, "kind": kind, "a": str(a),
                       "c_minus": str(cm), "c_plus": str(cp)},
        "coefficient_fibre_dimension": rank(p)*n,
        "boundary_d0_minus": encode(bm), "boundary_d0_plus": encode(bp),
        "boundary_d1": encode(s), "interface_ranks": [rank(t) for t in ts],
        "boundary_chain_defects": [encode(defect0), encode(defect1)],
        "boundary_relation": "gamma_plus^q(a)-T^q gamma_minus^q(a)=0",
        "zero_form_domain": "degreewise maximal covariant derivative domain with the displayed boundary relation",
        "one_form_domain": "all L2; no derivative or boundary trace imposed",
        "outer_endpoint_conditions": "none for D; minimal core imposes zero traces",
        "total_differential": "D_n(a,b)=(d a,(-1)^n nabla a+d b)",
        "closed_domain_written_proof": True, "dense_domain_written_proof": True,
        "square_zero_with_domain_invariance_written_proof": True,
        "contains_minimal_cut_extension": True,
        "contained_in_maximal_cut_extension": True,
        "spatial_operator_right_Linfinity_linear": False,
        "constant_right_Mn_action_preserved": True,
        "vertical_trace_dimensions_transferred": False,
        "total_cohomology_computed": False,
        "selfadjoint_total_laplacian_claimed": False,
        "global_smooth_parallel_transport_claimed": False,
        "regular_adjoint_derivative_interface": "v_minus=(T^q)^*v_plus; outer v=0" if mode == "regular" else None,
        "right_degree0_trace": "ordinary trace" if mode == "regular" else
            "P0*u(0)+Q0*(w*u)(0)",
        "right_weighted_Q0_residue_can_be_nonzero": residue_available,
        "right_weighted_Q0_residue_forced_zero_by_matching": mode == "singular",
        "matching_adds_Q0_residue_constraint": residue_available,
        "singular_Q0_finite_ordinary_trace_must_be_zero": mode == "singular",
        "singular_no_invertible_degree0_boundary_map": mode == "singular",
        "canonical_harmonic_matching": canonical,
        "canonical_channels": {
            "P0_degree0": "matched" if canonical else "read actual T0",
            "P1_degree1": "matched" if canonical else "read actual T1",
            "Q0_degree0": "left free; right zero ordinary trace" if canonical else "read actual boundary relation",
            "Q1_degree1_and_S_acyclic_pair": "ordinary traces matched" if canonical else "read actual T1,T2",
        },
        "harmonic_projections": [encode(p0), encode(p1)],
        "authority": "exact finite boundary algebra plus independent written analytic proof; not formal domain verification",
        "automatic_promotions": 0,
    }


def certificate():
    root = Path(__file__).resolve().parents[1]
    paths = ["theory319-rdic.md", "theory320-blind-rdic.md", "theory320-rdic.md",
             "apoly/theory318_rdic.py", "apoly/theory320_rdic.py",
             "tests/test_theory320_rdic.py"]
    examples = [fixture("regular"), fixture(), fixture("singular", "power", "1/2"),
                fixture("singular", "power", "1"), fixture("singular", "flat", "1/4")]
    return {
        "schema": "Theory320RDICCertificate-v1",
        "baseline": "07fb516882d521767740fe84b78531e2f5c42384",
        "cases": [receive_packet(p) for p in examples],
        "source_pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()}
                        for p in paths],
        "corpus_challenge": {
            "paper": "2609.19322v1",
            "title": "The spectral zeta-function of Sturm--Liouville operators with N generalized point potentials",
            "role": "post-blind source challenge; no theorem transfer",
            "read_scope": "NPointsPotentials.tex lines 199-295 and 560-586",
            "source_tar_sha256": "788b73d89940c9b3829fb401d3bf995249ff868226b67283eb4e3d026f6bd42a",
            "source_tex_sha256": "132811b43f8821547676ec48a3b8c11319b9fe473c6f4f9dc72f3c6cd5faf7a2",
            "mirror_modified": False,
            "mismatch": "semibounded second-order selfadjoint boundary theory is not the first-order cochain-domain theorem",
        },
        "analytic_authority": "written proof, not numerical or kernel verification",
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))

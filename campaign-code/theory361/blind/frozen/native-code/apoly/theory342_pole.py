"""Actual chart-isometry covariance and basis-sensitive Schur thresholds.

The analytic operator/domain argument is written in theory342-pole.md.
Finite Gaussian controls are not actual Abel eigencomponents. Cutoff changes
retain the full distribution residual rather than an invented spectral ratio.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction as Q
import json

import theory341_pole as prior

Gaussian, I = prior.Gaussian, prior.I
metric, heat, digest = prior.metric, prior.heat, prior.digest
BASELINE = "1d3fb6acfc80014f4af381f503bdc185569cbb58"
SCHEMA = "Theory342AbelForcingCovarianceInput-v1"
MODES = ("chart-isometry", "force-basis", "cutoff-residual")


def determinant(matrix):
    if not matrix:
        return Q(1)
    return sum(((-1)**j*matrix[0][j]*determinant([r[:j]+r[j+1:] for r in matrix[1:]])
                for j in range(len(matrix))), Q(0))


def orthogonal_chart(matrix):
    if type(matrix) is not list or len(matrix) != 6 or any(type(r) is not list or len(r) != 6 for r in matrix):
        raise ValueError("literal six-dimensional chart matrix required")
    r = [[metric.rational(v) for v in row] for row in matrix]
    if any(sum(r[k][i]*r[k][j] for k in range(6)) != int(i == j)
           for i in range(6) for j in range(6)) or determinant(r) != 1:
        raise ValueError("orientation-preserving exact orthogonal chart with pulled marking required")
    return r


def basis(matrix):
    if type(matrix) is not list or len(matrix) != 2 or any(type(r) is not list or len(r) != 2 for r in matrix):
        raise ValueError("literal constant complex two-force basis matrix required")
    c = [[metric.gaussian(v) for v in row] for row in matrix]
    det = c[0][0]*c[1][1]-c[0][1]*c[1][0]
    if det == Gaussian():
        raise ValueError("invertible constant force basis required; singular basis erases the exterior force")
    return c, det


def mix_forces(b, q, c):
    if len(b) != len(q) or any(type(v) is not Gaussian for v in b+q):
        raise ValueError("exact equal-size Gaussian finite control vectors required")
    return ([c[0][0]*x+c[0][1]*y for x, y in zip(b, q)],
            [c[1][0]*x+c[1][1]*y for x, y in zip(b, q)])


def exterior_atoms(b, q, eigenvalues):
    if len(b) != len(q) or len(b) != len(eigenvalues) or any(type(v) is not Gaussian for v in b+q):
        raise ValueError("exact equal-size forcing control required")
    if any(type(v) is not int or v < 1 for v in eigenvalues):
        raise ValueError("positive integer finite eigenvalues required")
    atoms = {}
    for i in range(len(b)):
        for j in range(i+1, len(b)):
            lam = eigenvalues[i]+eigenvalues[j]
            atoms[lam] = atoms.get(lam, Q(0))+metric.norm(b[i]*q[j]-q[i]*b[j])
    return {lam: w for lam, w in atoms.items() if w}


def basis_profile(c):
    det = c[0][0]*c[1][1]-c[0][1]*c[1][0]
    scale = metric.norm(det)
    if not scale:
        raise ValueError("invertible basis required")
    normal3 = c[0][0] != Gaussian()
    denominator = metric.norm(c[0][0] if normal3 else c[0][1])
    return {"determinant_scale": str(scale),
            "first_force_normal_order": 3 if normal3 else 2,
            "first_force_heat_exponent": 4 if normal3 else 3,
            "Delta_heat_exponent": 7,
            "Schur_heat_exponent": 3 if normal3 else 4,
            "Schur_leading_scale": str(scale/denominator),
            "Schur_leading_coefficient": "C_Q0" if normal3 else "C_B0",
            "Schur_Mellin_initial_half_plane": "Re(s)>3" if normal3 else "Re(s)>4",
            "leading_pole_guaranteed": 3 if normal3 else 4,
            "full_jet_arrays_retained": True}


def cutoff_exterior_delta(b, q, db, dq):
    """Exact bilinear identity control; same-space separate-variable tensor."""
    if not len(b) == len(q) == len(db) == len(dq) or any(type(v) is not Gaussian for v in b+q+db+dq):
        raise ValueError("equal exact Gaussian control vectors required")
    return {(i, j): b[i]*dq[j]+db[i]*q[j]+db[i]*dq[j]
                     -q[i]*db[j]-dq[i]*b[j]-dq[i]*db[j]
            for i in range(len(b)) for j in range(len(b))}


def finite_controls():
    b, q = [Gaussian(1), I, Gaussian(2)], [I, Gaussian(2), Gaussian(1, -1)]
    c, det = basis([[["1", "1"], ["2", "0"]], [["0", "1"], ["1", "-1"]]])
    bp, qp = mix_forces(b, q, c)
    weights = [Q(3, 4), Q(3, 4)**2, Q(3, 4)**4]
    g, gp = prior.finite_Gram(b, q, weights), prior.finite_Gram(bp, qp, weights)
    atoms, transformed = exterior_atoms(b, q, [1, 2, 4]), exterior_atoms(bp, qp, [1, 2, 4])
    if gp["determinant"] != metric.norm(det)*g["determinant"] or transformed != {k: metric.norm(det)*v for k, v in atoms.items()}:
        raise ArithmeticError("finite basis/minor covariance failed")
    # Equal individual norms and Gram determinant at t=0 do not fix the measure.
    b0 = [Gaussian(1), Gaussian(), Gaussian()]
    q0, q1 = [Gaussian(), Gaussian(1), Gaussian()], [Gaussian(), Gaussian(), Gaussian(1)]
    m0, m1 = exterior_atoms(b0, q0, [1, 2, 4]), exterior_atoms(b0, q1, [1, 2, 4])
    if m0 == m1 or sum(m0.values()) != sum(m1.values()):
        raise ArithmeticError("norm-only hostile failed")
    return {"basis_determinant": [str(det.real), str(det.imag)], "Delta_scale": str(metric.norm(det)),
            "original_atoms": {str(k): str(v) for k, v in atoms.items()},
            "transformed_atoms": {str(k): str(v) for k, v in transformed.items()},
            "norm_only_hostile": {"first_atoms": {str(k): str(v) for k, v in m0.items()},
                "second_atoms": {str(k): str(v) for k, v in m1.items()}, "equal_unheated_Gram_determinant": "1"},
            "finite_controls_are_actual_Abel_eigencomponents": False}


def fixture(mode="chart-isometry"):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal chart-isometry, force-basis or cutoff-residual mode required")
    packet = prior.fixture()
    rotation = [[str(int(i == j)) for j in range(6)] for i in range(6)]
    rotation[0][0], rotation[0][1], rotation[1][0], rotation[1][1] = "3/5", "-4/5", "4/5", "3/5"
    packet.update(schema=SCHEMA, input_sort="AbelForcingCovarianceInput", mode=mode, baseline=BASELINE,
        chart_matrix=rotation, chart_translation=["0"]*6,
        chart_transport="Omega'=R*Omega+v;Euclidean-isometry;metric-marking-cutoff-all-jets-and-beta-domain-pushed",
        force_basis=[[["1", "0"], ["0", "0"]], [["0", "0"], ["1", "0"]]],
        force_basis_scope="constant-GL2(C);first-row-not-automatically-dF_R-after-mixing",
        cutoff_transport="rho+eta;eta-smooth-compact-interior;full-B_eta-Q_eta-exterior-cross-and-quadratic-residual",
        output="NativeAbelForcingCovariance;actual-isometry-and-basis-laws;cutoff-residual-not-ratio")
    return packet


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal AbelForcingCovarianceInput required")
    expected = fixture(packet.get("mode"))
    variable = {"parameter", "boundary", "expansion_order", "chart_matrix", "chart_translation", "force_basis"}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
            for k, v in expected.items() if k not in variable):
        raise ValueError("changed actual chart/boundary/cutoff/basis/authority guard")
    r = orthogonal_chart(packet["chart_matrix"])
    if type(packet["chart_translation"]) is not list or len(packet["chart_translation"]) != 6:
        raise ValueError("literal rational six-coordinate translation required")
    translation = [metric.rational(v) for v in packet["chart_translation"]]
    c, det = basis(packet["force_basis"])
    parent = prior.fixture()
    for key in ("parameter", "boundary", "expansion_order"):
        parent[key] = deepcopy(packet[key])
    native = prior.receive_packet(parent)["analysis"]["result"]
    profile = basis_profile(c)
    result = {"output_sort": "NativeAbelForcingCovariance", "profile": packet["mode"],
        "isometry_det": str(determinant(r)), "translation": [str(v) for v in translation],
        "domain_transport": "U is unitary on actual 2-forms;U D(A_beta)=D(A'_beta);A'=U A U^-1;one same beta",
        "exterior_transport": "Omega_force'=det(C)*(U tensor U)*Omega_force;L'=U_tensor*L*U_tensor^-1",
        "measure_transport": "mu_Delta'=|det(C)|^2*mu_Delta;all spectral projection weights, not just eigenvalues",
        "Delta_transport": "Delta'=|det(C)|^2*Delta;all full coefficients and continued Mellin residues scale equally",
        "Schur_transport": "Sigma'=|det(C)|^2*Delta/||heat(a*B+b*Q)||^2;basis-dependent;not fixed positive measure by default",
        "basis_profile": profile,
        "native_parent_positive_leading_Delta": "C_B0*C_Q0>0;exact normal3/normal2 symbols",
        "full_response_recipe_sha256": native["full_response_recipe"]["canonical_json_sha256"],
        "cutoff_linear_forces": {"B_eta": "d T1(eta*M1^-1*R)",
            "Q_eta": "T2[eta*M2^-1*dR-d(eta*M1^-1*R)]"},
        "cutoff_exterior_residual": "deltaOmega=B tensor Q_eta+B_eta tensor Q+B_eta tensor Q_eta-Q tensor B_eta-Q_eta tensor B-Q_eta tensor B_eta",
        "cutoff_measure_residual": "mu_new(J)-mu_old(J)=1/2*(2Re<1_J(L)Omega,1_J(L)deltaOmega>+||1_J(L)deltaOmega||^2);bounded spectral J only",
        "cutoff_jet_guard": "all eta jets and actual metric-dependent Q retained;leading norms alone do not determine spectral change",
        "finite_controls": finite_controls(),
        "arbitrary_metric_change_isospectrality_or_FK_claim": False,
        "cutoff_integrals_actual_eigencomponents_or_effective_chart_supplied": False,
        "standing_hard_gate_changed": False,
        "authority": "written native operator-domain covariance and threshold proof;finite controls and symbolic recipes distinct",
        "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": deepcopy(packet), "result": result}, "automatic_promotions": 0}


execute = analyze = receive_packet


def certificate():
    swap = fixture("force-basis")
    swap["force_basis"] = [[["0", "0"], ["1", "0"]], [["1", "0"], ["0", "0"]]]
    return {"schema": "Theory342ForcingCovarianceEvidence-v1", "baseline": BASELINE,
        "mode_summaries": {mode: receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES},
        "swapped_basis": receive_packet(swap)["analysis"]["result"]["basis_profile"],
        "automatic_promotions": 0, "authority": "written actual covariance;finite companions separately marked"}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(receive_packet(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))

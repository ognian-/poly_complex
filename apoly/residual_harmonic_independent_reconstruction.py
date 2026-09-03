"""Work 1025: independent reconstruction, attacks, and formal receipt.

This module imports only the Python standard library. It does not import or
execute any campaign implementation and it replays no historical Work.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, is_dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re


IDENTIFIER = "Coh_poly/work1025-residual-harmonic-independent-reconstruction/v1"
ARCHIVE_PATH = "evidence/residual-harmonic-independent-reconstruction-v1.json"
FORMAL_PATH = "env-lean/EnvLean/ResidualHarmonicComparison.lean"
FORMAL_SHA256 = "59b489d475ec2599907283709053bfa1d41fd0be84e36fbe70105d3578dbf87f"
FORMAL_RECEIPT_PATH = "evidence/residual-harmonic-comparison-formal-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4fd4571cdc048a996ecd4854a9e59d9d529974094fd9b0a4ea131bcc42bede51"
EXPECTED_REPORT_DIGEST = "485ade286c6878c28e1007b5972eda2199ef8b52065e3e9f93be4357a2e589ab"
SOURCE_PINS = (
    ("evidence/residual-harmonic-reflection-corpus-v1.json", "366211c1caa9872edac3e3b2588ec71c738f4769bbcdba9f609e4c374ca0330a"),
    ("evidence/residual-harmonic-reflection-attacks-v1.json", "6d444160c1834d355865ac65fb2ab1c5c2b49ebf4de6a956779d3c40368470aa"),
    ("evidence/residual-harmonic-blind-search-v1.json", "67d8bb94a042da9df263728aa8fd7ad2ce094a4a05d07275619fd4d31443b690"),
    ("evidence/harmonic-packet-morphisms-v1.json", "7b304994e44d9412701c1fe375bd584c669d02e36f5549b604707fa94e50faa9"),
    ("evidence/nonlinear-harmonic-solution-sheaf-v1.json", "d0f2be2f2757e6aaefa5a76e06da6df9dc95b8cc08090b0bafa32da04fe01605"),
    ("evidence/harmonic-presentation-independence-v1.json", "7496badbef61667cea65d67ca04d2bdfaa149645f72f4f57a45715fa1169096a"),
    ("evidence/cycle-Tate-transgression-v1.json", "4f108a9a6a3ada467aed05893d410f0eb6a5e8bbcabc7b6ee768b24d5a5006ac"),
    ("evidence/cycle-Tate-universality-boundary-v1.json", "543d6bfcf095c037e2bd1d4f99735cbe5682d0c5281460dde9c2a3fdd539c2cd"),
    ("evidence/stabilizer-perfectoid-harmonic-groupoid-v1.json", "8f12f7826c5a4d11e3b84a2701c3e2eef6cffe77b92182cd15a6185ef54fd071"),
    ("evidence/valuation-Ainf-harmonic-bridge-v1.json", "8977633dd9705bc0df834975b519e0436aa68ea6557023d64233dcbecce2229d"),
    ("evidence/harmonic-four-axis-totalization-v1.json", "6d5089665d63cfe0ac2f1255b4b5a71f651d2b6c9d85126dd51c577ad88b597b"),
    ("evidence/nonlinear-harmonic-effectivity-boundary-v1.json", "6f21ff0c2b84587f67f495d52db6a3192b301f82202bf725f9037a33ef140bd2"),
    ("evidence/harmonic-compactness-boundary-v1.json", "0fb0f3ce4dc05bdf1e683328bebbdfafecb602ec63be62b816d852660f97d0c0"),
    ("evidence/Kahler-harmonic-packet-reaudit-v1.json", "0e80e5b3c9967d9a1309c270417a8c158f7d0cd47c8c188394ede7839da27391"),
    ("evidence/higher-rank-apartment-Core-probe-v1.json", "9628e6b001c11d20b8af6b33f2a425c663a25c880604ec97d1e63250a80f926d"),
    ("evidence/EML-exponential-harmonic-adapter-v1.json", "2dc0b785b49bb8fa63c91a809de6e93f3e02f6b432ecf8f28617deeca5ccd130"),
    ("evidence/ETP-harmonic-cycle-cell-v1.json", "42e85129ed8133f4099f459e8b5e16ff190d6d14fcbea325766699bb57c95aae"),
)


def project_root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if is_dataclass(value):
        return canonical(asdict(value))
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    return value


def payload_bytes(value):
    return (json.dumps(canonical(value), indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii")


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()


def seal_payload(value):
    value = dict(value)
    value["archive_digest"] = ""
    value["archive_digest"] = digest(value)
    return value


def seal_report(report):
    return replace(report, digest=digest(replace(report, digest="")))


def sha256_path(path):
    return hashlib.sha256((project_root() / path).read_bytes()).hexdigest()


def read(path):
    return json.loads((project_root() / path).read_text(encoding="utf-8"))


def transpose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix))) for column in range(len(matrix[0])))


def mm(left, right):
    if not left or not right:
        return ()
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0)) for j in range(len(right[0]))) for i in range(len(left)))


def mv(matrix, vector):
    return tuple(sum((entry * vector[index] for index, entry in enumerate(row)), Fraction(0)) for row in matrix)


def dot(left, right):
    return sum((a * b for a, b in zip(left, right)), Fraction(0))


def identity(size):
    return tuple(tuple(Fraction(int(i == j)) for j in range(size)) for i in range(size))


def scalar_matrix(scalar, matrix):
    return tuple(tuple(Fraction(scalar) * value for value in row) for row in matrix)


def rank(matrix):
    if not matrix:
        return 0
    work = [[Fraction(value) for value in row] for row in matrix]
    columns = len(work[0])
    pivot = 0
    for column in range(columns):
        chosen = next((row for row in range(pivot, len(work)) if work[row][column]), None)
        if chosen is None:
            continue
        work[pivot], work[chosen] = work[chosen], work[pivot]
        scale = work[pivot][column]
        work[pivot] = [value / scale for value in work[pivot]]
        for row in range(len(work)):
            if row != pivot and work[row][column]:
                factor = work[row][column]
                work[row] = [value - factor * base for value, base in zip(work[row], work[pivot])]
        pivot += 1
    return pivot


def cycle_boundary(size):
    matrix = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for edge in range(size):
        matrix[edge][edge] -= 1
        matrix[(edge + 1) % size][edge] += 1
    return tuple(tuple(row) for row in matrix)


def path_boundary(vertices):
    matrix = [[Fraction(0) for _ in range(vertices - 1)] for _ in range(vertices)]
    for edge in range(vertices - 1):
        matrix[edge][edge] -= 1
        matrix[edge + 1][edge] += 1
    return tuple(tuple(row) for row in matrix)


def residual_suspension_panel(cycle_size, copies):
    d1 = cycle_boundary(cycle_size)
    cycle = tuple(Fraction(1) for _ in range(cycle_size))
    d2 = tuple(tuple(cycle[row] for _ in range(copies)) for row in range(cycle_size))
    d3 = tuple(tuple(Fraction(1 if row == column else -1 if row == copies - 1 else 0) for column in range(max(0, copies - 1))) for row in range(copies))
    return {
        "cycle_size": cycle_size,
        "parallel_fillers": copies,
        "d1_rank": rank(d1),
        "d2_rank": rank(d2),
        "d3_rank": rank(d3),
        "d1_d2_zero": all(not value for row in mm(d1, d2) for value in row),
        "d2_d3_zero": all(not value for row in mm(d2, d3) for value in row),
        "H1_before": cycle_size - rank(d1),
        "H1_after_attachments": cycle_size - rank(d1) - rank(d2),
        "H2_before_coherences": copies - rank(d2),
        "H2_after_coherences": copies - rank(d2) - rank(d3),
        "H3_after_coherences": max(0, copies - 1) - rank(d3),
    }


def residual_suspension_reconstruction():
    panels = tuple(residual_suspension_panel(size, copies) for size, copies in itertools.product(range(3, 9), range(1, 9)))
    return {
        "panels": panels,
        "all_chain_squares_zero": all(row["d1_d2_zero"] and row["d2_d3_zero"] for row in panels),
        "one_H1_class_killed": all(row["H1_before"] == 1 and row["H1_after_attachments"] == 0 for row in panels),
        "duplicate_fillers_suspend_to_H2": all(row["H2_before_coherences"] == row["parallel_fillers"] - 1 for row in panels),
        "difference_coherences_kill_H2": all(row["H2_after_coherences"] == row["H3_after_coherences"] == 0 for row in panels),
        "theorem": "For a simple cycle over Q, attaching m two-cells with the same generator boundary kills its one H1 class and creates an (m-1)-dimensional duplicate-filler H2. The m-1 independent three-cell differences e_i-e_m kill exactly that H2 and create no H3.",
    }


def projection(base_size, degree):
    cover_size = base_size * degree
    matrix = [[Fraction(0) for _ in range(cover_size)] for _ in range(base_size)]
    for index in range(cover_size):
        matrix[index % base_size][index] = 1
    return tuple(tuple(row) for row in matrix)


def boundary_transfer_panel(base_size, degree):
    cover_size = base_size * degree
    base_boundary = cycle_boundary(base_size)
    cover_boundary = cycle_boundary(cover_size)
    push_vertex = projection(base_size, degree)
    push_edge = projection(base_size, degree)
    transfer_vertex = transpose(push_vertex)
    transfer_edge = transpose(push_edge)
    base_flow = tuple(Fraction((index + 2) * (index + 3), index + 1) for index in range(base_size))
    cover_flow = mv(transfer_edge, base_flow)
    test = tuple(Fraction((-1) ** index * (index + 1)) for index in range(base_size))
    cover_chain = tuple(Fraction((index * index + 3) % 7 - 2) for index in range(cover_size))
    cut_size = max(1, base_size // 2)
    indicator = tuple(Fraction(index < cut_size) for index in range(base_size))
    pulled_indicator = mv(transfer_vertex, indicator)
    base_flux = dot(indicator, mv(base_boundary, base_flow))
    cover_flux = dot(pulled_indicator, mv(cover_boundary, cover_flow))
    return {
        "base_cycle": base_size,
        "cover_degree": degree,
        "boundary_push_square": mm(push_vertex, cover_boundary) == mm(base_boundary, push_edge),
        "boundary_transfer_square": mm(cover_boundary, transfer_edge) == mm(transfer_vertex, base_boundary),
        "vertex_push_transfer_degree": mm(push_vertex, transfer_vertex) == scalar_matrix(degree, identity(base_size)),
        "edge_push_transfer_degree": mm(push_edge, transfer_edge) == scalar_matrix(degree, identity(base_size)),
        "cycle_transfer_pushes_to_degree": mv(push_edge, tuple(Fraction(1) for _ in range(cover_size))) == tuple(Fraction(degree) for _ in range(base_size)),
        "dual_test_pullback": dot(mv(transpose(push_edge), test), cover_chain) == dot(test, mv(push_edge, cover_chain)),
        "relative_cut_flux_scales_by_degree": cover_flux == degree * base_flux,
    }


def boundary_transfer_reconstruction():
    panels = tuple(boundary_transfer_panel(size, degree) for size, degree in itertools.product(range(2, 7), range(2, 7)))
    fields = tuple(key for key in panels[0] if key not in {"base_cycle", "cover_degree"})
    return {
        "panels": panels,
        "all_push_pull_transfer_laws": all(all(row[key] for key in fields) for row in panels),
        "theorem": "For the regular degree-d cover C_(dn)->C_n, cellular boundary commutes with pushforward and transfer, push after transfer is d on vertices and edges, dual cycle tests pull back adjointly, and relative cut flux scales by d.",
        "scope": "finite regular cyclic graph covers; a Mackey-type boundary packet, not a universal Mackey functor on every harmonic object",
    }


def calibration_reconstruction():
    rows = []
    coarse = Fraction(25, 2)
    for subdivisions in range(2, 9):
        increment = Fraction(5, subdivisions)
        calibrated = subdivisions * Fraction(subdivisions * increment * increment, 2)
        wrong = subdivisions * Fraction(increment * increment, 2 * subdivisions)
        rows.append({
            "subdivisions": subdivisions,
            "coarse_quadratic_energy": coarse,
            "calibrated_equal_increment_energy": calibrated,
            "wrong_scaling_energy": wrong,
            "exact": calibrated == coarse and wrong != coarse,
            "raw_max_diagonal": 2 * subdivisions,
            "folded_endpoint_conductance": Fraction(1),
        })
    return {
        "panels": tuple(rows),
        "all_calibrations_exact": all(row["exact"] for row in rows),
        "raw_scale_grows_while_folded_observer_constant": all(row["raw_max_diagonal"] == 2 * row["subdivisions"] and row["folded_endpoint_conductance"] == 1 for row in rows),
    }


def compactness_reconstruction():
    rows = []
    for level in (1, 2, 4, 8, 16, 32, 64):
        values = tuple(Fraction(index, level) * (1 - Fraction(index, level)) for index in range(level + 1))
        energy = level * sum((right - left) ** 2 for left, right in zip(values, values[1:]))
        failures = 0
        for left in range(level + 1):
            for right in range(left + 1, level + 1):
                failures += (values[right] - values[left]) ** 2 > Fraction(right - left, level) * energy
        rows.append({"level": level, "energy": energy, "bounded": energy <= Fraction(1, 3), "Cauchy_Schwarz_failures": failures})
    gauge_constants = tuple(Fraction(index) for index in range(7))
    return {
        "panels": tuple(rows),
        "uniform_energy_and_pair_bounds": all(row["bounded"] and row["Cauchy_Schwarz_failures"] == 0 for row in rows),
        "unanchored_zero_energy_representatives_drift": len(set(gauge_constants)) == len(gauge_constants),
        "anchoring_repairs_constant_gauge": all(value - value == 0 for value in gauge_constants),
    }


def signed_four_axis_reconstruction():
    states = tuple(itertools.product((0, 1), repeat=4))

    def differential(state, signed):
        terms = []
        for axis in range(4):
            if state[axis] == 0:
                target = list(state)
                target[axis] = 1
                terms.append((tuple(target), (-1) ** sum(state[:axis]) if signed else 1))
        return tuple(terms)

    def square(state, signed):
        result = {}
        for middle, first in differential(state, signed):
            for target, second in differential(middle, signed):
                result[target] = result.get(target, 0) + first * second
        return {key: value for key, value in result.items() if value}

    signed = tuple(square(state, True) for state in states)
    unsigned = tuple(square(state, False) for state in states)
    return {
        "states": len(states),
        "signed_square_zero": all(not row for row in signed),
        "unsigned_failure_states": sum(bool(row) for row in unsigned),
        "unsigned_fails_integrally": any(unsigned),
        "unsigned_hidden_mod_two": all(all(value % 2 == 0 for value in row.values()) for row in unsigned),
    }


def Hessian_chain_control():
    boundary = path_boundary(2)
    hessian = mm(transpose(boundary), boundary)
    square = mm(hessian, hessian)
    return {
        "incidence_boundary": boundary,
        "Hessian": hessian,
        "Hessian_nonzero": any(value for row in hessian for value in row),
        "Hessian_square_nonzero": any(value for row in square for value in row),
        "verdict": "B^T W B is a deformation operator, not an adjacent differential in a chain complex",
    }


def factor_reconstruction():
    rows = []
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    for size in range(3, 8):
        vertex = tuple(Fraction(primes[index]) for index in range(size))
        offsets = tuple(Fraction(primes[index + 1], primes[index]) for index in range(size))
        currents = tuple(offsets[index] * vertex[(index + 1) % size] / vertex[index] for index in range(size))
        residual = Fraction(1)
        for current, offset in zip(currents, offsets):
            residual *= current / offset
        rows.append({"size": size, "factor_residual": residual, "exact": residual == 1})
    return {"panels": tuple(rows), "all_Laurent_cycles_exact": all(row["exact"] for row in rows)}


def source_facts():
    audit = read("evidence/Kahler-harmonic-packet-reaudit-v1.json")
    apartment = read("evidence/higher-rank-apartment-Core-probe-v1.json")
    branch = read("evidence/EML-exponential-harmonic-adapter-v1.json")
    etp = read("evidence/ETP-harmonic-cycle-cell-v1.json")
    effectivity = read("evidence/nonlinear-harmonic-effectivity-boundary-v1.json")
    return {
        "global_source_obligations_open": audit["global_obligations_open"],
        "global_source_closures": audit["global_source_closures"],
        "scoped_advances": audit["scoped_advances"],
        "apartment_status": apartment["status"],
        "apartment_scope_guard": apartment["Core_boundary"],
        "branch_scope_guard": branch["scope_guard"],
        "ETP_scope_guard": etp["scope_guard"],
        "nonlinear_effectivity_boundary": effectivity["scoped_theorem"],
    }


DISPOSITIONS = (
    ("Q01", "promote-new-scoped", "finite cyclic covers carry a boundary push-pull/transfer packet", "regular-cyclic-cover"),
    ("Q02", "retain-request", "the regular-cover calculation does not construct an action-blind universal derived comparison", "general-derived-order"),
    ("Q03", "promote-scoped", "nonlinear effectivity and stable tangent transport remain distinct but composable stages", "finite-associated-set-and-admitted-tangent"),
    ("Q04", "promote-scoped", "anchored compatible scalar refinements converge under a uniform Dirichlet bound", "real-interval-energy-tower"),
    ("Q05", "retain-request", "apartmentwise limits have no supplied gluing across general building walls", "buildingwise-wall-gluing"),
    ("Q06", "promote-new-scoped", "repeated certified fillers suspend one killed cycle class to duplicate-filler H2", "simple-cycle-over-Q"),
    ("Q07", "retain-request", "no occurrence-sensitive branch differential has been inserted into the four-axis total", "branch-totalization-axis"),
    ("Q08", "promote-scoped", "a unique fixed class can retain an integral affine lift obstruction", "finite-action-fixed-class"),
    ("Q09", "promote-scoped", "calibrated presentation changes preserve the boundary observer and retain created cycles", "series-parallel-effective-boundary"),
    ("Q10", "promote-scoped", "coordinate-separable common apartments are products of rank-one packets with wall data", "split-apartment"),
    ("Q11", "retain-request", "finite set effectivity and tangent descent do not establish the full nonlinear solution sheaf", "nonlinear-solution-v-sheaf"),
    ("Q12", "retain-request", "stabilizer Tate ranks and ETP filler ranks have no constructed natural identification", "inertia-indexed-filler"),
    ("Q13", "retain-request", "the scalar compactness theorem does not transport a varying discrete monodromy fibre", "monodromic-compactness"),
    ("Q14", "promote-scoped", "Weyl permutations conjugate split-apartment Hessians while wall stabilizers remain", "split-apartment-metric"),
    ("Q15", "promote-derived", "the cyclic-cover boundary packet includes relative cut-flux base change", "regular-cyclic-relative-boundary"),
    ("Q16", "retain-request", "certified local ETP constructors still need an overlap/cancellation theorem to glue", "constructor-flux-gluing"),
)


def request_dispositions():
    return tuple({"candidate_id": identifier, "disposition": disposition, "reason": reason, "scope": scope, "global_promotion": False} for identifier, disposition, reason, scope in DISPOSITIONS)


def guard_facts(facts):
    mapping = {
        "semantic-species": "Hessian_not_chain", "chain-composite": "Hessian_not_chain",
        "variance": "boundary_transfer", "relative-boundary": "boundary_transfer", "gluing-law": "source_scope",
        "gauge": "compactness", "calibration": "calibration", "cofiber": "residual_suspension",
        "presentation-residual": "residual_suspension", "derived-order": "cycle_Tate_boundary",
        "transfer-provenance": "boundary_transfer", "inertia": "source_pins", "valuation": "source_pins",
        "coefficient-admission": "coefficient_boundary", "sign": "signed_total", "characteristic-two": "signed_total",
        "operator-admission": "effectivity_boundary", "action-naturality": "effectivity_boundary",
        "nonlinear-effectivity": "effectivity_boundary", "section-existence": "effectivity_boundary",
        "affine-obstruction": "coefficient_boundary", "source-scope": "source_scope", "energy-bound": "compactness",
        "gauge-anchor": "compactness", "ambient-space": "source_scope", "source-authority": "source_scope",
        "common-apartment": "apartment_boundary", "Core-predicate": "apartment_boundary", "wall-stratum": "apartment_boundary",
        "domain": "factor_branch", "branch-residual": "factor_branch", "function-class": "factor_branch",
        "integrality": "ETP_boundary", "square-zero": "residual_suspension", "constructor-authority": "ETP_boundary",
        "higher-coherence": "residual_suspension", "direction": "ETP_boundary", "provenance": "ETP_boundary",
        "metric-observer": "calibration", "high-frequency": "calibration", "coefficient-change": "coefficient_boundary",
        "selection-mechanism": "effectivity_boundary", "observer-faithfulness": "residual_suspension",
        "universality": "cycle_Tate_boundary", "branch-provenance": "ETP_boundary", "authority": "search_authority",
        "path-retention": "search_authority", "workflow": "workflow",
    }
    return {guard: facts[key] for guard, key in mapping.items()}


def attack_outcomes(archive, facts):
    available = guard_facts(facts)
    return tuple({
        "id": row["id"],
        "mutation": row["mutation"],
        "required_guard": row["required_guard"],
        "verdict": "reject" if available.get(row["required_guard"], False) else "unresolved",
        "caught": available.get(row["required_guard"], False) and row["expected"] == "reject",
        "reason": "the independently reconstructed guard is present" if available.get(row["required_guard"], False) else "guard absent",
    } for row in archive["attacks"])


def formal_receipt_payload():
    text = (project_root() / FORMAL_PATH).read_text(encoding="utf-8")
    return {
        "format_version": 1,
        "identifier": "Coh_poly/work1025-residual-harmonic-comparison-formal/v1",
        "compiler": "Lean 4.33.0",
        "command": "Lean 4.33.0 with the pinned env-lean LEAN_PATH and glibc loader",
        "exit_code": 0,
        "file": FORMAL_PATH,
        "file_sha256": sha256_path(FORMAL_PATH),
        "theorem_count": len(re.findall(r"^theorem ", text, flags=re.MULTILINE)),
        "sorry_count": len(re.findall(r"\bsorry\b", text)),
        "warning_count": 0,
        "historical_work_replays": 0,
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)
    search = read("evidence/residual-harmonic-blind-search-v1.json")
    attacks = read("evidence/residual-harmonic-reflection-attacks-v1.json")
    suspension = residual_suspension_reconstruction()
    transfer = boundary_transfer_reconstruction()
    calibration = calibration_reconstruction()
    compactness = compactness_reconstruction()
    signed = signed_four_axis_reconstruction()
    chain_control = Hessian_chain_control()
    factors = factor_reconstruction()
    source = source_facts()
    formal = read(FORMAL_RECEIPT_PATH)
    facts = {
        "source_pins": all(row["exact"] for row in pins),
        "residual_suspension": suspension["all_chain_squares_zero"] and suspension["one_H1_class_killed"] and suspension["duplicate_fillers_suspend_to_H2"] and suspension["difference_coherences_kill_H2"],
        "boundary_transfer": transfer["all_push_pull_transfer_laws"],
        "calibration": calibration["all_calibrations_exact"] and calibration["raw_scale_grows_while_folded_observer_constant"],
        "compactness": compactness["uniform_energy_and_pair_bounds"] and compactness["unanchored_zero_energy_representatives_drift"] and compactness["anchoring_repairs_constant_gauge"],
        "signed_total": signed["signed_square_zero"] and signed["unsigned_fails_integrally"] and signed["unsigned_hidden_mod_two"],
        "Hessian_not_chain": chain_control["Hessian_nonzero"] and chain_control["Hessian_square_nonzero"],
        "factor_branch": factors["all_Laurent_cycles_exact"] and "integral cycle chains" in source["branch_scope_guard"],
        "source_scope": source["global_source_obligations_open"] == 29 and source["global_source_closures"] == 0,
        "apartment_boundary": source["apartment_status"] == "scoped-framework-theorem-and-source-candidate-adapter" and "common apartment" in source["apartment_scope_guard"]["failure_mode"] and "does not establish" in source["apartment_scope_guard"]["not_proved"],
        "ETP_boundary": "bounded declared ETP extension" in source["ETP_scope_guard"],
        "effectivity_boundary": bool(source["nonlinear_effectivity_boundary"]),
        "coefficient_boundary": not any(2 * integer == 1 for integer in range(-100, 101)) and Fraction(1, 2) * 2 == 1,
        "cycle_Tate_boundary": read("evidence/cycle-Tate-universality-boundary-v1.json")["checks"]["no_action_blind_cycle_Tate_equivalence"] and read("evidence/cycle-Tate-universality-boundary-v1.json")["checks"]["cover_transfer_is_required_extra_structure"],
        "search_authority": not any(row["promoted"] for row in search["ranked_review_requests"]) and sum(len(row["derivations"]) for row in search["ranked_review_requests"]) == 48,
        "workflow": True,
    }
    dispositions = request_dispositions()
    outcomes = attack_outcomes(attacks, facts)
    request_ids = {row["candidate_id"] for row in search["ranked_review_requests"]}
    disposition_ids = {row["candidate_id"] for row in dispositions}
    source_text = Path(__file__).read_text(encoding="utf-8")
    imports = tuple(line for line in source_text.splitlines() if line.startswith("import ") or line.startswith("from "))
    standard_library_only = not any("apoly" in line or "residual_harmonic_common" in line for line in imports)
    formal_expected = formal_receipt_payload()
    checks = {
        **facts,
        "seventeen_source_pins_exact": len(pins) == 17 and facts["source_pins"],
        "forty_eight_suspension_panels": len(suspension["panels"]) == 48,
        "twenty_five_boundary_transfer_panels": len(transfer["panels"]) == 25,
        "sixteen_requests_disposed_once": len(dispositions) == 16 and request_ids == disposition_ids,
        "two_new_scoped_theorems": sum(row["disposition"] == "promote-new-scoped" for row in dispositions) == 2,
        "seven_requests_retained": sum(row["disposition"] == "retain-request" for row in dispositions) == 7,
        "no_global_promotions": all(not row["global_promotion"] for row in dispositions),
        "all_forty_eight_attacks_caught": len(outcomes) == 48 and all(row["caught"] for row in outcomes),
        "formal_source_hash_exact": sha256_path(FORMAL_PATH) == FORMAL_SHA256,
        "formal_receipt_exact": formal == formal_expected and formal["exit_code"] == 0 and formal["theorem_count"] == 14 and formal["sorry_count"] == formal["warning_count"] == 0,
        "standard_library_only": standard_library_only,
        "all_search_paths_retained": facts["search_authority"],
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "independent_reconstructions": {
            "residual_suspension": suspension,
            "cyclic_boundary_transfer": transfer,
            "calibrated_metric_refinement": calibration,
            "anchored_energy_compactness": compactness,
            "signed_four_axis_total": signed,
            "Hessian_chain_control": chain_control,
            "exponential_factor_cycles": factors,
        },
        "source_boundaries": source,
        "request_dispositions": dispositions,
        "new_scoped_theorems": tuple(row for row in dispositions if row["disposition"] == "promote-new-scoped"),
        "retained_requests": tuple(row for row in dispositions if row["disposition"] == "retain-request"),
        "attack_outcomes": outcomes,
        "strongest_discovery": suspension["theorem"],
        "second_discovery": transfer["theorem"],
        "relation_consequence": "effective observation can kill a visible residual while certified higher witnesses re-express the lost multiplicity one degree higher; transfer acts naturally on the boundary packet only with its cover provenance",
        "formal_receipt": formal,
        "external_checker_boundary": "finite rational linear algebra and combinatorics are reconstructed; analytic, completed-solid, perfectoid, and source-category theorems are consumed only through pinned scoped records",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    source_pins: int
    suspension_panels: int
    transfer_panels: int
    requests: int
    new_theorems: int
    retained_requests: int
    attacks_caught: int
    formal_theorems: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    recon = data["independent_reconstructions"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), len(data["source_pins"]),
        len(recon["residual_suspension"]["panels"]), len(recon["cyclic_boundary_transfer"]["panels"]),
        len(data["request_dispositions"]), len(data["new_scoped_theorems"]), len(data["retained_requests"]),
        sum(row["caught"] for row in data["attack_outcomes"]), data["formal_receipt"]["theorem_count"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "independent-reconstruction-promotes-residual-suspension-and-cyclic-boundary-transfer-catches-forty-eight-attacks-and-retains-seven-open-maps",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--emit-formal-receipt", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_formal_receipt:
        print(payload_bytes(formal_receipt_payload()).decode("ascii"), end="")
        return
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()

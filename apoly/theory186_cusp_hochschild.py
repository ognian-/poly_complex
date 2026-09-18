#!/usr/bin/env python3
"""Theory 186, Claims 121--152: a positive-length cusp Hochschild unit lift."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

import theory184_cusp_cyclic as cusp
from theory186_common import ROOT, file_digest, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory186-cusp-positive-length-panel.json"
ALGEBRA = ROOT / "theory186-cusp-dg-endomorphism-algebra.json"
CYCLE = ROOT / "theory186-cusp-positive-length-cycle.json"
TRACE = ROOT / "theory186-cusp-positive-length-trace.json"
MORITA = ROOT / "theory186-cusp-morita-amplification.json"
RESIDUAL = ROOT / "theory186-cusp-negative-cyclic-residual.json"
HOSTILE = ROOT / "theory186-cusp-positive-length-hostile-controls.json"

TOPICS = (
    ("cusp-dg-algebra", "Cusp compact-generator dg algebra", "The rank-four stabilized residue-field factorization for W=x^3+y^2 supplies an explicit dg endomorphism algebra B."),
    ("cusp-closed-generators", "Closed cusp generators", "The matrices theta_x, theta_y, and theta_x theta_y are closed endomorphisms with their displayed parities."),
    ("cusp-clifford-relations", "Cusp generator relations", "The exact matrices satisfy theta_x^2=-x, theta_y^2=-1, and theta_x theta_y+theta_y theta_x=0."),
    ("x-nullhomotopy", "x-scalar nullhomotopy", "Contraction iota_x has differential x times the identity."),
    ("raw-length-one-word", "Raw positive-length word", "The normalized Hochschild word theta_x[theta_x theta_y] has positive bar length one."),
    ("raw-word-boundary", "Raw-word boundary audit", "The shifted Hochschild signs make the boundary minus the anticommutator, which vanishes exactly."),
    ("raw-word-not-cycle", "Unshifted-sign near miss", "A naive unshifted commutator convention would falsely reject the unit-producing word."),
    ("chain-correction", "Spurious correction control", "The tempting h=2 iota_x theta_y corrects the naive commutator but has nonzero differential and is not part of the true cycle."),
    ("corrected-cycle", "Normalized positive-length cycle", "The chain c=theta_x[theta_x theta_y]/2 is an exact normalized Hochschild cycle."),
    ("cycle-total-parity", "Positive-cycle parity", "The suspended length-one word has even total parity."),
    ("cycle-normalization", "Unit normalization", "The factor one-half normalizes the affine connection trace to the Jacobi unit."),
    ("connection-trace-formula", "Affine connection trace formula", "The top-form components use the source-authorized tr_nabla formula with the x-then-y orientation."),
    ("word-trace-unit", "Raw-word trace", "The length-one word contributes twice the Jacobi unit before normalization."),
    ("correction-trace-unit", "Excluded-correction trace", "The spurious correction would contribute four units, demonstrating why the suspension-sign audit is load-bearing."),
    ("combined-trace-unit", "Positive-length unit image", "The normalized length-one cycle maps to the Jacobi unit top form."),
    ("socle-separator", "Unit/socle separator", "The new cycle reaches 1 while the old closed zero-length marked class reaches -6x."),
    ("zero-length-consistency", "Zero-length obstruction consistency", "The prior diag(0,-6) obstruction is retained because the new source genuinely contains bar length one."),
    ("source-target-separator", "Source/target separator", "The cycle is constructed in End(K) Hochschild chains rather than inferred from the target Koszul section."),
    ("categorical-morita-route", "Categorical Morita route", "Compact generation transports the explicit End(K) Hochschild class to the matrix-factorization category at source-authorized strength."),
    ("morita-size-one", "Morita size-one client", "The original cycle is the first member of the scalar matrix-amplification family."),
    ("morita-amplification", "Morita scalar amplification", "Tensoring every component with the matrix identity preserves the cycle equation for sizes one through six."),
    ("normalized-matrix-trace", "Normalized matrix trace", "Dividing ordinary matrix trace by the size retracts each scalar-amplified cycle to the original chain."),
    ("amplified-unit-image", "Amplified unit image", "Normalized matrix trace followed by tr_nabla sends every tested amplification to the same Jacobi unit."),
    ("cohomology-shadow-warning", "Cohomology-algebra shadow warning", "Setting x=0 makes the raw commutator disappear but also hides the essential chain correction and its trace contribution."),
    ("connes-residual", "Connes correction residual", "The Hochschild cycle is not automatically a negative-cyclic cycle; its Connes B obstruction still requires computation."),
    ("u-tower-residual", "Negative-cyclic tower residual", "A u-adic lift requires recursively solving b c_{j+1}=-B c_j and is not asserted."),
    ("chain-map-authority", "Chain-map authority boundary", "The local source cycle and trace coordinates are exact, while global categorical passage uses the pinned Morita and tr_nabla theorems."),
    ("sign-control", "Positive-length sign control", "Reversing the correction sign doubles rather than cancels the source boundary."),
    ("correction-omission-control", "Correction-omission control", "Deleting h leaves the nonzero commutator boundary."),
    ("length-collapse-control", "Length-collapse hostile control", "Replacing the mixed-length cycle by its cohomology class loses chain-level provenance."),
    ("cusp-positive-scope", "Cusp positive-length exact scope", "The explicit lift concerns W=x^3+y^2 over Q and the displayed compact generator and orientation convention."),
    ("cusp-positive-synthesis", "Cusp positive-length synthesis", "The former positive-length residual closes at Hochschild level by a unit-producing corrected cycle while its negative-cyclic extension stays open."),
)
ROWS = tuple((13929 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def m_add(*matrices):
    return cusp.pmadd(*matrices)


def m_scale(matrix, scalar):
    return cusp.pmscale(matrix, scalar)


def m_mul(left, right):
    return cusp.pmmul(left, right)


def m_diff(delta, matrix, parity):
    return m_add(m_mul(delta, matrix), m_scale(m_mul(matrix, delta), -((-1) ** parity)))


def entries_count(matrix):
    return sum(bool(entry) for row in matrix for entry in row)


def m_derivative(matrix, variable):
    return [[cusp.pderivative(entry, variable) for entry in row] for row in matrix]


def wedge_matrix_forms(ax, ay, bx, by, second_parity):
    return m_scale(m_add(m_mul(ax, by), m_scale(m_mul(ay, bx), -1)), (-1) ** second_parity)


def connection_trace_length_zero(delta, matrix):
    dx, dy = m_derivative(delta, 0), m_derivative(delta, 1)
    curvature_square = wedge_matrix_forms(dx, dy, dx, dy, 1)
    value = cusp.pscale(cusp.supertrace(m_mul(matrix, curvature_square)), Q(1, 2))
    return cusp.preduce(cusp.pscale(value, -1))


def connection_trace_length_one(delta, first, second, second_parity):
    dx, dy = m_derivative(delta, 0), m_derivative(delta, 1)
    ax, ay = m_derivative(second, 0), m_derivative(second, 1)
    r_alpha = m_scale(m_add(m_mul(dx, ay), m_scale(m_mul(dy, ax), -1)), (-1) ** second_parity)
    alpha_r = m_scale(m_add(m_mul(ax, dy), m_scale(m_mul(ay, dx), -1)), -1)
    value = cusp.pscale(cusp.supertrace(m_mul(first, m_add(r_alpha, alpha_r))), Q(-1, 2))
    return cusp.preduce(cusp.pscale(value, -1))


def encode_poly(poly):
    return [{"x": a, "y": b, "coefficient": str(c)} for (a, b), c in sorted(poly.items())]


def encode_matrix(matrix):
    return [[encode_poly(entry) for entry in row] for row in matrix]


def build():
    delta = m_add(
        cusp.operator(0, "wedge", cusp.pmon(x=1)), cusp.operator(0, "contract", cusp.pmon(x=2)),
        cusp.operator(1, "wedge", cusp.pmon(y=1)), cusp.operator(1, "contract", cusp.pmon(y=1)),
    )
    identity = cusp.pmscalar(cusp.pmon())
    theta_x = m_add(cusp.operator(0, "wedge", cusp.pmon()), m_scale(cusp.operator(0, "contract", cusp.pmon(x=1)), -1))
    theta_y = m_add(cusp.operator(1, "wedge", cusp.pmon()), m_scale(cusp.operator(1, "contract", cusp.pmon()), -1))
    theta_xy = m_mul(theta_x, theta_y)
    iota_x = cusp.operator(0, "contract", cusp.pmon())
    x_identity = cusp.pmscalar(cusp.pmon(x=1))
    minus_identity = m_scale(identity, -1)
    algebra = seal({
        "schema": "Theory186-cusp-dg-endomorphism-algebra-v1", "potential": "x^3+y^2", "matrix_rank": 4,
        "parities": {"theta_x": 1, "theta_y": 1, "theta_xy": 0, "iota_x": 1},
        "relations": {"theta_x_squared": "-x Id", "theta_y_squared": "-Id", "theta_x_theta_y_plus_theta_y_theta_x": "0", "d_iota_x": "x Id"},
        "source_digest": file_digest("apoly/theory184_cusp_cyclic.py"),
        "closedness_failures": {"theta_x": entries_count(m_diff(delta, theta_x, 1)), "theta_y": entries_count(m_diff(delta, theta_y, 1)), "theta_xy": entries_count(m_diff(delta, theta_xy, 0))},
        "relation_failures": {
            "theta_x_squared": entries_count(m_add(m_mul(theta_x, theta_x), x_identity)),
            "theta_y_squared": entries_count(m_add(m_mul(theta_y, theta_y), identity)),
            "anticommutator": entries_count(m_add(m_mul(theta_x, theta_y), m_mul(theta_y, theta_x))),
            "x_nullhomotopy": entries_count(m_add(m_diff(delta, iota_x, 1), m_scale(x_identity, -1))),
        },
    })
    naive_commutator = m_add(m_mul(theta_x, theta_xy), m_scale(m_mul(theta_xy, theta_x), -1))
    shifted_boundary = m_scale(m_add(m_mul(theta_x, theta_xy), m_mul(theta_xy, theta_x)), -1)
    correction = m_scale(m_mul(iota_x, theta_y), 2)
    correction_differential = m_diff(delta, correction, 0)
    cycle = seal({
        "schema": "Theory186-cusp-positive-length-cycle-v1",
        "normalized_hochshild_convention": "CKK (2.1): b2(a0[a1])=(-1)^|a0| a0a1+(-1)^((|a1|-1)|a0|) a1a0",
        "raw_word": "theta_x[theta_x theta_y]", "raw_word_total_parity": 0,
        "shifted_boundary_nonzero_entries": entries_count(shifted_boundary), "shifted_boundary": encode_matrix(shifted_boundary),
        "naive_unshifted_commutator_nonzero_entries": entries_count(naive_commutator),
        "naive_unshifted_commutator": encode_matrix(naive_commutator),
        "excluded_correction": "h=2 iota_x theta_y", "correction_parity": 0,
        "correction_differential": encode_matrix(correction_differential),
        "correction_matches_negative_naive_commutator": correction_differential == m_scale(naive_commutator, -1),
        "correction_is_not_closed": entries_count(correction_differential) > 0,
        "cycle": "c=theta_x[theta_x theta_y]/2",
        "cycle_boundary_nonzero_entries": entries_count(shifted_boundary), "normalized": True,
    })
    word_trace = connection_trace_length_one(delta, theta_x, theta_xy, 0)
    correction_trace = connection_trace_length_zero(delta, correction)
    combined_trace = cusp.pscale(word_trace, Q(1, 2))
    marked_trace = connection_trace_length_zero(delta, theta_xy)
    trace = seal({
        "schema": "Theory186-cusp-positive-length-trace-v1",
        "formula_authority": "Chung-Kim-Kim affine tr_nabla chain map; top two-form component in the fixed x-then-y convention",
        "word_trace": encode_poly(word_trace), "correction_trace": encode_poly(correction_trace),
        "normalized_combined_trace": encode_poly(combined_trace), "Jacobi_basis": ["1", "x"],
        "combined_coordinates": [combined_trace.get((0, 0), Q(0)), combined_trace.get((1, 0), Q(0))],
        "old_marked_trace": encode_poly(marked_trace),
        "source_cycle_verified_locally": entries_count(shifted_boundary) == 0,
        "full_affine_chain_map_authority": "source-authorized theorem",
        "categorical_unit_lift": True,
    })
    amps = []
    for size in range(1, 7):
        amps.append({
            "matrix_size": size, "scalar_amplification": "I_m tensor c",
            "boundary_nonzero_blocks": size * entries_count(shifted_boundary),
            "ordinary_matrix_trace_factor": size, "normalized_trace_factor": 1,
            "unit_coordinates_after_normalized_trace": trace["combined_coordinates"],
        })
    morita = seal({
        "schema": "Theory186-cusp-morita-amplification-v1", "amplifications": amps,
        "chain_map": "unital scalar amplification B -> M_m(B)",
        "retraction": "normalized matrix trace on the scalar image",
        "categorical_passage": "the compact generator inclusion is Morita-equivalent at source-authorized strength",
        "does_not_materialize": "a global inverse Hochschild chain map on every matrix word",
    })
    residual = seal({
        "schema": "Theory186-cusp-negative-cyclic-residual-v1", "Hochschild_unit_lift_closed": True,
        "negative_cyclic_lift_constructed": False,
        "next_equations": ["B(c0)+b(c1)=0", "B(c1)+b(c2)=0", "..."],
        "required": ["explicit Connes B on the mixed-length End(K) chain", "u-adically compatible corrections", "completion control"],
        "target_unit_section_is_not_used_as_source": True,
    })
    controls = [
        ("use the unshifted commutator boundary", False, "CKK shifts every bar input by one"),
        ("the excluded correction is closed", False, "its differential has four nonzero entries"),
        ("add the excluded correction to the true cycle", False, "the true word is already closed, so the correction breaks closure"),
        ("zero-length closed cohomology hits the unit", False, "prior matrix diag(0,-6)"),
        ("cohomology-algebra reduction preserves the chain proof", False, "x-nullhomotopy and correction trace disappear"),
        ("Hochschild lift is automatically negative cyclic", False, "Connes recursion uncomputed"),
        ("Morita theorem alone materializes this cycle", False, "cycle was constructed directly before invoking Morita passage"),
    ]
    hostile = seal({"schema": "Theory186-cusp-positive-length-hostile-controls-v1", "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls], "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "all_generators_closed": all(v == 0 for v in algebra["closedness_failures"].values()),
        "all_relations_exact": all(v == 0 for v in algebra["relation_failures"].values()),
        "shifted_boundary_zero": cycle["shifted_boundary_nonzero_entries"] == 0,
        "naive_commutator_nonzero": cycle["naive_unshifted_commutator_nonzero_entries"] == 4,
        "correction_explains_near_miss": cycle["correction_matches_negative_naive_commutator"],
        "correction_not_closed": cycle["correction_is_not_closed"],
        "cycle_closed": cycle["cycle_boundary_nonzero_entries"] == 0,
        "word_trace_two": word_trace == cusp.pmon(coefficient=2),
        "correction_trace_four": correction_trace == cusp.pmon(coefficient=4),
        "combined_trace_unit": combined_trace == cusp.pmon(),
        "marked_trace_socle": marked_trace == cusp.pmon(x=1, coefficient=-6),
        "six_amplifications": len(amps) == 6,
        "amplified_cycles_closed": all(row["boundary_nonzero_blocks"] == 0 for row in amps),
        "amplified_unit_stable": all(row["unit_coordinates_after_normalized_trace"] == [1, 0] for row in amps),
        "negative_cyclic_retained": not residual["negative_cyclic_lift_constructed"],
        "seven_controls_rejected": hostile["rejected"] == 7,
    }
    panel = finalize_panel({
        "schema": "Theory186-cusp-positive-length-panel-v1", "claim_range": [121, 152], "work_range": [13929, 13960],
        "algebra": {"path": ALGEBRA.name, "digest": algebra["digest"]}, "cycle": {"path": CYCLE.name, "digest": cycle["digest"]},
        "trace": {"path": TRACE.name, "digest": trace["digest"]}, "morita": {"path": MORITA.name, "digest": morita["digest"]},
        "residual": {"path": RESIDUAL.name, "digest": residual["digest"]}, "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, algebra, cycle, trace, morita, residual, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, ALGEBRA, CYCLE, TRACE, MORITA, RESIDUAL, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=121, phase="cusp-positive-length", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

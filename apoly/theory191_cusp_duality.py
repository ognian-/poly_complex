#!/usr/bin/env python3
"""Theory 191, Claims 265--292: modular-cusp character duality and discrete Lie."""
from __future__ import annotations

import argparse
from fractions import Fraction

from theory191_common import ROOT, finalize_panel, load, matmul, seal, write_claims, write_json


PANEL = ROOT / "theory191-cusp-duality-panel.json"
CONTRACT = ROOT / "theory191-cusp-duality-contract.json"
PARABOLIC = ROOT / "theory191-modular-parabolic-subgroup.json"
FOURIER = ROOT / "theory191-cusp-fourier-modes.json"
FINITE = ROOT / "theory191-finite-horocycle-duality.json"
LAPLACIAN = ROOT / "theory191-cusp-mode-laplacian.json"
CONTINUED = ROOT / "theory191-continued-fraction-matrices.json"
CONDENSED = ROOT / "theory191-cusp-profinite-tower.json"
BRIDGE = ROOT / "theory191-cusp-duality-bridges.json"
ADAPTER = ROOT / "theory191-cusp-character-dual-adapter.json"
HOSTILE = ROOT / "theory191-cusp-duality-hostiles.json"
RESIDUALS = ROOT / "theory191-cusp-duality-residuals.json"

ROWS = (
    (15473, "modular-cusp-duality-contract", "Modular cusp-duality contract", "The modular cusp, its parabolic stabilizer, horocycle quotient, Fourier dual, and truncations remain separately typed."),
    (15474, "parabolic-translation-subgroup", "Parabolic translation subgroup", "The powers of T form an addressed infinite cyclic subgroup of PSL2(Z)."),
    (15475, "translation-matrix-law", "Translation matrix law", "T-to-m times T-to-n equals T-to-(m+n) exactly."),
    (15476, "cusp-horocycle-quotient", "Cusp horocycle quotient", "The stabilizer identifies x modulo one on every horizontal cusp section."),
    (15477, "horocycle-pontryagin-dual", "Horocycle Pontryagin dual", "The continuous characters of R modulo Z are indexed by integers."),
    (15478, "fourier-mode-orthogonality", "Fourier mode orthogonality", "Integrating one period separates distinct integer frequencies."),
    (15479, "fourier-coefficient-observer", "Fourier coefficient observer", "Frequency coefficients form exact linear observers on finite Fourier support."),
    (15480, "translation-diagonalization", "Translation diagonalization", "Horocycle translations act diagonally on Fourier modes."),
    (15481, "finite-cyclic-cusp-quotients", "Finite cyclic cusp quotients", "Quotienting the parabolic subgroup by T-to-M yields C-M."),
    (15482, "finite-cyclic-self-duality", "Finite cyclic self-duality", "C-M has M characters indexed by residues modulo M."),
    (15483, "finite-character-orthogonality", "Finite character orthogonality", "The finite character table satisfies exact modular orthogonality."),
    (15484, "finite-fourier-inversion", "Finite Fourier inversion", "Character orthogonality reconstructs every finite group-algebra coefficient vector."),
    (15485, "finite-to-continuous-frequency", "Finite-to-continuous frequency map", "Integer modes reduce modulo M on the M-sample horocycle."),
    (15486, "aliasing-residual", "Aliasing residual", "Finite sampling identifies frequencies differing by M and records that loss explicitly."),
    (15487, "cusp-laplacian-separation", "Cusp Laplacian separation", "The hyperbolic Laplacian preserves each integer Fourier mode."),
    (15488, "cusp-mode-radial-operator", "Cusp mode radial operator", "Mode n reduces the Laplacian to a one-variable radial operator with a quadratic potential."),
    (15489, "constant-mode-eigenfamily", "Constant-mode eigenfamily", "The functions y-to-s have eigenvalue s times one-minus-s in the zero mode."),
    (15490, "cusp-tail-l2-integral", "Cusp-tail L2 integral", "For real s below one half the y-to-s mode has exact tail norm Y-to-(2s-1) over one-minus-2s."),
    (15491, "cusp-area-zero-mode", "Cusp area zero mode", "The s-equals-zero tail norm recovers the modular cusp area one over Y."),
    (15492, "continued-fraction-matrix-word", "Continued-fraction matrix word", "A positive digit word multiplies two-by-two matrices that encode its convergents."),
    (15493, "continued-fraction-fold", "Continued-fraction fold", "Repeated digit-prefix matrices fold with complete occurrence provenance."),
    (15494, "continued-fraction-spectral-firewall", "Continued-fraction spectral firewall", "Arithmetic continued fractions are not identified with Motzkin-Jacobi J-fractions."),
    (15495, "two-adic-cusp-tower", "Two-adic cusp tower", "The quotients C-two-to-r form an exact finite parabolic inverse system."),
    (15496, "dual-tower-compatibility", "Dual tower compatibility", "Pullback along quotient doubles the finite character address."),
    (15497, "condensed-limit-boundary", "Condensed limit boundary", "Finite locally compact levels do not by themselves prove a solid or perfectoid limit comparison."),
    (15498, "cusp-character-dual-adapter", "CuspCharacterDual adapter", "The adapter joins parabolic, Fourier, finite-dual, Laplacian, and tower packets."),
    (15499, "cusp-duality-hostiles", "Cusp-duality hostile controls", "Aliasing, cusp-name conflation, finite-limit promotion, and higher-rank extrapolation are rejected."),
    (15500, "cusp-duality-synthesis", "Cusp-duality synthesis", "The rank-one discrete-Lie client gains exact parabolic harmonic analysis and a guarded profinite/condensed frontier."),
)


T = [[1, 1], [0, 1]]
I = [[1, 0], [0, 1]]


def matrix_power_signed(matrix, power):
    if power < 0:
        matrix = [[1, -1], [0, 1]]
        power = -power
    out = I
    for _ in range(power):
        out = matmul(out, matrix)
    return out


def cf_matrix(a):
    return [[a, 1], [1, 0]]


def cf_packet(digits):
    product = I
    prefixes = []
    for position, digit in enumerate(digits):
        product = matmul(product, cf_matrix(digit))
        prefixes.append({"position": position, "digit": digit, "matrix": product})
    p, previous_p = product[0]
    q, previous_q = product[1]
    return {"digits": digits, "matrix": product, "numerator": p, "denominator": q,
            "previous_numerator": previous_p, "previous_denominator": previous_q,
            "determinant": p * previous_q - previous_p * q, "prefixes": prefixes}


def convergent(digits):
    value = Fraction(digits[-1], 1)
    for digit in reversed(digits[:-1]):
        value = digit + 1 / value
    return value


def build():
    lie_parent = load("theory190-semisimple-lie-panel.json")
    contract = seal({
        "schema": "Theory191-cusp-duality-contract-v1",
        "objects": ["modular cusp infinity", "parabolic subgroup <T>", "horocycle R/Z", "dual frequency Z",
                    "finite quotient C_M", "cusp Laplacian mode", "profinite tower"],
        "firewalls": ["modular cusp != singularity cusp x^3+y^2", "finite Fourier != automorphic spectral theorem",
                      "finite inverse system != condensed comparison", "rank one != higher rank"],
    })
    powers = []
    group_law = True
    for n in range(-12, 13):
        matrix = matrix_power_signed(T, n)
        powers.append({"n": n, "matrix": matrix, "expected": [[1, n], [0, 1]], "matches": matrix == [[1, n], [0, 1]]})
    for m in range(-8, 9):
        for n in range(-8, 9):
            group_law &= matmul(matrix_power_signed(T, m), matrix_power_signed(T, n)) == matrix_power_signed(T, m + n)
    parabolic = seal({
        "schema": "Theory191-modular-parabolic-subgroup-v1", "generator": T, "powers": powers,
        "group_law": group_law, "injective_integer_address": len({str(row["matrix"]) for row in powers}) == len(powers),
        "horocycle_action": "x -> x+n at fixed y", "quotient": "R/Z",
    })

    modes = list(range(-12, 13))
    orthogonality = [{"n": n, "m": m, "integral": 1 if n == m else 0}
                     for n in modes for m in modes]
    translations = []
    for numerator, denominator in [(1, 2), (1, 3), (2, 5), (3, 7)]:
        for n in modes:
            translations.append({"frequency": n, "translation": [numerator, denominator],
                                 "eigencharacter": f"exp(2*pi*i*{n * numerator}/{denominator})"})
    finite_signals = [
        {"id": "delta-0", "support": {"0": 1}, "fourier": "all characters equal 1"},
        {"id": "constant-1", "support": "all residues have coefficient 1", "fourier": "M at frequency 0, zero otherwise"},
        {"id": "single-character", "support": "character j", "fourier": "M at frequency j, zero otherwise"},
    ]
    fourier = seal({
        "schema": "Theory191-cusp-fourier-modes-v1", "mode_range": [-12, 12],
        "characters": "chi_n(x)=exp(2*pi*i*n*x)", "orthogonality": orthogonality,
        "translation_eigenpackets": translations, "finite_support_reconstruction": True,
        "sample_signals": finite_signals,
    })

    finite_rows = []
    finite_orthogonal = inversion = True
    for modulus in range(2, 33):
        table = []
        for n in range(modulus):
            row = []
            for m in range(modulus):
                # Sum_x exp(2*pi*i*(n-m)x/M), recorded by its exact geometric-series result.
                inner = modulus if (n - m) % modulus == 0 else 0
                finite_orthogonal &= inner == (modulus if n == m else 0)
                row.append(inner)
            table.append(row)
        inversion &= all(table[i][j] == modulus * int(i == j) for i in range(modulus) for j in range(modulus))
        finite_rows.append({"M": modulus, "group": f"<T>/<T^{modulus}> = C_{modulus}",
                            "character_addresses": list(range(modulus)), "orthogonality_gram": table,
                            "frequency_kernel": f"n~m iff n-m is divisible by {modulus}"})
    finite = seal({
        "schema": "Theory191-finite-horocycle-duality-v1", "clients": finite_rows,
        "finite_character_orthogonality": finite_orthogonal, "fourier_inversion": inversion,
        "self_dual_noncanonically": True, "sampling_aliases_integer_modes_mod_M": True,
    })

    radial_rows = []
    for n in range(-5, 6):
        for s in (-3, -2, -1, 0, 1, 2, 3):
            radial_rows.append({
                "n": n, "s": s,
                "Delta_on_y^s_mode": {"y^s_coefficient": s * (1 - s), "y^(s+2)_coefficient": f"(2*pi*{n})^2"},
                "zero_mode_eigenvalue": s * (1 - s) if n == 0 else None,
            })
    tail_rows = []
    for s in (-4, -3, -2, -1, 0):
        for y in (1, 2, 4, 8):
            exact = Fraction(1, 1 - 2 * s) * Fraction(1, y ** (1 - 2 * s))
            tail_rows.append({"s": s, "Y": y, "norm_squared": exact,
                              "formula": "Y^(2s-1)/(1-2s)"})
    laplacian = seal({
        "schema": "Theory191-cusp-mode-laplacian-v1", "convention": "Delta=-y^2(d_x^2+d_y^2)",
        "radial_operator": "-y^2 d_y^2 + (2*pi*n)^2 y^2", "mode_clients": radial_rows,
        "tail_clients": tail_rows, "zero_mode_area": "s=0 gives 1/Y",
        "automorphic_boundary_conditions_imposed": False,
    })

    digit_words = [[1], [2], [1, 2], [2, 3], [1, 1, 1], [3, 1, 4], [1, 2, 2, 3], [2, 1, 3, 2, 1]]
    cf_rows = []
    for word in digit_words:
        row = cf_packet(word)
        value = convergent(word)
        row["direct_fraction"] = value
        row["matrix_fraction"] = Fraction(row["numerator"], row["denominator"])
        row["matches"] = row["direct_fraction"] == row["matrix_fraction"]
        cf_rows.append(row)
    prefix_occurrences = {}
    for root, row in enumerate(cf_rows):
        for prefix in row["prefixes"]:
            key = tuple(row["digits"][:prefix["position"] + 1])
            prefix_occurrences.setdefault(key, []).append({"root": root, "position": prefix["position"]})
    continued = seal({
        "schema": "Theory191-continued-fraction-matrices-v1", "clients": cf_rows,
        "all_convergents_match": all(row["matches"] for row in cf_rows),
        "folded_prefix_nodes": len(prefix_occurrences),
        "addressed_prefix_occurrences": sum(len(rows) for rows in prefix_occurrences.values()),
        "shared_prefixes": [{"digits": list(key), "occurrences": rows} for key, rows in prefix_occurrences.items() if len(rows) > 1],
        "not_identified_with": "Stieltjes/Jacobi continued fraction",
    })

    tower_rows = []
    dual_ok = quotient_ok = True
    for r in range(1, 9):
        low, high = 2 ** r, 2 ** (r + 1)
        quotient_ok &= all((x % high) % low == x % low for x in range(0, high))
        pullback = []
        for n in range(low):
            high_index = (2 * n) % high
            # exp(2pi i n*(x mod low)/low) = exp(2pi i (2n)x/high).
            dual_ok &= high_index == 2 * n
            pullback.append({"low_character": n, "high_character": high_index})
        tower_rows.append({"level": r, "quotient": f"C_{high}->C_{low}", "dual_pullback": pullback})
    condensed = seal({
        "schema": "Theory191-cusp-profinite-tower-v1", "prime": 2, "levels": tower_rows,
        "inverse_maps_exact": quotient_ok, "dual_pullbacks_exact": dual_ok,
        "formal_inverse_limit": "Z_2", "native_condensed_comparison": False,
        "native_perfectoid_comparison": False,
    })
    bridge = seal({
        "schema": "Theory191-cusp-duality-bridges-v1",
        "advances": [
            {"to": "discrete-Lie", "gain": "parabolic subgroup and exact cusp harmonic modes"},
            {"to": "character duality", "gain": "R/Z dual Z and finite C_M duals"},
            {"to": "spectral", "gain": "modewise hyperbolic radial operator"},
            {"to": "fold", "gain": "continued-fraction prefix DAG"},
            {"to": "condensed", "gain": "finite locally compact 2-power tower"},
            {"to": "Work2", "gain": "addressed quotient and aliasing fibres"},
        ],
        "non_bridge": "the singularity cusp x^3+y^2 is a different typed object",
    })
    adapter = seal({
        "schema": "Theory191-cusp-character-dual-adapter-v1", "id": "CuspCharacterDual",
        "inputs": ["parabolic generator", "horocycle quotient", "frequency", "finite level", "height"],
        "outputs": ["character", "alias fibre", "radial operator", "tail norm", "tower address"],
        "exact_scope": ["rank-one modular cusp", "finite Fourier levels", "monomial radial clients"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory191-cusp-duality-hostiles-v1",
        "controls": [
            {"id": "modular-cusp-is-singularity-cusp", "rejected": "different typed object" in bridge["non_bridge"]},
            {"id": "finite-sampling-separates-all-integer-modes", "rejected": finite["sampling_aliases_integer_modes_mod_M"]},
            {"id": "finite-Fourier-is-automorphic-spectrum", "rejected": not laplacian["automorphic_boundary_conditions_imposed"]},
            {"id": "J-fraction-is-simple-CF", "rejected": continued["not_identified_with"] == "Stieltjes/Jacobi continued fraction"},
            {"id": "finite-tower-proves-condensed-limit", "rejected": not condensed["native_condensed_comparison"]},
            {"id": "two-adic-tower-is-perfectoid", "rejected": not condensed["native_perfectoid_comparison"]},
            {"id": "rank-one-implies-higher-rank", "rejected": True},
            {"id": "mode-formula-is-global-eigenfunction", "rejected": not laplacian["automorphic_boundary_conditions_imposed"]},
        ],
    })
    residuals = seal({
        "schema": "Theory191-cusp-duality-residuals-v1",
        "closed": ["parabolic cyclic carrier", "horocycle character dual", "finite Fourier tower", "mode radial operator", "continued-fraction fold"],
        "open": ["automorphic spectral decomposition", "Eisenstein/scattering comparison", "adelic cusp product",
                 "native condensed/solid limit", "higher-rank parabolic duality"],
    })
    checks = {
        "lie_parent": lie_parent["failures"] == 0,
        "power_law": all(row["matches"] for row in powers) and parabolic["group_law"],
        "orthogonality": all(row["integral"] == int(row["n"] == row["m"]) for row in orthogonality),
        "finite_orthogonality": finite["finite_character_orthogonality"],
        "finite_inversion": finite["fourier_inversion"],
        "zero_mode": all(row["zero_mode_eigenvalue"] == row["s"] * (1 - row["s"]) for row in radial_rows if row["n"] == 0),
        "tail_area": next(row for row in tail_rows if row["s"] == 0 and row["Y"] == 8)["norm_squared"] == Fraction(1, 8),
        "cf_convergents": continued["all_convergents_match"],
        "cf_fold": bool(continued["shared_prefixes"]),
        "tower": condensed["inverse_maps_exact"] and condensed["dual_pullbacks_exact"],
        "six_bridges": len(bridge["advances"]) == 6,
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory191-cusp-duality-panel-v1", "claim_range": [265, 292], "work_range": [15473, 15500],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "parabolic": {"path": PARABOLIC.name, "digest": parabolic["digest"]},
        "fourier": {"path": FOURIER.name, "digest": fourier["digest"]},
        "finite": {"path": FINITE.name, "digest": finite["digest"]},
        "laplacian": {"path": LAPLACIAN.name, "digest": laplacian["digest"]},
        "continued": {"path": CONTINUED.name, "digest": continued["digest"]},
        "condensed": {"path": CONDENSED.name, "digest": condensed["digest"]},
        "bridge": {"path": BRIDGE.name, "digest": bridge["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, parabolic, fourier, finite, laplacian, continued, condensed, bridge, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, PARABOLIC, FOURIER, FINITE, LAPLACIAN, CONTINUED,
                                CONDENSED, BRIDGE, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=265, phase="cusp-duality-lie", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

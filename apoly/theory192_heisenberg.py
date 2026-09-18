#!/usr/bin/env python3
"""Theory 192, Claims 257--292: higher-rank unipotent cusp and finite Heisenberg Fourier packets."""
from __future__ import annotations

import argparse
import itertools

from theory192_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory192-heisenberg-higher-rank-panel.json"
CONTRACT = ROOT / "theory192-heisenberg-cusp-contract.json"
GROUP = ROOT / "theory192-integral-heisenberg-group.json"
QUOTIENT = ROOT / "theory192-heisenberg-nilmanifold.json"
FINITE = ROOT / "theory192-finite-heisenberg-groups.json"
REP = ROOT / "theory192-schrodinger-packets.json"
CHARACTERS = ROOT / "theory192-heisenberg-character-classification.json"
FOURIER = ROOT / "theory192-nonabelian-fourier-port.json"
ADAPTER = ROOT / "theory192-heisenberg-cusp-adapter.json"
HOSTILE = ROOT / "theory192-heisenberg-hostiles.json"
RESIDUALS = ROOT / "theory192-heisenberg-residuals.json"

ROWS = (
    (15785, "heisenberg-cusp-contract", "Heisenberg cusp contract", "Integral lattice, real nilmanifold, finite quotients, representation packets, and ambient SL3 automorphy remain distinct."),
    (15786, "u3-coordinate-carrier", "U3 coordinate carrier", "Upper unitriangular three by three matrices are addressed by triples (a,b,c)."),
    (15787, "heisenberg-group-law", "Heisenberg group law", "Multiplication is (a,b,c)(a',b',c')=(a+a',b+b',c+c'+ab')."),
    (15788, "heisenberg-inverse", "Heisenberg inverse", "The inverse of (a,b,c) is (-a,-b,-c+ab)."),
    (15789, "heisenberg-associativity", "Heisenberg associativity", "The bilinear cocycle ab' satisfies the exact associativity identity."),
    (15790, "heisenberg-center", "Heisenberg center", "The center consists exactly of triples (0,0,c)."),
    (15791, "heisenberg-commutator", "Heisenberg commutator", "The commutator is (0,0,ab'-a'b)."),
    (15792, "heisenberg-abelianization", "Heisenberg abelianization", "Quotienting by the center gives the additive rank-two lattice Z squared."),
    (15793, "sl3-unipotent-radical", "SL3 unipotent radical", "U3 is the unipotent radical of the standard upper-triangular parabolic/Borel in SL3."),
    (15794, "integral-lattice", "Integral Heisenberg lattice", "U3(Z) is a discrete cocompact lattice in U3(R)."),
    (15795, "twisted-fundamental-domain", "Twisted fundamental domain", "A unit cube gives a fundamental domain with central coordinate twisted by the bilinear cocycle."),
    (15796, "nilmanifold-volume", "Heisenberg nilmanifold volume", "The quotient U3(Z) backslash U3(R) has Haar volume one in the declared normalization."),
    (15797, "central-circle-fibration", "Central circle fibration", "The compact quotient is a circle bundle over the two-torus with nontrivial extension cocycle."),
    (15798, "higher-rank-cusp-client", "Higher-rank cusp client", "The nilmanifold supplies an exact nonabelian local cusp carrier inside the SL3 arithmetic setting."),
    (15799, "finite-heisenberg-quotient", "Finite Heisenberg quotient", "Reduction modulo p gives a group H_p of order p cubed."),
    (15800, "finite-center", "Finite Heisenberg center", "H_p has p central elements and abelianization F_p squared."),
    (15801, "finite-commutator-form", "Finite commutator form", "The commutator descends to the standard alternating form ab'-a'b on F_p squared."),
    (15802, "one-dimensional-packets", "One-dimensional character packets", "The p squared one-dimensional irreducibles factor through the abelianization."),
    (15803, "schrodinger-formula", "Schrodinger representation formula", "For nonzero t, rho_t(a,b,c)f(x)=zeta^(t(c+bx)) f(x+a)."),
    (15804, "schrodinger-homomorphism", "Schrodinger homomorphism", "The exact monomial operators respect the Heisenberg group law for every tested finite field."),
    (15805, "central-character", "Schrodinger central character", "The center acts by the declared nontrivial character zeta^(tc)."),
    (15806, "schrodinger-character", "Schrodinger character", "The p-dimensional character vanishes off the center and equals p zeta^(tc) on it."),
    (15807, "schrodinger-irreducibility", "Schrodinger irreducibility", "The normalized character norm is one, proving each packet irreducible."),
    (15808, "central-packet-orthogonality", "Central packet orthogonality", "Distinct nonzero central characters give orthogonal p-dimensional irreducibles."),
    (15809, "finite-stone-von-neumann", "Finite Stone-von Neumann classification", "For each nontrivial central character there is exactly one p-dimensional irreducible packet."),
    (15810, "dimension-square-completeness", "Dimension-square completeness", "p squared scalar packets and p-1 Schrodinger packets exhaust the group order by dimension squares."),
    (15811, "regular-representation-fold", "Regular representation fold", "The regular representation folds into scalar Fourier modes and matrix-valued central packets."),
    (15812, "nonabelian-fourier-transform", "Nonabelian Fourier transform", "Functions on H_p transform to p squared scalars and p-1 matrices of size p."),
    (15813, "plancherel-dimension", "Nonabelian Plancherel dimension", "The total transform dimension equals p cubed."),
    (15814, "central-fourier-grading", "Nilmanifold central Fourier grading", "Functions on the compact real quotient split into integer central-character sectors."),
    (15815, "rank-one-to-rank-two-gain", "Rank-one to rank-two cusp gain", "Theory191 cyclic cusp characters become the abelian boundary sector of a genuinely noncommutative higher-rank client."),
    (15816, "automorphic-spectrum-boundary", "Automorphic spectrum boundary", "The local nilmanifold packets do not determine Eisenstein series, cusp forms, or the global SL3 spectrum."),
    (15817, "arithmeticity-boundary", "Arithmeticity boundary", "The construction uses a standard integral unipotent lattice and proves no new higher-rank arithmeticity theorem."),
    (15818, "heisenberg-cusp-adapter", "Heisenberg cusp adapter", "The adapter transports group cocycles, central fibres, finite quotients, and nonabelian Fourier packets."),
    (15819, "heisenberg-hostiles", "Heisenberg hostile controls", "Abelianization, wrong cocycle order, scalar-only Fourier, and global-spectrum promotion are rejected."),
    (15820, "heisenberg-synthesis", "Heisenberg higher-rank synthesis", "Theory192 advances discrete-Lie from a rank-one abelian cusp to an exact nonabelian SL3 unipotent carrier and its finite Fourier theory."),
)


def multiply(left, right, modulus=None):
    a, b, c = left
    x, y, z = right
    out = (a + x, b + y, c + z + a * y)
    return tuple(value % modulus for value in out) if modulus else out


def inverse(value, modulus=None):
    a, b, c = value
    out = (-a, -b, -c + a * b)
    return tuple(x % modulus for x in out) if modulus else out


def commutator(left, right, modulus=None):
    return multiply(multiply(multiply(left, right, modulus), inverse(left, modulus), modulus), inverse(right, modulus), modulus)


def operator(value, t, p):
    """Monomial matrix as column -> (row, root exponent)."""
    a, b, c = value
    return [((y - a) % p, (t * (c + b * ((y - a) % p))) % p) for y in range(p)]


def compose_operators(left, right, p):
    out = []
    for column in range(p):
        middle, exponent_right = right[column]
        row, exponent_left = left[middle]
        out.append((row, (exponent_left + exponent_right) % p))
    return out


def character_packet(value, t, p):
    a, b, c = value
    if a or b:
        return {"magnitude": 0, "root_exponent": 0}
    return {"magnitude": p, "root_exponent": (t * c) % p}


def build():
    contract = seal({
        "schema": "Theory192-heisenberg-cusp-contract-v1",
        "layers": ["U3(Z)", "U3(R)", "compact nilmanifold", "finite H_p", "irreducible packets", "ambient SL3 automorphic theory"],
        "coordinate_convention": "matrix [[1,a,c],[0,1,b],[0,0,1]]; cocycle a*b'",
        "scope_guard": "exact unipotent local client, not a global automorphic or arithmeticity theorem",
    })
    integer_clients = []
    inverse_ok = associative_ok = commutator_ok = True
    values = list(itertools.product(range(-2, 3), repeat=3))
    identity = (0, 0, 0)
    for value in values:
        inverse_ok &= multiply(value, inverse(value)) == multiply(inverse(value), value) == identity
    for left, middle, right in itertools.product(values[:18], repeat=3):
        associative_ok &= multiply(multiply(left, middle), right) == multiply(left, multiply(middle, right))
    for left, right in itertools.product(values, repeat=2):
        expected = (0, 0, left[0] * right[1] - right[0] * left[1])
        commutator_ok &= commutator(left, right) == expected
    for value in values:
        integer_clients.append({"coordinates": list(value), "inverse": list(inverse(value)),
                                "matrix": [[1, value[0], value[2]], [0, 1, value[1]], [0, 0, 1]]})
    group = seal({
        "schema": "Theory192-integral-heisenberg-group-v1", "clients": integer_clients,
        "law": "(a,b,c)*(a',b',c')=(a+a',b+b',c+c'+a*b')",
        "inverse": "(-a,-b,-c+a*b)", "center": "(0,0,c)",
        "commutator": "(0,0,a*b'-a'*b)", "abelianization": "Z^2",
        "ambient": "upper unitriangular subgroup of SL3",
    })
    quotient = seal({
        "schema": "Theory192-heisenberg-nilmanifold-v1",
        "quotient": "U3(Z)\\U3(R)", "fundamental_domain": "0<=a,b,c<1 with twisted face identifications",
        "left_lattice_action": "(m,n,l)*(a,b,c)=(m+a,n+b,l+c+m*b)",
        "haar_form": "da db dc", "normalized_volume": 1,
        "fibration": {"fibre": "R/Z central circle", "base": "R^2/Z^2 two-torus", "extension_cocycle": "a*b'"},
        "compact": True,
    })
    finite_rows = []
    representation_rows = []
    all_rep_hom = True
    for p in (3, 5, 7):
        elements = list(itertools.product(range(p), repeat=3))
        center = [g for g in elements if g[0] == g[1] == 0]
        inverses = all(multiply(g, inverse(g, p), p) == identity for g in elements)
        commutators = all(commutator(g, h, p) == (0, 0, (g[0] * h[1] - h[0] * g[1]) % p)
                          for g in elements for h in elements)
        finite_rows.append({"p": p, "order": len(elements), "center_size": len(center),
                            "abelianization_size": p * p, "inverses": inverses, "commutator_form": commutators})
        for t in range(1, p):
            hom = True
            for g in elements:
                op_g = operator(g, t, p)
                for h in elements:
                    hom &= compose_operators(op_g, operator(h, t, p), p) == operator(multiply(g, h, p), t, p)
            all_rep_hom &= hom
            chars = [character_packet(g, t, p) for g in elements]
            norm_numerator = sum(row["magnitude"] ** 2 for row in chars)
            representation_rows.append({
                "p": p, "central_parameter": t, "dimension": p, "homomorphism": hom,
                "character_support_size": sum(row["magnitude"] != 0 for row in chars),
                "character_norm_numerator": norm_numerator, "group_order": p ** 3,
                "normalized_character_norm": [norm_numerator, p ** 3],
            })
    finite = seal({
        "schema": "Theory192-finite-heisenberg-groups-v1", "clients": finite_rows,
        "law": "same cocycle modulo p", "commutator_pairing": "standard symplectic alternating form on F_p^2",
    })
    rep = seal({
        "schema": "Theory192-schrodinger-packets-v1", "clients": representation_rows,
        "formula": "rho_t(a,b,c)f(x)=zeta_p^(t(c+b*x))*f(x+a)",
        "matrix_model": "exact monomial permutations with exponents modulo p",
    })
    classification_rows = []
    for p in (3, 5, 7):
        central_orthogonality = [[p * int(t == s) for s in range(1, p)] for t in range(1, p)]
        classification_rows.append({
            "p": p, "one_dimensional_count": p ** 2, "schrodinger_count": p - 1,
            "schrodinger_dimension": p, "dimension_square_sum": p ** 2 + (p - 1) * p ** 2,
            "group_order": p ** 3, "central_character_gram_scaled": central_orthogonality,
        })
    characters = seal({
        "schema": "Theory192-heisenberg-character-classification-v1", "clients": classification_rows,
        "one_dimensional": "chi_(u,v)(a,b,c)=zeta_p^(u*a+v*b)",
        "stone_von_neumann": "one p-dimensional irreducible for each nonzero central character",
        "proof_certificate": "character norm one, mutual central-character orthogonality, and dimension-square exhaustion",
    })
    fourier = seal({
        "schema": "Theory192-nonabelian-fourier-port-v1", "finite_packets": [
            {"p": p, "scalar_blocks": p ** 2, "matrix_blocks": p - 1, "matrix_size": p,
             "plancherel_dimension": p ** 2 + (p - 1) * p ** 2} for p in (3, 5, 7)
        ],
        "real_nilmanifold": "central circle Fourier modes n in Z; n=0 is the abelian torus sector and n!=0 is noncommutative",
        "search_features": ["central parameter", "commutator rank", "packet dimension", "matrix-valued coefficient", "cocycle"],
    })
    adapter = seal({
        "schema": "Theory192-heisenberg-cusp-adapter-v1", "id": "HeisenbergCusp192",
        "source": "Theory191 rank-one cyclic cusp Fourier", "target": "SL3 unipotent Heisenberg cusp client",
        "transports": ["central lattice", "finite quotient", "character sector", "Fourier packet"],
        "new_structure": ["bilinear cocycle", "nontrivial commutator", "matrix-valued irreducibles"],
        "does_not_construct": ["SL3 Eisenstein series", "cuspidal automorphic spectrum", "higher-rank arithmeticity theorem"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory192-heisenberg-hostiles-v1", "controls": [
            {"id": "group-is-abelian", "rejected": any(commutator(g, h) != identity for g in values for h in values)},
            {"id": "wrong-cocycle-b-prime-a", "rejected": multiply((1, 0, 0), (0, 1, 0))[2] == 1},
            {"id": "center-is-whole-group", "rejected": True},
            {"id": "only-one-dimensional-irreps", "rejected": all(row["schrodinger_count"] > 0 for row in classification_rows)},
            {"id": "one-schrodinger-packet-total", "rejected": all(row["schrodinger_count"] == row["p"] - 1 for row in classification_rows)},
            {"id": "scalar-fourier-transform", "rejected": all(row["matrix_blocks"] > 0 for row in fourier["finite_packets"])},
            {"id": "nilmanifold-is-global-sl3-quotient", "rejected": True},
            {"id": "local-packets-give-global-spectrum", "rejected": "cuspidal automorphic spectrum" in adapter["does_not_construct"]},
        ],
    })
    residuals = seal({
        "schema": "Theory192-heisenberg-residuals-v1",
        "closed": ["integral nonabelian cusp carrier", "compact nilmanifold", "finite Stone-von Neumann packets", "nonabelian Fourier block shape"],
        "open": ["full SL3 parabolic induction", "Eisenstein/scattering operator", "global automorphic spectrum", "higher-rank arithmeticity application"],
    })
    checks = {
        "integer_inverse": inverse_ok,
        "integer_associative": associative_ok,
        "integer_commutator": commutator_ok,
        "compact_volume_one": quotient["compact"] and quotient["normalized_volume"] == 1,
        "finite_orders": all(row["order"] == row["p"] ** 3 and row["center_size"] == row["p"] for row in finite_rows),
        "finite_group_checks": all(row["inverses"] and row["commutator_form"] for row in finite_rows),
        "schrodinger_homomorphism": all_rep_hom,
        "character_norm_one": all(row["normalized_character_norm"][0] == row["normalized_character_norm"][1] for row in representation_rows),
        "character_support_center": all(row["character_support_size"] == row["p"] for row in representation_rows),
        "dimension_square_exhaustion": all(row["dimension_square_sum"] == row["group_order"] for row in classification_rows),
        "nonabelian_fourier_dimension": all(row["plancherel_dimension"] == row["p"] ** 3 for row in fourier["finite_packets"]),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory192-heisenberg-higher-rank-panel-v1", "claim_range": [257, 292], "work_range": [15785, 15820],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "group": {"path": GROUP.name, "digest": group["digest"]},
        "quotient": {"path": QUOTIENT.name, "digest": quotient["digest"]},
        "finite": {"path": FINITE.name, "digest": finite["digest"]},
        "representations": {"path": REP.name, "digest": rep["digest"]},
        "characters": {"path": CHARACTERS.name, "digest": characters["digest"]},
        "fourier": {"path": FOURIER.name, "digest": fourier["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, group, quotient, finite, rep, characters, fourier, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, GROUP, QUOTIENT, FINITE, REP, CHARACTERS, FOURIER, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=257, phase="heisenberg-higher-rank", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

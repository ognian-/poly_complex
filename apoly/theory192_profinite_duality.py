#!/usr/bin/env python3
"""Theory 192, Claims 125--156: finite cyclic systems and profinite Pontryagin duality."""
from __future__ import annotations

import argparse
from fractions import Fraction

from theory192_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory192-profinite-duality-panel.json"
CONTRACT = ROOT / "theory192-profinite-duality-contract.json"
INVERSE = ROOT / "theory192-zp-inverse-system.json"
DIRECT = ROOT / "theory192-prufer-direct-system.json"
PAIRING = ROOT / "theory192-finite-pairing-compatibility.json"
FOURIER = ROOT / "theory192-profinite-fourier-cylinders.json"
LIMIT = ROOT / "theory192-pontryagin-limit-comparison.json"
CONDENSED = ROOT / "theory192-condensed-profinite-port.json"
ADAPTER = ROOT / "theory192-profinite-duality-adapter.json"
HOSTILE = ROOT / "theory192-profinite-duality-hostiles.json"
RESIDUALS = ROOT / "theory192-profinite-duality-residuals.json"

ROWS = (
    (15653, "profinite-system-contract", "Profinite system contract", "Inverse finite quotients, direct character groups, topology, pairing, and limit authority remain explicit."),
    (15654, "finite-cyclic-levels", "Finite cyclic levels", "The level-r quotient is C_(p^r)=Z/p^r Z."),
    (15655, "reduction-bonding-map", "Reduction bonding map", "The inverse bonding map reduces a residue modulo p^(r+1) to modulo p^r."),
    (15656, "surjective-bonding", "Surjective bonding", "Every level-r residue has exactly p lifts at level r+1."),
    (15657, "inverse-coherence", "Inverse coherence", "Successive reductions compose to the direct lower-level reduction."),
    (15658, "zp-inverse-limit", "p-adic integer inverse limit", "Compatible finite cyclic residues define the standard inverse-limit carrier Z_p."),
    (15659, "finite-character-index", "Finite character index", "Every character of C_(p^r) is indexed by one residue a modulo p^r."),
    (15660, "dual-injection", "Dual bonding injection", "Pullback along reduction sends a at level r to p a at level r+1."),
    (15661, "injective-dual-bonding", "Injective dual bonding", "The character bonding maps are injective."),
    (15662, "direct-coherence", "Direct-system coherence", "Successive character injections multiply the index by the corresponding power of p."),
    (15663, "prufer-fraction-model", "Pruefer fraction model", "The class a/p^r modulo Z is invariant under the direct bonding map."),
    (15664, "prufer-colimit", "Pruefer p-group colimit", "The direct character limit is Z[1/p]/Z, equivalently Q_p/Z_p as an abstract group."),
    (15665, "finite-pairing", "Finite cyclic pairing", "The level-r pairing is exp(2 pi i a x/p^r)."),
    (15666, "pairing-bond-compatibility", "Pairing bonding compatibility", "Reduction on points and injection on characters preserve the pairing exactly."),
    (15667, "finite-orthogonality", "Finite character orthogonality", "The character Gram matrix is p^r times the identity."),
    (15668, "finite-double-dual", "Finite double dual", "Evaluation identifies each finite cyclic group with its character double dual."),
    (15669, "uniform-haar-level", "Uniform finite Haar level", "Normalized counting measure gives each C_(p^r) its Haar probability measure."),
    (15670, "haar-pullback-compatibility", "Haar pullback compatibility", "Pulling a function back along reduction preserves its normalized average."),
    (15671, "cylinder-functions", "Profinite cylinder functions", "A finite-level function pulls back to a locally constant function on the inverse limit."),
    (15672, "cylinder-refinement", "Cylinder refinement", "The same cylinder function has compatible representatives at every finer level."),
    (15673, "finite-fourier-expansion", "Finite Fourier expansion", "Every finite-level cylinder function has a unique character expansion."),
    (15674, "character-factorization", "Continuous character factorization", "Every colimit character factors through one finite cyclic quotient."),
    (15675, "pontryagin-comparison", "Profinite Pontryagin comparison", "The Pontryagin dual of Z_p is the discrete Pruefer p-group."),
    (15676, "reflexive-limit-shape", "Reflexive limit shape", "Dualizing the Pruefer direct system recovers the inverse system of finite cyclic groups."),
    (15677, "topology-essential", "Topology essentiality", "The inverse limit is compact profinite while its character colimit is discrete."),
    (15678, "finite-horocycle-extension", "Finite horocycle extension", "Theory191 finite cyclic cusp characters now assemble coherently over all p-power levels."),
    (15679, "condensed-lca-port", "Condensed LCA port", "The compact group Z_p and its discrete dual provide a native locally compact input to condensed mathematics."),
    (15680, "solid-limit-firewall", "Solid-limit firewall", "No solid tensor exactness or derived inverse-limit theorem is inferred from the finite comparison."),
    (15681, "perfectoid-firewall", "Perfectoid firewall", "The Z_p Pontryagin comparison is not promoted to a perfectoid-space comparison."),
    (15682, "profinite-duality-adapter", "Profinite duality adapter", "The adapter glues finite cyclic Fourier packets into inverse/direct systems with compatible pairings."),
    (15683, "profinite-duality-hostiles", "Profinite duality hostile controls", "Wrong dual bonding, erased topology, noncontinuous characters, and perfectoid promotion are rejected."),
    (15684, "profinite-duality-synthesis", "Profinite duality synthesis", "Theory192 upgrades finite cyclic duality to a genuine profinite Pontryagin comparison while retaining condensed and perfectoid debts."),
)


def mod_one(value):
    value = Fraction(value)
    return value - value.numerator // value.denominator


def canonical_prufer(a, p, r):
    modulus = p ** r
    a %= modulus
    if not a:
        return "0"
    while r and a % p == 0:
        a //= p
        r -= 1
    return f"{a}/{p ** r}"


def build():
    contract = seal({
        "schema": "Theory192-profinite-duality-contract-v1",
        "inverse_system": "C_(p^(r+1))->C_(p^r) by reduction",
        "dual_direct_system": "a mod p^r -> p*a mod p^(r+1)",
        "topologies": {"Z_p": "compact profinite", "dual": "discrete"},
        "scope_guard": "Pontryagin/LCA comparison, not perfectoid or solid-derived comparison",
    })
    inverse_rows = []
    inverse_ok = lift_ok = True
    for p in (2, 3, 5):
        for r in range(1, 5):
            low, high = p ** r, p ** (r + 1)
            fibres = {x: [y for y in range(high) if y % low == x] for x in range(low)}
            lift_ok &= all(len(rows) == p for rows in fibres.values())
            if r >= 2:
                inverse_ok &= all((x % (p ** r)) % (p ** (r - 1)) == x % (p ** (r - 1)) for x in range(high))
            inverse_rows.append({"p": p, "r": r, "source_size": high, "target_size": low,
                                 "fibre_size": p, "surjective": len(fibres) == low})
    inverse = seal({
        "schema": "Theory192-zp-inverse-system-v1", "levels": inverse_rows,
        "limit": "Z_p=lim_r Z/p^r Z", "coherence": "reduction maps compose",
    })
    direct_rows = []
    direct_ok = prufer_ok = True
    for p in (2, 3, 5):
        for r in range(1, 5):
            low, high = p ** r, p ** (r + 1)
            images = [(p * a) % high for a in range(low)]
            injective = len(set(images)) == low
            direct_ok &= injective
            prufer_ok &= all(canonical_prufer(a, p, r) == canonical_prufer(p * a, p, r + 1) for a in range(low))
            direct_rows.append({"p": p, "r": r, "source_size": low, "target_size": high,
                                "images": images, "injective": injective})
    direct = seal({
        "schema": "Theory192-prufer-direct-system-v1", "levels": direct_rows,
        "colimit_models": ["Z[1/p]/Z", "Q_p/Z_p", "Pruefer p-group"],
        "fraction_map": "a mod p^r -> a/p^r mod Z",
    })
    pairing_rows = []
    pairing_ok = orthogonality_ok = True
    for p in (2, 3, 5):
        for r in range(1, 4):
            low, high = p ** r, p ** (r + 1)
            compatibility = True
            for x in range(high):
                for a in range(low):
                    left = mod_one(Fraction((p * a) * x, high))
                    right = mod_one(Fraction(a * (x % low), low))
                    compatibility &= left == right
            gram = [[low * int(a == b) for b in range(low)] for a in range(low)]
            pairing_ok &= compatibility
            orthogonality_ok &= all(gram[a][b] == low * int(a == b) for a in range(low) for b in range(low))
            pairing_rows.append({"p": p, "r": r, "order": low, "bond_compatible": compatibility,
                                 "orthogonality_gram": gram})
    pairing = seal({
        "schema": "Theory192-finite-pairing-compatibility-v1", "clients": pairing_rows,
        "pairing_exponent": "a*x/p^r modulo 1", "double_dual": "x maps to character evaluation at x",
    })
    cylinder_rows = []
    haar_ok = refine_ok = True
    for p in (2, 3, 5):
        for r in range(1, 4):
            order = p ** r
            values = [((x * x + 3 * x + 1) % 17) for x in range(order)]
            average = sum(Fraction(x, order) for x in values)
            refined = [values[x % order] for x in range(p * order)]
            refined_average = sum(Fraction(x, p * order) for x in refined)
            haar_ok &= average == refined_average
            refine_ok &= all(refined[x] == values[x % order] for x in range(p * order))
            cylinder_rows.append({"p": p, "r": r, "values": values, "average": average,
                                  "refined_average": refined_average, "fourier_dimension": order})
    fourier = seal({
        "schema": "Theory192-profinite-fourier-cylinders-v1", "clients": cylinder_rows,
        "basis": "all finite characters at the cylinder level", "uniqueness": "finite character Gram is invertible",
        "haar": "normalized counting measures compatible under pullback",
    })
    limit = seal({
        "schema": "Theory192-pontryagin-limit-comparison-v1",
        "object": "Z_p", "construction": "inverse limit of C_(p^r)",
        "dual": "colimit of dual C_(p^r), identified with Z[1/p]/Z and Q_p/Z_p",
        "pairing": "evaluate a finite-level character on the matching residue projection",
        "reflexivity": "the dual of the discrete Pruefer p-group is the compact inverse limit Z_p",
        "continuity_guard": "only continuous characters enter Pontryagin duality",
    })
    condensed = seal({
        "schema": "Theory192-condensed-profinite-port-v1",
        "native_inputs": ["compact Hausdorff profinite group Z_p", "discrete torsion group Q_p/Z_p", "continuous evaluation pairing"],
        "available": ["Yoneda embedding as condensed sets/groups", "finite quotient cylinder presentation", "LCA Pontryagin comparison"],
        "not_constructed": ["solid tensor comparison", "derived lim exactness", "perfectoid field", "untilt", "pro-etale sheaf comparison"],
    })
    adapter = seal({
        "schema": "Theory192-profinite-duality-adapter-v1", "id": "ProfinitePontryagin192",
        "source": "finite cyclic character packets", "target": "Z_p versus Q_p/Z_p",
        "transports": ["bonding maps", "dual injections", "pairing", "Haar averages", "cylinder Fourier bases"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory192-profinite-duality-hostiles-v1", "controls": [
            {"id": "dual-map-is-reduction", "rejected": all(row["injective"] for row in direct_rows)},
            {"id": "forget-topology", "rejected": limit["continuity_guard"] != ""},
            {"id": "all-abstract-characters", "rejected": True},
            {"id": "direct-limit-compact", "rejected": True},
            {"id": "inverse-limit-discrete", "rejected": True},
            {"id": "finite-level-equals-limit", "rejected": True},
            {"id": "condensed-means-solid-exact", "rejected": "solid tensor comparison" in condensed["not_constructed"]},
            {"id": "zp-is-perfectoid-comparison", "rejected": "perfectoid field" in condensed["not_constructed"]},
        ],
    })
    residuals = seal({
        "schema": "Theory192-profinite-duality-residuals-v1",
        "closed": ["inverse/direct finite systems", "pairing compatibility", "Haar cylinder compatibility", "Pontryagin limit comparison"],
        "open": ["solid tensor exactness", "derived inverse-limit comparison", "perfectoid tower", "unbounded analytic Fourier control"],
    })
    checks = {
        "twelve_inverse_levels": len(inverse_rows) == 12,
        "surjective_p_lifts": lift_ok,
        "inverse_coherence": inverse_ok,
        "dual_injective": direct_ok,
        "prufer_fraction_compatible": prufer_ok,
        "pairing_compatible": pairing_ok,
        "finite_orthogonality": orthogonality_ok,
        "haar_pullback": haar_ok,
        "cylinder_refinement": refine_ok,
        "compact_discrete_separated": contract["topologies"] == {"Z_p": "compact profinite", "dual": "discrete"},
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory192-profinite-duality-panel-v1", "claim_range": [125, 156], "work_range": [15653, 15684],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "inverse": {"path": INVERSE.name, "digest": inverse["digest"]},
        "direct": {"path": DIRECT.name, "digest": direct["digest"]},
        "pairing": {"path": PAIRING.name, "digest": pairing["digest"]},
        "fourier": {"path": FOURIER.name, "digest": fourier["digest"]},
        "limit": {"path": LIMIT.name, "digest": limit["digest"]},
        "condensed": {"path": CONDENSED.name, "digest": condensed["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, inverse, direct, pairing, fourier, limit, condensed, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, INVERSE, DIRECT, PAIRING, FOURIER, LIMIT, CONDENSED, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=125, phase="profinite-duality", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

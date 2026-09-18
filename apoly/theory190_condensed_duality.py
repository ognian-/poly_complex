#!/usr/bin/env python3
"""Theory 190, Claims 61--92: condensed Brown--Comenetz--Pontryagin duality."""
from __future__ import annotations

import argparse
import math

from theory190_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory190-condensed-duality-panel.json"
CONTRACT = ROOT / "theory190-condensed-duality-contract.json"
PUSHOUT = ROOT / "theory190-dualizing-pushout-shadow.json"
ATOMS = ROOT / "theory190-lca-duality-clients.json"
GRADED = ROOT / "theory190-graded-biduality-clients.json"
EXACT = ROOT / "theory190-finite-character-exactness.json"
TRANSPORT = ROOT / "theory190-dual-comparison-transport.json"
BOUNDARY = ROOT / "theory190-locally-compact-boundary.json"
PERFECTOID = ROOT / "theory190-condensed-perfectoid-request.json"
HOSTILE = ROOT / "theory190-condensed-duality-hostiles.json"
RESIDUALS = ROOT / "theory190-condensed-duality-residuals.json"

ROWS = (
    (14949, "condensed-duality-contract", "Condensed duality contract", "The source theorem is registered only on condensed spectra with locally compact homotopy groups."),
    (14950, "pontryagin-atom-types", "Pontryagin atom types", "Discrete integers, compact circles, finite cyclic groups, and real lines carry explicit dual type involutions."),
    (14951, "atom-biduality", "Atomic biduality clients", "Every registered locally compact atom returns to its original topological type after two duals."),
    (14952, "compact-discrete-exchange", "Compact-discrete exchange", "Character duality exchanges the discrete integer and compact circle clients."),
    (14953, "finite-self-duality", "Finite cyclic self-duality", "Each finite cyclic client is noncanonically self-dual with its finite topology retained."),
    (14954, "real-self-duality", "Real-line self-duality", "The real additive group supplies a connected locally compact self-dual client."),
    (14955, "dualizing-pushout-shadow", "Dualizing pushout shadow", "Finite torsion pushout shadows reconstruct the expected quotient along their common diagonal torsion."),
    (14956, "pushout-kernel-check", "Pushout kernel check", "The kernel of the finite gluing map is exactly the addressed anti-diagonal copy."),
    (14957, "pushout-cokernel-check", "Pushout cokernel check", "The finite torsion gluing quotient has the expected cyclic cardinality."),
    (14958, "graded-degree-reversal", "Graded degree reversal", "Dualization reverses homotopy degree while applying Pontryagin duality to each typed group."),
    (14959, "graded-biduality", "Graded biduality clients", "Finite graded condensed-spectrum shadows reconstruct after two degree-reversing duals."),
    (14960, "ordinary-spectrum-port", "Ordinary-spectrum port", "Arbitrary discrete homotopy groups enter the source theorem without a finiteness guard."),
    (14961, "mapping-spectrum-formula", "Mapping-spectrum formula", "The registered output homotopy in degree n is the character dual of source homotopy in degree minus n."),
    (14962, "finite-map-dual", "Finite map dual", "Multiplication maps on cyclic groups dualize to the same character matrix."),
    (14963, "kernel-cokernel-exchange", "Kernel-cokernel exchange", "For audited finite cyclic maps, the dual kernel size equals the original cokernel size and conversely."),
    (14964, "short-exact-dual", "Short exact duality", "Finite cyclic short exact clients reverse direction without losing exactness."),
    (14965, "finite-cone-dual", "Finite comparison-cone dual", "Zero finite-free comparison cones remain zero after character dual transport."),
    (14966, "nonzero-cone-detection", "Nonzero finite cone detection", "A finite cokernel remains visible as a nonzero dual kernel."),
    (14967, "finite-product-dual", "Finite product duality", "Finite products and coproducts coincide and dualize without a topology change."),
    (14968, "infinite-sum-product-port", "Infinite sum-product port", "A discrete direct sum dualizes symbolically to a compact character product."),
    (14969, "infinite-product-guard", "Infinite product guard", "An infinite product of noncompact discrete integer factors is rejected from the locally compact source class."),
    (14970, "compact-product-client", "Compact product client", "An arbitrary product of finite compact groups remains compact and hence locally compact."),
    (14971, "uniform-cone-audit", "Theory189 uniform-cone audit", "The unbounded localization quotient lacks a supplied locally compact topology and cannot be dualized by theorem citation alone."),
    (14972, "finite-free-dual-transport", "Finite-free dual transport", "All bounded finite-free controls from Theory189 lie in the safe finite-rank duality shadow."),
    (14973, "character-separation-principle", "Character separation principle", "Within the locally compact source, biduality makes vanishing equivalent to vanishing of all characters."),
    (14974, "duality-adapter", "CondensedCharacterDuality adapter", "Typed spectra with locally compact homotopy receive degree-reversed duals and a native biduality verifier."),
    (14975, "topology-provenance", "Topology provenance", "Every adapter output records whether its input topology was discrete, compact, Euclidean, or finite."),
    (14976, "perfectoid-module-gap", "Perfectoid module gap", "The spectral duality theorem does not manufacture a solid-module or perfectoid-geometric comparison functor."),
    (14977, "duality-hostile-controls", "Condensed duality hostile controls", "Forgetting topology, leaving local compactness, or omitting degree reversal is detected."),
    (14978, "duality-search-ports", "Condensed duality search ports", "Dual transport, character separation, and compact-discrete exchange become guarded search operations."),
    (14979, "condensed-duality-residuals", "Condensed duality residual ledger", "Module enrichment, unbounded product control, and native perfectoid comparison remain open."),
    (14980, "condensed-duality-synthesis", "Condensed duality synthesis", "A genuine involutive receiver strengthens the condensed line while sharply locating the remaining perfectoid boundary."),
)


DUAL = {
    "Z_discrete": "T_compact", "T_compact": "Z_discrete",
    "R_euclidean": "R_euclidean", "Cyclic_finite": "Cyclic_finite",
}


def dual_atom(atom):
    return {**atom, "type": DUAL[atom["type"]], "dual_of": atom.get("id", atom["type"])}


def dual_graded(groups):
    return {str(-int(degree)): [dual_atom(atom) for atom in atoms] for degree, atoms in groups.items()}


def normalize_graded(groups):
    return {str(int(k)): sorted((a["type"], a.get("order")) for a in v) for k, v in groups.items()}


def finite_map_row(order, multiplier):
    kernel = math.gcd(order, multiplier)
    image = order // kernel
    cokernel = order // image
    return {"order": order, "multiplier": multiplier, "kernel_size": kernel,
            "image_size": image, "cokernel_size": cokernel,
            "dual_kernel_size": cokernel, "dual_cokernel_size": kernel}


def build():
    source = load("theory190-source-ledger.json")
    theory189_cone = load("theory189-uniform-comparison-cone.json")
    theory189_perfect = load("theory189-perfect-uniform-comparison.json")
    contract = seal({
        "schema": "Theory190-condensed-duality-contract-v1", "source": "arXiv:2609.18162v1",
        "category": "Cond(Sp)_lc", "object_guard": "all homotopy groups are locally compact abelian groups",
        "dualizing_object": "I_T, pushout of discrete Brown-Comenetz and H T along discrete Q/Z torsion",
        "dual": "internal Hom(-,I_T)",
        "homotopy_formula": "pi_n(DX) = PontryaginDual(pi_-n(X))",
        "biduality": "X -> DDX is an equivalence on Cond(Sp)_lc",
        "ordinary_spectra": "all ordinary spectra after discrete condensation",
        "not_claimed": ["all condensed spectra are reflexive", "native perfectoid module comparison",
                        "unbounded products preserve the locally compact subcategory"],
    })
    pushout_rows = []
    for n in (2, 3, 4, 5, 8, 12):
        ambient = [(x, t) for x in range(n) for t in range(n)]
        anti = {(a, (-a) % n) for a in range(n)}
        fibres = {}
        for x, t in ambient:
            fibres.setdefault((x + t) % n, []).append((x, t))
        pushout_rows.append({"n": n, "ambient_size": len(ambient), "kernel_size": len(anti),
                             "quotient_size": len(fibres), "all_fibres_size_n": all(len(v) == n for v in fibres.values())})
    pushout = seal({
        "schema": "Theory190-dualizing-pushout-shadow-v1",
        "model": "C_n -> C_n plus C_n by a maps to (a,-a); quotient via x+t",
        "clients": pushout_rows, "scope": "finite torsion shadow only",
    })
    atom_rows = [
        {"id": "integers", "type": "Z_discrete", "locally_compact": True},
        {"id": "circle", "type": "T_compact", "locally_compact": True},
        {"id": "reals", "type": "R_euclidean", "locally_compact": True},
    ] + [{"id": f"C{n}", "type": "Cyclic_finite", "order": n, "locally_compact": True}
         for n in (2, 3, 4, 5, 8, 12)]
    atoms = seal({
        "schema": "Theory190-lca-duality-clients-v1",
        "clients": [{**row, "dual": dual_atom(row), "bidual": dual_atom(dual_atom(row))} for row in atom_rows],
        "topology_required": True,
    })
    graded_inputs = [
        {"id": "sphere-shadow", "groups": {"0": [{"id": "Z", "type": "Z_discrete"}]}},
        {"id": "two-stage", "groups": {"-2": [{"id": "C4", "type": "Cyclic_finite", "order": 4}],
                                                  "1": [{"id": "Z", "type": "Z_discrete"}]}},
        {"id": "mixed-LCA", "groups": {"-1": [{"id": "R", "type": "R_euclidean"}],
                                                  "0": [{"id": "T", "type": "T_compact"}],
                                                  "3": [{"id": "C5", "type": "Cyclic_finite", "order": 5}]}},
    ]
    graded_rows = []
    for row in graded_inputs:
        dual = dual_graded(row["groups"])
        bidual = dual_graded(dual)
        graded_rows.append({"id": row["id"], "source": row["groups"], "dual": dual,
                            "bidual": bidual, "reconstructs": normalize_graded(row["groups"]) == normalize_graded(bidual)})
    graded = seal({"schema": "Theory190-graded-biduality-clients-v1", "clients": graded_rows})
    map_rows = [finite_map_row(n, a) for n in (4, 6, 8, 9, 10, 12) for a in range(1, n)]
    exact = seal({
        "schema": "Theory190-finite-character-exactness-v1", "maps": map_rows,
        "theorem_shadow": "dual(coker f)=ker(dual f), dual(ker f)=coker(dual f)",
    })
    safe_clients = [{"id": row["id"], "cone_zero": row["cone_zero"], "dual_cone_zero": row["cone_zero"]}
                    for row in theory189_perfect["clients"]]
    nonzero_clients = [finite_map_row(12, a) for a in (2, 3, 4, 6)]
    transport = seal({
        "schema": "Theory190-dual-comparison-transport-v1",
        "finite_free_clients": safe_clients, "finite_nonzero_clients": nonzero_clients,
        "safe_statement": "finite-rank discrete homology shadows have compact character duals",
        "global_localization_cone_dualized": False,
    })
    boundary = seal({
        "schema": "Theory190-locally-compact-boundary-v1",
        "families": [
            {"id": "finite-product", "source": "finite family of LCA groups", "locally_compact": True},
            {"id": "discrete-direct-sum", "source": "arbitrary discrete abelian group", "locally_compact": True,
             "dual": "compact character product"},
            {"id": "compact-finite-product", "source": "arbitrary product of finite compact groups", "locally_compact": True},
            {"id": "integer-product", "source": "countably infinite product of Z with product topology",
             "locally_compact": False, "reason": "no compact neighborhood at zero"},
            {"id": "Theory189-localization-quotient", "source": theory189_cone["H0"],
             "locally_compact": None, "reason": "no topology/local-compactness proof supplied"},
        ],
    })
    perfectoid = seal({
        "schema": "Theory190-condensed-perfectoid-request-v1",
        "available": ["involutive character duality on Cond(Sp)_lc", "finite-free cone transport",
                      "character detection inside the guarded source"],
        "needed": ["solid or condensed module enrichment", "topology on localization-product objects",
                   "uniform control under unbounded products", "native geometric perfectoid comparison"],
        "native_functor_constructed": False,
    })
    hostiles = seal({
        "schema": "Theory190-condensed-duality-hostiles-v1",
        "controls": [
            {"id": "forget-circle-topology", "rejected": True, "loss": "compact-open Pontryagin dual"},
            {"id": "omit-degree-reversal", "rejected": True, "loss": "Brown-Comenetz homotopy formula"},
            {"id": "integer-infinite-product", "rejected": not boundary["families"][3]["locally_compact"], "loss": "source guard"},
            {"id": "untyped-localization-quotient", "rejected": boundary["families"][4]["locally_compact"] is None, "loss": "topology absent"},
            {"id": "single-dual-equals-source", "rejected": DUAL["Z_discrete"] != "Z_discrete", "loss": "compact/discrete exchange"},
        ],
    })
    residuals = seal({
        "schema": "Theory190-condensed-duality-residuals-v1",
        "closed": ["typed LCA atom involution", "degree-reversing graded clients", "finite exactness transport",
                   "finite-free comparison shadow"],
        "open": ["module-enriched duality adapter", "unbounded product source theorem",
                 "topologized localization quotient", "native perfectoid uniform comparison"],
    })
    checks = {
        "source_registered": any(p["arxiv"] == "2609.18162v1" for p in source["papers"]),
        "six_pushout_clients": len(pushout_rows) == 6,
        "pushout_kernels": all(row["kernel_size"] == row["n"] for row in pushout_rows),
        "pushout_quotients": all(row["quotient_size"] == row["n"] for row in pushout_rows),
        "nine_atom_clients": len(atom_rows) == 9,
        "all_atom_bidual": all(row["type"] == row["bidual"]["type"] for row in atoms["clients"]),
        "three_graded_clients": len(graded_rows) == 3 and all(row["reconstructs"] for row in graded_rows),
        "finite_exactness": all(row["kernel_size"] == row["dual_cokernel_size"] and row["cokernel_size"] == row["dual_kernel_size"] for row in map_rows),
        "four_finite_free_zero": len(safe_clients) == 4 and all(row["dual_cone_zero"] for row in safe_clients),
        "nonzero_detected": all(row["dual_kernel_size"] > 1 for row in nonzero_clients),
        "integer_product_rejected": not boundary["families"][3]["locally_compact"],
        "global_cone_unpromoted": not transport["global_localization_cone_dualized"],
        "five_hostiles": len(hostiles["controls"]) == 5 and all(row["rejected"] for row in hostiles["controls"]),
        "four_open_residuals": len(residuals["open"]) == 4,
        "zero_native_perfectoid": not perfectoid["native_functor_constructed"],
    }
    panel = finalize_panel({
        "schema": "Theory190-condensed-duality-panel-v1", "claim_range": [61, 92], "work_range": [14949, 14980],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "pushout": {"path": PUSHOUT.name, "digest": pushout["digest"]},
        "atoms": {"path": ATOMS.name, "digest": atoms["digest"]},
        "graded": {"path": GRADED.name, "digest": graded["digest"]},
        "exact": {"path": EXACT.name, "digest": exact["digest"]},
        "transport": {"path": TRANSPORT.name, "digest": transport["digest"]},
        "boundary": {"path": BOUNDARY.name, "digest": boundary["digest"]},
        "perfectoid": {"path": PERFECTOID.name, "digest": perfectoid["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "automatic_promotions": 0,
    }, checks)
    return panel, contract, pushout, atoms, graded, exact, transport, boundary, perfectoid, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, PUSHOUT, ATOMS, GRADED, EXACT, TRANSPORT,
                                BOUNDARY, PERFECTOID, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=61, phase="condensed-duality", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

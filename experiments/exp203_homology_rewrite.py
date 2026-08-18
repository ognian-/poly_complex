"""Experiment 203 — the homological local move as a rewrite system on
F_2 1-cycles (Work 2-4; charter work2-1.md path P4; work2-3.md §12 step 1).

Deterministic, fail-fast execution of the Work-2-4 cut:

  §A  the three certified fixtures (grid torus T^2, minimal RP^2, tetra-
      hedron-boundary S^2), their exact F_2 homology (Work-2-2 engine,
      Sage cross-check), and the enumerated full cycle state spaces;
  §B  the face-push rule family as data: boundary masks, closure of the
      rule family on the state space, involution (e + e = 0), peak
      joinability — all measured on every (state, rule) and every
      (state, rule pair) of every fixture;
  §C  soundness: certified dual-cocycle bases, class coordinates of the
      named cycles, coordinates independent of the dual representative
      (measured), transition invariance on every transition;
  §D  completeness / confluence modulo boundaries: exhaustive partition of
      the transition graph; components = H_1 cosets (count 2^b1, size
      2^rank d2, cross-checked); canonical representatives; the torus
      coordinates cross-checked against the Work-2-2 lift-witness engine;
      every named cycle exhibited rewriting to its class representative;
      "0 = empty cycle" as measured class data;
  §E  derivations Z <-> Z + partial W and push histories: order-free
      derivation replay, the fundamental-boundary push (all faces ->
      identity), doubled pushes cancelling, telescoping sequences;
  §F  the Work-72 doubled-filler echo (integral SNF fixture data, cited)
      against the measured F_2 involution; the W18 banner (no contraction
      used or claimed);
  §G  adversarial controls: forgeries fail closed (vacuity-checked),
      tampered certificates rejected, scope grep of the module surface.

Every check raises on failure; there is no soft path.  Sage is used only
for independent cross-checks (pinned backend, works 60/61 discipline),
never inside the certificates.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import re
from dataclasses import replace
from itertools import product

from apoly import homology_labels as hl
from apoly import homology_rewrite as hr
from apoly.phi_m import s2_boundary

N = 3  # grid torus side


def banner(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def expect_raise(fn, label: str) -> None:
    try:
        fn()
    except (hr.HomologyRewriteError, hl.HomologyLabelError) as exc:
        print(f"  [gate ok] {label}: raised -> {str(exc)[:70]}")
        return
    raise SystemExit(f"FAIL: {label} did not fail closed")


def sage_betti_crosscheck(fixtures) -> None:
    from sage.all import SimplicialComplex, GF

    for name, fixture, expected in fixtures:
        SC = SimplicialComplex([tuple(v + 1 for v in t) for t in fixture.triangles])
        SC.set_immutable()
        table = SC.homology(base_ring=GF(2), reduced=False)
        got = tuple(
            table[k].dimension() if k in table and table[k] else 0 for k in range(3)
        )
        assert got == expected, (name, got, expected)
        print(f"  Sage: b_*({name}; F_2) = {got}  (matches the exact certificate)")


def section_a() -> dict:
    banner("§A  Fixtures, certified homology, full cycle state spaces")
    T = hl.torus_grid(N)
    cert = hl.certify_homology_f2(T, [("a", hl.row_loop(N, 0)), ("b", hl.col_loop(N, 0))])
    R = hl.rp2_minimal()
    z_rp = hr.first_nonbounding_cycle(R)
    certR = hl.certify_homology_f2(R, [("x", z_rp)])
    S = s2_boundary()
    certS = hl.certify_homology_f2(S, [])
    sage_betti_crosscheck(
        (("T^2", T, (1, 2, 1)), ("RP^2", R, (1, 1, 1)), ("S^2", S, (1, 0, 1)))
    )
    spaces = {}
    for name, fixture, certificate in (("T^2", T, cert), ("RP^2", R, certR), ("S^2", S, certS)):
        cycles = hr.enumerate_cycles(fixture)
        spaces[name] = cycles
        dim = len(fixture.edges) - certificate.rank_d1
        assert len(cycles) == 1 << dim
        print(f"  {name:<5} edges {len(fixture.edges):>2}  faces {len(fixture.triangles):>2}"
              f"  ker d1 dim {dim:>2}  states {len(cycles):>6}"
              f"  (rank d1 {certificate.rank_d1}, rank d2 {certificate.rank_d2},"
              f" b_1 {certificate.betti[1]})")
    return {"T": T, "cert": cert, "R": R, "certR": certR, "S": S, "certS": certS,
            "spaces": spaces, "z_rp": z_rp}


def section_b(bundle) -> dict:
    banner("§B  The face-push rule family, measured on the full state space")
    certs = {}
    for name, fixture, certificate in (
        ("T^2", bundle["T"], bundle["cert"]),
        ("RP^2", bundle["R"], bundle["certR"]),
        ("S^2", bundle["S"], bundle["certS"]),
    ):
        dual = hr.dual_cocycles(fixture, certificate)
        cert = hr.certify_rewrite_system(fixture, certificate, dual)
        certs[name] = (cert, dual)
        states = cert.cycle_count
        rules = cert.n_faces
        pairs = rules * (rules - 1) // 2
        print(f"  {name:<5} states {states:>6}  rules {rules:>2}  transitions"
              f" {cert.transition_count:>8}  all closed / involutive / class-invariant")
        print(f"        peaks {cert.peak_count:>8}  all joinable in exactly 2 steps")
        assert cert.closure_count == cert.transition_count
        assert cert.involution_count == cert.transition_count
        assert cert.invariance_count == cert.transition_count
        assert cert.peak_joinable_count == cert.peak_count
    print("  -> rule family closed on the state space; every rule an involution")
    print("     (e + e = 0 over F_2); every peak joins — the system is locally")
    print("     confluent exactly, and the join target is the translation")
    print("     Z + dF + dG (the peak identity is replayed as mask arithmetic).")
    return {"certs": certs}


def section_c(bundle, certs) -> dict:
    banner("§C  Soundness: class coordinates are the measured invariant")
    T, cert = bundle["T"], bundle["cert"]
    dual = certs["T^2"][1]
    z_a = hr.mask_of_edges(T, hl.row_loop(N, 0))
    z_b = hr.mask_of_edges(T, hl.col_loop(N, 0))
    named = {"0": 0, "z_a": z_a, "z_b": z_b, "z_a+z_b": z_a ^ z_b}
    for label, mask in named.items():
        coordinates = hr.class_coordinates(T, dual, mask)
        print(f"      class({label:<7}) = {coordinates}")
        assert coordinates == {"0": (0, 0), "z_a": (1, 0), "z_b": (0, 1),
                               "z_a+z_b": (1, 1)}[label]

    # coordinates are independent of the dual representative (measured):
    # perturb gamma_0 by the coboundary of a 0-cochain and replay.
    alpha_struct, beta_struct = hl.torus_dual_cocycles(T, N)
    perturbed_g0 = tuple(
        (g ^ d) % 2
        for g, d in zip(dual.cocycles[0], hl.coboundary_0(T, [1] + [0] * 8))
    )
    perturbed = DualLike = replace(
        dual, cocycles=(perturbed_g0, dual.cocycles[1])
    )
    assert perturbed.verifies(T, cert), "perturbed dual failed its pairing replay"
    for label, mask in named.items():
        assert hr.class_coordinates(T, perturbed, mask) == hr.class_coordinates(T, dual, mask)
    # the structural Work-2-2 cocycles are a second, independent dual basis
    structural = replace(dual, cocycles=(tuple(alpha_struct), tuple(beta_struct)))
    assert structural.verifies(T, cert)
    for label, mask in named.items():
        assert hr.class_coordinates(T, structural, mask) == hr.class_coordinates(T, dual, mask)
    print("  coordinates unchanged under coboundary perturbation and under the")
    print("  independent Work-2-2 structural dual basis (measured on all named cycles).")
    print("  transition invariance: every one of the"
          f" {certs['T^2'][0].transition_count} transitions preserves the"
          " coordinates (§B counts).")
    assert not hr.equivalent(T, dual, z_a, z_b)
    assert hr.equivalent(T, dual, z_a, z_a ^ hr.boundary_masks(T)[0] ^ hr.boundary_masks(T)[0])
    print("  equivalent(z_a, z_b) -> False; a doubled push returns z_a exactly.")
    return {"named": named, "dual": dual}


def section_d(bundle, certs, named) -> dict:
    banner("§D  Completeness: components = H_1 cosets; canonical representatives")
    for name, fixture, certificate in (
        ("T^2", bundle["T"], bundle["cert"]),
        ("RP^2", bundle["R"], bundle["certR"]),
        ("S^2", bundle["S"], bundle["certS"]),
    ):
        cert = certs[name][0]
        expected_classes = 1 << certificate.betti[1]
        expected_size = 1 << certificate.rank_d2
        assert len(cert.components) == expected_classes
        assert all(c.size == expected_size for c in cert.components)
        print(f"  {name:<5} components {len(cert.components)} = 2^b_1"
              f"   (sizes {expected_size} = 2^rank d2)")
        for c in cert.components:
            print(f"        canonical {c.canonical_mask:>6}  coordinates"
                  f" {c.coordinates}  members {c.size}")
        assert sum(c.size for c in cert.components) == cert.cycle_count
    # the zero class: canonical representative is the empty cycle
    zero_comp = certs["T^2"][0].components[0]
    assert zero_comp.canonical_mask == 0 and zero_comp.coordinates == (0, 0)
    print("  dictionary line as measured data: the zero class has canonical")
    print("  representative the EMPTY CYCLE (0 = empty cycle), chosen by")
    print("  lexicographic order alone — no normalizing strategy is claimed.")

    # cross-check the torus coordinates against the independent lift engine
    T, cert = bundle["T"], bundle["cert"]
    for label, mask in named.items():
        witness = hl.certify_cycle_class(T, hr.edges_of_mask(T, mask), cert)
        pairing_coords = hr.class_coordinates(T, certs["T^2"][1], mask)
        assert tuple(witness.coordinates) == pairing_coords, (label, witness.coordinates, pairing_coords)
    print("  torus coordinates cross-checked: pairing-based (this work) == lift-")
    print("  witness reduction (Work 2-2 engine) on all four named cycles.")

    # every named cycle rewrites to its class-canonical representative;
    # NOTE (review finding): the named cycles ARE the canonical representatives,
    # so genuine non-canonical witnesses are pushed off canonical first.
    by_coords = {c.coordinates: c for c in certs["T^2"][0].components}
    for label, mask in named.items():
        coordinates = hr.class_coordinates(T, certs["T^2"][1], mask)
        canonical = by_coords[coordinates].canonical_mask
        assert mask == canonical, "the named cycles must be the canonical representatives"
    push_faces = [0, 5, 11]
    for label, mask in named.items():
        displaced = hr.run_pushes(T, mask, push_faces)
        _, cols2 = T.as_chain_lists_f2()
        coordinates = hr.class_coordinates(T, certs["T^2"][1], displaced.final_mask)
        canonical = by_coords[coordinates].canonical_mask
        assert displaced.final_mask != canonical  # a genuine non-canonical witness
        solution = hl._f2_solve(
            cols2, hr._mask_to_vector(T, displaced.final_mask ^ canonical)
        )
        assert solution is not None
        faces = [k for k, bit in enumerate(solution) if bit]
        derivation = hr.derive(T, displaced.final_mask, faces)
        assert derivation.end_mask == canonical
        assert derivation.verifies(T)
        print(f"      {label:<7} pushed over {push_faces}, then rewrites to canonical"
              f" {canonical:>6} through |W| = {len(faces)} faces (replayed)")
    return {"by_coords": by_coords}


def section_e(bundle, certs, named) -> None:
    banner("§E  Derivations Z <-> Z + dW and push histories")
    T = bundle["T"]
    cert = certs["T^2"][0]
    masks = hr.boundary_masks(T)

    # the fundamental-boundary push: all faces of a closed fixture -> identity
    history = hr.run_pushes(T, named["z_a"], list(range(len(masks))))
    assert history.final_mask == named["z_a"] and history.verifies(T)
    print(f"  pushing z_a across ALL {len(masks)} faces returns z_a exactly")
    print("  (the fundamental 2-chain is a cycle: its boundary is 0).")

    # doubled pushes cancel (the mod-2 W72 echo, measured on the nose)
    for face in range(len(masks)):
        doubled = hr.run_pushes(T, named["z_a"], [face, face])
        assert doubled.final_mask == named["z_a"]
    print("  every doubled push (F, F) is the identity on z_a — e + e = 0.")

    # an order-free derivation: same W, any order, same end (replayed)
    faces = [0, 5, 11]
    d1 = hr.derive(T, named["z_b"], faces)
    assert d1.verifies(T)
    shuffled = hr.run_pushes(T, named["z_b"], [11, 0, 5])
    assert shuffled.final_mask == d1.end_mask
    assert hr.class_coordinates(T, certs["T^2"][1], d1.end_mask) == (0, 1)
    print(f"  derivation faces {faces}: end has class (0, 1) = class(z_b);")
    print("  pushing in a different order reaches the same cycle (commutation).")

    # a longer telescoping sequence with repetitions
    sequence = [0, 1, 0, 2, 2, 3]
    long = hr.run_pushes(T, named["z_a+z_b"], sequence)
    assert long.verifies(T)
    reduced_faces = sorted({f for f in sequence if sequence.count(f) % 2})
    reduced = hr.derive(T, named["z_a+z_b"], reduced_faces)
    assert reduced.end_mask == long.final_mask
    print(f"  sequence {sequence} telescopes to the reduced derivation"
          f" {reduced_faces} — identical end cycle.")

    # S^2: every cycle rewrites to the empty cycle (trivial H_1)
    S, certS = bundle["S"], bundle["certS"]
    for mask in hr.enumerate_cycles(S):
        _, cols2S = S.as_chain_lists_f2()
        solution = hl._f2_solve(cols2S, hr._mask_to_vector(S, mask))
        assert solution is not None, "every S^2 cycle must bound"
        facesS = [k for k, bit in enumerate(solution) if bit]
        if mask == 0:
            continue
        derivation = hr.derive(S, mask, facesS)
        assert derivation.end_mask == 0
    print("  on S^2 every cycle rewrites to the EMPTY cycle (one class, b_1 = 0):")
    print("  the component table's canonical representative is 0 itself.")


def section_f(bundle, certs) -> None:
    banner("§F  The Work-72 doubled-filler echo and the W18 banner")
    echo = hr.w72_doubled_filler_echo()
    print(f"  fixture : {echo['fixture']}")
    print(f"  over Z  : attaching the doubled filler (boundary 2z, 2z != 0) turns")
    print(f"             H_1 = Z into H_1 = Z/2  (SNF diag {echo['snf before']} ->"
          f" {echo['snf after']}; exact integer arithmetic)")
    print(f"  over F_2: 2z mod 2 = {echo['2z mod 2']}, the doubled push is the identity —")
    print(f"             measured on every state of every fixture (§B involution counts:")
    print(f"             {certs['T^2'][0].involution_count} on T^2 alone)")
    print("  W18 banner: no cone contraction is used, built, or claimed here —")
    print("  completeness is MEASURED by exhaustive enumeration on finite fixtures;")
    print("  a fibre-level contraction remains unavailable (Audit-2 retraction).")


def section_g(bundle, certs, named) -> None:
    banner("§G  Adversarial controls (fail-closed; vacuity-checked)")
    T, cert = bundle["T"], bundle["cert"]
    R, certR = bundle["R"], bundle["certR"]
    dual = certs["T^2"][1]
    dualR = certs["RP^2"][1]
    masks = hr.boundary_masks(T)

    # G1: non-cycle start chains are rejected
    bad_chain = hr.mask_of_edges(T, [T.edges[0], T.edges[1]])
    if hr.chain_is_cycle(T, bad_chain):  # ensure the probe is really a non-cycle
        bad_chain = hr.mask_of_edges(T, [T.edges[0]])
    assert not hr.chain_is_cycle(T, bad_chain)
    expect_raise(lambda: hr.derive(T, bad_chain, [0]), "G1 non-cycle start (derive)")
    expect_raise(lambda: hr.run_pushes(T, bad_chain, [0]), "G1 non-cycle start (history)")
    expect_raise(lambda: hr.derive(T, named["z_a"], [99]), "G1 unknown face index")

    # G2: tampered derivation / history certificates (each differs first)
    honest = hr.derive(T, named["z_b"], [0, 5, 11])
    tampered = replace(honest, end_mask=honest.end_mask ^ masks[0])
    assert tampered != honest and not tampered.verifies(T)
    tampered2 = replace(honest, faces=(0, 5))
    assert tampered2 != honest and not tampered2.verifies(T)
    print("  G2 tampered derivation (end mask / dropped face): verifies() -> False")
    hist = hr.run_pushes(T, named["z_a"], [0, 1, 0, 2])
    tampered3 = replace(hist, final_mask=hist.final_mask ^ 1 << 3)
    assert tampered3 != hist and not tampered3.verifies(T)
    tampered4 = replace(hist, sequence=(0, 1, 2, 2))
    assert tampered4 != hist and not tampered4.verifies(T)
    print("  G2 tampered push history (final / sequence): verifies() -> False")

    # G3: tampered exhaustive certificates (fast-failing fields on T^2)
    big = certs["T^2"][0]
    for field, value in (
        ("cycle_count", big.cycle_count + 1),
        ("n_faces", big.n_faces + 1),
        ("boundary_digest", "0" * 64),
        ("transition_count", big.transition_count + 1),
    ):
        tampered = replace(big, **{field: value})
        assert tampered != big and not tampered.verifies(T, cert, dual)
    print("  G3 tampered T^2 certificate (counts / digests): verifies() -> False")

    # component-level tampers on the small fixtures (full-pass replay)
    for name, fixture, certificate, d in (
        ("RP^2", R, certR, dualR), ("S^2", bundle["S"], bundle["certS"], certs["S^2"][1])
    ):
        small = certs[name][0]
        c0 = small.components[0]
        wrong_size = replace(small, components=(replace(c0, size=c0.size + 1),) + small.components[1:])
        assert wrong_size != small and not wrong_size.verifies(fixture, certificate, d)
        wrong_canon = replace(small, components=(replace(c0, canonical_mask=c0.canonical_mask + 1),) + small.components[1:])
        assert wrong_canon != small and not wrong_canon.verifies(fixture, certificate, d)
        if c0.coordinates:  # S^2 has empty coordinates: the flip probe would be vacuous
            wrong_coords = replace(small, components=(replace(c0, coordinates=tuple(1 - c for c in c0.coordinates)),) + small.components[1:])
            assert wrong_coords != small and not wrong_coords.verifies(fixture, certificate, d)
        wrong_digest = replace(small, components=(replace(c0, member_digest="0" * 64),) + small.components[1:])
        assert wrong_digest != small and not wrong_digest.verifies(fixture, certificate, d)
        wrong_peaks = replace(small, peak_joinable_count=small.peak_joinable_count - 1)
        assert wrong_peaks != small and not wrong_peaks.verifies(fixture, certificate, d)
    print("  G3 tampered components (size / canonical / coordinates / membership")
    print("     digest) and peak counts on RP^2, S^2: verifies() -> False")

    # G4: forged dual-cocycle certificates
    swapped = replace(dual, cocycles=(dual.cocycles[1], dual.cocycles[0]))
    assert swapped != dual and not swapped.verifies(T, cert)
    flipped = list(dual.cocycles[0])
    flipped[0] ^= 1
    forged = replace(dual, cocycles=(tuple(flipped), dual.cocycles[1]))
    assert forged != dual and not forged.verifies(T, cert)
    print("  G4 forged dual basis (swapped / bit-flipped): verifies() -> False")

    # G5: cross-class equivalence claims are rejected by the coordinates
    assert not hr.equivalent(T, dual, named["z_a"], named["z_b"])
    assert not hr.equivalent(T, dual, named["z_a"], named["z_a+z_b"])
    print("  G5 cross-class equivalence claims: equivalent() -> False")

    # scope grep on the module (W79 discipline): the whole module is the
    # certificate surface here (no regression helper split); prose docstring
    # excluded.
    source = open(os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "homology_rewrite.py")).read()
    code = source.split('"""', 2)[2]
    forbidden = {
        r"\.value\(": "lineage-1 evaluator oracle",
        r"decorated_cup": "exp05 oracle",
        r"M_total": "lineage-1 move generators (W88)",
        r"sympy": "polynomial-equality oracle",
        r"Phi\b": "arithmetic invariant oracle",
        r"stellar|edge_flip|pachner": "bistellar move import (P6 surface)",
    }
    for pattern, what in forbidden.items():
        assert re.search(pattern, code, re.IGNORECASE if pattern == r"Phi\b" else 0) is None, \
            f"scope leak: {what}"
    print("  scope grep: no evaluator oracles, no M_total, no Phi, no bistellar")
    print("              imports in the certificate surface (W79/W88 respected)")

    import apoly.homology_rewrite as module
    assert not hasattr(module, "M_total") and not hasattr(module, "Phi")
    print("  module imports: apoly.homology_labels only (read-only), plus stdlib")


def main() -> None:
    print("=" * 70)
    print("Experiment 203 — the homological local move Z <-> Z + dW as a rewrite")
    print("system on F_2 1-cycles (Work 2-4, charter path P4)")
    print("=" * 70)
    bundle = section_a()
    certs = section_b(bundle)
    safety = section_c(bundle, certs["certs"])
    named = safety["named"]
    section_d(bundle, certs["certs"], named)
    section_e(bundle, certs["certs"], named)
    section_f(bundle, certs["certs"])
    section_g(bundle, certs["certs"], named)
    print("\n" + "=" * 70)
    print("PASS — all Work-2-4 certificates constructed and replayed on the FULL")
    print("cycle state spaces (2^19 / 2^10 / 2^3 states); the face-push system is")
    print("closed, involutive, locally confluent, class-preserving, and its classes")
    print("are exactly the H_1 cosets (confluence modulo boundaries, measured).")
    print("=" * 70)


if __name__ == "__main__":
    main()

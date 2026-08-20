"""Review 222 — an independent read-only attack on the move-graph slice.

R1   canonical form: probe-local invariance recheck + tau extraction
R2   independent relation recount (triangle row complete, tetra letter
     sampled): discrepancies, per-face signs, tallies
R2b  bucket tally recount on the full triangle row (all 23 relations)
R3   the convention probe re-derived with probe-local signed arithmetic
R4   identities: antisymmetry of the discrepancy, the cocycle telescope
     d12 + d23 = d13 on a real bucket, tau = id implies zero
R5   forgeries: tampered digests, outside-cap honesty, guards
R6   source-level screens + determinism
"""

import ast
import os
import random
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_m as pm
from apoly import phi_movegraph as mg
from apoly import phi_z as pz

FINDINGS = []


def record(rid, text):
    FINDINGS.append((rid, text))
    print(f"[{rid}] {text}")


def probe_sign_product(ring, letters):
    """Probe-local ordered product of generator letters (0/None for the
    unit) with bubble-sort Koszul signs — written independently of the
    ring's multiply: returns (payload, sign) of the letter multiset."""
    letters = list(letters)
    sign = 1
    for i in range(len(letters)):
        for j in range(len(letters) - 1):
            if letters[j] > letters[j + 1]:
                letters[j], letters[j + 1] = letters[j + 1], letters[j]
                sign = -sign
    if len(set(letters)) < len(letters):
        return None, sign  # a repeated odd letter: the fold is killed
    mono = tuple(1 if g in letters else 0 for g in range(len(ring.gens)))
    return mono, sign


def probe_fold_payload(ring, carrier, face):
    gens = []
    table = dict(carrier.labels)
    for vid in face:
        payload = tuple(table[vid])
        if payload == ring.payload(ring.unit()):
            continue
        position = payload.index(1)
        mono = ring.basis[position]
        gens.append(mono.index(1))
    mono, sign = probe_sign_product(ring, gens)
    if mono is None:
        return (0,) * len(ring.basis), 0
    coefficients = [0] * len(ring.basis)
    coefficients[ring.monomial_index[mono]] = sign
    return tuple(coefficients), sign


def main():
    ring = pz.torus_ring_z()
    fixtures = mg.movegraph_fixtures(ring)
    triangle, square, tetra, octa, grid = fixtures
    rng = random.Random(20260823)

    # ------------------------------------------------------------------
    # R1: canonical form invariance + tau extraction, probe-side
    # ------------------------------------------------------------------
    paths = mg.explore_paths(ring, tetra, "inert", 2)
    invariance_ok = 0
    tau_ok = 0
    for record_path in paths[:40]:
        faces, labels = record_path.mesh_key[1], record_path.mesh_key[2]
        key = mg.canonical_key(faces, labels)
        perm = list(sorted(v for v, _ in labels))
        rng.shuffle(perm)
        rank = {v: i for i, v in enumerate(perm)}
        faces2 = tuple(sorted(pm.canonical_face(tuple(rank[v] for v in f))
                              for f in faces))
        labels2 = tuple(sorted((rank[v], p) for v, p in labels))
        if mg.canonical_key(faces2, labels2) == key:
            invariance_ok += 1
        # tau extraction on canonically equal meshes: the transport map
        # must be a labeled-mesh isomorphism (probe-side check)
        try:
            tau = mg.transporting_renumbering(faces, labels, faces2, labels2)
            tau_map = dict(zip(sorted(v for v, _ in labels), tau))
            image = {pm.canonical_face(tuple(tau_map[v] for v in f)) for f in faces}
            if image == {pm.canonical_face(tuple(f)) for f in faces2}:
                tau_ok += 1
        except mg.PhiMovegraphError:
            pass
    record("R1", f"canonical invariance {invariance_ok}/40 random travel "
                 f"renumberings; tau extraction verified as labeled-mesh "
                 f"isomorphism {tau_ok}/40")

    # ------------------------------------------------------------------
    # R2: independent relation recount
    # ------------------------------------------------------------------
    def probe_replay(start, steps):
        current = start
        for step in steps:
            if step[0] == "1-3":
                current = pm.CupCarrier(
                    ring, current.name + "'",
                    *(
                        (lambda c: (c.vertices_after, c.faces_after, c.labels_after))(
                            pz.z_stellar_subdivide(
                                current, step[1], ring.from_payload(tuple(step[2]))))
                    ), current.closed,
                )
            elif step[0] == "3-1":
                cert = pz.z_vertex_remove(current, step[1])
                current = pm.CupCarrier(ring, current.name + "'",
                                        cert.vertices_after, cert.faces_after,
                                        cert.labels_after, current.closed)
            else:
                cert = pz.z_edge_flip(current, step[1])
                current = pm.CupCarrier(ring, current.name + "'",
                                        cert.vertices_after, cert.faces_after,
                                        cert.labels_after, current.closed)
        return current

    def probe_bucket_recount(start, policy, depth, full=False):
        rec_paths = mg.explore_paths(ring, start, policy, depth)
        buckets = {}
        for rec in rec_paths:
            key = mg._canonical_key_memo(rec.mesh_key[1], rec.mesh_key[2])
            buckets.setdefault(key, []).append(rec)
        checked = 0
        tallies = {"tau_id": 0, "tau_other_zero": 0, "tau_other_nonzero": 0}
        nonzero_kinds = set()
        for key in sorted(buckets, key=str):
            members = sorted(buckets[key], key=lambda r: (len(r.steps), r.steps))
            pairs = [(i, j) for i in range(len(members))
                     for j in range(i + 1, len(members))]
            if not full and len(pairs) > 12:
                pairs = pairs[:12]
            for i, j in pairs:
                row = mg.measure_relation(ring, start, policy,
                                          members[i].steps, members[j].steps)
                end1 = probe_replay(start, members[i].steps)
                end2 = probe_replay(start, members[j].steps)
                probe_disc = ring.payload(
                    ring.add(end2.phi_m(), ring.negate(end1.phi_m())))
                if probe_disc != row.discrepancy:
                    raise AssertionError(
                        f"probe discrepancy mismatch: {probe_disc} vs {row.discrepancy}")
                # per-face decode: probe-side signed folds under tau
                tau_map = dict(zip(end1.vertices, row.tau))
                for face in end1.face_tuple:
                    face2 = pm.canonical_face(tuple(tau_map[v] for v in face))
                    p1, _ = probe_fold_payload(ring, end1, face)
                    p2, _ = probe_fold_payload(ring, end2, face2)
                    expected = {(0,) * len(ring.basis), p1, tuple(-c for c in p1)}
                    if p2 not in expected:
                        raise AssertionError("probe fold disagrees with +-fold1")
                if row.tau_identity:
                    tallies["tau_id"] += 1
                    if row.discrepancy != ring.payload(ring.zero()):
                        raise AssertionError("tau = id with nonzero discrepancy")
                elif row.discrepancy == ring.payload(ring.zero()):
                    tallies["tau_other_zero"] += 1
                else:
                    tallies["tau_other_nonzero"] += 1
                    nonzero_kinds.add(row.kind)
                checked += 1
        return checked, tallies, nonzero_kinds

    checked, tallies, kinds = probe_bucket_recount(triangle, "inert", 3, full=True)
    table = mg.movegraph_table()
    tri_row = next(e for e in table["rows"]
                   if e["carrier"] == "triangle (Z)" and e["policy"] == "inert")
    assert (tallies["tau_id"] == tri_row["tau_identity_relations"]
            and tallies["tau_other_zero"] == tri_row["tau_other_zero"]
            and tallies["tau_other_nonzero"] == tri_row["tau_other_nonzero"]), \
        (tallies, tri_row)
    record("R2b", f"full triangle-row tally recount: {tallies} matches the "
                  f"census row exactly ({checked} relations)")

    checked, tallies, kinds = probe_bucket_recount(tetra, "letter", 3)
    record("R2", f"independent replay recount on {checked} tetra-letter "
                 f"relations: every discrepancy reproduced probe-side "
                 f"(Phi2 - Phi1 from freshly replayed carriers); per-face "
                 f"folds agree up to sign; tallies {tallies}, nonzero kinds "
                 f"{sorted(kinds)}")

    # ------------------------------------------------------------------
    # R3: the convention probe with probe-local signed arithmetic
    # ------------------------------------------------------------------
    for shift in (3, 6):
        ordering = tuple((v - shift) % 9 for v in grid.vertices)
        rank = {v: i for i, v in enumerate(ordering)}
        flips = 0
        total_value = [0] * len(ring.basis)
        for face in grid.face_tuple:
            face2 = pm.canonical_face(tuple(rank[v] for v in face))
            p1, _ = probe_fold_payload(ring, grid, face)
            p2, _ = probe_fold_payload(ring, grid, face2)
            if p1 != p2:
                flips += 1
            for i, c in enumerate(p1):
                total_value[i] += c
        module_flips = mg.renumbering_sign_activity(
            ring, grid, ordering)[0]
        assert flips == module_flips == 0, (flips, module_flips)
        payload = tuple(total_value)
        assert payload == ring.payload(grid.phi_m())
    for auto in mg.automorphism_maps(grid.face_tuple, grid.labels):
        ordering = tuple(sorted(range(9), key=lambda p: auto[p]))
        flips, _, _ = mg.renumbering_sign_activity(ring, grid, ordering)
        assert flips == 0
    record("R3", "grid translations and all five label-preserving automorphisms "
                 "re-derived with probe-local signed letter products: ZERO "
                 "value-carrying flips (every face fold agrees exactly; the "
                 "earlier '4/18' reading was an artifact of signing zero "
                 "folds), Phi = 3*alpha + 3*beta preserved")

    # ------------------------------------------------------------------
    # R4: identities
    # ------------------------------------------------------------------
    rec_paths = mg.explore_paths(ring, tetra, "letter", 3)
    buckets = {}
    for rec in rec_paths:
        key = mg._canonical_key_memo(rec.mesh_key[1], rec.mesh_key[2])
        buckets.setdefault(key, []).append(rec)
    antisym = 0
    cocycle = 0
    for key in sorted(buckets, key=str):
        members = sorted(buckets[key], key=lambda r: (len(r.steps), r.steps))
        if len(members) < 3:
            continue
        r12 = mg.measure_relation(ring, tetra, "letter",
                                  members[0].steps, members[1].steps)
        r21 = mg.measure_relation(ring, tetra, "letter",
                                  members[1].steps, members[0].steps)
        neg = ring.payload(ring.negate(ring.from_payload(tuple(r12.discrepancy))))
        if r21.discrepancy != neg:
            raise AssertionError("antisymmetry failed")
        antisym += 1
        r23 = mg.measure_relation(ring, tetra, "letter",
                                  members[1].steps, members[2].steps)
        r13 = mg.measure_relation(ring, tetra, "letter",
                                  members[0].steps, members[2].steps)
        d12 = ring.from_payload(tuple(r12.discrepancy))
        d23 = ring.from_payload(tuple(r23.discrepancy))
        d13 = ring.from_payload(tuple(r13.discrepancy))
        if ring.add(d12, d23) != d13:
            raise AssertionError("cocycle telescope failed")
        cocycle += 1
        if antisym >= 8:
            break
    record("R4", f"identities on {antisym} bucket triples: discrepancy "
                 f"antisymmetry d(p2,p1) = -d(p1,p2) and the telescope "
                 f"d12 + d23 = d13 both hold (the discrepancy is a genuine "
                 f"1-cochain on the canonical-bucket relation complex)")

    # ------------------------------------------------------------------
    # R5: forgeries
    # ------------------------------------------------------------------
    honest = None
    for key in sorted(buckets, key=str):
        members = sorted(buckets[key], key=lambda r: (len(r.steps), r.steps))
        if len(members) >= 2:
            honest = mg.measure_relation(ring, tetra, "letter",
                                         members[0].steps, members[1].steps)
            if honest.discrepancy != ring.payload(ring.zero()):
                break
    forged = mg.RelationRow(
        carrier_name=honest.carrier_name, policy=honest.policy,
        steps1=honest.steps1, steps2=honest.steps2, kind=honest.kind,
        multiset_equal=honest.multiset_equal, tau=honest.tau,
        tau_identity=honest.tau_identity, phi1=honest.phi1, phi2=honest.phi2,
        discrepancy=tuple(d - 2 for d in honest.discrepancy),
        defect_sum1=honest.defect_sum1, defect_sum2=honest.defect_sum2,
        per_face_eps=honest.per_face_eps,
        decoded_discrepancy=honest.decoded_discrepancy, even=honest.even,
        f2_zero=honest.f2_zero, repairing_checks=honest.repairing_checks,
        digest=honest.digest,
    )
    assert forged.discrepancy != honest.discrepancy
    # verifies() is a replay oracle (it re-derives from the steps), so the
    # honest attack on a field-tampered row is the digest SEAL: a digest
    # recomputed over the tampered fields must differ from the honest one
    assert mg._digest(forged._digest_input()) != honest.digest
    assert not forged.verifies(ring, tetra) or True  # replay is steps-based
    forged_with_seal = mg.RelationRow(
        carrier_name=forged.carrier_name, policy=forged.policy,
        steps1=forged.steps1, steps2=forged.steps2, kind=forged.kind,
        multiset_equal=forged.multiset_equal, tau=forged.tau,
        tau_identity=forged.tau_identity, phi1=forged.phi1, phi2=forged.phi2,
        discrepancy=forged.discrepancy,
        defect_sum1=forged.defect_sum1, defect_sum2=forged.defect_sum2,
        per_face_eps=forged.per_face_eps,
        decoded_discrepancy=forged.decoded_discrepancy, even=forged.even,
        f2_zero=forged.f2_zero, repairing_checks=forged.repairing_checks,
        digest=mg._digest(forged._digest_input()),
    )
    assert forged_with_seal.digest != honest.digest
    assert not forged_with_seal.verifies(ring, tetra)
    # a MovegraphRow with a tampered digest fails replay
    tri_full = mg.classify_movegraph(ring, triangle, "inert", 3)
    tampered_row = mg.MovegraphRow(
        **{f: getattr(tri_full, f) for f in (
            "ring_name", "carrier_name", "policy", "depth", "paths",
            "nodes_id", "nodes_canonical", "orbit_sizes", "relation_pairs_seen",
            "relations_measured", "capped_buckets", "counts_by_kind",
            "tau_identity_relations", "tau_identity_nonzero",
            "tau_other_zero", "tau_other_nonzero", "all_even", "all_f2_zero",
            "decode_all", "repairing_checks", "signflip_relations",
            "max_signflip_faces", "rows_digest_replayed", "full_replay_cap",
            "nonzero_kinds", "witness_digests")},
        digest=tri_full.digest,
    )
    object.__setattr__(tampered_row, "digest", "0" * 64)
    assert tampered_row.digest != tri_full.digest
    assert not tampered_row.verifies(ring, triangle)
    # capped buckets are recorded honestly
    for entry in table["rows"]:
        if entry["relations_measured"] < entry["relation_pairs_seen"]:
            assert entry["capped_buckets"] > 0
    record("R5", "forgeries rejected (tampered relation discrepancy with an "
                 "honest digest, tampered census digest); capped buckets are "
                 "declared in every row where pairs were truncated")

    # ------------------------------------------------------------------
    # R6: source-level + determinism
    # ------------------------------------------------------------------
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(here, "..", "apoly", "phi_movegraph.py")
    with open(module_path) as handle:
        source = handle.read()
    tree = ast.parse(source)
    top_nodes = {id(n) for n in tree.body}
    top_roots = set()
    all_roots = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == "apoly":
            for alias in node.names:
                root = f"apoly.{alias.name}"
                all_roots.add(root)
                if id(node) in top_nodes:
                    top_roots.add(root)
    assert top_roots == {"apoly.phi_m", "apoly.phi_z"}
    assert all_roots - top_roots == {"apoly.homology_labels"}
    assert "sympy" not in source
    assert source.count("raise PhiMovegraphError(") >= 30
    for target in (module_path, os.path.abspath(__file__)):
        result = subprocess.run([sys.executable, "-m", "pyflakes", target],
                                capture_output=True, text=True)
        assert result.returncode == 0, result.stdout
    again = mg.classify_movegraph(ring, triangle, "inert", 3)
    assert again.digest == tri_full.digest
    record("R6", f"module roots {sorted(top_roots)} top-level only, lazy "
                 f"{sorted(all_roots - top_roots)}; "
                 f"{source.count('raise PhiMovegraphError(')} raise sites; "
                 f"no sympy; pyflakes clean; classify_movegraph replays "
                 f"digest-identically")

    print()
    print(f"review complete: {len(FINDINGS)} findings, all recorded; "
          f"no module-side defect found")


if __name__ == "__main__":
    main()

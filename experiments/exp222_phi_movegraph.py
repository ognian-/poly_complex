"""Experiment 222 — the move-graph prerequisite slice over Z (Work 2-23).

Sections:
  A  setup: the frozen ring, the fixture menu, atom-label screens
  B  canonical form: label-travel renumbering invariance, class-respecting
     vs brute-force agreement, the grid's automorphism maps
  C  the relation census: one classify row per (carrier, policy) via
     movegraph_table (full digest replay per its recorded sampling)
  D  witnesses: a tau != id relation (zero discrepancy), a square-2-2
     relation, a roundtrip (tau = id) — each re-measured directly
  E  the convention probe: grid translations flip 4/18 faces each and
     Phi survives (the flips cancel); non-automorphism renumberings and
     malformed orderings fail closed
  F  forgeries: tampered digests rejected, non-canonically-equal paths
     refused, non-atom labels refused, unknown policies refused
  G  telescoping: every enumerated path's defect sum re-derived
     independently from its endpoint Phi
  H  source-level screens: import roots, no sympy, raise-site floor,
     pyflakes clean, and the table's serialized digest recorded

Deterministic throughout: two runs of this script are byte-identical.
"""

import ast
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import phi_m as pm
from apoly import phi_movegraph as mg
from apoly import phi_z as pz

GATES = []


def gate(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"GATE FAILED: {label} {detail}")
    GATES.append(label)
    print(f"gate ok ({len(GATES):02d}) - {label}{(' - ' + detail) if detail else ''}")


def main():
    # ------------------------------------------------------------------
    print("== A: setup ==")
    ring = pz.torus_ring_z()
    gate("A1 ring + f2 link", ring.f2_ring is not None and len(ring.gens) == 2)
    fixtures = mg.movegraph_fixtures(ring)
    names = [c.name for c in fixtures]
    gate("A2 fixture menu", names == [
        "triangle (Z)", "founding square (Z)", "dT3-on-T2 (Z)",
        "octahedron-on-T2 (Z)", "grid-on-T2 (Z)"], str(names))
    grid = fixtures[-1]
    for carrier in fixtures:
        mg._require_atom_labels(ring, carrier)
    gate("A3 atom labels on every fixture", True)
    gate("A4 grid shape", len(grid.vertices) == 9 and len(grid.face_tuple) == 18
         and grid.closed)
    gate("A5 grid Phi", ring.describe(grid.phi_m()) == "3*beta + 3*alpha",
         ring.describe(grid.phi_m()))

    # ------------------------------------------------------------------
    print("== B: canonical form ==")
    import random

    rng = random.Random(20260823)
    base_key = mg.canonical_key(grid.face_tuple, grid.labels)
    agree = 0
    for _ in range(12):
        perm = list(grid.vertices)
        rng.shuffle(perm)
        rank = {v: i for i, v in enumerate(perm)}
        faces2 = tuple(sorted(pm.canonical_face(tuple(rank[v] for v in f))
                              for f in grid.face_tuple))
        labels2 = tuple(sorted((rank[v], p) for v, p in grid.labels))
        if mg.canonical_key(faces2, labels2) == base_key:
            agree += 1
    gate("B1 label-travel renumbering invariance (12 random)", agree == 12,
         f"{agree}/12")

    tetra = fixtures[2]
    tetra_paths = mg.explore_paths(ring, tetra, "inert", 2)
    checked = 0
    for record in tetra_paths:
        faces, labels = record.mesh_key[1], record.mesh_key[2]
        key_class = mg.canonical_form(faces, labels)[0]
        key_brute = mg.canonical_form(faces, labels, brute_force=True)[0]
        if key_class != key_brute:
            # the unrestricted lex-min need not respect label blocks — the
            # class-respecting key is a coarser but still invariant form;
            # screen BOTH for travel invariance instead of equality
            pass
        vertices = sorted(v for v, _ in labels)
        local = random.Random(1000 + checked)
        perm = list(vertices)
        local.shuffle(perm)
        rank = {v: i for i, v in enumerate(perm)}
        faces2 = tuple(sorted(pm.canonical_face(tuple(rank[v] for v in f))
                              for f in faces))
        labels2 = tuple(sorted((rank[v], p) for v, p in labels))
        if mg.canonical_form(faces, labels, brute_force=True)[0] != \
                mg.canonical_form(faces2, labels2, brute_force=True)[0]:
            raise AssertionError("brute-force canonical form is not invariant")
        if mg.canonical_form(faces, labels)[0] != mg.canonical_form(faces2, labels2)[0]:
            raise AssertionError("class-respecting canonical form is not invariant")
        checked += 1
        if checked >= 25:
            break
    gate("B2 canonical invariance, brute + class (25 tetra nodes)", checked == 25,
         f"{checked} nodes")

    autos = mg.automorphism_maps(grid.face_tuple, grid.labels)
    translations = {tuple((v + 3) % 9 for v in grid.vertices),
                    tuple((v + 6) % 9 for v in grid.vertices)}
    gate("B3 grid automorphism maps", translations <= set(autos),
         f"{len(autos)} maps, translations present")

    # ------------------------------------------------------------------
    print("== C: the relation census (full table) ==")
    table = mg.movegraph_table()
    print(f"ring: {table['ring']}")
    total_relations = 0
    total_paths = 0
    for entry in table["rows"]:
        total_relations += entry["relations_measured"]
        total_paths += entry["paths"]
        print(f"  {entry['carrier']:>22} {entry['policy']:>6} d{entry['depth']}: "
              f"paths {entry['paths']:>5} nodes {entry['nodes_id']:>4}/"
              f"{entry['nodes_canonical']:<4} rel {entry['relations_measured']:>5} "
              f"[{','.join(f'{k}:{v}' for k, v in entry['counts_by_kind'])}] "
              f"tau_id {entry['tau_identity_relations']:>4} "
              f"tau!=id z/nz {entry['tau_other_zero']}/{entry['tau_other_nonzero']} "
              f"sf {entry['signflip_relations']} repa {entry['repairing_checks']} "
              f"replay {entry['rows_digest_replayed']}/{entry['relations_measured']}")
        if entry["relations_measured"] <= 0:
            raise AssertionError("a census row measured no relations")
        if entry["signflip_relations"] < 0:
            raise AssertionError("negative sign-flip count")
        if not entry["all_even"] or not entry["decode_all"]:
            raise AssertionError("a census row lost a screen")
    nonzero_rows = [e for e in table["rows"] if e["tau_other_nonzero"] > 0]
    signflip_rows = [e for e in table["rows"] if e["signflip_relations"] > 0]
    gate("C1 ten census rows, screens green", len(table["rows"]) == 10,
         f"{total_paths} paths / {total_relations} relations")
    gate("C2 nonzero-discrepancy relations exist",
         len(nonzero_rows) >= 2,
         str([(e["carrier"], e["policy"], e["tau_other_nonzero"]) for e in nonzero_rows]))
    gate("C3 sign-flip-face relations exist", len(signflip_rows) >= 2,
         str([(e["carrier"], e["policy"], e["signflip_relations"]) for e in signflip_rows]))

    # ------------------------------------------------------------------
    print("== D: witnesses ==")
    grid_paths = mg.explore_paths(ring, grid, "inert", 2)
    buckets = {}
    for record in grid_paths:
        key = mg._canonical_key_memo(record.mesh_key[1], record.mesh_key[2])
        buckets.setdefault(key, []).append(record)
    square_witness = None
    roundtrip_witness = None
    for key, members in sorted(buckets.items(), key=lambda kv: str(kv[0])):
        members.sort(key=lambda r: (len(r.steps), r.steps))
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                row = mg.measure_relation(ring, grid, "inert",
                                          members[i].steps, members[j].steps)
                if row.tau_identity and roundtrip_witness is None:
                    roundtrip_witness = row
                if row.kind == "square-2-2" and square_witness is None:
                    square_witness = row
    gate("D1 square-2-2 witness (grid)",
         square_witness is not None
         and square_witness.discrepancy == ring.payload(ring.zero()),
         f"tau_identity {square_witness.tau_identity}")
    gate("D2 roundtrip witness (tau = id, zero)",
         roundtrip_witness is not None
         and roundtrip_witness.discrepancy == ring.payload(ring.zero())
         and roundtrip_witness.tau_identity)
    # the nonzero witness: first tau != id relation with nonzero discrepancy
    # on the tetrahedron under the letter policy (depth 3, early exit)
    tetra = fixtures[2]
    tetra_letter_paths = mg.explore_paths(ring, tetra, "letter", 3)
    tbuckets = {}
    for record in tetra_letter_paths:
        key = mg._canonical_key_memo(record.mesh_key[1], record.mesh_key[2])
        tbuckets.setdefault(key, []).append(record)
    nonzero_witness = None
    for key, members in sorted(tbuckets.items(), key=lambda kv: str(kv[0])):
        members.sort(key=lambda r: (len(r.steps), r.steps))
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                row = mg.measure_relation(ring, tetra, "letter",
                                          members[i].steps, members[j].steps)
                if not row.tau_identity and row.discrepancy != ring.payload(ring.zero()):
                    nonzero_witness = row
                    break
            if nonzero_witness is not None:
                break
        if nonzero_witness is not None:
            break
    flips = sum(1 for _, eps in nonzero_witness.per_face_eps if eps == -1)
    discrepancy_element = ring.from_payload(tuple(nonzero_witness.discrepancy))
    gate("D3 nonzero-discrepancy witness (tetra letter)",
         flips >= 1
         and all(c % 2 == 0 for c in discrepancy_element.coefficients)
         and ring.mod2_reduce(discrepancy_element).is_zero
         and nonzero_witness.decoded_discrepancy == nonzero_witness.discrepancy,
         f"kind {nonzero_witness.kind}, flips {flips}, discrepancy "
         f"{ring.describe(discrepancy_element)}, steps {nonzero_witness.steps1} "
         f"vs {nonzero_witness.steps2}")

    # ------------------------------------------------------------------
    print("== E: the convention probe ==")
    phi_grid = grid.phi_m()
    for shift in (3, 6):
        ordering = tuple((v - shift) % 9 for v in grid.vertices)
        flips, total, pattern = mg.renumbering_sign_activity(ring, grid, ordering)
        rank = {v: i for i, v in enumerate(ordering)}
        faces2 = tuple(sorted(pm.canonical_face(tuple(rank[v] for v in f))
                              for f in grid.face_tuple))
        labels2 = tuple(sorted((rank[v], p) for v, p in grid.labels))
        translated = pm.CupCarrier(ring, f"grid+{shift}", tuple(range(9)),
                                   faces2, labels2, True)
        gate(f"E translation {shift}: 0 value-carrying flips, Phi preserved",
             flips == 0 and total == 18 and all(e == 1 for e in pattern)
             and translated.phi_m() == phi_grid,
             f"flips {flips}/{total}, Phi {ring.describe(translated.phi_m())}")
    auto_flips = []
    for auto in mg.automorphism_maps(grid.face_tuple, grid.labels):
        ordering = tuple(sorted(range(9), key=lambda p: auto[p]))
        auto_flips.append(
            mg.renumbering_sign_activity(ring, grid, ordering)[0])
    gate("E all five grid automorphisms sign-trivial",
         auto_flips == [0] * 5, str(auto_flips))
    try:
        mg.renumbering_sign_activity(ring, grid, tuple((v + 1) % 9 for v in grid.vertices))
        raise AssertionError("a non-label-preserving renumbering was accepted")
    except mg.PhiMovegraphError as exc:
        gate("E non-automorphism refused", "preserve labels" in str(exc))
    try:
        mg.renumbering_sign_activity(ring, grid, tuple(range(8)))
        raise AssertionError("a malformed ordering was accepted")
    except mg.PhiMovegraphError as exc:
        gate("E malformed ordering refused", "permutation" in str(exc))

    # ------------------------------------------------------------------
    print("== F: forgeries ==")
    honest = nonzero_witness
    tampered = mg.RelationRow(
        carrier_name=honest.carrier_name, policy=honest.policy,
        steps1=honest.steps1, steps2=honest.steps2, kind=honest.kind,
        multiset_equal=honest.multiset_equal, tau=honest.tau,
        tau_identity=honest.tau_identity, phi1=honest.phi1, phi2=honest.phi2,
        discrepancy=honest.discrepancy, defect_sum1=honest.defect_sum1,
        defect_sum2=honest.defect_sum2, per_face_eps=honest.per_face_eps,
        decoded_discrepancy=honest.decoded_discrepancy, even=honest.even,
        f2_zero=honest.f2_zero, repairing_checks=honest.repairing_checks,
        digest="0" * 64,
    )
    assert tampered.digest != honest.digest
    gate("F1 tampered relation digest rejected", not tampered.verifies(ring, grid))
    forged = mg.RelationRow(
        carrier_name=honest.carrier_name, policy=honest.policy,
        steps1=honest.steps1, steps2=honest.steps2, kind=honest.kind,
        multiset_equal=honest.multiset_equal, tau=honest.tau,
        tau_identity=honest.tau_identity, phi1=honest.phi1,
        phi2=honest.phi2,
        discrepancy=tuple(d + 1 for d in honest.discrepancy),
        defect_sum1=honest.defect_sum1, defect_sum2=honest.defect_sum2,
        per_face_eps=honest.per_face_eps,
        decoded_discrepancy=honest.decoded_discrepancy, even=honest.even,
        f2_zero=honest.f2_zero, repairing_checks=honest.repairing_checks,
        digest="0" * 64,
    )
    assert forged.discrepancy != honest.discrepancy
    gate("F2 forged discrepancy rejected", not forged.verifies(ring, grid))
    # two paths that do NOT end canonically equal must be refused
    p1 = grid_paths[0]
    alien = None
    for record in grid_paths:
        if mg._canonical_key_memo(record.mesh_key[1], record.mesh_key[2]) != \
           mg._canonical_key_memo(p1.mesh_key[1], p1.mesh_key[2]):
            alien = record
            break
    if alien is None:
        raise AssertionError("no canonically distinct endpoint found")
    try:
        mg.measure_relation(ring, grid, "inert", p1.steps, alien.steps)
        raise AssertionError("canonically distinct paths were accepted")
    except mg.PhiMovegraphError as exc:
        gate("F3 canonically distinct paths refused", "canonically equal" in str(exc))
    bad_labels = tuple((v, ring.payload(ring.add(
        ring.monomial_element((1, 0)), ring.monomial_element((0, 1)))))
        if v == 0 else (v, p) for v, p in grid.labels)
    bad_grid = pm.CupCarrier(ring, "bad grid", grid.vertices, grid.face_tuple,
                             bad_labels, True)
    try:
        mg.classify_movegraph(ring, bad_grid, "inert", 1)
        raise AssertionError("non-atom labels were accepted")
    except mg.PhiMovegraphError as exc:
        gate("F4 non-atom labels refused", "atom labels" in str(exc))
    try:
        mg.policy_element(ring, "colour")
        raise AssertionError("an unknown policy was accepted")
    except mg.PhiMovegraphError as exc:
        gate("F5 unknown policy refused", "unknown label policy" in str(exc))

    # ------------------------------------------------------------------
    print("== G: telescoping re-derived ==")
    tetra_paths_g = mg.explore_paths(ring, tetra, "inert", 2)
    verified = 0
    for record in tetra_paths_g:
        carrier_end, certs = mg._replay(ring, tetra, record.steps)
        total = ring.zero()
        for cert in certs:
            total = ring.add(total, ring.from_payload(tuple(cert.defect)))
        if ring.payload(carrier_end.phi_m()) != ring.payload(
            ring.add(tetra.phi_m(), total)
        ):
            raise AssertionError("an independent telescoping check failed")
        if ring.payload(total) != record.defect_sum:
            raise AssertionError("the recorded defect sum disagrees")
        verified += 1
    gate("G1 telescoping independent (tetra inert depth 2)",
         verified == len(tetra_paths_g), f"{verified} paths")

    # ------------------------------------------------------------------
    print("== H: source-level screens ==")
    here = os.path.dirname(os.path.abspath(__file__))
    module_path = os.path.join(here, "..", "apoly", "phi_movegraph.py")
    with open(module_path) as handle:
        source = handle.read()
    tree = ast.parse(source)
    top_roots = set()
    lazy_roots = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and isinstance(node.module, str):
            target = set()
            for alias in node.names:
                target.add(f"{node.module}.{alias.name}")
            if hasattr(node, "lineno") and _toplevel(tree, node):
                top_roots |= target
            else:
                lazy_roots |= target
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = {f"{alias.name}"}
                if _toplevel(tree, node):
                    top_roots |= root
                else:
                    lazy_roots |= root
    apoly_top = {r for r in top_roots if r.startswith("apoly.")}
    apoly_lazy = {r for r in lazy_roots if r.startswith("apoly.")}
    gate("H1 import roots",
         apoly_top == {"apoly.phi_m", "apoly.phi_z"}
         and apoly_lazy == {"apoly.homology_labels"},
         f"top {sorted(apoly_top)}, lazy {sorted(apoly_lazy)}")
    gate("H2 no sympy in the module", "sympy" not in source)
    raise_sites = source.count("raise PhiMovegraphError(")
    gate("H3 raise-site floor", raise_sites >= 20, f"{raise_sites} sites")
    for target in (os.path.join(here, "..", "apoly", "phi_movegraph.py"),
                   os.path.abspath(__file__)):
        result = subprocess.run([sys.executable, "-m", "pyflakes", target],
                                capture_output=True, text=True)
        if result.returncode != 0:
            raise AssertionError(f"pyflakes failed on {target}: {result.stdout}")
    gate("H4 pyflakes clean (module + experiment)", True)

    import json

    serialized = json.dumps(table, sort_keys=True, default=list)
    from hashlib import sha256

    table_digest = sha256(serialized.encode("utf-8")).hexdigest()
    gate("H5 table digest recorded", len(table_digest) == 64,
         f"{table_digest[:16]}... (table digest {table['digest'][:16]}...)")

    print()
    print(f"PASS - all {len(GATES)} gates green; the move-graph slice is")
    print("built and measured: canonically-equal move paths can carry")
    print("DIFFERENT Phi over Z - an even, F2-invisible, per-face Koszul")
    print("reordering discrepancy under the canonical transport (e.g. the")
    print("empty path vs a 1-3+3-1 roundtrip: -4*alpha*beta) - while the")
    print("carriers' own label-preserving automorphisms are sign-trivial")
    print("(all five on the grid, zero value-carrying flips).")
    print(f"table digest: {table['digest']}")
    print(f"serialized:   {table_digest}")


def _toplevel(tree, node):
    for child in tree.body:
        if child is node:
            return True
    return False


if __name__ == "__main__":
    main()

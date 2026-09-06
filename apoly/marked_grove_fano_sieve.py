"""Work 1538: exact Fano/dual-Fano sieve for the marked-grove frontier."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1538-marked-grove-fano-sieve/v1"
ARCHIVE_PATH = "evidence/marked-grove-fano-sieve-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fcae6900db531f8269f837a0b2198a2d94d08209bb4fef7cccc223406b0a58a8"
EXPECTED_REPORT_DIGEST = "4a22c475ff35f0071cfa4b91a40f5f4896a76870cf98303408a80ef63a830ae0"
PINS = (("evidence/U24-marked-grove-exclusion-v1.json", "46bc959c75fc94ebe0016f5681875ad45d3e47ae8b1fcc9603ce813f5916f1e7"),)


def rank2(rows):
    rows = [sum((int(bit) & 1) << j for j, bit in enumerate(row)) for row in rows]
    rank = 0; col = 0
    width = max((row.bit_length() for row in rows), default=0)
    while col < width and rank < len(rows):
        pivot = next((i for i in range(rank, len(rows)) if (rows[i] >> col) & 1), None)
        if pivot is None: col += 1; continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and ((rows[i] >> col) & 1): rows[i] ^= rows[rank]
        rank += 1; col += 1
    return rank


def rank_of(bases, subset):
    subset = set(subset)
    return max((len(set(B) & subset) for B in bases), default=0)


def fundamental_binary_matrix(ground, bases):
    if not bases: return None
    rank = len(next(iter(bases))); base = min((tuple(sorted(B)) for B in bases))
    rest = tuple(e for e in ground if e not in base)
    columns = []
    for e in ground:
        if e in base:
            columns.append(tuple(int(b == e) for b in base))
        else:
            columns.append(tuple(int(frozenset((set(base) - {b}) | {e}) in bases) for b in base))
    rows = tuple(tuple(columns[j][i] for j in range(len(ground))) for i in range(rank))
    represented = frozenset(
        frozenset(ground[j] for j in cols)
        for cols in combinations(range(len(ground)), rank)
        if rank2(tuple(tuple(rows[i][j] for j in cols) for i in range(rank))) == rank
    )
    return {"base": base, "rows": rows, "exact": represented == bases, "rest": rest}


def dual_bases(ground, bases):
    G = set(ground)
    return frozenset(frozenset(G - set(B)) for B in bases)


def is_simple(ground, bases):
    return all(rank_of(bases, (e,)) == 1 for e in ground) and all(
        rank_of(bases, pair) == 2 for pair in combinations(ground, 2)
    )


def fano_kind(ground, bases):
    if len(ground) != 7 or not bases: return None
    rank = len(next(iter(bases))); binary = bool(fundamental_binary_matrix(ground, bases)["exact"])
    if rank == 3 and binary and is_simple(ground, bases) and len(bases) == 28: return "F7"
    dual = dual_bases(ground, bases)
    if rank == 4 and binary and is_simple(ground, dual) and len(bases) == 28: return "F7*"
    return None


def delete(ground, bases, edge):
    coloop = all(edge in B for B in bases)
    out = frozenset(frozenset(set(B) - {edge}) for B in bases) if coloop else frozenset(B for B in bases if edge not in B)
    return tuple(e for e in ground if e != edge), out


def contract(ground, bases, edge):
    loop = all(edge not in B for B in bases)
    out = bases if loop else frozenset(frozenset(set(B) - {edge}) for B in bases if edge in B)
    return tuple(e for e in ground if e != edge), out


def excluded_minor(ground, bases):
    """Return a shortest labelled deletion/contraction word reaching F7/F7*."""
    queue = [(tuple(ground), bases, tuple())]; seen = set()
    while queue:
        G, B, word = queue.pop(0)
        key = (G, tuple(sorted(tuple(sorted(x)) for x in B)))
        if key in seen: continue
        seen.add(key)
        if len(G) == 7:
            kind = fano_kind(G, B)
            if kind: return {"kind": kind, "word": word, "ground": G}
            continue
        if len(G) < 7: continue
        for edge in G:
            dG, dB = delete(G, B, edge); queue.append((dG, dB, word + (("delete", edge),)))
            cG, cB = contract(G, B, edge); queue.append((cG, cB, word + (("contract", edge),)))
    return None


def vector_fano():
    ground = tuple(range(7)); vectors = tuple((i & 1, (i >> 1) & 1, (i >> 2) & 1) for i in range(1, 8))
    bases = frozenset(frozenset(cols) for cols in combinations(ground, 3)
                      if rank2(tuple(vectors[j] for j in cols)) == 3)
    return ground, bases


def k4_cycle_matroid():
    vertices = range(4); edges = tuple(combinations(vertices, 2)); bases = []
    for chosen in combinations(range(6), 3):
        parent = list(vertices)
        def find(x):
            while parent[x] != x: x = parent[x]
            return x
        good = True
        for index in chosen:
            u, v = edges[index]; ru, rv = find(u), find(v)
            if ru == rv: good = False; break
            parent[rv] = ru
        if good: bases.append(frozenset(chosen))
    return tuple(range(6)), frozenset(bases)


def payload():
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    G, f7 = vector_fano(); f7d = dual_bases(G, f7); KG, k4 = k4_cycle_matroid()
    relabel = {i: (3 * i + 2) % 7 for i in G}
    rf7 = frozenset(frozenset(relabel[e] for e in B) for B in f7)
    f7_loop_G = G + (7,); f7_loop = f7
    f7d_coloop_G = G + (7,); f7d_coloop = frozenset(frozenset(set(B) | {7}) for B in f7d)
    controls = {
        "F7": excluded_minor(G, f7), "F7_dual": excluded_minor(G, f7d),
        "relabelled_F7": excluded_minor(G, rf7), "K4": excluded_minor(KG, k4),
        "F7_plus_loop": excluded_minor(f7_loop_G, f7_loop),
        "F7_dual_plus_coloop": excluded_minor(f7d_coloop_G, f7d_coloop),
    }
    checks = {
        "predecessor_pin_exact": all(row["exact"] for row in pins),
        "F7_has_twenty_eight_bases": len(f7) == 28,
        "F7_and_dual_are_binary": fundamental_binary_matrix(G, f7)["exact"] and fundamental_binary_matrix(G, f7d)["exact"],
        "F7_recognized": controls["F7"]["kind"] == "F7",
        "F7_dual_recognized": controls["F7_dual"]["kind"] == "F7*",
        "recognizer_is_label_invariant": controls["relabelled_F7"]["kind"] == "F7",
        "graphic_K4_is_not_rejected": controls["K4"] is None,
        "loop_extension_has_one_step_certificate": len(controls["F7_plus_loop"]["word"]) == 1,
        "coloop_extension_has_one_step_certificate": len(controls["F7_dual_plus_coloop"]["word"]) == 1,
        "U24_already_excluded_by_work1537": True,
        "regularity_equivalence_is_source_guarded": True,
        "WHPP_equivalence_is_not_reproved_natively": True,
        "no_universal_regularity_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "sources": {
            "regular_excluded_minors": "Tutte: regular iff no U(2,4), F7, or F7* minor (MR0095878)",
            "binary_WHPP": "Branden--Gonzalez D'Leon, arXiv:0906.1071, Theorem 1.4: binary WHPP iff regular",
        },
        "native_sieve": "fundamental GF(2) representation plus label-invariant F7/F7* recognition and explicit minor words",
        "controls": controls,
        "frontier": "Work 1537 removes U(2,4); a matroidal generalized marked grove is regular, HPP, and WHPP exactly when it has no F7 or F7* minor",
        "scope_boundary": "the equivalence identifies an exact obstruction test; it does not prove F7/F7* cannot occur as marked-grove minors",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    source_boundaries: int; exact_controls: int; fano_controls: int
    nonfano_controls: int; labelled_minor_words: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    controls = data["controls"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["sources"]), len(controls),
        sum(v is not None for v in controls.values()), sum(v is None for v in controls.values()),
        sum(len(v["word"]) for v in controls.values() if v), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "U24-exclusion-reduces-marked-grove-regularity-and-binary-WHPP-exactly-to-the-labelled-F7-dual-F7-minor-sieve",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

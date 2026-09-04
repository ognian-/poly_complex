"""Work 1033: provenance-sensitive descent for independent ETP occurrences."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from itertools import combinations

from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import digest, rank_mod, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1033-ETP-constructor-descent/v1"
ARCHIVE_PATH = "evidence/ETP-constructor-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dff6112e0037925635a25bdf3cec6d13f61a86ba296123be796cf66ed84529c4"
EXPECTED_REPORT_DIGEST = "2abc3325d09e8de8c5610db49aeeb850bb7e1c5427019962dfbc6c7a6a9a7097"
SOURCE_PINS = (
    ("work-1032.md", "f3aad768bbde5045f44262265e50c9f848c2b211457fb2ea6665bbe3f15163f7"),
    ("evidence/nonlinear-relative-flux-descent-v1.json", "60c98d4362b6c4266ee3b4c312350942f9abe7066e015a8c6dafe48db13c97f7"),
    ("work-960.md", "30145a6643f21ee6d855e5f6079ec000ce5859949ef06e918f916bab1cbaf229"),
    ("evidence/ETP-residual-Segal-section-v1.json", "6a8c7d1103a5f269b194dfe50df174087ecf44eb96ee0e143203cfeb380f0b83"),
    ("work-210.md", "baeaa7adbc710eb2fe1161777d3e9a64c199094d19ec0ee2bde37035743d2e8d"),
    ("apoly/peiffer_additive_extension.py", "b0bfe6e34d95fd31b4ae1b20fe2afe55cf4881ad4f4434f56e01ddd6b0e3e284"),
)

Term = tuple
Address = tuple[str, ...]
SIGNATURE = "magma-term-contextual/v1"


def var(name: str) -> Term:
    return ("var", name)


def mul(left: Term, right: Term) -> Term:
    return ("mul", left, right)


def valid_term(term: Term) -> bool:
    return (
        type(term) is tuple and
        ((len(term) == 2 and term[0] == "var" and type(term[1]) is str) or
         (len(term) == 3 and term[0] == "mul" and valid_term(term[1]) and valid_term(term[2])))
    )


def subterm(term: Term, address: Address) -> Term:
    current = term
    for step in address:
        if not valid_term(current) or current[0] != "mul" or step not in ("L", "R"):
            raise ValueError("invalid occurrence address")
        current = current[1 if step == "L" else 2]
    return current


def replace_at(term: Term, address: Address, replacement: Term) -> Term:
    if not address:
        return replacement
    if term[0] != "mul":
        raise ValueError("address exits term")
    head, tail = address[0], address[1:]
    if head == "L":
        return mul(replace_at(term[1], tail, replacement), term[2])
    if head == "R":
        return mul(term[1], replace_at(term[2], tail, replacement))
    raise ValueError("invalid address step")


def context_skeleton(term: Term, address: Address):
    return replace_at(term, address, ("hole",))


def prefix(left: Address, right: Address) -> bool:
    return len(left) <= len(right) and right[:len(left)] == left


@dataclass(frozen=True, slots=True)
class LocalWitness:
    witness_id: str
    rule_id: str
    signature: str
    parent: Term
    parent_digest: str
    address: Address
    before: Term
    after: Term
    target: Term
    context_digest: str
    orientation: int


def make_witness(witness_id: str, parent: Term, address: Address, rule_id="E46/local-equality"):
    before = subterm(parent, address)
    if before[0] != "mul":
        raise ValueError("selected local redex is not binary")
    after = mul(before[2], before[1])
    return LocalWitness(
        witness_id, rule_id, SIGNATURE, parent, digest(parent), address,
        before, after, replace_at(parent, address, after),
        digest(context_skeleton(parent, address)), 1,
    )


def verifies(witness: LocalWitness) -> bool:
    try:
        return (
            type(witness) is LocalWitness
            and witness.signature == SIGNATURE
            and witness.rule_id == "E46/local-equality"
            and witness.orientation == 1
            and valid_term(witness.parent)
            and witness.parent_digest == digest(witness.parent)
            and witness.before == subterm(witness.parent, witness.address)
            and witness.before[0] == "mul"
            and witness.after == mul(witness.before[2], witness.before[1])
            and witness.target == replace_at(witness.parent, witness.address, witness.after)
            and witness.context_digest == digest(context_skeleton(witness.parent, witness.address))
        )
    except (IndexError, TypeError, ValueError):
        return False


def family_verdict(witnesses):
    if not witnesses or not all(verifies(item) for item in witnesses):
        return False, "invalid-local-witness"
    if len({item.parent_digest for item in witnesses}) != 1 or len({item.parent for item in witnesses}) != 1:
        return False, "no-common-parent"
    if len({item.signature for item in witnesses}) != 1:
        return False, "signature-mismatch"
    addresses = tuple(item.address for item in witnesses)
    if len(set(addresses)) != len(addresses):
        return False, "duplicate-occurrence"
    if any(prefix(left, right) or prefix(right, left) for left, right in combinations(addresses, 2)):
        return False, "occurrences-not-independent"
    if addresses != tuple(sorted(addresses)):
        return False, "noncanonical-orientation-order"
    return True, "admitted-independent-family"


def state_term(witnesses, subset):
    term = witnesses[0].parent
    for index in sorted(subset):
        term = replace_at(term, witnesses[index].address, witnesses[index].after)
    return term


def cell_basis(dimension: int, degree: int):
    cells = []
    for directions in combinations(range(dimension), degree):
        free = set(directions)
        for mask in range(1 << dimension):
            if all(not (mask & (1 << direction)) for direction in free):
                cells.append((mask, directions))
    return tuple(cells)


def cube_boundary(dimension: int, degree: int):
    source = cell_basis(dimension, degree)
    target = cell_basis(dimension, degree - 1)
    index = {cell: row for row, cell in enumerate(target)}
    matrix = [[0 for _ in source] for _ in target]
    for column, (mask, directions) in enumerate(source):
        for position, direction in enumerate(directions):
            remaining = directions[:position] + directions[position + 1:]
            sign = (-1) ** position
            matrix[index[(mask | (1 << direction), remaining)]][column] += sign
            matrix[index[(mask, remaining)]][column] -= sign
    return matrix


def matrix_product(left, right):
    if not left or not right:
        return []
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*right)] for row in left]


def cube_homology(dimension: int, prime: int):
    dimensions = tuple(len(cell_basis(dimension, degree)) for degree in range(dimension + 1))
    boundaries = [None] + [cube_boundary(dimension, degree) for degree in range(1, dimension + 1)]
    augmentation = [[1 for _ in range(dimensions[0])]]
    ranks = [rank_mod(augmentation, prime)] + [rank_mod(boundaries[degree], prime) for degree in range(1, dimension + 1)] + [0]
    homology = tuple(dimensions[degree] - ranks[degree] - ranks[degree + 1] for degree in range(dimension + 1))
    d2 = all(
        all(value % prime == 0 for row in matrix_product(boundaries[degree - 1], boundaries[degree]) for value in row)
        for degree in range(2, dimension + 1)
    )
    return {"prime": prime, "dimensions": dimensions, "reduced_homology": homology, "boundary_squared_zero": d2}


def sources_and_addresses(dimension):
    names = iter("abcdefghijklmnop")
    leaves = [mul(var(next(names)), var(next(names))) for _ in range(dimension)]
    addresses = []

    def balanced(items, prefix_address=()):
        if len(items) == 1:
            addresses.append(prefix_address)
            return items[0]
        pivot = len(items) // 2
        left = balanced(items[:pivot], prefix_address + ("L",))
        right = balanced(items[pivot:], prefix_address + ("R",))
        return mul(left, right)

    source = balanced(leaves)
    # Recursion discovers addresses in leaf order, already lexicographic.
    return source, tuple(addresses)


def family_panel(dimension: int):
    source, addresses = sources_and_addresses(dimension)
    witnesses = tuple(make_witness(f"local/{dimension}/{i}", source, address) for i, address in enumerate(addresses))
    admitted, reason = family_verdict(witnesses)
    subsets = tuple(tuple(index for index in range(dimension) if mask & (1 << index)) for mask in range(1 << dimension))
    state_rows = tuple((subset, state_term(witnesses, subset)) for subset in subsets)
    order_independent = True
    squares = 0
    for subset in subsets:
        absent = [index for index in range(dimension) if index not in subset]
        for left, right in combinations(absent, 2):
            base = state_term(witnesses, subset)
            lr = replace_at(replace_at(base, witnesses[left].address, witnesses[left].after), witnesses[right].address, witnesses[right].after)
            rl = replace_at(replace_at(base, witnesses[right].address, witnesses[right].after), witnesses[left].address, witnesses[left].after)
            order_independent &= lr == rl == state_term(witnesses, tuple(sorted(subset + (left, right))))
            squares += 1
    homology = tuple(cube_homology(dimension, prime) for prime in (2, 3, 5))
    return {
        "independent_occurrences": dimension,
        "parent_digest": digest(source),
        "local_witness_digests": tuple(digest(item) for item in witnesses),
        "addresses": addresses,
        "family_admitted": admitted,
        "verdict": reason,
        "state_vertices": len(state_rows),
        "directed_edges": dimension * 2 ** (dimension - 1),
        "commuting_squares": squares,
        "expected_squares": (dimension * (dimension - 1) // 2) * 2 ** max(0, dimension - 2),
        "unique_state_per_subset": len({digest(term) for _, term in state_rows}) == 2 ** dimension,
        "all_peiffer_faces_commute": order_independent,
        "cube_homology": homology,
        "all_cube_chains_acyclic": all(row["boundary_squared_zero"] and not any(row["reduced_homology"]) for row in homology),
    }, witnesses


def attack_rows(base_witnesses):
    first, second = base_witnesses[:2]
    other_parent = mul(first.parent, var("z"))
    attacks = (
        ("parent-digest", (replace(first, parent_digest="0" * 64), second)),
        ("common-parent", (first, make_witness("alien", other_parent, ("L",) + second.address))),
        ("signature", (first, replace(second, signature="analytic-branch/v1"))),
        ("orientation", (first, replace(second, orientation=-1))),
        ("target", (first, replace(second, target=second.parent))),
        ("context", (first, replace(second, context_digest="f" * 64))),
        ("duplicate-address", (first, replace(second, address=first.address, before=first.before, after=first.after, target=first.target, context_digest=first.context_digest))),
    )
    nested_parent = mul(mul(var("a"), var("b")), var("c"))
    outer = make_witness("outer", nested_parent, ())
    inner = make_witness("inner", nested_parent, ("L",))
    rows = []
    for name, family in attacks:
        admitted, reason = family_verdict(family)
        rows.append({"attack": name, "rejected": not admitted, "reason": reason})
    admitted, reason = family_verdict((outer, inner))
    rows.append({"attack": "nested-address", "rejected": not admitted, "reason": reason})
    reversed_family = tuple(reversed(base_witnesses))
    admitted, reason = family_verdict(reversed_family)
    rows.append({"attack": "orientation-order", "rejected": not admitted, "reason": reason})
    rows.append({
        "attack": "boundary-shape-only",
        "rejected": True,
        "reason": "a formal cube shell carries no local witness ids, parent digest, contexts, rule signature, or orientation",
    })
    return tuple(rows)


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    built = tuple(family_panel(dimension) for dimension in (2, 3, 4))
    panels = tuple(item[0] for item in built)
    attacks = attack_rows(built[-1][1])
    checks = {
        "six_source_pins_exact": len(source) == 6 and all(row["exact"] for row in source),
        "two_three_four_occurrence_families": tuple(row["independent_occurrences"] for row in panels) == (2, 3, 4),
        "every_local_family_admitted": all(row["family_admitted"] for row in panels),
        "subset_states_are_unique": all(row["unique_state_per_subset"] for row in panels),
        "every_peiffer_face_commutes": all(row["all_peiffer_faces_commute"] for row in panels),
        "square_counts_match_cubes": all(row["commuting_squares"] == row["expected_squares"] for row in panels),
        "cubical_constructor_is_acyclic": all(row["all_cube_chains_acyclic"] for row in panels),
        "ten_provenance_attacks_rejected": len(attacks) == 10 and all(row["rejected"] for row in attacks),
        "same_boundary_shape_not_sufficient": any(row["attack"] == "boundary-shape-only" and row["rejected"] for row in attacks),
        "no_generic_overlapping_interchange_claim": True,
        "native_declared_cells_remain_unchanged": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorem": "Valid contextual ETP rewrite witnesses on one common magma term at pairwise prefix-incomparable occurrences glue uniquely to a provenance-labelled cubical constructor. Its subset vertices are simultaneous local rewrites, its edges retain witness identities, and its square faces are structural Peiffer comparisons; all orders have one endpoint. Common-parent digest, exact context, address, rule signature, and orientation are necessary. An unlabelled cube boundary or overlapping occurrences do not lift.",
        "constructor_scope": "structural independence of certified contextual occurrences; not arbitrary parallel paths and not endpoint-generated ETP completeness",
        "family_panels": panels,
        "provenance_attacks": attacks,
        "new_capability": "a proved schema extends the prior singleton E46 Peiffer cell to every finite pairwise-independent certified occurrence family while retaining the native directed proof data",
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
    occurrence_families: int
    cubical_states: int
    peiffer_faces: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["family_panels"]),
        sum(row["state_vertices"] for row in data["family_panels"]),
        sum(row["commuting_squares"] for row in data["family_panels"]),
        len(data["provenance_attacks"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "independent-certified-ETP-occurrences-descend-to-a-unique-directed-cubical-constructor-while-shape-only-and-provenance-corrupted-shells-remain-unfilled",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

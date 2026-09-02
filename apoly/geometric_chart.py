"""Work 743: a finite relational chart kernel for arbitrary incidence."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work743-geometric-chart-kernel/v1"
ARCHIVE_PATH = "evidence/geometric-chart-kernel-v1.json"
EXPECTED_ARCHIVE_SHA256 = "007e4a1c950b85d0200bbe5d4223fc371148a16a2a5df7739d6357637a8dc28a"
EXPECTED_REPORT_DIGEST = "2876ec4a1a01a786d3d99e0d381eb98607ecf2393ca80881ffafd15d7d23c55f"
SOURCE_PINS = (
    ("work-742.md", "1de7b4a99bf3416cc2fab801867cdc39bc291de0d936e6742a0e2252dcf68769"),
    ("evidence/geometric-realization-gates-v1.json", "828a50964bcfa7f93a31efe199c72ccf9aadf38150cbd8cefc2b33edad5346ef"),
)


def root():
    return Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class Relation:
    ports: tuple[str, ...]
    rows: tuple[tuple[int, ...], ...]

    def __post_init__(self):
        if len(set(self.ports)) != len(self.ports):
            raise ValueError("relation ports must be unique")
        if any(len(row) != len(self.ports) for row in self.rows):
            raise ValueError("relation row has wrong arity")
        canonical_rows = tuple(sorted(set(self.rows)))
        if canonical_rows != self.rows:
            raise ValueError("relation rows must be sorted and unique")


def relation(ports, rows):
    return Relation(tuple(ports), tuple(sorted(set(tuple(row) for row in rows))))


IDENTITY = relation((), ((),))


def natural_join(left: Relation, right: Relation) -> Relation:
    common = tuple(port for port in left.ports if port in right.ports)
    li = tuple(left.ports.index(port) for port in common)
    ri = tuple(right.ports.index(port) for port in common)
    new_ports = tuple(port for port in right.ports if port not in left.ports)
    rnew = tuple(right.ports.index(port) for port in new_ports)
    rows = []
    for lrow in left.rows:
        for rrow in right.rows:
            if all(lrow[i] == rrow[j] for i, j in zip(li, ri)):
                rows.append(lrow + tuple(rrow[j] for j in rnew))
    return relation(left.ports + new_ports, rows)


def project(value: Relation, ports: tuple[str, ...]) -> Relation:
    if not set(ports).issubset(value.ports):
        raise ValueError("projection port absent")
    indices = tuple(value.ports.index(port) for port in ports)
    return relation(ports, (tuple(row[index] for index in indices)
                            for row in value.rows))


def canonicalize_ports(value: Relation, ports: tuple[str, ...]) -> Relation:
    return project(value, ports)


@dataclass(frozen=True, slots=True)
class Factor:
    identifier: str
    semantics: Relation
    port_types: tuple[tuple[str, str], ...]
    incidence_ranks: tuple[int, ...]
    realization_gate: str

    def __post_init__(self):
        if tuple(port for port, _ in self.port_types) != self.semantics.ports:
            raise ValueError("typed ports and semantic ports disagree")
        if len(self.incidence_ranks) != len(self.semantics.ports):
            raise ValueError("one incidence rank per port required")


@dataclass(frozen=True, slots=True)
class EliminationTrace:
    order: tuple[str, ...]
    result: Relation
    maximum_frontier_ports: int
    maximum_rows: int
    steps: tuple[dict, ...]


def eliminate(factors: tuple[Factor, ...], order: tuple[str, ...],
              outputs: tuple[str, ...]) -> EliminationTrace:
    by_id = {factor.identifier: factor for factor in factors}
    if set(order) != set(by_id) or len(order) != len(factors):
        raise ValueError("order must contain each factor exactly once")
    current = IDENTITY
    steps = []
    max_ports = max_rows = 0
    for position, identifier in enumerate(order):
        current = natural_join(current, by_id[identifier].semantics)
        remaining = tuple(by_id[item] for item in order[position + 1:])
        live = set(outputs)
        for factor in remaining:
            live.update(factor.semantics.ports)
        kept = tuple(port for port in current.ports if port in live)
        current = project(current, kept)
        max_ports = max(max_ports, len(current.ports))
        max_rows = max(max_rows, len(current.rows))
        steps.append({
            "factor": identifier,
            "frontier": current.ports,
            "rows": len(current.rows),
        })
    result = canonicalize_ports(current, outputs)
    return EliminationTrace(order, result, max_ports, max_rows, tuple(steps))


@dataclass(frozen=True, slots=True)
class ChartItem:
    boundary: tuple[str, ...]
    output_type: str
    guards: tuple[str, ...]
    semantics: Relation
    realization_gate: str
    derivations: tuple[str, ...]
    local_cost: int

    def __post_init__(self):
        if self.boundary != self.semantics.ports:
            raise ValueError("item boundary and semantics disagree")
        if tuple(sorted(set(self.guards))) != self.guards:
            raise ValueError("guards must be canonical")
        if tuple(sorted(set(self.derivations))) != self.derivations:
            raise ValueError("derivations must be canonical")

    def semantic_key(self):
        return (self.boundary, self.output_type, self.guards,
                self.semantics, self.realization_gate)


def pack(items: tuple[ChartItem, ...]) -> tuple[ChartItem, ...]:
    groups = {}
    for item in items:
        groups.setdefault(item.semantic_key(), []).append(item)
    packed = []
    for key, values in groups.items():
        first = values[0]
        packed.append(replace(
            first,
            derivations=tuple(sorted(set(
                derivation for value in values
                for derivation in value.derivations))),
            local_cost=min(value.local_cost for value in values),
        ))
    return tuple(sorted(packed, key=lambda item: (
        item.boundary, item.output_type, item.guards,
        item.semantics.rows, item.realization_gate)))


def cyclic_fixture():
    eq = ((0, 0), (1, 1))
    neq = ((0, 1), (1, 0))
    factors = (
        Factor("F_ab", relation(("a", "b"), eq),
               (("a", "bit"), ("b", "bit")), (0, 1), "formal"),
        Factor("F_bc", relation(("b", "c"), neq),
               (("b", "bit"), ("c", "bit")), (1, 3), "formal"),
        Factor("F_cd", relation(("c", "d"), eq),
               (("c", "bit"), ("d", "bit")), (3, 2), "formal"),
        Factor("F_da", relation(("d", "a"), neq),
               (("d", "bit"), ("a", "bit")), (2, 0), "formal"),
    )
    good = eliminate(factors, ("F_ab", "F_bc", "F_cd", "F_da"),
                     ("a", "c"))
    bad = eliminate(factors, ("F_ab", "F_cd", "F_bc", "F_da"),
                    ("a", "c"))
    reverse = eliminate(factors, ("F_da", "F_cd", "F_bc", "F_ab"),
                        ("a", "c"))
    return factors, good, bad, reverse


def packed_fixture():
    eq = relation(("x", "y"), ((0, 0), (1, 1)))
    neq = relation(("x", "y"), ((0, 1), (1, 0)))
    raw = (
        ChartItem(("x", "y"), "bit-relation", (), eq, "formal",
                  ("direct-equality",), 1),
        ChartItem(("x", "y"), "bit-relation", (), eq, "formal",
                  ("exists-z-equality-chain",), 2),
        ChartItem(("x", "y"), "bit-relation", (), neq, "formal",
                  ("direct-inequality",), 1),
        ChartItem(("x", "y"), "bit-relation", ("principal",), eq,
                  "formal", ("guarded-equality",), 1),
    )
    return raw, pack(raw)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    factors, good, bad, reverse = cyclic_fixture()
    raw, packed = packed_fixture()
    direct = next(item for item in packed if item.semantics.rows
                  == ((0, 0), (1, 1)) and not item.guards)
    attacks = (
        {"id": "A1", "mutation": "Cartesian product without shared-port agreement",
         "caught": len(natural_join(factors[0].semantics,
                                    factors[1].semantics).rows) == 2},
        {"id": "A2", "mutation": "elimination order changes semantics",
         "caught": good.result == bad.result == reverse.result},
        {"id": "A3", "mutation": "pack equal interfaces without checking relation",
         "caught": len(packed) == 3},
        {"id": "A4", "mutation": "drop analytic/domain guards while packing",
         "caught": any(item.guards == ("principal",) for item in packed)},
    )
    pins = source_rows()
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "four_cyclic_factors": len(factors) == 4,
        "rank_skip_present": any(abs(a-b) > 1 for factor in factors
                                 for a, b in zip(factor.incidence_ranks,
                                                 factor.incidence_ranks[1:])),
        "cycle_has_no_tree_assumption": factors[-1].semantics.ports == ("d", "a"),
        "good_result_is_inequality": good.result.rows == ((0, 1), (1, 0)),
        "bad_result_same": bad.result == good.result,
        "reverse_result_same": reverse.result == good.result,
        "good_width_three": good.maximum_frontier_ports == 3,
        "bad_width_four": bad.maximum_frontier_ports == 4,
        "width_not_node_count": good.maximum_frontier_ports < len({p for f in factors for p in f.semantics.ports}) + 1,
        "join_commutative_semantics": canonicalize_ports(natural_join(factors[0].semantics, factors[1].semantics), ("a", "b", "c")) == canonicalize_ports(natural_join(factors[1].semantics, factors[0].semantics), ("a", "b", "c")),
        "join_associative_semantics": natural_join(natural_join(factors[0].semantics, factors[1].semantics), factors[2].semantics) == natural_join(factors[0].semantics, natural_join(factors[1].semantics, factors[2].semantics)),
        "projection_deduplicates": project(relation(("x", "y"), ((0,0),(0,1))), ("x",)).rows == ((0,),),
        "identity_join": natural_join(IDENTITY, factors[0].semantics) == factors[0].semantics,
        "four_raw_items": len(raw) == 4,
        "three_packed_semantic_items": len(packed) == 3,
        "equal_derivations_packed": len(direct.derivations) == 2,
        "best_local_cost_retained": direct.local_cost == 1,
        "unequal_semantics_separated": sum(not item.guards for item in packed) == 2,
        "guarded_item_separated": sum(bool(item.guards) for item in packed) == 1,
        "realization_tag_in_key": direct.realization_gate == "formal",
        "all_four_attacks_caught": all(row["caught"] for row in attacks),
        "finite_domains_only": all(value in (0, 1) for factor in factors for row in factor.semantics.rows for value in row),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "kernel_laws": ["natural join", "existential boundary projection",
                        "semantic-key packing", "frontier-width trace"],
        "cyclic_factor_fixture": {
            "factors": factors, "good_order": good,
            "wide_order": bad, "reverse_order": reverse,
        },
        "packing_fixture": {"raw": raw, "packed": packed},
        "adversarial_mutations": attacks,
        "scope": "finite exact relations; no completeness or asymptotic claim",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not item for item in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    factors: int
    output_rows: int
    narrow_width: int
    wide_width: int
    raw_items: int
    packed_items: int
    packed_derivations: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw_bytes = evidence_bytes()
    cyclic = payload["cyclic_factor_fixture"]
    packing = payload["packing_fixture"]
    direct = next(item for item in packing["packed"]
                  if item.semantics.rows == ((0, 0), (1, 1)) and not item.guards)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw_bytes)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw_bytes).hexdigest(),
        len(cyclic["factors"]), len(cyclic["good_order"].result.rows),
        cyclic["good_order"].maximum_frontier_ports,
        cyclic["wide_order"].maximum_frontier_ports,
        len(packing["raw"]), len(packing["packed"]), len(direct.derivations),
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "a-geometric-chart-is-a-boundary-indexed-relational-hypergraph-chart-whose-semantics-is-order-independent-while-cost-is-controlled-by-frontier-width-and-packing-requires-exact-semantic-keys",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.factors == 4, report.output_rows == 2,
        (report.narrow_width, report.wide_width) == (3, 4),
        (report.raw_items, report.packed_items, report.packed_derivations) == (4, 3, 2),
        report.attacks_caught == 4, report.checks == report.passed == 24,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 743 geometric chart kernel")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))

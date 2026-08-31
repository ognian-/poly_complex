"""Work 566: charter for the higher-jet homological-sieve campaign.

The sieve is a discovery instrument.  Necessary homological obstructions may
reject a proposed typed equivalence, but survival through any finite observer
tower never proves equivalence.  Mathematical promotion remains external.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work566-higher-jet-sieve-charter/v1"
EXPECTED_REPORT_DIGEST = "49959919d4580e0fbf1ad1fa0885b3eac5ef3b74dc36ba245c866c6b027f9852"
ROOT_COMMIT = "ed66883508a584ddf29d8367217819a3508c3772"
SOURCE_PINS = (
    ("work-565.md", "1dc01a3363aa61ab8eb9bf81982f5910f81745454aa8eb588c8efce4ac84f53f"),
    ("theory-39.md", "18968506eed2fe1cce79fcd146ed5efe29e2f9a452bd0337033bb1f78a99ab4c"),
    ("theorem-ledger-39.json", "7ae64f9870994312d5beaa8d3ea8ce4bca5a190db213af5e96cb34557b755049"),
    ("reflective-discovery-atlas.md", "5081aade0a7545dbf08dfe71ddb856fe478f9aab9d42268a9ce0aefc4657e111"),
    ("apoly/reflective_discovery_capstone.py", "b304d9291c374cbd40408650e69b94320c5acf2d8e4252b2d389253fe2b89722"),
)


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    required_evidence: str
    forbidden_shortcut: str


GATES = (
    Gate("sieve-not-authority", "every observer has a retention/loss contract and promotion cites an external proof", "promote survival as equivalence"),
    Gate("derived-boundary", "ordinary cokernel base change and derived tensor are separately computed", "call a nonflat specialization exact"),
    Gate("tower", "D_(p,n)=F_p[q]/(q^(n+1)) and every transition direction are explicit", "identify jet order with cell dimension"),
    Gate("grammar-before-candidate", "prime colours, block bounds, quotients, and scores are frozen before enumeration", "seed a desired partition pair"),
    Gate("delayed-collision", "the chosen pair agrees through declared lower observers and first separates later", "select merely because two encodings differ"),
    Gate("prime-labels", "labelled and aggregated profiles are both retained", "infer prime placement from total length"),
    Gate("classification-scope", "any completeness statement is confined to the finite q-primary block category proved", "claim jets classify arbitrary Laurent modules"),
    Gate("quadratic-layer", "Gamma is computed from its universal quadratic laws with deck action retained", "replace equivariant Gamma by its underlying group"),
    Gate("lineage-transfer", "each adapter declares what it preserves, forgets, and cannot reflect", "identify poly, ETP, EML, fold, and topology"),
    Gate("positive-reflection", "every reflects=true record cites a uniquely discharged external obligation", "let a proof complex certify itself"),
    Gate("attacks", "quotient, depth, transition, Bockstein, novelty, and scope mutations are tested", "treat expected rejection as positive evidence"),
    Gate("clean-room", "a dependency-free reconstruction rebuilds the search and decisive algebra", "import or replay campaign builders"),
    Gate("publication", "only attacked scoped statements enter Theory/Ledger/Atlas 40", "freeze an unsuccessful grammar as an ontology"),
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (566, "charter", "freeze the sieve boundary, finite grammar, loss contracts, and campaign gates"),
    (567, "exact-kernel", "implement truncated polynomial arithmetic, chain homology, and transition checks"),
    (568, "derived-controls", "separate ordinary base change from the Koszul-derived neighborhood tower"),
    (569, "bounded-census", "enumerate prime-coloured q-primary block objects modulo declared block symmetries"),
    (570, "delayed-tournament", "select an unseeded long-surviving collision by property-only scoring"),
    (571, "exact-discovery", "prove the selected separation and all advertised coarse collisions"),
    (572, "family-and-classification", "generalize the depth pattern and test restricted jet-profile reconstruction"),
    (573, "quadratic-intersection", "compute how Whitehead Gamma and deck action erase, preserve, or advance separation"),
    (574, "lineage-adapters", "transport the result through fold, EML, systems, ETP, factorization, poly, and Work2"),
    (575, "reflective-r3", "add externally obligated positive reflection and encode the discovery feedback"),
    (576, "promotion", "state a scoped higher-jet homological-sieve theorem family"),
    (577, "attacks", "probe mathematical, search, certificate, and ontology boundaries"),
    (578, "clean-room", "independently reconstruct the finite search, theorem, and quadratic calculations"),
    (579, "publication", "publish Theory/Ledger/Atlas 40 and a read-only capstone"),
))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    ring: str
    jet_algebras: str
    prime_colours: tuple[int, ...]
    block_length_bound: int
    blocks_per_prime: int
    total_length_per_prime: int
    quotient: str
    candidate_seeded: bool
    finite_survival_proves_equivalence: bool
    ordinary_equals_derived: bool
    ontology_identifications: int
    permanent_dead_ends: int
    predecessor_files_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    checks = (
        len(SOURCE_PINS) == 5,
        len(GATES) == 13,
        tuple(row.number for row in WORKS) == tuple(range(566, 580)),
        len({row.name for row in WORKS}) == len(WORKS),
        all(row.required_evidence and row.forbidden_shortcut for row in GATES),
    )
    return _seal(Report(
        IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, GATES, WORKS,
        "Z[z,z^-1] with q=z-1", "D_(p,n)=F_p[q]/(q^(n+1))",
        (2, 3), 5, 2, 6,
        "unordered block partitions within each fixed prime colour; prime colours are not exchanged",
        False, False, False, 0, 0, 0, sum(not check for check in checks),
        "the-campaign-will-use-a-bounded-prime-coloured-derived-jet-tower-to-make-delayed-collisions-visible-then-require-exact-external-mathematics-before-ingestion-while-neither-finite-survival-nor-observer-aggregation-is-treated-as-equivalence",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.root_commit == ROOT_COMMIT
        and tuple(row.number for row in report.works) == tuple(range(566, 580))
        and not report.candidate_seeded
        and not report.finite_survival_proves_equivalence
        and not report.ordinary_equals_derived
        and report.ontology_identifications == report.permanent_dead_ends == 0
        and report.predecessor_files_mutated == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 566 higher-jet sieve charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False)), indent=2, sort_keys=True))

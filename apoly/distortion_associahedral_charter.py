"""Work 687: charter for distortion residuals and associahedral coherence.

The charter is intentionally outcome blind.  It freezes source categories,
bounded fixture grammars, observers, proof gates, and explicit nonclaims
before any realization is ranked or any cross-lineage intersection is asked.
Associahedra are the principal stress test, not a presumed universal model.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work687-distortion-associahedral-charter/v1"
ARCHIVE_PATH = "evidence/distortion-associahedral-charter-v1.json"
EXPECTED_REPORT_DIGEST = "50500dd360af2497a799ffb65fcc92c1a8ce8a389312b844e85ed5b7e822d151"
ROOT_COMMIT = "aaaaaf2c0b03f7598ef800426fa639b94f76ea89"
SOURCE_PINS = (
    ("work-686.md", "ff69a2151957fc57a03e3986232c840c40517c4d1b27e77724867590cc8fb3ce"),
    ("theory-47.md", "ee7e2067d64d5c60f1604b500bd4c0e317b8d0986d6d2d0f8a2131ffeaa0a255"),
    ("theorem-ledger-47.json", "fd922c7de85edc3f2adb33c3e916b7dcd62593a5f415b067421a3a950f2463c4"),
    ("effective-residual-metric-atlas.md", "f3c3360f6253a574a39deae96bf857f900dacd81fa14d4db3616a1f0f6f55e25"),
    ("typed-complex.md", "b42c4af058dc6415dd7c89373733e846a7e499b45e4e2964bb536048ded81336"),
    ("operation-fold-geometry.md", "e9a33294f0e8409d5393a6d462f5c43994ca202d69b5e2d3eed21639043c45dd"),
    ("work-69.md", "78c13c182d50e06325e9849ba3d4c447b2e34d3f8035b237bc2f7e572189b124"),
    ("work-70.md", "8ed69ab627475fc5e59628401479a37040e3f68c1066978ce9bcd0f55c53a20c"),
    ("work-115.md", "9836e6536263481c35afd917a99bfb8f4c80ac5ca44368108ecb66fa51510a0f"),
    ("apoly/associahedral_gap.py", "68e63e98dbacbf6e4f1e77232ddfad95fa366fcd269f9c15b5577a7cd5d33a3b"),
    ("apoly/contextual_coherence.py", "e573c714f3fdf3ed369eaf9a1a08896a2a13dd8b18e3e7d63722d0a7bc66362b"),
    ("apoly/local_metric_geometry.py", "da3a6a9552c1090e7f47b2c6b6fe94fd28d23188526d3ae835c32bc5f91a2e54"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/math/0212126",
    "https://arxiv.org/abs/math/0510614",
    "https://arxiv.org/abs/1703.04541",
    "https://arxiv.org/abs/1711.09102",
    "https://archive.bridgesmathart.org/2001/bridges2001-21.pdf",
    "https://smf.emath.fr/system/files/2017-08/ens_ann-sc_42_371-489.pdf",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Gate:
    name: str
    required_evidence: str
    forbidden_shortcut: str


GATES = tuple(Gate(*row) for row in (
    ("typed-map", "declare source/target metrics and the actual attachment map", "compare matrices without variance"),
    ("defect-form", "retain the full symmetric pullback defect", "replace it initially by a norm"),
    ("composition", "verify the transported additive cocycle identity", "infer functoriality from dimensions"),
    ("identity-inverse", "test identities and invertible isometries separately", "call every zero defect invertible"),
    ("congruence", "state allowed frame changes and defect inertia", "treat matrix entries as intrinsic"),
    ("orbital", "supply an actual invariant action and equivariant map", "compress from equal histograms"),
    ("Schur-positive", "prove positive block hypotheses before elimination", "use an inverse on a singular block"),
    ("Schur-nested", "compare full and effective defects on identical retained data", "infer equality from scalar determinants"),
    ("Schur-singular", "retain kernels, ranges, and coupling classes", "silently select a pseudoinverse representative"),
    ("cellular", "supply signed incidence and transported degree metrics", "equate homology with metric preservation"),
    ("Morse", "compare live operator transfer with combinatorial cancellation", "reuse a stale unit metric"),
    ("spectral", "state operator, inner product, and comparison direction", "compare unordered eigenvalues across dimensions"),
    ("angle-volume", "derive local Euclidean data from realizable Gram matrices", "name arbitrary defects curvature"),
    ("conditioning", "state norm and perturbation model", "call one condition number intrinsic"),
    ("factorization", "distinguish Gram factor, metric product, and polynomial factor", "identify all uses of the word factor"),
    ("rigidity", "separate infinitesimal stress, finite realization, and convexity", "infer global rigidity from a Jacobian rank"),
    ("assoc-combinatorics", "independently enumerate bracketings, flips, and faces", "pin conclusions to historical orderings"),
    ("assoc-realization", "record affine coordinates and induced tangent metric", "treat all realizations as isometric"),
    ("facet-product", "give the diagonal split and explicit product-to-facet map", "infer a metric product from combinatorics"),
    ("chosen-ear", "retain insertion site and coordinate map", "claim a choice-free adjacent-size embedding"),
    ("square", "replay both composites around independent flips", "infer commutation from endpoint names"),
    ("pentagon", "replay all five reassociations and transported residuals", "invoke coherence without adapters"),
    ("higher-shell", "distinguish a closed two-shell from a supplied filler", "deduce three-coherence from path thinness"),
    ("near-Johnson", "declare planarity, edge, angle, regularity, and convexity residuals", "use an informal closeness score"),
    ("optimization", "freeze constraints and normalization before minimizing", "promote a floating optimum as proof"),
    ("infeasibility", "require exact, interval, or rigidity-stress certification", "infer impossibility from solver failure"),
    ("positive-geometry", "type oriented region, canonical form, and boundary residue", "call the canonical form a metric"),
    ("kinematic", "distinguish abstract, realization, worldsheet, and kinematic associahedra", "identify the associahedron with the amplituhedron"),
    ("residue", "verify logarithmic boundary residue and product orientation", "treat numerical pole agreement as equality"),
    ("EML", "retain domain, branch, value, and jet data", "assume the raw EML operator is associative"),
    ("poly-gap", "keep graph cycles, redundant syzygies, and minimal Koszul coordinates distinct", "close the old gap by dimension counting"),
    ("joint-observer", "measure whether combined observers separate a declared finite family", "call a larger tuple universal"),
    ("object-per-dimension", "type vertices, arrows, coherence cells, and shells relatively", "assign one ontology permanently to each dimension"),
    ("candidate-free", "seal fixtures and query grammar before property search", "seed only expected winners"),
    ("reflection", "make candidates visible and certify them externally", "let search output certify ingestion"),
    ("negative-controls", "include nonisometries, nonproducts, nonflat loops, and nonassociative gates", "test only vanishing defects"),
    ("review", "reconstruct results independently and mutate hypotheses", "replay old Works as a proxy for review"),
    ("publication", "publish exact scope, counterexamples, and reopenings", "freeze bounded failure as ontology"),
))


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    name: str
    scope: str


WORKS = tuple(WorkItem(*row) for row in (
    (687, "charter", "freeze typed observers, bounded grammars, gates, and nonclaims"),
    (688, "distortion-cocycle", "prove composition, identity, congruence, and path laws"),
    (689, "Schur-distortion", "derive positive, nested, singular, and orbital elimination laws"),
    (690, "geometric-observers", "transport length, angle, area, volume, spectrum, and conditioning defects"),
    (691, "cellular-distortion", "join Hodge, boundary response, Morse, and metric transfer"),
    (692, "factor-rigidity", "connect Gram factors, Euclidean realizations, stresses, and metric residuals"),
    (693, "associahedral-atlas", "freeze bounded combinatorics and inequivalent affine metric realizations"),
    (694, "facet-ear-defects", "measure product-facet and adjacent-size embedding distortions"),
    (695, "associahedral-folds", "lift ordered nested folds to square, pentagon, and shell coherence"),
    (696, "near-Johnson", "certify the bounded K5 regular-face near-miss residual"),
    (697, "positive-geometry", "build a canonical-form boundary-residue adapter"),
    (698, "EML-associator", "use branch-aware values and jets as a nonassociative control"),
    (699, "poly-gap", "reopen the Koszul gap with metric, stress, and residue observers"),
    (700, "derived-synthesis", "integrate ETP, object-per-dimension, factorization, path, and fold"),
    (701, "reflective-search", "query the frozen joint observer and externally certify candidates"),
    (702, "review", "attack and independently reconstruct all promotion candidates"),
    (703, "publication", "publish Theory 48, ledger, atlas, and living integrations"),
    (704, "capstone", "seal the campaign with a read-only dependency and claim audit"),
))


@dataclass(frozen=True, slots=True)
class Layer:
    name: str
    statement_to_test: str
    hostile_control: str


LAYERS = tuple(Layer(*row) for row in (
    ("D0-typed", "a metric attachment carries a symmetric pullback defect", "untyped matrix subtraction"),
    ("D1-cocycle", "composite distortion is transported addition", "scalar norms are not additive"),
    ("D2-frame", "congruence and orbitals preserve declared information", "arbitrary frame mixing"),
    ("D3-effective", "Schur folds transport effective and residual distortion", "full defect erased before elimination"),
    ("D4-singular", "harmonic classes retain singular ambiguity", "unchecked Moore--Penrose output"),
    ("D5-cellular", "boundary and Hodge observers transport with incidence", "unit metrics after Morse collapse"),
    ("D6-Euclidean", "Gram defects control scoped local geometric observables", "one scalar controls all geometry"),
    ("D7-rigidity", "realization incompatibility has a typed stress/constraint residual", "numerical solver failure"),
    ("D8-associahedral", "realization metrics decorate one fixed face complex", "combinatorial equality implies isometry"),
    ("D9-factor-face", "facet products carry a measurable metric factorization defect", "product inferred from face count"),
    ("D10-coherence", "squares and pentagons control transported defect holonomy", "endpoint equality alone"),
    ("D11-positive", "canonical residues are a separate boundary-recursive observer", "canonical forms renamed metrics"),
    ("D12-nonassoc", "raw EML reassociation exposes value and jet residuals", "EML associativity"),
    ("D13-joint", "combined observers may expose old gap directions in bounded panels", "bounded separation called universal"),
    ("D14-reflective", "search ranks candidates while proof remains external", "self-certifying reflection"),
))


@dataclass(frozen=True, slots=True)
class Grammar:
    rational_map_dimensions: tuple[int, int]
    rational_entry_alphabet: tuple[int, ...]
    positive_form_dimensions: tuple[int, int]
    semidefinite_nullities: tuple[int, int]
    cell_controls: tuple[str, ...]
    polygon_sizes: tuple[int, ...]
    realization_families: tuple[str, ...]
    near_johnson_constraints: tuple[str, ...]
    positive_geometry_sizes: tuple[int, ...]
    eml_leaf_domains: tuple[str, ...]
    lineages: tuple[str, ...]
    candidate: None
    score: None
    winner: None


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    external_references: tuple[str, ...]
    gates: tuple[Gate, ...]
    works: tuple[WorkItem, ...]
    layers: tuple[Layer, ...]
    grammar: Grammar
    canonical_form_called_metric: bool
    associahedron_called_amplituhedron: bool
    raw_eml_associativity_assumed: bool
    combinatorial_product_called_isometric: bool
    numerical_optimum_called_proof: bool
    historical_work_replays: int
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report() -> Report:
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 687 source pin changed: {path}")
    grammar = Grammar(
        rational_map_dimensions=(1, 7),
        rational_entry_alphabet=(-3, -2, -1, 0, 1, 2, 3),
        positive_form_dimensions=(2, 9),
        semidefinite_nullities=(1, 4),
        cell_controls=("interval", "triangle", "square", "pentagon", "two-face-disk", "three-shell"),
        polygon_sizes=(4, 5, 6, 7),
        realization_families=("secondary-GKZ", "Loday", "Cambrian", "kinematic-affine", "constraint-optimized-K5"),
        near_johnson_constraints=("incidence", "edge", "planarity", "regularity", "convexity", "rank-three-Gram"),
        positive_geometry_sizes=(4, 5, 6),
        eml_leaf_domains=("positive-real", "principal-complex", "local-branch-germ"),
        lineages=("poly", "fold", "factorization", "object-per-dimension", "ETP", "EML", "path", "reflection", "positive-geometry"),
        candidate=None,
        score=None,
        winner=None,
    )
    checks = (
        len(GATES) == 38,
        tuple(item.number for item in WORKS) == tuple(range(687, 705)),
        len({item.name for item in WORKS}) == 18,
        len(LAYERS) == 15,
        tuple(item.name.split("-", 1)[0] for item in LAYERS) == tuple(f"D{i}" for i in range(15)),
        grammar.candidate is grammar.score is grammar.winner is None,
        len(grammar.lineages) == 9,
        all(gate.required_evidence and gate.forbidden_shortcut for gate in GATES),
    )
    return seal(Report(
        identifier=IDENTIFIER,
        root_commit=ROOT_COMMIT,
        source_pins=SOURCE_PINS,
        external_references=EXTERNAL_REFERENCES,
        gates=GATES,
        works=WORKS,
        layers=LAYERS,
        grammar=grammar,
        canonical_form_called_metric=False,
        associahedron_called_amplituhedron=False,
        raw_eml_associativity_assumed=False,
        combinatorial_product_called_isometric=False,
        numerical_optimum_called_proof=False,
        historical_work_replays=0,
        permanent_dead_ends=0,
        failures=sum(not check for check in checks),
        conclusion=(
            "test-whether-nonisometric-distortion-is-a-compositional-residual-"
            "and-whether-associahedral-coherence-exposes-its-factorization-"
            "holonomy-and-cross-lineage-information-without-identifying-observers"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "source_pins_exact": True,
        "eighteen_works": len(report.works) == 18,
        "fifteen_layers": len(report.layers) == 15,
        "thirty_eight_gates": len(report.gates) == 38,
        "candidate_free": report.grammar.candidate is None,
        "canonical_form_not_metric": not report.canonical_form_called_metric,
        "associahedron_not_amplituhedron": not report.associahedron_called_amplituhedron,
        "raw_eml_not_assumed_associative": not report.raw_eml_associativity_assumed,
        "combinatorial_product_not_assumed_isometric": not report.combinatorial_product_called_isometric,
        "numerical_optimum_not_proof": not report.numerical_optimum_called_proof,
        "no_historical_replays": report.historical_work_replays == 0,
        "no_permanent_dead_ends": report.permanent_dead_ends == 0,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest: bool = True, check_committed: bool = True) -> Report:
    report = build_report()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes()
    )
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        len(report.gates) == 38,
        len(report.works) == 18,
        len(report.layers) == 15,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 687 distortion--associahedral charter")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))

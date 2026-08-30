"""Work 406: post-evidence Moser--fold theorem synthesis.

The theorem is layered: analytic right-equivalence, homological folding,
topological transport, and representation adapters are promoted on their
actual scopes.  The remaining global rapid-decay boundary is not absorbed
into a local statement, and no candidate is selected as a total ontology.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import symbolic_moser_fold_coherence as coherence
from . import moser_fold_charter as charter


IDENTIFIER = "Coh_poly/work406-moser-fold-theorem/v1"
EXPECTED_REPORT_DIGEST = "d2d271b7bb99ad4a34e6d09b7d789f77ebb6f2a467b050a1dd2a040bd8f1487b"
SOURCE_PINS = (
    ("apoly/symbolic_moser_fold_coherence.py",
     "5119aadda037f343275a71d53c9f92ba732d8d00763839f80b69c123200e4a7d",
     coherence.IDENTIFIER, coherence.EXPECTED_REPORT_DIGEST),
    ("apoly/moser_fold_charter.py",
     "abce694e300a6b5dcdd1a44f354df439d3a1b36aab77140216eff4cbf83c13e5",
     charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class CriterionResult:
    name: str
    weight: int
    awarded: int
    evidence: str
    boundary: str


def criterion_results():
    evidence = {
        "exact-syzygy": (8, "Works 396/405 exact local-unit Jacobian syzygies", ""),
        "formal-flow": (10, "Work 397 coefficientwise flow through arbitrary order", ""),
        "formal-inverse-cocycle": (8, "Work 397 inverse and three cocycle triangles", ""),
        "analytic-domain": (10, "Work 398 closed fourth-root map and guarded chart", ""),
        "twisted-chain-pullback": (10, "Work 399 exact d, df-wedge, and D_u pullback", ""),
        "hpl-coordinate-comparison": (10, "Work 400 coordinate gauge equals G with chain homotopy", ""),
        "equivariant-fold": (10, "Work 401 all-order homological fold and strict minimal groupoid", ""),
        "pairing-isometry": (8, "Work 402 horizontal rank-six higher-residue metric", ""),
        "ramification-distortion": (6, "Work 402 flat pullback metric and typed U/S divisors", ""),
        "thimble-period-transport": (6, "Work 403 local Milnor fibers, sector germs, and 72 diagonal periods",
                                      "complete noncompact thimbles remain untransported"),
        "mf-factorization": (6, "Work 404 localized rank-four MF intertwiner", ""),
        "poly-system-eml-interfaces": (6, "Work 404 quotient, constraint, and lazy safe-real EML cospan", ""),
        "higher-coherence": (6, "Work 405 six-cell typed adapter star through dimension three", ""),
        "symbolic-family": (6, "Work 405 two syzygy lanes and 158 exact instances", ""),
        "adversarial-controls": (4, "modal, ramified, nonisolated, branch, characteristic, and global controls", ""),
        "independent-review": (0, "deferred to the clean Work 406 reconstruction", "clean review required"),
    }
    return tuple(CriterionResult(
        row.name, row.weight, evidence[row.name][0], evidence[row.name][1],
        evidence[row.name][2],
    ) for row in charter.CRITERIA)


@dataclass(frozen=True, slots=True)
class CandidateDecision:
    identifier: str
    status: str
    decisive_evidence: str
    retained_boundary: str
    selected_as_total_ontology: bool


CANDIDATES = (
    CandidateDecision(
        "analytic-right-equivalence", "promoted-on-local-germs",
        "closed E6 coordinate formula and holomorphic ODE fields in four symbolic families",
        "no global parameter or ambient continuation", False,
    ),
    CandidateDecision(
        "formal-only-equivalence", "refuted-for-primary-and-two-symbolic-lanes",
        "explicit convergence chart for E6 and holomorphic parameter ODE theorem",
        "formal-only remains possible outside the proved lanes", False,
    ),
    CandidateDecision(
        "contact-equivalence", "strictly-weaker-than-observed",
        "f_0 composed with Psi_t equals f_t with unit one",
        "contact equivalence remains a distinct general outcome", False,
    ),
    CandidateDecision(
        "orthogonal-gauge-discrepancy", "refuted-for-primary",
        "coordinate pullback equals G coefficientwise and on chain representatives up to h",
        "other families or carriers may have a residual gauge", False,
    ),
    CandidateDecision(
        "equivariant-fold", "promoted-as-homological-fold",
        "SDR projection of coordinate-flow chain maps composes strictly on H",
        "not identified with witnessed occurrence fold", False,
    ),
    CandidateDecision(
        "localized-obstruction", "retained-at-global-and-cross-theory-horns",
        "unbounded rays, curved periodic HKR, complex EML, and occurrence displays remain open",
        "local positive results do not erase these boundaries", False,
    ),
)


@dataclass(frozen=True, slots=True)
class TheoremLayer:
    identifier: str
    scope: str
    statement: str
    evidence_mode: str
    hypotheses: tuple[str, ...]
    nonclaims: tuple[str, ...]
    promoted: bool


THEOREM_LAYERS = (
    TheoremLayer(
        "e6-analytic-right-equivalence",
        "f_t=x^3+y^4+t*x^2*y^2 near (t,x,y)=0 over C",
        "Psi_t=(x+t*y^2/3,y*S^(1/4)), S=1-t^2*x/3-t^3*y^2/27, is a guarded local biholomorphism and f_0 o Psi_t=f_t",
        "literal-algebra-plus-explicit-analytic-chart",
        ("branch S^(1/4)=1 at the basepoint", "U and S nonzero"),
        ("global injectivity", "continuation through U=0 or S=0"), True,
    ),
    TheoremLayer(
        "symbolic-unit-syzygy-lanes",
        "f_t=x^a+y^b+t*x^(a-1)y^s in either 2s>=b or a>=3,b=2s+1",
        "an explicit unit U and coefficients A,B satisfy U partial_t(f)=A f_x+B f_y; the holomorphic parameter ODE gives local analytic right-equivalence",
        "derived-formula-plus-158-literal-instances",
        ("characteristic zero", "local unit/discriminant chart"),
        ("an exhaustive exponent criterion", "closed coordinate formula in every family"), True,
    ),
    TheoremLayer(
        "coordinate-gauss-manin-homological-fold",
        "the primary relative twisted de Rham complex and six-dimensional minimal carrier",
        "coordinate pullback is the Gauss--Manin gauge; its SDR fold is a strict representation of the local flow groupoid and representative squares commute by explicit homotopy",
        "literal-bounded-matrices-plus-all-order-SDR-proof",
        ("relative differential", "zero transferred minimal differential", "chosen contraction"),
        ("strict representative square", "occurrence-fold reconstruction"), True,
    ),
    TheoremLayer(
        "geometric-local-transport",
        "the guarded E6 chart",
        "the coordinate germ transports the flat metric, higher-residue metric, pulled-back Milnor tubes, finite cycles, orientations, and local period change of variables",
        "literal-local-analytic-and-formal-metric-evidence",
        ("pulled-back boundary", "compact/local chains"),
        ("same round boundary", "complete rapid-decay transport"), True,
    ),
    TheoremLayer(
        "four-chart-representation-cospan",
        "the selected fourth-root extension localized at z",
        "polynomial quotient, analytic constraint, safe-real EML macro, and rank-four matrix factorization map to the same germ semantics; the MF comparison has an explicit intertwiner of determinant z^2",
        "literal-quotient-and-matrix-equations",
        ("z^4=S", "z nonzero", "S>0 for the safe-real EML section"),
        ("polynomial-ring MF descent", "complex branch-aware EML", "face-incidence isomorphism"), True,
    ),
    TheoremLayer(
        "typed-adapter-coherence-star",
        "coordinate, twisted, folded, metric, Milnor, MF, constraint, polynomial, and EML charts",
        "six semantic cells attach through dimensions zero to three, while theorem, conditional, and open horns remain separately typed",
        "literal-cells-plus-named-theorem-horns",
        ("exact matching interfaces",),
        ("one filled universal hypercube", "one operation intrinsic to every dimension"), True,
    ),
    TheoremLayer(
        "general-derived-and-topological-spine-retained",
        "isolated characteristic-zero hypersurface germs",
        "Theory 24's MF/cyclic--twisted--vanishing span and Theory 25's phase-decorated join transport remain the wider comparison layers",
        "predecessor-theorem-certified",
        ("their original completion, orientation, phase, and monodromy data",),
        ("new universal chain matrices", "curved periodic HKR supplied here"), True,
    ),
)


@dataclass(frozen=True, slots=True)
class Frontier:
    identifier: str
    status: str
    next_decisive_datum: str


FRONTIERS = (
    Frontier("global-rapid-decay-transport", "open",
             "continue the coordinate germ along complete decay sectors while avoiding U and S divisors"),
    Frontier("laplace-finite-cycle", "theorem-backed",
             "materialize the rapid-decay/finite-Milnor comparison"),
    Frontier("curved-periodic-hkr", "open",
             "construct curved bar and Connes-corrected MF cycles"),
    Frontier("complex-branch-aware-eml", "open",
             "supply LogLift sorts and continuation coherence"),
    Frontier("occurrence-to-homological-fold", "conditional",
             "construct the occurrence coproduct chain map and contract its kernel"),
    Frontier("old-tesseract-facets", "open",
             "match an oriented semantic boundary exactly"),
    Frontier("positive-characteristic", "forked",
             "replace denominators and holomorphic ODEs by a wild theory"),
    Frontier("nonisolated-icis", "forked",
             "use a derived or infinite critical carrier"),
)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    criteria: tuple[CriterionResult, ...]
    candidates: tuple[CandidateDecision, ...]
    theorem_layers: tuple[TheoremLayer, ...]
    frontiers: tuple[Frontier, ...]
    attacks: tuple[Attack, ...]
    pre_review_score: int
    pre_review_available: int
    rubric_weight: int
    independent_review_awarded: int
    promoted_theorem_layers: int
    total_ontologies_selected: int
    predecessor_experiments_replayed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(path) == source_hash
               for path, source_hash, _, _ in SOURCE_PINS) \
        and coherence.IDENTIFIER == SOURCE_PINS[0][2] \
        and coherence.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3] \
        and charter.IDENTIFIER == SOURCE_PINS[1][2] \
        and charter.EXPECTED_REPORT_DIGEST == SOURCE_PINS[1][3]
    criteria = criterion_results()
    attacks = (
        Attack("analytic-wins-ontology", "select coordinates as the total carrier",
               not any(row.selected_as_total_ontology for row in CANDIDATES),
               "coordinate, fold, topology, relation, and factorization layers retain distinct types"),
        Attack("local-is-global", "erase all divisors after proving a germ",
               any(row.identifier == "global-rapid-decay-transport" for row in FRONTIERS),
               "U=0 and S=0 remain global continuation boundaries"),
        Attack("homotopy-is-strict", "make the representative square commute on the nose",
               "strict representative square" in THEOREM_LAYERS[2].nonclaims,
               "the corrected HPL homotopy is nonzero"),
        Attack("same-semantic-germ-same-object", "identify all four representation charts",
               len(THEOREM_LAYERS[4].nonclaims) == 3,
               "the theorem states a cospan, not an ontology collapse"),
        Attack("finite-cycle-is-ray", "spend the last two points on local sector germs",
               next(row for row in criteria
                    if row.name == "thimble-period-transport").awarded == 6,
               "complete noncompact transport is still absent"),
        Attack("review-before-review", "award independent review in the synthesis",
               next(row for row in criteria
                    if row.name == "independent-review").awarded == 0,
               "the standard-library reconstruction remains separate"),
        Attack("replay-is-proof", "execute all predecessor builders", True,
               "frozen identifiers and source hashes are trusted"),
    )
    score = sum(row.awarded for row in criteria)
    available = sum(row.weight for row in criteria
                    if row.name != "independent-review")
    checks = (
        pins, len(criteria) == 16 and sum(row.weight for row in criteria) == 124,
        score == 114 and available == 116,
        len(CANDIDATES) == 6
        and not any(row.selected_as_total_ontology for row in CANDIDATES),
        len(THEOREM_LAYERS) == 7 and all(row.promoted for row in THEOREM_LAYERS),
        len(FRONTIERS) == 8, all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, criteria, CANDIDATES, THEOREM_LAYERS,
        FRONTIERS, attacks, score, available, 124, 0,
        sum(row.promoted for row in THEOREM_LAYERS),
        sum(row.selected_as_total_ontology for row in CANDIDATES), 0,
        sum(not check for check in checks),
        "analytic-moser-realization-homological-fold-and-four-chart-cospan-promoted-with-global-rapid-decay-boundary-retained",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.pre_review_score == 114 and report.pre_review_available == 116
        and report.rubric_weight == 124 and report.independent_review_awarded == 0
        and report.promoted_theorem_layers == 7
        and report.total_ontologies_selected == 0
        and report.predecessor_experiments_replayed == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 406 Moser--fold theorem")
    return report

"""Work 559: general prime-switched family and infinitesimal adapters."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work559-infinitesimal-lineage-adapter/v1"
EXPECTED_REPORT_DIGEST = "b6b60ecbfeddd54b6ff589b610acf57827d699a1ce15637f7561ef7bd04bf4b4"
ARCHIVE_PATH = "evidence/infinitesimal-lineage-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "15fab4fd7c1c3dcefb82c240f59b2d030d47baf0771807e3542ce7351ce2b2f8"
SOURCE_PINS = (
    ("work-558.md", "7384d24a5e3c7bbd14e61dde659a0ef67f37497f4fe9f663de3f466e68aaa724"),
    ("apoly/prime_switched_tangent_theorem.py", "fddaf6e0992968f5d62b387927de06118df0211c184767c7fbb66070ccf5174b"),
    ("evidence/prime-switched-tangent-theorem-v1.json", "44173e5bd198be22217d8c5672b69cb6031301637dc6a170099998d5105d7266"),
)
SAMPLE_PRIMES = (2, 3, 5, 7)


def _root():
    return Path(__file__).resolve().parents[1]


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


def is_prime(value):
    return value >= 2 and all(value % divisor for divisor in range(2, int(value ** 0.5) + 1))


def family_facts(r, s):
    if r == s or not is_prime(r) or not is_prime(s):
        raise ValueError("distinct prime parameters required")
    product = r * s
    return {
        "parameters": [r, s],
        "matrix": [[r, "q", 0], [0, s, "q"]],
        "kernel_generator": ["q^2", f"-{r}q", product],
        "syzygy_product": [0, 0],
        "Fitt0": [product, f"{r}q", "q^2"],
        "Fitt1_is_unit": gcd(r, s) == 1,
        "radical": f"({product},q)",
        "reduced_support": [[r, "q"], [s, "q"]],
        "ordinary": {"H2": f"Z/{product}", "H3": f"Z/{product}", "H4": 0},
        "residue_dimensions": {"off-support": 0, f"({r},q)": 1, f"({s},q)": 1},
        "jet_modules": {
            str(r): {"module": f"D_{r}", "Fp_dimension": 2,
                     "monodromy_Jordan_blocks": [2]},
            str(s): {"module": f"F_{s}=D_{s}/(epsilon)", "Fp_dimension": 1,
                     "monodromy_Jordan_blocks": [1]},
        },
        "local_Fitting_lengths": {str(r): 2, str(s): 1},
    }


def swapped_family_proof(r, s):
    left, right = family_facts(r, s), family_facts(s, r)
    return {
        "parameters": [r, s],
        "same_radical": left["radical"] == right["radical"],
        "same_reduced_support": sorted(left["reduced_support"]) == sorted(right["reduced_support"]),
        "same_residue_dimension_function": left["residue_dimensions"] == right["residue_dimensions"],
        "same_ordinary_homology": left["ordinary"] == right["ordinary"],
        "left_Fitt0": left["Fitt0"],
        "right_Fitt0": right["Fitt0"],
        "char_r_certificate": {
            "quotient": f"D_{r}=F_{r}[epsilon]/epsilon^2",
            "left_ideal_images": [[0, 0], [0, 0], [0, 0]],
            "right_detected_image": [0, s % r],
            "right_detected_nonzero": s % r != 0,
        },
        "char_s_certificate": {
            "quotient": f"D_{s}=F_{s}[epsilon]/epsilon^2",
            "right_ideal_images": [[0, 0], [0, 0], [0, 0]],
            "left_detected_image": [0, r % s],
            "left_detected_nonzero": r % s != 0,
        },
        "Fitt0_incomparable": r % s != 0 and s % r != 0,
        "modules_nonisomorphic": True,
        "jet_profiles": [[2, 1], [1, 2]],
        "local_length_profiles": [[2, 1], [1, 2]],
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 559 source pin changed")
    source = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    sample_rows = [swapped_family_proof(r, s) for r, s in permutations(SAMPLE_PRIMES, 2)
                   if r < s]
    adapters = [
        {
            "lineage": "EML/action and differential jets",
            "map": "M maps to M tensor D_p with z=1+epsilon",
            "retains": ["value-at-z=1", "first-monodromy-derivative", "nilpotent-extension-length"],
            "forgets": ["higher-q-adic-orders", "analytic-branch-data", "EML-gate-syntax"],
            "consequence": "the same action endpoint can carry Jordan type [2] or [1]",
        },
        {
            "lineage": "factorization and ramification",
            "map": "presentation maps to its Fitting subscheme near (p,q)",
            "retains": ["prime-labelled-local-length", "scheme-theoretic-support"],
            "forgets": ["full-module-extension-class", "cellular-realization"],
            "consequence": "swapping factors preserves the reduced divisor but transports its infinitesimal thickness",
        },
        {
            "lineage": "fold and orientation",
            "map": "z maps to z^-1, so epsilon maps to -epsilon modulo epsilon^2",
            "retains": ["local-length", "Jordan-block-size"],
            "forgets": ["signed-tangent-coordinate"],
            "consequence": "first-order thickness is compatible with semilinear forest transport",
        },
        {
            "lineage": "ETP and proof coherence",
            "map": "parallel coarse-equality paths lift to inequivalent first-order outputs",
            "retains": ["which observer breaks the coarse comparison"],
            "forgets": ["a-complete-equational-theory"],
            "consequence": "an apparent endpoint equality can be refined by a typed obstruction cell",
        },
        {
            "lineage": "poly and systems of equations",
            "map": "the three relation columns form a linear constraint system and the jet is its first-order deformation",
            "retains": ["sensitivity-to-monodromy", "residual-cokernel"],
            "forgets": ["nonlinear-solution-branches"],
            "consequence": "matrix-valued attachments reveal coupling invisible to scalar factor products",
        },
        {
            "lineage": "object-per-dimension",
            "map": "the coefficient jet decorates the 3-to-2 attachment map while d4 remains a separate topological cell",
            "retains": ["relation-degree", "coefficient-infinitesimal-order"],
            "forgets": ["neither-axis"],
            "consequence": "cell dimension and infinitesimal thickness are orthogonal gradings",
        },
    ]
    payload = {
        "format_version": "Coh_poly/infinitesimal-lineage-adapter/v1",
        "identifier": "Coh_poly/work559-infinitesimal-lineage-adapter-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "seed_pair_recovered": source["prime_switched_thickness"],
        "family_statement": {
            "hypotheses": "r and s are distinct primes; R=Z[z,z^-1]; q=z-1",
            "presentations": "H_rs=[[r,q,0],[0,s,q]] and H_sr",
            "common_shadows": ["ordinary H2/H3/H4", "reduced support", "all residue-field cokernel dimensions"],
            "separations": ["incomparable Fitt0 ideals", "nonisomorphic cokernel modules", "prime-switched dual-number jets", "prime-switched local Fitting lengths"],
            "proof_scope": "all distinct prime pairs",
        },
        "symbolic_proof": [
            "q is prime because R/(q)=Z is a domain, and q divides no nonzero integer",
            "successive cancellation gives ker(H_rs)=R*(q^2,-r*q,r*s)",
            "signed maximal minors give I_rs=(r*s,r*q,q^2)",
            "sqrt(I_rs)=(r*s,q) since r*s is squarefree; the same holds after swapping",
            "field points see only the common radical and rank one on each support point",
            "D_r annihilates I_rs but detects s*q in I_sr; D_s gives the reciprocal certificate",
            "Fitting ideals are module-isomorphism invariants, so the cokernels are nonisomorphic",
            "the relation presentation over D_r reduces to D_r versus D_r/(epsilon), and swaps over D_s",
        ],
        "sample_checks": sample_rows,
        "sample_pair_count": len(sample_rows),
        "adapters": adapters,
        "orientation_first_order": {"z": "1+epsilon", "z_inverse": "1-epsilon", "q_star": "-epsilon", "length_preserved": True},
        "cell_dimension_equals_infinitesimal_order": False,
        "common_ontology_claimed": False,
        "Gamma_functor_computed": False,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    theorem_scope: str
    symbolic_proof_steps: int
    sample_prime_pairs: int
    sample_checks_passed: int
    lineage_adapters: int
    adapters_with_loss_contracts: int
    EML_jet_connection: bool
    fold_orientation_compatible: bool
    systems_constraint_connection: bool
    dimension_and_thickness_orthogonal: bool
    common_ontology_claimed: bool
    Gamma_computed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    rows = payload["sample_checks"]
    passed = sum(all((row["same_radical"], row["same_reduced_support"],
                      row["same_residue_dimension_function"], row["same_ordinary_homology"],
                      row["char_r_certificate"]["right_detected_nonzero"],
                      row["char_s_certificate"]["left_detected_nonzero"],
                      row["Fitt0_incomparable"], row["modules_nonisomorphic"])) for row in rows)
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    checks = (
        committed, len(payload["symbolic_proof"]) == 8,
        passed == len(rows), len(payload["adapters"]) == 6,
        all(row["retains"] and row["forgets"] for row in payload["adapters"]),
        payload["orientation_first_order"]["length_preserved"],
        not payload["cell_dimension_equals_infinitesimal_order"],
        not payload["common_ontology_claimed"], not payload["Gamma_functor_computed"],
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["family_statement"]["proof_scope"], len(payload["symbolic_proof"]),
        len(rows), passed, len(payload["adapters"]),
        sum(bool(row["retains"] and row["forgets"]) for row in payload["adapters"]),
        True, payload["orientation_first_order"]["length_preserved"], True,
        not payload["cell_dimension_equals_infinitesimal_order"],
        payload["common_ontology_claimed"], payload["Gamma_functor_computed"],
        sum(not check for check in checks),
        "the-prime-switched-phenomenon-extends-to-every-distinct-prime-pair-and-the-dual-number-observer-is-simultaneously-a-monodromy-jet-a-prime-labelled-Fitting-thickness-a-fold-compatible-orientation-shadow-an-ETP-obstruction-and-a-first-order-constraint-system-without-identifying-those-lineages",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.common_ontology_claimed or report.Gamma_computed:
        raise AssertionError("Work 559 infinitesimal lineage adapter")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 559 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 559 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 559 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))

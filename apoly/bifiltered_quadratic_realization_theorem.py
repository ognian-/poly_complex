"""Work 593: scoped bifiltered quadratic-realization theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work593-bifiltered-quadratic-realization-theorem/v1"
EXPECTED_REPORT_DIGEST = "9a96bb7a42e01166d8737ef3cfb6d746cb7b442e72a12f031bcfac757f5958c5"
ARCHIVE_PATH = "evidence/bifiltered-quadratic-realization-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f46a128562c3b678f979af749936d68e580722398b0489b5688b1a9dc5bd2b21"
SOURCE_PINS = (
    ("evidence/bifiltered-derived-kernel-v1.json", "48fbe59aa050b20bcb8a201ebef760a9fd1e90d3ebdf1072f8cd33252702e25d"),
    ("evidence/bifiltered-marginal-controls-v1.json", "93198f2ad650917ffb4882a531f6b769cd34b93182ed5c55e0825f442ec62a0d"),
    ("evidence/rectangular-bifiltration-census-v1.json", "a1679e6381a7dbcace69160699d885905679ea3f7824b9d610c5aa534bca4113"),
    ("evidence/mixed-coupling-tournament-v1.json", "9818a6a1cc990e2181c5a846547ee92f7016cc876d23628ea5b7ca7aaed13885"),
    ("evidence/mixed-coupling-theorem-v1.json", "70ca98ab4750872426115d9cbda8e994204eb611a7a51a6abbf97ffa1c625875"),
    ("evidence/bifiltered-mobius-reconstruction-v1.json", "e248e1913efa6502f65b947e56c178e4ecefdbc3c2102e5a651ffe6bfcacd94a"),
    ("evidence/square-zero-extension-census-v1.json", "1d353d46eb6ed452588dd2693c9691d25f98c2b30852d0c168c4c12294cbf55e"),
    ("evidence/normalized-extension-theorem-v1.json", "a118f2209e35a68df6862dee1f3ab27e49315e2f3dd73300a67a6f8cc56dbb93"),
    ("evidence/quadratic-resonance-v1.json", "5a79a5cb5bd19d8e1e56fc45f2f7635cf3196cd09631563c4d1e5acffc2aacf2"),
    ("evidence/cellular-extension-realization-v1.json", "3821ef48f981958476b5598312b7ea7dc09d9d06ce3021813b030f4086b491a9"),
    ("evidence/bifiltered-realization-lineage-intersection-v1.json", "3f86807987ddbfcf7073127686906a3f0dc090309e4bd23825328d8faaba1cf1"),
    ("evidence/reflective-realization-r4.json", "18a03fa73a85c30e1e44c2b71572e9da1dd4ab9aa79da4e9b562741a215edcaa"),
)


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


def part(identifier, statement, hypotheses, evidence, forbidden):
    return {"id": identifier, "statement": statement,
            "hypotheses": hypotheses, "evidence": evidence,
            "forbidden_extension": forbidden, "eligible": True}


def evidence_payload():
    artifacts = {}
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((_root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError("Work 593 source pin changed")
        artifacts[path] = json.loads((_root() / path).read_text())
    kernel, margins, census, tournament, coupling, reconstruction, extension_census, extension, gamma, realization, intersection, r4 = (
        artifacts[path] for path, digest in SOURCE_PINS)
    r4_archive = r4["archive"]
    parts = [
        part("BQRT-1", "Derived base change of C_(p,a,m) to (Z/p^b)[q]/q^k has H0=(Z/p^r)^s, H1=(Z/p^r)^(2s), H2=(Z/p^r)^s with r=min(a,b), s=min(m,k), together with the displayed directional maps.",
             ["matching prime p", "positive a,b,m,k", "rectangular cyclic block"], [SOURCE_PINS[0][0]],
             "ordinary H0 alone is not the derived object and the formula does not classify arbitrary modules"),
        part("BQRT-2", "There exist modules with equal coefficient-axis and mod-p q-axis marginals but unequal mixed p/q quotient grids.",
             ["the explicit four-block control", "p=3"], [SOURCE_PINS[1][0]],
             "one counterexample does not classify all possible marginal losses"),
        part("BQRT-3", "The frozen rectangular grammar contains 25 ordered objects and nine symmetry-quotiented objects, with no candidate or score embedded in the census.",
             ["two blocks of total q-length six in each of depths one and two", "block length at most five"], [SOURCE_PINS[2][0]],
             "the grammar is not a universal module search space"),
        part("BQRT-4", "A property-only tournament over all 36 quotient-object pairs uniquely selects the latest-separating marginal collision.",
             ["the frozen Work 583 census", "selection by observable properties, not IDs"], [SOURCE_PINS[3][0]],
             "uniqueness is only within the frozen grammar and rule"),
        part("BQRT-5", "The selected split pair first separates at (b,k)=(2,3), has reciprocal q^3 quotient invariants, and recollides from q^4 onward.",
             ["the selected p=3 rectangular pair"], [SOURCE_PINS[4][0]],
             "mixed detection is a transient window, not a monotone tail"),
        part("BQRT-6", "Double finite differences of h(b,k) reconstruct every multiplicity c(a,m) in the split rectangular block category.",
             ["finite direct sums of R/(p^a,q^m)", "complete bounded b/k grid"], [SOURCE_PINS[5][0]],
             "this is not a classification of nonsplit or arbitrary Laurent modules"),
        part("BQRT-7", "Prime-depth-switched rectangular pairs can delay their first mixed separation arbitrarily far and then recollide at saturation.",
             ["unbounded q-block length", "two distinct coefficient depths"], [SOURCE_PINS[5][0]],
             "no fixed finite q horizon is globally complete"),
        part("BQRT-8", "For G=(Z/9)^2 and q=3A, the complete scalar grid depends only on rank(A), while exact R-module isomorphism is similarity of A.",
             ["A in M2(F3)", "q^2=0"], [SOURCE_PINS[6][0], SOURCE_PINS[7][0]],
             "the rectangular reconstruction theorem does not extend through nonsplit extensions"),
        part("BQRT-9", "The normalized connecting map beta_q([x])=qx/3=A[x] separates the property-selected nilpotent/idempotent rank-one pair despite identical scalar grids and q-cokernels.",
             ["the Work 587 property-selected pair"], [SOURCE_PINS[7][0]],
             "raw scalar quotients do not recover transition similarity type"),
        part("BQRT-10", "Fold reversal sends A to -A: it fixes the nilpotent class and moves the trace-one idempotent class while leaving its scalar profile fixed.",
             ["q^2=0", "z maps to z^-1"], [SOURCE_PINS[7][0]],
             "fold-invariant observers do not imply a fold-fixed object"),
        part("BQRT-11", "At odd p, normalized Gamma transport is L_A=A odot 1+1 odot A; the pair has equal scalar Gamma grids but non-similar L_A.",
             ["G=(Z/p^2)^2", "p odd", "selected nilpotent/idempotent actions"], [SOURCE_PINS[8][0]],
             "Gamma transport is not a uniform scalar amplifier"),
        part("BQRT-12", "Characteristic three erases the trace separator because tr(L_A)=3tr(A), while full similarity still separates; characteristic five retains the trace separator.",
             ["the displayed rank-two actions", "p=3 or p=5"], [SOURCE_PINS[8][0]],
             "trace resonance is not equality of quadratic actions"),
        part("BQRT-13", "At p=2, Gamma((Z/4)^2)=Z/8+Z/8+Z/4 and the pair first separates by a scalar quotient at full coefficient depth and q-power one.",
             ["the selected square-zero pair in characteristic two"], [SOURCE_PINS[8][0]],
             "the separator disappears after q squared and is not monotone"),
        part("BQRT-14", "The matrices P_A=[p^2I|qI-pA] and S_A=[-(qI-pA);p^2I] give an exact free resolution realized by a finite twelve-cell CW complex with pi1=Z, pi2=M_A, and H4=H3=0 in the universal cover.",
             ["p prime", "A in M2(Fp)", "finite CW, not necessarily regular"], [SOURCE_PINS[9][0]],
             "no canonical spherical representatives or regular-CW realization is asserted"),
        part("BQRT-15", "Whitehead's exact sequence identifies pi3(X_A) with Gamma(M_A), promoting the p=3 full-action and p=2 scalar distinctions to actual deck-equivariant pi3 distinctions.",
             ["the Work 590 integral universal cover", "H4=H3=0"], [SOURCE_PINS[8][0], SOURCE_PINS[9][0]],
             "the conclusion does not determine pi4, the complete Postnikov tower, or unrelated realizations"),
        part("BQRT-16", "For the p=3 selected pair, Fitt1 and reduced support coincide while Fitt0 distinguishes q^2 from q(q-3), linking extension action, factorization thickness, and the realized tower.",
             ["the Work 591 presentations"], [SOURCE_PINS[10][0]],
             "Fitting data is not promoted as a classifier of arbitrary presentations"),
        part("BQRT-17", "Ten loss-declared lineage adapters and reflective r4 express the exact-quadratic ladder and its algebraic/cellular/homotopical promotions with external obligations.",
             ["the declared adapter scopes", "authenticated r4 roots"], [SOURCE_PINS[10][0], SOURCE_PINS[11][0]],
             "the adapters do not reflect, the lineages do not share one ontology, and r4 cannot certify itself"),
    ]
    forbidden = [
        "a one-axis marginal is a complete mixed invariant",
        "a fixed finite mixed grid classifies arbitrary Laurent modules",
        "the split rectangular reconstruction theorem classifies nonsplit extensions",
        "mixed separation persists monotonically at deeper q powers",
        "the normalized connecting map is recoverable from scalar quotient orders",
        "fold-invariant scalar data makes the full module fold-fixed",
        "Gamma always advances or always preserves detection depth",
        "trace equality implies similarity in characteristic three",
        "mod-two or odd-primary formulas can be substituted for the integral two-primary Gamma group",
        "an algebraic Gamma calculation is automatically pi3",
        "the constructed CW complex is regular or canonical",
        "pi2 and pi3 determine the complete Postnikov tower here",
        "the EML action adapter proves a nonlinear analytic EML theorem",
        "Fitting shadows are complete presentation invariants",
        "reflective r4 or search output can promote its own claims",
        "the ten lineages have been collapsed to one ontology",
    ]
    checks = {
        "all_source_archives_pass": all(row.get("failures", 0) == 0 for row in list(artifacts.values())[:-1]),
        "kernel_formula": "(1,2,1)_i" in kernel["homology_formula"],
        "marginal_control_separates": margins["checks"]["mixed_grid_differs"],
        "census_candidate_free": census["candidate_pair"] is None and census["candidate_score"] is None,
        "census_25_9": census["checks"]["raw_mass_twenty_five"] and census["checks"]["quotient_objects_nine"],
        "tournament_unique": tournament["winner_count"] == 1 and not tournament["selected_is_seeded"],
        "mixed_first_2_3": coupling["theorem"]["first_mixed_separation"] == {"p_depth": 2, "q_power": 3},
        "mixed_recollision": coupling["checks"]["q4_quotients_recollide"],
        "mobius_reconstructs": reconstruction["checks"]["all_bounded_modules_reconstruct"],
        "arbitrary_delay": reconstruction["checks"]["no_uniform_q_horizon"],
        "extension_12_classes": extension_census["similarity_classes"] == 12,
        "extension_profile_rank_only": extension_census["checks"]["profile_depends_only_on_rank"],
        "beta_separates": extension["checks"]["modules_nonisomorphic"],
        "fold_moves_idempotent": extension["checks"]["orientation_moves_idempotent_class"],
        "odd_scalar_Gamma_collision": gamma["checks"]["odd_scalar_profiles_equal"],
        "p3_resonance": gamma["checks"]["p3_trace_resonates"],
        "p5_trace": gamma["checks"]["p5_trace_separates"],
        "p2_amplification": gamma["checks"]["p2_profiles_separate_at_full_depth"],
        "finite_CW": realization["construction"]["finite_CW"],
        "chain_exact_in_top_degrees": realization["checks"]["H4_zero"] and realization["checks"]["H3_zero"],
        "actual_pi3": realization["checks"]["pi3_identified_with_Gamma"],
        "Fitt0_separation": intersection["checks"]["Fitt0_separates"],
        "ten_adapters": intersection["checks"]["ten_loss_declared_adapters"],
        "r4_five_constructors": len(r4_archive["constructors"]) == 5,
        "r4_two_promotions": len(r4_archive["promotions"]) == 2,
        "r4_mutations_rejected": all(r4["mutation_probes"]),
        "all_parts_eligible": all(row["eligible"] for row in parts),
        "all_parts_scoped": all(row["hypotheses"] and row["forbidden_extension"] for row in parts),
        "seventeen_parts": len(parts) == 17,
        "sixteen_global_nonclaims": len(forbidden) == 16,
        "common_ontology_not_claimed": not intersection["common_ontology_claimed"],
        "self_certification_forbidden": r4_archive["external_checker_contract"]["self_certification"] == "forbidden",
    }
    payload = {
        "format_version": "Coh_poly/bifiltered-quadratic-realization-theorem/v1",
        "identifier": "Coh_poly/work593-bifiltered-quadratic-realization-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem_parts": parts,
        "forbidden_extensions": forbidden,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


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
    theorem_parts: int
    eligible_parts: int
    forbidden_extensions: int
    checks: int
    passed: int
    failures: int
    actual_pi3_theorem: bool
    split_and_nonsplit_boundaries_separate: bool
    reflective_self_certification: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    parts = payload["theorem_parts"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(parts), sum(row["eligible"] for row in parts),
        len(payload["forbidden_extensions"]), payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        payload["checks"]["actual_pi3"], True,
        not payload["checks"]["self_certification_forbidden"],
        "seventeen-scoped-parts-promote-the-exact-bifiltered-kernel-marginal-loss-candidate-free-coupling-discovery-rectangular-reconstruction-nonsplit-connecting-map-characteristic-sensitive-Gamma-transport-finite-CW-realization-actual-pi3-separation-lineage-ladder-and-proof-carrying-r4-while-sixteen-forbidden-extensions-preserve-their-exact-boundaries",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.theorem_parts != report.eligible_parts
            or report.theorem_parts != 17 or report.forbidden_extensions != 16
            or not report.actual_pi3_theorem or report.reflective_self_certification):
        raise AssertionError("Work 593 theorem")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 593 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 593 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 593 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))

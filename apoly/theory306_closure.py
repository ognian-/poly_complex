"""Close the reviewed bounded campaign without rewriting predecessor evidence."""
import hashlib
import json
import re
import subprocess

from theory257_adjudication import ROOT, file_sha, install, json_data


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {"path": path, "sha256": file_sha(ROOT / path)}


def dispositions():
    rows = [
        ("integral-norm-fold", "Native integral S4 action and full norm/carry transport",
         "integral", "Exact radical-fiber minima, ambient saturation and full NS generation remain open."),
        ("native-sixfold-cycles", "Actual regular embeddings, excess intersections and rank-eight generated lattice",
         "family", "Mixed intersections against the entire older library and ambient saturation remain open."),
        ("nodal-Prym", "All-base goodness for the named family, with five nodal character/support calculations",
         "prym", "Deep complex Chow consequence is source-scoped; rational projectors and octic correspondence require further proof."),
        ("noisy-native-existence", "Shared exact witnesses checked against all noisy measurements",
         "metric", "Bounded rational enumeration does not decide real infeasibility or authenticate the apparatus."),
        ("observed-spectral-refinement", "Minimal observed pencils, hidden modes and composed dynamic Schur residuals",
         "refinement", "Dense state-space minimality is not a native integral cellular reduction or full-spectrum deletion."),
        ("native-rational-localization", "Actual bounded separate-univariate inverse parser and curved jets",
         "native", "Mixed inverses, arbitrary coefficients, an all-algebra decision and a solid receiver remain unprovided."),
        ("ordered-Heisenberg", "Native integral swap and two independent secondary classes modulo full ambiguity",
         "ordered", "A strict full CE/ordered DGA or holomorphic comparison remains open."),
        ("metric-deformation", "Actual variation/constraint/relation complex and nonzero second-order obstruction",
         "deformation", "A complete cotangent resolution and all-order integrability are not established."),
        ("EML-native-jets", "938-gate compilation with independently checked jets at the specified native configuration",
         "eml", "Efficient arbitrary-point evaluation, stability and root selection remain distinct debts."),
        ("permitted-construction", "Replayable rational/square-root singular-chart construction traces",
         "construction", "Not universal root construction, physical motion or an impossibility theorem for other traces."),
        ("trace-dimensional-module", "Actual finite-factor right-module complex with trace cohomology and surviving obstruction",
         "module", "Only linearized base change; no nonlinear noncommutative geometry or infinite analytic limit."),
        ("residual-guided-search", "60 manually adjudicated source contacts, seven literal services and 16 guarded sketches",
         "search", "No autonomous theorem, ranking gain or new source-record-to-port binding is claimed."),
        ("fresh-halo-and-corpus", "Four blind clients followed by conditioned primary-source and native-client integration",
         "conditioned-halo", "All 15 broad benchmark obligations remain open; unrelated clients are unchanged."),
        ("trajectory-policy", "Eleven ancestry-linked post-outcome mathematical groups and readiness evaluation",
         "policy", "Independent holdouts, effective sample size and learned gains not established; training/RL disabled."),
        ("AC-sentinel", "Intentional no-op after no native legal-move trigger",
         "ac", "No new AC sequence, connectivity or nonreachability claim."),
    ]
    result = [{"lane": lane, "status": status,
               "evidence": pin(f"theory306-{slug}.md"), "remaining": debt}
              for lane, status, slug, debt in rows]
    return {
        "schema": "Theory306ScopeDisposition-v1",
        "baseline": pin("theory306-baseline.json"),
        "plan": pin("theory306-plan.md"), "rows": result,
        "all_required_bounded_work_complete": True,
        "standing_benchmark_discharge": 0, "automatic_promotions": 0,
    }


def close():
    validation = read("theory306-validation.json")
    publication = read("theory306-publication.json")
    receipts = [validation[key] for key in (
        "publication", "mathematics_tests", "sage_tests", "formal", "policy", "blind_receipt")]
    receipts += validation["commands"] + validation["independent_reviews"]
    for item in receipts:
        assert item == pin(item["path"]), item["path"]
    tests = read("theory306-tests.json")
    sage = read("theory306-sage-tests.json")
    formal = read("theory306-formal.json")
    for item in tests["test_sources"] + [sage["source"], formal["source"]]:
        assert item == pin(item["path"]), item["path"]
    assert tests["tests"] == 76 and sage["test_count"] == 5 and sage["exit_code"] == 0
    assert len(formal["theorems"]) == 4 and formal["compile"]["exit_code"] == 0
    assert "sorryAx" not in formal["compile"]["stdout"]
    assert len(validation["commands"]) == 12
    assert len(validation["independent_reviews"]) == 7
    assert validation["blind_inputs_checked_at_baseline"] == 16
    assert validation["standing_benchmark_discharge"] == validation["automatic_promotions"] == 0
    assert validation["atlas_counts"] == publication["global_counts"]
    assert validation["grammar_count"] == 44971 and validation["coordinate_count"] == 904
    for key in ("old_atlas_and_grammar_prefixes_preserved", "new_higher_incidence_resolves",
                "manual_snapshot_matches", "configuration_snapshot_matches"):
        assert validation[key], key
    for live, frozen in (("search-current.json", "theory306-current-config.json"),
                         ("search-manual.md", "theory306-search-manual-snapshot.md")):
        assert (ROOT / live).read_bytes() == (ROOT / frozen).read_bytes()
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    committed_validation = subprocess.check_output(
        ["git", "show", head + ":theory306-validation.json"], cwd=ROOT)
    assert committed_validation == (ROOT / "theory306-validation.json").read_bytes()
    # Only these explicit closure documents may differ from the validated phase.
    closing_paths = {"theory306.md", "theory306-successor-seed.md",
                     "theory306-obligation-transitions.json", "theory306-closure.json"}
    changed = subprocess.check_output(
        ["git", "diff", "--name-only", "HEAD", "-z"], cwd=ROOT).decode().split("\0")
    new = subprocess.check_output(
        ["git", "ls-files", "--others", "--exclude-standard", "-z"], cwd=ROOT).decode().split("\0")
    assert set(filter(None, changed + new)) <= closing_paths, sorted(set(filter(None, changed + new)) - closing_paths)
    scope_packet = dispositions()
    scope_data = json_data(scope_packet)
    scope_path = "theory306-obligation-transitions.json"
    paths = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=ROOT
    ).decode().split("\0")

    def selected(path):
        if path in ("theory306-closure.json", scope_path) or "__pycache__" in path:
            return False
        if path in ("search-current.json", "search-manual.md", "global-relation-complex-roadmap.md"):
            return True
        if any(tag in path for tag in ("theory306", "Theory306", "t306-")):
            return True
        match = re.fullmatch(r"work-(\d+)\.md", path)
        return bool(match and 40054 <= int(match[1]) <= 40092)

    pins = [pin(path) for path in sorted(set(paths)) if selected(path) and (ROOT / path).is_file()]
    pins.append({"path": scope_path, "sha256": hashlib.sha256(scope_data).hexdigest()})
    pins.sort(key=lambda row: row["path"])
    assert sum(bool(re.fullmatch(r"work-\d+\.md", p["path"])) for p in pins) == 39
    assert sum(p["path"].startswith("evidence/Theory306-work-") for p in pins) == 39
    for path in ("theory306.md", "theory306-successor-seed.md", "theory306-obligation-transitions.json",
                 "theory306-rational-Prym-successor-scout.md"):
        assert any(item["path"] == path for item in pins), path
    closure = {
        "schema": "Theory306Closure-v1", "baseline_commit": read("theory306-baseline.json")["commit"],
        "planning_commit": "523d085db", "mathematics_commit": "e8b4ec33b",
        "validated_publication_commit": head, "closure_commit": "commit containing this file; no self hash",
        "work_range": [40054, 40092], "evidence_pins": pins, "scope_disposition": scope_packet["rows"],
        "python_tests": 76, "host_sage_tests": 5, "CLI_checks": 12, "Lean_kernels": 4,
        "independent_review_reports": 7, "publication": publication,
        "recurring_lanes": {
            "blind_halo": "Fresh four-client sentinel before current mirror intake; all 16 inputs baseline-pinned",
            "corpus": "Read-only exact-source, adapter and orthogonal guard roles; fixed-family deformation primary-source fallback",
            "independent_review": "Seven scoped reports; overlaps disclosed, no voting-based promotion",
            "trajectory": "Eleven grouped post-outcome families; readiness evaluated, not independent samples",
            "training": "Intentional no-op without independent holdouts and equal-checker-budget evidence; no weights or RL",
            "AC": "Intentional no-op without a legal-move producer; no historical trust replay",
            "worker_capacity": "Thread cap handled by reassigning a nonblind attacker; blind/corpus agent fresh",
        },
        "unchanged_boundaries": [
            "General Hodge and all 15 broad standing benchmark gates remain open",
            "Full octic integral NS generation, saturation and coset minima not established",
            "No complete real feasibility or global permitted-construction procedure",
            "No arbitrary-A section decision or solid receiver cast",
            "Rational Prym Chow projectors and octic correspondence still require a dedicated proof",
            "No fractional point-set cells or nonlinear noncommutative geometry",
            "Historical source-role coverage 279845 unchanged; no generic source-record bindings",
            "No autonomous-discovery, learned-ranking or whole-atlas acceleration claim",
        ],
        "authority": "Reviewed local proofs, exact computations, source-scoped deep theorems and four Lean kernels remain distinct",
        "successor": "theory306-successor-seed.md", "automatic_promotions": 0,
    }
    # No completion metadata is written until every preceding check has passed.
    install(scope_path, scope_data)
    install("theory306-closure.json", json_data(closure))
    print("PASS Theory306 closure:", len(pins), "pinned files, 39 works, 81 tests, four Lean kernels")


if __name__ == "__main__":
    close()

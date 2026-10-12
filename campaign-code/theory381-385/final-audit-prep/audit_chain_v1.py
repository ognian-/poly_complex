"""Read-only evidence/continuity audit; no mathematics replay or goal mutation.

--prepare permits a future campaign to be absent. --final requires all five
actual-clean documentary closures and an observed clean, pushed final HEAD.
Output is stdout only; redirect outside this repository to preserve cleanliness.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import argparse
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
CAP = 100_000_000
EXPECTED = dict(parents=63, facets=557, bindings=2298,
                completed_inputs=86, contexts=5307, source_actions=46)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=False).encode()).hexdigest()


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, timeout=180).stdout.strip()


class Audit:
    def __init__(self):
        self.reads = {}

    def pin(self, name):
        p = (ROOT / name).resolve()
        require(p.is_relative_to(ROOT), "Uncontained evidence path")
        before = p.stat()
        raw = p.read_bytes()
        after = p.stat()
        stamp = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
        require(stamp(before) == stamp(after), "Evidence changed while reading: " + name)
        self.reads[p] = stamp(after)
        return dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())

    def read(self, ref):
        require(self.pin(ref["path"]) == {k: ref[k] for k in ("path", "bytes", "sha256")},
                "Evidence pin mismatch: " + ref["path"])
        return json.loads((ROOT / ref["path"]).read_bytes())

    def load(self, name):
        ref = self.pin(name)
        return ref, self.read(ref)

    def check_pin(self, ref):
        require(self.pin(ref["path"]) == {k: ref[k] for k in ("path", "bytes", "sha256")},
                "Evidence pin mismatch: " + ref["path"])

    def stable(self):
        for p, old in self.reads.items():
            s = p.stat()
            require(old == (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns),
                    "An audited file changed during the audit: " + str(p))


def scope_identity(audit, ref):
    scope = audit.read(ref)
    require(ref["bytes"] < CAP, "Scope exceeds strict repository byte cap")
    view = audit.read(scope["operative_binding_view"])
    life = audit.read(scope["local_debt_lifecycle"])
    require(view["local_lifecycle"] == scope["local_debt_lifecycle"], "Lifecycle routing mismatch")
    pairs = {tuple(r) for r in view["operative_pairs"]}
    done = {tuple(r) for r in view["completed_local_pairs"]}
    require(len(pairs) == len(view["operative_pairs"]) and len(done) == len(view["completed_local_pairs"]),
            "Duplicate binding identity")
    require(not pairs & done and pairs | done == {tuple(r) for r in view["all_historical_pairs"]},
            "Incomplete operative/completed partition")
    require(done == {(r["commitment_id"], r["facet_id"]) for r in life["completed_bindings"]},
            "Completed input identities differ")
    questions = scope["questions"]
    parents = {r["commitment_id"] for r in questions}
    require(len(parents) == len(questions) and parents == set(scope["carried_commitment_ids"])
            == set(scope["must_attempt_commitment_ids"]), "Parent identity conservation failure")
    require(life["all_broad_original_parents_pending"] is True, "Broad parent pending boundary changed")
    contexts = {r["commitment_id"]: r["current_facet_receiver_interpretations"] for r in questions}
    actions = {r["commitment_id"]: r.get("accepted_pending_source_actions_from_theory368", [])
               for r in questions}
    counts = dict(parents=len(parents), facets=len({f for _, f in pairs}), bindings=len(pairs),
                  completed_inputs=len(done), contexts=sum(map(len, contexts.values())),
                  source_actions=sum(map(len, actions.values())))
    require(counts == EXPECTED, "Complete frontier count mismatch: " + str(counts))
    return scope, dict(counts=counts, parents=digest(sorted(parents)),
        operative_bindings=digest(sorted(pairs)), completed_inputs=digest(sorted(done)),
        historical_contexts=digest(contexts), literal_source_actions=digest(actions))


def campaign(audit, number, inherited_identity, previous_receipt):
    bp, baseline = audit.load(f"theory{number}-baseline.json")
    vp, validation = audit.load(f"theory{number}-validation-v1.json")
    require(validation["status"] == "PASS-WITH-EXPLICIT-GUARDS", "Campaign lacks validation PASS")
    require(baseline["actual_predecessor_closure"] == previous_receipt, "Broken predecessor receipt chain")
    require(validation["baseline_commit"] == baseline["repository_commit"], "Baseline commit differs")
    previous = audit.read(previous_receipt)
    git("merge-base", "--is-ancestor", previous["synthesis_commit"], baseline["repository_commit"])
    previous_at_baseline = subprocess.check_output(["git", "-C", str(ROOT), "show",
        baseline["repository_commit"] + ":" + previous_receipt["path"]])
    require(sha256(previous_at_baseline).hexdigest() == previous_receipt["sha256"],
            "Baseline does not contain predecessor documentary closure")
    require(validation["automatic_promotions"] == 0, "Automatic promotion boundary violated")
    for key, ref in validation.items():
        if isinstance(ref, dict) and {"path", "sha256", "bytes"} <= ref.keys():
            audit.check_pin(ref)
    publication = audit.read(validation["publication"])
    math = audit.read(validation["root_mathematics"])
    require(math["root_adjudicated"] is True, "Mathematics lacks root adjudication")
    selected = audit.read(math["selected"])
    require(len(selected["records"]) == publication["scoped_mathematical_records"]
            == validation["scoped_records"], "Scoped clause count mismatch")
    for ref in math["reviews"] + math["lane_advisories"]:
        audit.check_pin(ref)
    roles = None
    if "root_input_versions" in validation:
        roles = audit.read(validation["root_input_versions"])
        require(roles["root_adjudicated"] is True, "Role map is not root adjudicated")
        required = {"selected_records", "reviewed_mathematics", "record_assembly", "residual_decisions",
                    "residual_handoff", "local_debt_lifecycle", "successor_portfolio"}
        require(required <= roles["inputs"].keys(), "Incomplete authoritative role map")
        for ref in roles["inputs"].values():
            audit.check_pin(ref)
        for role, expected in [("selected_records", math["selected"]),
            ("reviewed_mathematics", validation["root_mathematics"]),
            ("residual_handoff", validation["residual_handoff"]),
            ("local_debt_lifecycle", validation["local_debt"]),
            ("successor_portfolio", validation["successor_test_portfolio"])]:
            require(roles["inputs"][role] == expected, "Authoritative role mismatch: " + role)
    else:
        require(number == 381, "Later campaign requires an authoritative role map")
    effort = audit.read(validation["protected_effort"])
    ratio = Fraction(str(effort["protected_implementation_units"])) / Fraction(str(effort["total_substantive_units"]))
    require(ratio == Fraction(effort["protected_fraction"]) >= Fraction(1, 4), "Protected effort below quarter or ratio mismatch")
    halo = audit.read(validation["halo"])
    require(len(halo["clients"]) == 4 and halo["automatic_promotions"] == 0, "Four-client halo missing")
    audit.check_pin(halo["blind"])
    audit.check_pin(halo["blind_adjudication"])
    corpus = audit.read(validation["source_context"])
    require(corpus["mirrors_read_only"] is True and corpus["literal_source_actions"] == 46,
            "Corpus or literal source boundary missing")
    for key in ("phase_evidence", "phase_separated_lane_advisories", "fresh_reviews"):
        require(corpus[key], "Missing recurring corpus/review lane: " + key)
        for ref in corpus[key]:
            audit.check_pin(ref)
    trajectory = audit.read(validation["trajectory"])
    require(trajectory["automatic_promotions"] == 0, "Trajectory authority boundary changed")
    for key in ("actual_evaluation", "dataset", "model_card"):
        audit.check_pin(trajectory[key])
    checks = []
    for ref in validation["actual_checks"]:
        receipt = audit.read(ref)
        require(str(receipt.get("status", "")).startswith("PASS"), "Actual validation check did not pass: " + ref["path"])
        checks.append(ref)
    scope, identity = scope_identity(audit, validation["successor"])
    require(identity == inherited_identity, "Exact inherited frontier identities or contexts changed")
    coverage = audit.read(validation["full_coverage"])
    require(coverage["root_adjudicated"] is True and coverage["automatic_promotions"] == 0,
            "Complete receiver coverage lacks root authority")
    coverage_pairs = [(r["commitment_id"], r["facet_id"]) for r in coverage["rows"]]
    require(len(coverage_pairs) == len(set(coverage_pairs)) == EXPECTED["bindings"]
            and digest(sorted(coverage_pairs)) == identity["operative_bindings"],
            "Root receiver coverage omits or duplicates a pending binding")
    for row in coverage["rows"]:
        require(row.get("primary_binding_pass") and row.get("primary_facet_pass")
                and row.get("review_qualifications") and row.get("current_residual") is not None,
                "Binding pass, review or residual missing")
    portfolio = audit.read(validation["successor_test_portfolio"])
    require(portfolio["root_adjudicated"] is True and portfolio["proposed_campaign"] == f"Theory{number+1}"
            and portfolio["tests"], "Complete successor portfolio is not root adopted")
    require(scope[f"root_theory{number}_successor_test_portfolio"] == validation["successor_test_portfolio"],
            "Scope routes to different successor portfolio")
    registry = audit.read(validation["checked_services"])
    require(len(registry["services"]) == validation["checked_services_total"], "Service count mismatch")
    base_services = audit.read(baseline["checked_services"])["services"]
    require(registry["services"][:len(base_services)] == base_services, "Inherited service prefix changed")
    apath = f"campaign-code/theory{number}/actual-clean-closure-v1.json"
    actual = None
    ap = None
    documentary = None
    if (ROOT / apath).exists():
        ap, actual = audit.load(apath)
        require(actual["campaign"] == number and actual["clean_tree"] is True
                and actual["status_porcelain"] == "" and actual["automatic_promotions"] == 0,
                "Actual clean receipt malformed")
        require(actual["validation"] == vp and actual["complete_successor"] == validation["successor"],
                "Actual clean receipt routes to different validation or successor")
        closure = audit.read(actual["closure"])
        require(closure["full_successor"] == validation["successor"], "Closure successor differs")
        git("merge-base", "--is-ancestor", baseline["repository_commit"], actual["synthesis_commit"])
        documentary = git("log", "-1", "--diff-filter=A", "--format=%H", "--", apath)
        require(sha256(subprocess.check_output(["git", "-C", str(ROOT), "show", documentary+":"+apath])).hexdigest()
                == ap["sha256"], "Actual receipt differs from its documentary commit")
        git("merge-base", "--is-ancestor", actual["synthesis_commit"], documentary)
        git("merge-base", "--is-ancestor", documentary, "HEAD")
    return dict(campaign=number, status="actual-clean-closed" if actual else "validated-awaiting-actual-clean",
        baseline=bp, baseline_commit=baseline["repository_commit"], validation=vp,
        synthesis_commit=actual["synthesis_commit"] if actual else None, documentary_commit=documentary,
        actual_clean_closure=ap, accepted_scoped_clauses=validation["scoped_records"],
        new_checked_services=validation["new_checked_services"], total_checked_services=validation["checked_services_total"],
        native_rules=validation["native_rules"], native_interfaces=validation["native_interfaces"],
        new_native_rules=publication["new_native_rules"], new_native_interfaces=publication["new_native_interfaces"],
        cumulative_reviewed=validation["current_library"], cumulative_scoped=validation["current_scoped"],
        effort_fraction=str(ratio), effort_percent=float(ratio*100), effort_is_estimated=True,
        effort_evidence=validation["protected_effort"], blind=halo["blind"], corpus=validation["source_context"],
        mathematics=validation["root_mathematics"], actual_checks=checks, trajectory=validation["trajectory"],
        manual=validation["manual"], root_input_versions=validation.get("root_input_versions"),
        coverage=validation["full_coverage"], successor=validation["successor"],
        successor_test_count=len(portfolio["tests"]), complete_inheritance=identity), ap


def run(final=False):
    audit = Audit()
    goal_pin, goal = audit.load("theory381-385-goal-v1.json")
    require(goal["automatic_promotions"] == 0, "Goal authority boundary changed")
    base_pin, base = audit.load("campaign-code/theory380/actual-clean-closure-v1.json")
    _, identity = scope_identity(audit, base["complete_successor"])
    rows = []
    previous = base_pin
    for number in range(381, 386):
        if not (ROOT / f"theory{number}-validation-v1.json").exists():
            rows.append(dict(campaign=number, status="not-yet-validated", future_work_required=True))
            require(not final, f"Theory{number} still requires validated actual closure")
            continue
        require(previous is not None, "Successor validation exists before actual predecessor closure")
        row, previous = campaign(audit, number, identity, previous)
        rows.append(row)
        require(not final or previous is not None, "Missing actual clean documentary closure")
    final_git = None
    if final:
        head = git("rev-parse", "HEAD")
        require(not git("status", "--porcelain", "--untracked-files=all"), "Final tree is not clean")
        require(git("rev-parse", "@{upstream}") == head, "HEAD differs from local upstream")
        branch = git("symbolic-ref", "--short", "HEAD")
        remote = git("config", f"branch.{branch}.remote")
        merge = git("config", f"branch.{branch}.merge")
        remote_rows = git("ls-remote", "--exit-code", remote, merge).splitlines()
        require(len(remote_rows) == 1 and remote_rows[0].split()[0] == head, "Actual remote does not contain final HEAD")
        _, pointer = audit.load("research-frontier-current.json")
        require(pointer["active_campaign"] == 385 and pointer["active_campaign_status"] == "actual-clean-closed",
                "Current pointer lacks actual Theory385 closure")
        require(pointer["actual_clean_closure"] == previous and pointer["commitment_scope"] == rows[-1]["successor"],
                "Final pointer does not route to complete Theory386 scope")
        require(git("rev-parse", "HEAD") == head and not git("status", "--porcelain", "--untracked-files=all"),
                "Repository changed during final audit")
        final_git = dict(head=head, branch=branch, remote=remote, remote_ref=merge,
                         local_upstream_matches=True, actual_remote_matches=True, clean_tree=True)
    audit.stable()
    return dict(schema="FiveCampaignReadOnlyChainAudit-v1", status="PASS" if final else "PREPARED-PARTIAL-CHAIN",
        automatic_promotions=0, mathematical_replays=0, atlas_mutations=0, goal_complete=False,
        authority="Read-only root advisory; final goal decision remains root.", enclosing_goal=goal_pin,
        baseline_actual_closure=base_pin, campaigns=rows, exact_inherited_identity=identity,
        final_git=final_git, immutable_files_checked=len(audit.reads),
        limitations=["Effort fractions are estimated substantive implementation units, not measured time.",
          "Clauses, checkers and trajectory cases are not independent discoveries or distinct papers.",
          "Native composition is reported separately from callable source checkers and written results.",
          "Historical clean observations are pinned receipts; current final cleanliness is independently observed.",
          "Historical mutable alias pins are not recursively treated as current authority.",
          "File stability checks are ordinary filesystem observations, not an atomic snapshot."])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", action="store_true")
    mode.add_argument("--final", action="store_true")
    args = parser.parse_args()
    try:
        result = run(final=args.final)
    except (ValueError, OSError, KeyError, IndexError, subprocess.SubprocessError) as error:
        print(json.dumps(dict(status="FAIL", error=str(error), goal_complete=False, automatic_promotions=0)))
        sys.exit(1)
    print(json.dumps(result, sort_keys=True, indent=2))

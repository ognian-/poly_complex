#!/usr/bin/env python3
"""Root-only documentary gate for Theory395--398. No goal, commit, or push API.

Default commands are read-only. Only ``prepare --apply --root-adjudicated``
may add a goal-ready receipt and update research-frontier-current.json. Even
then goal_complete remains false. ``verify-final`` checks the later documentary
commit and actual remote before permitting a separate root goal-tool call.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
CAMPAIGNS = [395, 396, 397, 398]
BASELINE = "85c642d686c19d411b3c3d464a3ed0ca7cc70ce0"
THREAD = "01a1022b-a798-7760-9a53-4533ca67ae01"
GOAL = "theory395-398-goal-v1.json"
POINTER = "research-frontier-current.json"
HERE = "campaign-code/theory398/publication-engineering/"
READY = HERE + "goal-ready-v2.json"
POINTER_BEFORE = HERE + "pre-goal-ready-pointer-v2.json"
SUCCESSOR = "planning/after-theory398/scope-v1.json"
CAP = 100_000_000


def need(condition, message):
    if not condition:
        raise ValueError(message)


def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False,
                       indent=2, allow_nan=False) + "\n").encode()


def zero(value, label):
    need(type(value.get("automatic_promotions")) is int and
         value["automatic_promotions"] == 0, label + ": automatic promotions")


def active_goal(value, objective):
    goal = value["goal"]
    need(goal["threadId"] == THREAD and goal["objective"] == objective,
         "Different enclosing goal thread/objective")
    need(goal["status"] == "active", "Goal receipt is not active")


def assert_state(state, *, final=False):
    """Pure gate used by collection and hostile fixtures; no authority by itself."""
    zero(state, "final state")
    need(state["authorized_campaigns"] == CAMPAIGNS and
         state["requested_campaign_count"] == 4, "Wrong four-campaign scope")
    need(state["goal_status"] == "active" and state["goal_complete"] is False,
         "Premature goal completion or non-active goal")
    need(state["active_campaign"] == 398 and
         state["active_campaign_status"] == "actual-clean-closed",
         "Theory398 is not the current actually closed campaign")
    need(state["successor_campaign"] == 399 and
         state["successor_opened"] is False, "Theory399 has been opened")
    need(state["successor_complete"] is True, "Incomplete Theory399 successor")
    need(state["pending_discussion_supplements"] == [], "Unabsorbed discussion leads")
    need(state["next_scope_refresh_required"] is False, "Successor requires refresh")
    rows = state["campaigns"]
    need([row["campaign"] for row in rows] == CAMPAIGNS,
         "Missing, repeated, or reordered campaign")
    previous_head = BASELINE
    for row in rows:
        c = row["campaign"]
        need(all(type(row[k]) is str and re.fullmatch(r"[0-9a-f]{40}", row[k])
                 for k in ("baseline_commit", "documentary_commit")),
             f"Theory{c}: malformed commit")
        need(row["baseline_commit"] == previous_head,
             f"Theory{c} baseline does not consume preceding documentary closure")
        for key in ("executed", "closed", "pins_verified", "baseline_is_ancestor",
                    "synthesis_is_ancestor", "documentary_receipt_committed",
                    "complete_successor_verified"):
            need(row[key] is True, f"Theory{c}: missing {key}")
        need(row["automatic_promotions"] == 0 and
             type(row["automatic_promotions"]) is int, f"Theory{c}: promotion boundary")
        need(type(row["paper_execution_fraction"]) is str and
             Fraction(row["paper_execution_fraction"]) >= Fraction(1, 4),
             f"Theory{c}: paper-to-execution fraction below one quarter")
        previous_head = row["documentary_commit"]
    for key in ("clean_tree", "all_artifacts_committed", "current_398_verifier_passed",
                "alias_bytes_match", "no_399_execution_artifacts"):
        need(state[key] is True, "Missing final condition: " + key)
    need(re.fullmatch(r"[0-9a-f]{40}", state["head"]) is not None, "Malformed HEAD")
    need(state["head"] == state["upstream_head"] == state["remote_head"],
         "HEAD/upstream/live remote differ")
    need(state["remote"] not in ("", ".") and
         state["remote_branch"].startswith("refs/heads/"), "Real tracked remote required")
    if final:
        for key in ("goal_ready_receipt_committed", "goal_ready_pointer_verified",
                    "documentary_changes_only", "preparation_head_is_ancestor"):
            need(state[key] is True, "Missing documentary final condition: " + key)
    return dict(goal_scope_achieved=True, goal_complete=False,
                enclosing_goal_still_active=True,
                eligible_for_tool_goal_completion=final,
                tool_goal_mutations=0, automatic_promotions=0)


class Repository:
    def __init__(self, root=ROOT):
        self.root = Path(root).resolve()
        self.checked = {}

    def path(self, name):
        need(type(name) is str and name and not Path(name).is_absolute() and
             ".." not in Path(name).parts, "Unsafe repository path")
        p = self.root / name
        need(p.resolve().is_relative_to(self.root), "Path leaves repository")
        need(not any(x.is_symlink() for x in [p, *p.parents] if x != self.root.parent),
             "Symlinked evidence/output is not accepted")
        return p

    def read(self, name):
        return json.loads(self.path(name).read_bytes())

    def git(self, *args, raw=False):
        out = subprocess.check_output(["git", *args], cwd=self.root,
                                      stderr=subprocess.PIPE, timeout=60)
        return out if raw else out.decode().strip()

    def clean(self):
        return not self.git("status", "--porcelain", "--untracked-files=all")

    def pin(self, name, committed=True):
        p = self.path(name)
        need(p.is_file(), "Missing evidence: " + name)
        raw = p.read_bytes()
        need(len(raw) < CAP, "Individual artifact exceeds conservative GitHub cap: " + name)
        result = dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())
        if committed:
            need(self.git("show", "HEAD:" + name, raw=True) == raw,
                 "Evidence is not the committed HEAD bytes: " + name)
        return result

    def checked_pin(self, ref):
        need(type(ref) is dict and {"path", "bytes", "sha256"} <= ref.keys(),
             "Invalid pin")
        need(type(ref["bytes"]) is int and 0 <= ref["bytes"] < CAP and
             type(ref["sha256"]) is str and
             re.fullmatch(r"[0-9a-f]{64}", ref["sha256"]) is not None, "Invalid pin fields")
        key = (ref["path"], ref["bytes"], ref["sha256"])
        if key not in self.checked:
            actual = self.pin(ref["path"])
            need(all(actual[k] == ref[k] for k in actual), "Changed evidence: " + ref["path"])
            self.checked[key] = actual
        return self.checked[key]

    def pinned(self, ref):
        self.checked_pin(ref)
        return self.read(ref["path"])

    def pin_tree(self, value):
        # Check declared pins in the supplied document, without recursively
        # opening every source. Historical append-only ledger prefixes are not
        # submitted here: whole-file equality would incorrectly reject growth.
        if isinstance(value, dict):
            if {"path", "bytes", "sha256"} <= value.keys():
                self.checked_pin(value)
            else:
                for child in value.values():
                    self.pin_tree(child)
        elif isinstance(value, list):
            for child in value:
                self.pin_tree(child)

    def ancestor(self, older, newer):
        need(all(re.fullmatch(r"[0-9a-f]{40}", x) for x in (older, newer)), "Invalid commit")
        return subprocess.run(["git", "merge-base", "--is-ancestor", older, newer],
                              cwd=self.root, check=False, timeout=60).returncode == 0

    def remote_state(self):
        branch = self.git("symbolic-ref", "--quiet", "--short", "HEAD")
        remote = self.git("config", "--get", "branch." + branch + ".remote")
        merge = self.git("config", "--get", "branch." + branch + ".merge")
        need(remote and remote != "." and merge.startswith("refs/heads/"),
             "Real tracked remote required")
        rows = self.git("ls-remote", "--exit-code", remote, merge).splitlines()
        need(len(rows) == 1 and rows[0].split()[1] == merge, "Ambiguous remote branch")
        return dict(head=self.git("rev-parse", "HEAD"),
                    upstream_head=self.git("rev-parse", "@{upstream}"),
                    remote_head=rows[0].split()[0], remote=remote, remote_branch=merge)


def campaign_receipt(repo, c, objective, head):
    """Consume frozen validation and actual closure; do not replay mathematics."""
    paths = dict(baseline=f"theory{c}-baseline.json",
                 validation=f"theory{c}-validation-v1.json",
                 closure=f"theory{c}-closure-v1.json",
                 actual_clean=f"campaign-code/theory{c}/actual-clean-closure-v1.json",
                 executed=f"campaign-code/theory{c}/executed-scope-v1.json",
                 successor=f"planning/after-theory{c}/scope-v1.json")
    refs = {k: repo.pin(p) for k, p in paths.items()}
    b, v, cl, a, ex, successor = [repo.read(paths[k]) for k in paths]
    for label, value in (("baseline", b), ("validation", v), ("closure", cl),
                         ("actual clean", a), ("executed scope", ex), ("successor", successor)):
        zero(value, f"Theory{c} " + label)
    need(b["campaign"] == c and ex["campaign_index"] == c and
         a["campaign"] == c, "Campaign identity mismatch")
    active_goal(repo.pinned(b["goal"]), objective)
    repo.checked_pin(b["execution_scope"])
    repo.pin_tree(v)
    repo.pin_tree(cl)
    repo.pin_tree(ex["closure_evidence"])
    need(v["status"] == "PASS-WITH-EXPLICIT-GUARDS" and
         v["goal_complete"] is False and v["enclosing_goal_still_active"] is True,
         f"Theory{c}: validation status/goal boundary")
    need(v["baseline"] == refs["baseline"] and v["baseline_commit"] == b["repository_commit"],
         "Validation baseline mismatch")
    need(a["clean_tree"] is True and a["status_porcelain"] == "" and
         a["next_campaign_unopened"] is True and a["goal_complete"] is False,
         "Actual clean receipt is not valid")
    need(a["validation"] == refs["validation"] == cl["validation"] and
         a["closure"] == refs["closure"] and
         a["complete_successor"] == cl["full_successor"] == v["successor"] == refs["successor"],
         "Campaign closure/validation/successor pin mismatch")
    need(ex["closure_evidence"]["successor_scope"] == [refs["successor"]],
         "Executed scope lacks the complete successor")
    official = repo.pinned(v["official_closure"])
    scheduled = repo.pinned(v["official_successor"])
    need(official["status"] == scheduled["status"] == "PASS" and
         scheduled["campaign_executed"] is False and scheduled["all_pending_in_scope"] is True,
         "Official closure or complete-unexecuted successor failed")
    pending = official["pending"]
    need(len(pending) == len(set(pending)) == official["attempted"] == v["parents"],
         "Official current commitment attempts do not cover parents")
    need(set(pending) == {q["commitment_id"] for q in successor["questions"]},
         "Successor dropped pending parents")
    need(successor["successor_campaign"] == c + 1 and successor["successor_opened"] is False and
         successor["root_finalization_pending"] is False and
         successor["complete_successor_freeze_pending"] is False and
         successor["goal_complete"] is False, "Successor is not frozen and unopened")
    repo.pin_tree(successor["complete_current_inputs"])
    need(successor["complete_current_inputs"]["portfolio"] == v["successor_test_portfolio"],
         "Current successor portfolio differs from validated portfolio")
    if c < 398:
        next_baseline = repo.read(f"theory{c+1}-baseline.json")
        capture_ref = repo.pin(f"campaign-code/theory{c+1}/prep/predecessor-capture-v1.json")
        capture = repo.read(capture_ref["path"])
        final_ref = capture["actual_predecessor_final_verification"]
        final = repo.pinned(final_ref)
        need(next_baseline["actual_predecessor_closure"] == refs["actual_clean"] and
             capture["actual_predecessor_closure"] == refs["actual_clean"],
             "Next campaign did not consume this actual clean closure")
        need(final["status"] == "PASS" and final["campaign"] == c and
             final["successor_campaign"] == c+1 and final["goal_complete"] is False and
             final["enclosing_goal_still_active"] is True,
             "Predecessor actual final verifier did not pass")
        for key in ("clean_tree", "actual_clean_receipt_verified", "complete_successor_verified",
                    "documentary_receipt_committed", "baseline_is_ancestor", "synthesis_is_ancestor"):
            need(final[key] is True, "Predecessor final verifier missing " + key)
        need(final["head"] == final["upstream_head"] == final["remote_head"] ==
             next_baseline["repository_commit"] == capture["repository_commit"],
             "Predecessor remote/documentary head is not the next baseline")
        need(final["actual_clean_receipt"] == refs["actual_clean"] and
             final["validation"] == refs["validation"] and
             final["complete_successor"] == refs["successor"], "Captured closure pins differ")
        documentary = final["head"]
        refs.update(next_capture=capture_ref, historical_final_verification=final_ref)
    else:
        documentary = head
    need(repo.git("show", documentary + ":" + paths["actual_clean"], raw=True) ==
         repo.path(paths["actual_clean"]).read_bytes(), "Actual receipt absent from documentary commit")
    return dict(campaign=c, baseline_commit=b["repository_commit"],
                documentary_commit=documentary, synthesis_commit=a["synthesis_commit"],
                executed=True, closed=True, pins_verified=True,
                baseline_is_ancestor=repo.ancestor(b["repository_commit"], a["synthesis_commit"]),
                synthesis_is_ancestor=repo.ancestor(a["synthesis_commit"], documentary) and
                                      repo.ancestor(documentary, head),
                documentary_receipt_committed=True, complete_successor_verified=True,
                paper_execution_fraction=v["paper_execution_fraction"],
                automatic_promotions=0, evidence=refs)


def current_verifier_path(path):
    """Only the exact root-reviewed current implementation may be executed."""
    need(type(path) is str and path ==
         "campaign-code/theory398/publication-engineering/finish_campaign_v7.py",
         "Unexpected current closure implementation")
    return path


def collect(repo, *, final=False):
    need(repo.clean(), "Working tree must be clean before final-goal verification")
    original_head = repo.git("rev-parse", "HEAD")
    definition = repo.read(GOAL)
    need(definition["campaigns"] == CAMPAIGNS and definition["baseline"] == BASELINE and
         definition["goal_status_at_opening"] == "active", "Enclosing goal definition changed")
    zero(definition, "goal definition")
    pointer = repo.read(POINTER)
    need(pointer["active_campaign"] == 398 and pointer["active_campaign_status"] == "actual-clean-closed",
         "Four campaigns are not closed; Theory398 must remain current")
    need(pointer["goal_complete"] is False and pointer["enclosing_goal_still_active"] is True,
         "Premature pointer goal completion")
    goal_ref = repo.read("theory398-baseline.json")["goal"]
    active_goal(repo.pinned(goal_ref), definition["objective"])
    rows = [campaign_receipt(repo, c, definition["objective"], original_head) for c in CAMPAIGNS]
    validation = repo.read("theory398-validation-v1.json")
    successor = repo.read(SUCCESSOR)
    need(pointer["commitment_scope"] == repo.pin(SUCCESSOR) and
         pointer["active_execution_scope"] == repo.pin("campaign-code/theory398/executed-scope-v1.json") and
         pointer["current_validation"] == repo.pin("theory398-validation-v1.json") and
         pointer["actual_clean_closure"] == repo.pin("campaign-code/theory398/actual-clean-closure-v1.json"),
         "Current pointer does not identify final execution/closure/successor")
    need(pointer["campaign_scope_achieved"] is True and pointer["next_campaign_opened"] is False,
         "Current campaign is not closed or successor opened")
    forbidden = ["theory399-baseline.json", "theory399-scoped-math-publication-v1.json",
                 "theory399-closure-v1.json", "campaign-code/theory399/execution-scope-v1.json",
                 "campaign-code/theory399/executed-scope-v1.json",
                 "campaign-code/theory399/actual-clean-closure-v1.json"]
    unopened = not any(repo.path(p).exists() for p in forbidden)
    # Use the actual current closure verifier. Historical campaigns are checked
    # through their committed receipts/captures, rather than rerunning old work.
    verifier = validation["closure_implementation"]
    repo.checked_pin(verifier)
    current_verifier_path(verifier["path"])
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    run = subprocess.run([sys.executable, str(repo.path(verifier["path"])), "verify-final"],
                         cwd=repo.root, env=env, capture_output=True, text=True, timeout=60)
    need(run.returncode == 0, "Current Theory398 verify-final failed: " + run.stderr[-2000:])
    current = json.loads(run.stdout)
    need(current["status"] == "PASS" and current["campaign"] == 398 and
         current["campaign_scope_achieved"] is True and current["goal_complete"] is False and
         current["eligible_for_tool_goal_completion"] is False,
         "Per-campaign final verifier changed its authority boundary")
    remote = repo.remote_state()
    need(current["head"] == remote["head"] == original_head and
         current["remote_head"] == remote["remote_head"], "Repository/remote moved during checks")
    need(repo.clean(), "Working tree changed during final-goal verification")
    aliases = (repo.path("search-current.json").read_bytes() ==
               repo.path("theory398-search-current-v1.json").read_bytes() and
               repo.path("search-manual.md").read_bytes() ==
               repo.path("theory398-search-manual-v1.md").read_bytes())
    state = dict(authorized_campaigns=pointer["authorized_campaigns"],
                 requested_campaign_count=pointer["requested_campaign_count"],
                 active_campaign=pointer["active_campaign"], active_campaign_status=pointer["active_campaign_status"],
                 successor_campaign=successor["successor_campaign"], successor_opened=successor["successor_opened"],
                 successor_complete=True, pending_discussion_supplements=pointer["pending_discussion_supplements"],
                 next_scope_refresh_required=pointer["next_scope_refresh_required"],
                 campaigns=rows, goal_status="active", goal_complete=False,
                 clean_tree=True, all_artifacts_committed=True, current_398_verifier_passed=True,
                 alias_bytes_match=aliases, no_399_execution_artifacts=unopened,
                 automatic_promotions=0, **remote)
    assert_state(state)
    evidence = dict(goal_definition=repo.pin(GOAL), goal_status_receipt=goal_ref,
                    complete_unopened_successor=repo.pin(SUCCESSOR),
                    implementation=repo.pin(HERE + Path(__file__).name),
                    current_campaign_verification=current)
    if final:
        ready = repo.read(READY)
        repo.pin(READY)
        before = repo.pinned(ready["pre_goal_ready_pointer"])
        need(ready["schema"] == "FourCampaignGoalReady-v2" and ready["root_adjudicated"] is True and
             ready["goal_complete"] is False and ready["eligible_for_tool_goal_completion"] is False,
             "Invalid goal-ready receipt or premature completion")
        need(ready["evidence"]["goal_definition"] == evidence["goal_definition"] and
             ready["evidence"]["complete_unopened_successor"] == evidence["complete_unopened_successor"] and
             ready["evidence"]["implementation"] == evidence["implementation"],
             "Goal-ready dependency changed")
        old_state = ready["state"]
        assert_state(old_state)
        for old, now in zip(old_state["campaigns"], rows):
            if old["campaign"] < 398:
                need(old["documentary_commit"] == now["documentary_commit"],
                     "Historical documentary closure changed after preparation")
            need({k: v for k, v in old.items() if k != "documentary_commit"} ==
                 {k: v for k, v in now.items() if k != "documentary_commit"},
                 "Campaign evidence changed after goal-ready preparation")
        changed = set(repo.git("diff", "--name-only", old_state["head"], original_head).splitlines())
        expected = {READY, POINTER_BEFORE, POINTER}
        state.update(goal_ready_receipt_committed=True,
                     goal_ready_pointer_verified=pointer == ready_pointer(before, repo.pin(READY)),
                     documentary_changes_only=changed == expected,
                     preparation_head_is_ancestor=repo.ancestor(old_state["head"], original_head))
        assert_state(state, final=True)
        evidence["goal_ready_receipt"] = repo.pin(READY)
    return state, evidence


def ready_pointer(before, ref):
    out = dict(before)
    out.update(four_campaign_goal_ready=ref, completed_campaigns=CAMPAIGNS,
               goal_scope_achieved=True, goal_complete=False, enclosing_goal_still_active=True,
               eligible_for_tool_goal_completion=False,
               goal_completion_stage="goal-ready-documentary-push-required",
               status="All four campaigns closed; complete Theory399 remains unopened. "
                      "Final goal-ready documentary push and fresh final verification are required "
                      "before the separate root goal-completion call.")
    return out


def file_pin(name, raw):
    return dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())


def atomic_write(repo, name, raw, *, mutable=False):
    need(len(raw) < CAP, "Output exceeds individual artifact cap")
    p = repo.path(name)
    if p.exists() and not mutable:
        need(p.read_bytes() == raw, "Refusing to rewrite immutable receipt: " + name)
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix="." + p.name + ".", dir=p.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(raw)
            f.flush()
            os.fsync(f.fileno())
        if mutable:
            os.replace(tmp, p)
        else:
            os.link(tmp, p)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def prepare(repo, *, apply=False, root_adjudicated=False):
    need(not apply or root_adjudicated, "--apply requires explicit --root-adjudicated")
    need(not repo.path(READY).exists() and not repo.path(POINTER_BEFORE).exists(),
         "Goal-ready output already exists; inspect or verify-final, never overwrite")
    state, evidence = collect(repo)
    before_raw = repo.path(POINTER).read_bytes()
    before = json.loads(before_raw)
    receipt = dict(schema="FourCampaignGoalReady-v2", status="READY-FOR-DOCUMENTARY-COMMIT-AND-PUSH",
                   root_adjudicated=root_adjudicated, adjudicated_by="root" if root_adjudicated else None,
                   observed_utc=datetime.now(timezone.utc).isoformat(), state=state, evidence=evidence,
                   pre_goal_ready_pointer=file_pin(POINTER_BEFORE, before_raw),
                   **assert_state(state), goal_status_authority="Pinned tool receipt, not a live goal API call.",
                   root_must_check_live_goal_before_completion=True,
                   final_documentary_commit_and_push_required=True,
                   historical_evidence_rewritten=False, next_campaign_opened=False)
    raw = encode(receipt)
    outputs = {POINTER_BEFORE: before_raw, READY: raw,
               POINTER: encode(ready_pointer(before, file_pin(READY, raw)))}
    if apply:
        need(repo.clean() and repo.git("rev-parse", "HEAD") == state["head"] and
             repo.path(POINTER).read_bytes() == before_raw, "State changed before documentary apply")
        # Additive files first; a partial I/O failure cannot claim tool completion.
        for name, data in outputs.items():
            atomic_write(repo, name, data, mutable=name == POINTER)
    return dict(status="DOCUMENTARY-READY-WRITTEN" if apply else "PREVIEW-ONLY",
                planned_outputs=[file_pin(p, raw) for p, raw in outputs.items()],
                repository_writes=len(outputs) if apply else 0,
                **assert_state(state))


def missing(repo):
    paths = [GOAL, POINTER, SUCCESSOR]
    for c in CAMPAIGNS:
        paths += [f"theory{c}-baseline.json", f"theory{c}-validation-v1.json",
                  f"theory{c}-closure-v1.json", f"campaign-code/theory{c}/executed-scope-v1.json",
                  f"campaign-code/theory{c}/actual-clean-closure-v1.json"]
    return dict(schema="FourCampaignGoalMissingInputs-v2", status="GUIDANCE-NOT-VALIDATION",
                missing=[p for p in paths if not repo.path(p).is_file()],
                goal_complete=False, eligible_for_tool_goal_completion=False,
                automatic_promotions=0, repository_writes=0, tool_goal_mutations=0)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=["missing", "prepare", "verify-final"], nargs="?", default="missing")
    p.add_argument("--apply", action="store_true")
    p.add_argument("--root-adjudicated", action="store_true")
    args = p.parse_args()
    try:
        need(not args.apply or args.stage == "prepare", "Only prepare supports --apply")
        repo = Repository()
        if args.stage == "missing":
            result = missing(repo)
        elif args.stage == "prepare":
            result = prepare(repo, apply=args.apply, root_adjudicated=args.root_adjudicated)
        else:
            state, evidence = collect(repo, final=True)
            result = dict(schema="FourCampaignActualFinalReadiness-v2", status="PASS",
                          observed_utc=datetime.now(timezone.utc).isoformat(), state=state,
                          evidence=evidence, repository_writes=0,
                          root_must_check_live_goal_before_completion=True,
                          **assert_state(state, final=True))
        print(json.dumps(result, sort_keys=True, indent=2))
    except (ValueError, KeyError, FileNotFoundError, subprocess.SubprocessError, OSError) as exc:
        print(json.dumps(dict(status="BLOCKED", reason=str(exc), goal_complete=False,
                              eligible_for_tool_goal_completion=False, automatic_promotions=0,
                              tool_goal_mutations=0)), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Prepare campaign engineering only after the actual clean predecessor closure.

No opening, mathematical admission, service execution, ledger/alias write,
commit, push, or goal operation is implemented here. Root owns those actions.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import ast
import importlib.util
import json
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MANIFEST = HERE / "template-manifest-v2.json"
CAP = 100_000_000


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False,
                       indent=2, allow_nan=False) + "\n").encode()


def pin(path, root=ROOT):
    file = Path(path)
    raw = file.read_bytes()
    return dict(path=str(file.relative_to(root)), bytes=len(raw),
                sha256=sha256(raw).hexdigest())


def pinned(ref, root=ROOT):
    root = Path(root).resolve()
    file = root / ref["path"]
    require(not file.is_symlink() and file.resolve().is_relative_to(root),
            "Reference is not a literal repository file: " + ref["path"])
    require(pin(file, root) == ref, "Pinned engineering dependency changed: " + ref["path"])
    return file.read_bytes()


def sources():
    manifest = json.loads(MANIFEST.read_bytes())
    require(manifest["template_campaign"] == 383 and
            manifest["target_campaigns"] == [384, 385], "Wrong template manifest")
    result = {}
    for row in manifest["files"]:
        raw = pinned(row["template"])
        require(raw == pinned(row["source"]),
                "Frozen template differs from reviewed original: " + row["destination"])
        require(row["destination"] not in result, "Duplicate template destination")
        result[row["destination"]] = raw.decode()
    for ref in manifest["continuation_dependencies"]:
        pinned(ref)
    return result


def migrate(text, campaign, destination):
    """Simultaneous current/previous/next substitution; older history stays literal."""
    require(type(campaign) is int and campaign in (384, 385), "Only campaigns 384 and 385")
    # Do not repeatedly replace strings: 382 -> 383 -> 384 would destroy history.
    mapping = {382: campaign - 1, 383: campaign, 384: campaign + 1}
    text = re.sub(r"(?<![0-9])(382|383|384)(?![0-9])",
                  lambda m: str(mapping[int(m.group())]), text)
    # The source namespace is Theory383's corrected helper directory. Future
    # campaigns begin their own conventional helper namespace and current
    # coverage v1. Historical coverage is never guessed by these serializers:
    # continuation capture follows the exact predecessor frontier coverage pin.
    text = text.replace("publication-prep-v2", "publication-prep")
    text = text.replace("closure-prep-v2", "closure-prep")
    text = text.replace("complete-receiver-coverage-v2.json", "complete-receiver-coverage-v1.json")
    if destination == "closure-prep/selfcheck_v1.py":
        # A changed-count fixture must not assume 63 inherited parents.
        text = text.replace("changed['ledger_events']==154", "changed['ledger_events']==90+con['partial_attempts']+con['change_events']")
    if destination == "closure-prep/finish_campaign_v1.py":
        text = text.replace("an intermediate five-campaign step", "one step of the five-campaign goal")
        old = (f"Theory{campaign} actual clean synthesis observed. Commit and push the documentary receipt, "
               f"verify clean/upstream state, then open Theory{campaign+1}. Two requested campaigns remain.")
        if campaign == 384:
            new = ("Theory384 actual clean synthesis observed. Commit and push the documentary receipt, "
                   "verify clean/upstream state, then open Theory385. One requested campaign remains.")
        else:
            new = ("Theory385 actual clean synthesis observed. Commit and push the documentary receipt "
                   "and verify clean/upstream state. The complete Theory386 successor and final five-campaign "
                   "audit remain required before root may complete the enclosing goal. No Theory386 campaign is opened.")
        require(old in text, "Closure narration template changed; review migration")
        text = text.replace(old, new)
    if campaign == 385 and destination == "publication-prep/finalize_continuity_v1.py":
        old = "Complete successor frozen; actual clean Theory385 closure required before386"
        new = ("Complete Theory386 successor frozen; actual clean Theory385 closure and final "
               "five-campaign audit still required; Theory386 is not opened")
        require(old in text, "Successor narration template changed; review migration")
        text = text.replace(old, new)
    ast.parse(text, filename=destination)
    return text.encode()


def installed_readme(campaign, lane):
    base = f"campaign-code/theory{campaign}"
    if lane == "publication-prep":
        commands = "\n".join(
            f"PYTHONDONTWRITEBYTECODE=1 python3 {base}/{lane}/{command}" for command in
            ["selfcheck_v1.py", "selfcheck_context_v1.py", "selfcheck_versions_v1.py",
             "preflight_v1.py --missing", "preflight_v1.py --stage publish",
             "run_publication_v1.py all", "run_publication_v1.py all --apply",
             "run_publication_v1.py activate", "run_publication_v1.py activate --apply"])
    else:
        commands = "\n".join(
            f"PYTHONDONTWRITEBYTECODE=1 python3 {base}/{lane}/{command}" for command in
            ["selfcheck_v1.py", "finish_campaign_v1.py validate",
             "finish_campaign_v1.py prepare-closure", "finish_campaign_v1.py observe-clean"])
    return f"""# Theory{campaign} {lane}

Root-only migrated engineering for campaign {campaign-380} of 5. The exact
predecessor capture supplies baseline, service prefix, ledger, work and frontier
manifest numbers. No mathematical input, authority, count or baseline is invented.
See `../engineering-prep/README-v2.md` and `migration-receipt-v2.json` here.

Run the selfchecks after preparation. Publication commands require all fresh
root-reviewed mathematical, runtime, trajectory, source and coverage inputs.
The exact seven-role map at `../root/input-versions-v1.json` selects current
versions; historical predecessor inputs follow their immutable published map.
Never substitute a guessed v1 predecessor file. Root must freshly review the
migration and campaign outputs before admission and closure.

```bash
{commands}
```

The commands are a sequence of separate root decisions, not a batch to run
immediately. Closure requires literal manual validation, official continuity,
protected paper execution effort and the complete successor. Commit synthesis
and verify a genuinely clean tree before `observe-clean`; then commit/push its
documentary receipt and check clean/upstream state. These helpers never mutate
Git or the tool goal. Goal completion remains false even at Theory385 until the
five actual closures, complete Theory386 successor and final chain audit pass.

Conservative inherited policy: zero new native rules/interfaces, no whole-binding
or broad-parent closure, no automatic companion facets, evaluation-only learned
trajectory lane, and zero automatic promotions. Changes to these policies need
their own explicitly reviewed implementation, not silent reuse of this serializer.
""".encode()


def plan_files(campaign):
    result = {path: migrate(text, campaign, path) for path, text in sources().items()}
    for lane in ("publication-prep", "closure-prep"):
        result[lane + "/README.md"] = installed_readme(campaign, lane)
    require(all(len(raw) < CAP for raw in result.values()), "Engineering artifact at byte cap")
    return result


def continuation():
    path = ROOT / "campaign-code/theory381-385/continuation-prep/continuation_v1.py"
    spec = importlib.util.spec_from_file_location("campaign_continuation", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ensure_pushed_clean(root=ROOT):
    """Check local Git evidence; no fetch, push, or network operation occurs."""
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()
    require(not git("status", "--porcelain", "--untracked-files=all"),
            "Actual clean predecessor is required before preparation")
    head = git("rev-parse", "HEAD")
    upstream = git("rev-parse", "@{upstream}")
    require(head == upstream, "Commit and regularly push the predecessor closure before preparation")
    return dict(head=head, local_upstream_commit=upstream,
                remote_contact_performed=False,
                limitation="Local upstream evidence only; root must have confirmed its ordinary push.")


def destination_checks(directory, files):
    require(not directory.is_symlink() and directory.resolve() == directory,
            "Campaign path must be literal")
    for relative, raw in files.items():
        file = directory / relative
        require(not file.is_symlink() and file.resolve().is_relative_to(directory),
                "Engineering destination escapes campaign: " + relative)
        if file.exists():
            require(file.is_file() and file.read_bytes() == raw,
                    "Immutable engineering destination differs: " + str(file))


def validate_existing_capture(campaign):
    """Resume only installation after a complete capture; never recapture dirty state."""
    base = ROOT / f"campaign-code/theory{campaign}/continuity-prep"
    descriptor = json.loads((base / "adapter-input-v1.json").read_bytes())
    require(descriptor["campaign"] == campaign and descriptor["previous_campaign"] == campaign-1,
            "Wrong existing continuation adapter")
    require(descriptor["automatic_promotions"] == 0 and descriptor["root_adjudicated"] is False,
            "Capture cannot supply root mathematical authority")
    capture = json.loads(pinned(descriptor["capture"]))
    require(capture["campaign"] == campaign and capture["previous_campaign"] == campaign-1
            and capture["five_campaign_ordinal"] == campaign-380
            and capture["goal_complete"] is False, "Invalid existing campaign capture")
    receipt = json.loads(pinned(capture["actual_predecessor_closure"]))
    require(receipt["campaign"] == campaign-1 and receipt["clean_tree"] is True
            and receipt["goal_complete"] is False, "Predecessor actual closure is required")
    subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor",
                    capture["repository_commit"], "HEAD"], check=True,
                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    # Adapter verification follows the complete pinned bundle and current evidence,
    # retaining all contexts, literal actions and exact predecessor role versions.
    reader_path = ROOT / "campaign-code/theory381-385/continuation-prep/read_inventory_v1.py"
    sys.path.insert(0, str(reader_path.parent))
    spec = importlib.util.spec_from_file_location("campaign_adapter", reader_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    adapter = module.Adapter(str(base / "adapter-input-v1.json"))
    adapter.verify()
    return descriptor, capture


def install(campaign, files):
    descriptor, capture = validate_existing_capture(campaign)
    directory = ROOT / f"campaign-code/theory{campaign}"
    receipt = dict(schema="ConsecutiveCampaignEngineeringMigration-v2", campaign=campaign,
        previous_campaign=campaign-1, five_campaign_ordinal=campaign-380,
        actual_capture=descriptor["capture"], complete_adapter=pin(directory/"continuity-prep/adapter-input-v1.json"),
        source_manifest=pin(MANIFEST), migration_driver=pin(Path(__file__)),
        files=[dict(path=str((directory/path).relative_to(ROOT)), bytes=len(raw),
                    sha256=sha256(raw).hexdigest()) for path,raw in sorted(files.items())],
        baseline_and_counts="Derived only from the pinned actual future predecessor capture.",
        automatic_promotions=0, root_adjudicated=False, campaign_opened=False,
        goal_complete=False, goal_scope_achieved=False, enclosing_goal_still_active=True,
        mathematical_inputs_generated=0, publication_executions=0, closure_executions=0,
        commit_push_or_goal_operations=0,
        review_required="Root review plus current-capture selfchecks, fresh campaign reviews and actual closure.")
    for lane in ("publication-prep", "closure-prep"):
        files[lane + "/migration-receipt-v2.json"] = canonical(receipt)
    destination_checks(directory, files)
    for relative, raw in sorted(files.items()):
        file = directory / relative
        file.parent.mkdir(parents=True, exist_ok=True)
        if not file.exists():
            with file.open("xb") as stream:
                stream.write(raw)
    return dict(status="ENGINEERING-PREPARED-NOT-OPENED", campaign=campaign,
                ordinal=campaign-380, files=len(files), counts=capture["counts"],
                actual_capture=descriptor["capture"], goal_complete=False,
                root_adjudicated=False, automatic_promotions=0)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("plan", "prepare", "install"))
    parser.add_argument("--campaign", type=int, choices=(384, 385), required=True)
    args = parser.parse_args(argv)
    try:
        require(__debug__, "Run ordinary Python; optimized execution is unsupported")
        files = plan_files(args.campaign)
        directory = ROOT / f"campaign-code/theory{args.campaign}"
        destination_checks(directory, files)
        if args.stage == "install":
            result = install(args.campaign, files)
        else:
            require(not (directory / "continuity-prep").exists(),
                    "Existing capture: inspect it and use install only to resume engineering installation")
            pushed = ensure_pushed_clean()
            helper = continuation()
            if args.stage == "plan":
                capture = helper.inspect_predecessor(ROOT, args.campaign)
                result = dict(status="READ-ONLY-ENGINEERING-PLAN", campaign=args.campaign,
                    capture=capture, local_push_evidence=pushed,
                    install_paths=sorted(files), automatic_promotions=0, goal_complete=False)
            else:
                # All destinations were checked before capture writes. If interrupted
                # after capture, install resumes identical engineering files only.
                helper.prepare(ROOT, args.campaign, directory / "continuity-prep")
                result = install(args.campaign, files)
        print(json.dumps(result, sort_keys=True, indent=2))
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(2, "REFUSED: " + str(exc) + "\n")


if __name__ == "__main__":
    main()

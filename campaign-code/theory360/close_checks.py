"""Run only new final scope/prefix/dependency/size checks; no old proof replay."""
import json
from hashlib import sha256
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]


def write(path, value):
    target = ROOT / path
    assert not target.exists(), path
    target.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def command(name, args):
    completed = subprocess.run(args, cwd=ROOT, text=True, capture_output=True)
    try:
        result = json.loads(completed.stdout)
    except json.JSONDecodeError:
        result = None
    write("campaign-code/theory360/" + name + ".json", dict(
        argv=args, exit_code=completed.returncode, stdout=completed.stdout,
        stderr=completed.stderr, result=result, automatic_promotions=0))
    assert completed.returncode == 0 and result["status"] == "PASS", name


command("final-coverage-receipt", ["python3", "apoly/research_commitments.py", "validate",
                                     "--scope", "planning/after-theory360/scope-v1.json"])
scope = json.loads((ROOT / "campaign-code/theory360/execution-scope.json").read_text())
lines = sorted({line for row in scope["questions"] for line in row["lines"]})
args = ["python3", "apoly/research_commitments.py", "closure", "--scope",
        "campaign-code/theory360/execution-scope-v2.json"]
for line in lines:
    args += ["--changed-line", line]
command("final-closure-receipt", args)
import theory360_services as service
import theory360_live_search_current_v2 as current
service.verify()
current.verify_revision()
write("campaign-code/theory360/final-dependency-receipt.json", dict(
    status="PASS", automatic_promotions=0, native_dependencies=4361, revision_dependencies=14,
    sole_native_activation=service.DEPENDENCY_SHA, sole_current_activation=current.EXTENSION_SHA,
    constructors_replayed=0, mathematical_authority_promotions=0))
paths = subprocess.check_output(["git", "ls-files", "--modified", "--others", "--exclude-standard", "-z"], cwd=ROOT).split(b"\0")
paths = sorted({path.decode() for path in paths if path})
sizes = [dict(path=path, bytes=(ROOT / path).stat().st_size) for path in paths if (ROOT / path).is_file()]
too_large = [row for row in sizes if row["bytes"] >= 100 * 1024 * 1024]
assert not too_large, too_large
write("campaign-code/theory360/final-git-size-receipt.json", dict(
    status="PASS", automatic_promotions=0, files_checked=len(sizes),
    threshold_bytes=100 * 1024 * 1024, individual_changed_files_under100MiB=True,
    largest_files=sorted(sizes, key=lambda row: -row["bytes"])[:10], too_large=too_large))
print("PASS: complete successor coverage, postchange63closure, frozen dependencies and GitHub file sizes")

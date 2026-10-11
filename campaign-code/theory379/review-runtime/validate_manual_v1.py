"""Run each literal fenced command from the newly published manual exactly once."""
import hashlib
import json
from pathlib import Path
import re
import shlex
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUT = HERE / "manual-validation"
OUT.mkdir(exist_ok=True)


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def write(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


manual = ROOT / "theory379-search-manual-v1.md"
text = manual.read_text()
commands = [line.strip() for block in re.findall(r"```bash\n(.*?)```", text, flags=re.S) for line in block.splitlines() if line.strip()]
assert len(commands) == 16
view = ROOT.parent / ".poly-complex-theory379-search-view"
assert not view.exists(), "Literal prepare command requires a fresh declared view"
immutable = [pin(path) for path in ["theory379-search-manual-v1.md", "theory379-search-current-v1.json", "search-manual.md", "search-current.json", "campaign-code/theory379/review-runtime/review-v1.json", "campaign-code/theory379/review-runtime/seal-v1.json"]]
assert (ROOT / "search-manual.md").read_bytes() == manual.read_bytes()
assert (ROOT / "search-current.json").read_bytes() == (ROOT / "theory379-search-current-v1.json").read_bytes()
write(OUT / "frozen-v1.json", dict(schema="Theory379LiteralManualCommandFreeze-v1", manual=pin(manual), immutable_files=immutable, evaluator=pin(Path(__file__)), literal_commands=commands, configuration_route="Commands use the actual maintained aliases; native view pins the published Theory379 configuration", native_view=str(view), writes_authorized="Only the manual's explicit prepare command creates the new sibling view; no existing view file is edited", automatic_promotions=0))
results = []
for index, command in enumerate(commands, 1):
    print(json.dumps(dict(command=index, total=len(commands), phase="starting", literal=command)), flush=True)
    started = time.monotonic()
    response = subprocess.run(shlex.split(command), cwd=ROOT, text=True, capture_output=True, timeout=300)
    stdout = OUT / (f"command-{index:02d}-stdout.json")
    stderr = OUT / (f"command-{index:02d}-stderr.txt")
    assert not stdout.exists() and not stderr.exists()
    stdout.write_text(response.stdout)
    stderr.write_text(response.stderr)
    row = dict(command=index, literal=command, argv=shlex.split(command), elapsed_seconds=time.monotonic()-started, exit_code=response.returncode, stdout=pin(stdout), stderr=pin(stderr))
    results.append(row)
    write(OUT / (f"command-{index:02d}-receipt.json"), row)
    print(json.dumps(dict(command=index, phase="completed", exit_code=response.returncode, seconds=round(row["elapsed_seconds"],3))), flush=True)
    if response.returncode:
        write(OUT / "failure-v1.json", dict(schema="Theory379LiteralManualFailure-v1", status="FAIL", failed=row, completed=results, automatic_promotions=0))
        raise SystemExit(response.returncode)
    value = json.loads(response.stdout)
    assert isinstance(value, dict)
for ref in immutable:
    assert pin(ref["path"]) == ref, ref
write(OUT / "commands-v1.json", dict(schema="Theory379LiteralManualCommandExecution-v1", status="PASS", commands=len(results), results=results, immutable_files=immutable, declared_view_created=True, old_native_selectors_replayed=0, interpretation_review_pending=True, automatic_promotions=0))
print(json.dumps(dict(status="PASS", commands=len(results))))

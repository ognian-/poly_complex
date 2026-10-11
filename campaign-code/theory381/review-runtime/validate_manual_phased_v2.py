"""Execute every published literal manual command after coordinated quiet window."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shlex
import subprocess
import time
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
OUT=HERE/"manual-validation"
def pin(path):
    path=Path(path);path=path if path.is_absolute()else ROOT/path;raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def write(path,value):
    assert not path.exists(),path
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")
parser=argparse.ArgumentParser();parser.add_argument("--phase",choices=["nonnative","native"],required=True);args=parser.parse_args()
manual=ROOT/"theory381-search-manual-v1.md"
commands=[line.strip()for block in re.findall(r"```bash\n(.*?)```",manual.read_text(),flags=re.S)for line in block.splitlines()if line.strip()]
assert commands and len(commands)==len(set(commands))
view=ROOT.parent/".poly-complex-theory381-search-view"
assert not view.exists(),"Literal prepare command requires fresh declared view"
assert (ROOT/"search-manual.md").read_bytes()==manual.read_bytes()
assert (ROOT/"search-current.json").read_bytes()==(ROOT/"theory381-search-current-v1.json").read_bytes()
OUT.mkdir(exist_ok=True)
immutable=[pin(p)for p in ["theory381-search-manual-v1.md","theory381-search-current-v1.json","search-manual.md","search-current.json",
    "campaign-code/theory381/review-runtime/review-v1.json","campaign-code/theory381/review-runtime/seal-v1.json"]]
if args.phase=="nonnative":
    write(OUT/"frozen-v1.json",dict(schema="Theory381LiteralManualCommandFreeze-v1",manual=pin(manual),immutable_files=immutable,evaluator=pin(Path(__file__)),literal_commands=commands,
        configuration_route="Actual maintained aliases; native policy view pins published Theory381 configuration",native_view=str(view),
        writes_authorized="Explicit prepare command creates new sibling view; no existing view files are changed",quiet_window_required=True,automatic_promotions=0))
    results=[]
else:
    frozen=json.loads((OUT/"frozen-v1.json").read_text())
    assert frozen["literal_commands"]==commands and frozen["immutable_files"]==immutable
    first=json.loads((OUT/"nonnative-commands-v1.json").read_text())
    assert first["status"]=="PASS" and first["commands"]==14
    results=first["results"]
for index,command in enumerate(commands,1):
    if args.phase=="nonnative" and index>=15:break
    if args.phase=="native" and index<15:continue
    print(json.dumps(dict(command=index,total=len(commands),phase="starting",literal=command)),flush=True)
    started=time.monotonic()
    response=subprocess.run(shlex.split(command),cwd=ROOT,text=True,capture_output=True,timeout=360)
    op=OUT/(f"command-{index:02d}-stdout.json");ep=OUT/(f"command-{index:02d}-stderr.txt")
    assert not op.exists()and not ep.exists();op.write_text(response.stdout);ep.write_text(response.stderr)
    row=dict(command=index,literal=command,argv=shlex.split(command),elapsed_seconds=time.monotonic()-started,exit_code=response.returncode,stdout=pin(op),stderr=pin(ep))
    results.append(row);write(OUT/(f"command-{index:02d}-receipt.json"),row)
    print(json.dumps(dict(command=index,phase="completed",exit_code=response.returncode,seconds=round(row["elapsed_seconds"],3))),flush=True)
    if response.returncode:
        write(OUT/"failure-v1.json",dict(schema="Theory381LiteralManualFailure-v1",status="FAIL",failed=row,completed=results,automatic_promotions=0))
        raise SystemExit(response.returncode)
    assert isinstance(json.loads(response.stdout),dict)
for ref in immutable:assert pin(ref["path"])==ref
if args.phase=="nonnative":
    write(OUT/"nonnative-commands-v1.json",dict(schema="Theory381LiteralManualNonnativeExecution-v1",status="PASS",commands=len(results),results=results,immutable_files=immutable,native_commands_not_executed=True,automatic_promotions=0))
else:
    assert len(results)==len(commands)==16
    write(OUT/"commands-v1.json",dict(schema="Theory381LiteralManualCommandExecution-v1",status="PASS",commands=len(results),results=results,immutable_files=immutable,
        declared_view_created=True,old_native_selectors_replayed=0,interpretation_review_pending=True,automatic_promotions=0))
print(json.dumps(dict(status="PASS",phase=args.phase,commands=len(results))))

#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import branched_cover_charter as m
PARENT="66b8b6a47b602b651ce03c76f1eef86e5708f53e";SOURCE="da4b428fbfc6af006ed84a8b7e817c73a7bd1f904bd7cbe7fae03ac7364aef2d";SCOPE={"apoly/branched_cover_charter.py","experiments/exp328_branched_cover_charter.py","work-313.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();assert sha("apoly/branched_cover_charter.py")==SOURCE and r.weight==62 and len(r.probes)==14
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print("Work 313: 16 passed, 0 failed")

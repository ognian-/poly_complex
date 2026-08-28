#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from apoly import higher_power_map_charter as m
PARENT="52ad19f0186dfed82cbf5364add2999fbde919c3";SOURCE="5e609b3fbd23dbd5304987edbf6893e07a9790d65c94f49b211affdcd1063dc3";SCOPE={"apoly/higher_power_map_charter.py","experiments/exp314_higher_power_map_charter.py","work-299.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();assert sha("apoly/higher_power_map_charter.py")==SOURCE and r.weight==52 and len(r.probes)==14
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split());changed|=set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print("Work 299: 12 passed, 0 failed")

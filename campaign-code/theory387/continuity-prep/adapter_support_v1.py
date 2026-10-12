"""Pinned campaign-agnostic inventory support; no predecessor-chain goal logic."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json
import sys
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent

def require(ok,msg):
    if not ok:raise ValueError(msg)

def dependency_modules():
    deps=json.loads((HERE/'dependencies-v1.json').read_text());result={}
    for name in ('read_successor_inventory_draft_v1','build_successor_inventory_draft_v1'):
        ref=deps[name];raw=(ROOT/ref['path']).read_bytes()
        require(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'Changed portable inventory dependency')
        spec=importlib.util.spec_from_file_location(name,ROOT/ref['path']);mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod;spec.loader.exec_module(mod);result[name]=mod
    return result

"""Reviewed supplied literal receivers; source records never cast themselves."""
from autonomous_runtime import invoke, verify_manifest
DEPENDENCY_PATH='theory344-runtime-dependencies-v2.json'
DEPENDENCY_SHA='73b73aa006b752018f107a3099c17126cce208a6e0570446fffb3a7c1d1dfde9'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(344,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(344,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(344,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def cross(p):return invoke(344,'cross',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

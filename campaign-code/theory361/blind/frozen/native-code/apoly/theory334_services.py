"""Reviewed supplied receivers only; no historical-record casts."""
from autonomous_runtime import invoke,verify_manifest
DEPENDENCY_PATH='theory334-runtime-dependencies.json'
DEPENDENCY_SHA='b0e0851eb74f58603f0645e89ddd407949848013c99f68567d0f53b45a8888ca'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(334,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(334,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(334,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

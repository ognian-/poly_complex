"""Reviewed 3D, module and forcing receivers, never metadata casts."""
from autonomous_runtime import invoke, verify_manifest
DEPENDENCY_PATH = 'theory342-runtime-dependencies-v2.json'
DEPENDENCY_SHA='a7fbac8c8d0b19143f9939ee77560ca1aea27127140a3cbcaf4e2af4f5c2e7cf'
def verify(): verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
def overlap(p): return invoke(342, 'compact', p, DEPENDENCY_PATH, DEPENDENCY_SHA)
def pole(p): return invoke(342, 'pole', p, DEPENDENCY_PATH, DEPENDENCY_SHA)
def uniform(p): return invoke(342, 'uniform', p, DEPENDENCY_PATH, DEPENDENCY_SHA)

"""Guarded native diagram/chart/Gram constructors; never metadata casts."""
from autonomous_runtime import invoke, verify_manifest
DEPENDENCY_PATH = 'theory341-runtime-dependencies.json'
DEPENDENCY_SHA='7587869deda64d7db0c72c08af170d25f7f3b1a5b361e88504cddade5abbee9d'
def verify(): verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
def overlap(p): return invoke(341, 'overlap', p, DEPENDENCY_PATH, DEPENDENCY_SHA)
def pole(p): return invoke(341, 'pole', p, DEPENDENCY_PATH, DEPENDENCY_SHA)
def uniform(p): return invoke(341, 'uniform', p, DEPENDENCY_PATH, DEPENDENCY_SHA)

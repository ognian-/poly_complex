"""Reviewed 4D, finite pointed-module and joint-wall literal receivers."""
from autonomous_runtime import invoke, verify_manifest
DEPENDENCY_PATH = 'theory343-runtime-dependencies.json'
DEPENDENCY_SHA='204e9b1698a9ef3d1b810107376059512ac5bfc5707b2908a0caa4e48011ffe6'
def verify(): verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
def overlap(p): return invoke(343, 'overlap', p, DEPENDENCY_PATH, DEPENDENCY_SHA)
def uniform(p): return invoke(343, 'uniform', p, DEPENDENCY_PATH, DEPENDENCY_SHA)
def pole(p): return invoke(343, 'pole', p, DEPENDENCY_PATH, DEPENDENCY_SHA)
def cross(p): return invoke(343, 'cross', p, DEPENDENCY_PATH, DEPENDENCY_SHA)

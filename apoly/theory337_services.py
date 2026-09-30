"""Reviewed native literals only; historical records are not bound operands."""
from autonomous_runtime import invoke,verify_manifest
DEPENDENCY_PATH='theory337-runtime-dependencies.json'
DEPENDENCY_SHA='bab18a1f0fa6fc3e66d24abf166b0d9cca11e6e657ab8771c46e850c570a9607'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(337,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(337,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(337,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

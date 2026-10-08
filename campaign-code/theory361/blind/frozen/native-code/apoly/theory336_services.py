"""Reviewed native literals only; historical records are not bound operands."""
from autonomous_runtime import invoke,verify_manifest
DEPENDENCY_PATH='theory336-runtime-dependencies.json'
DEPENDENCY_SHA='d4edbfe6766a9d3334a80ed861b85f90c948377782cbb24fead959e2a6293446'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(336,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(336,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(336,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

"""Reviewed supplied receivers only; no historical-record casts."""
from autonomous_runtime import invoke,verify_manifest
DEPENDENCY_PATH='theory335-runtime-dependencies.json'
DEPENDENCY_SHA='3418b4bb4901394e6a08247b5e3ee061e6822d7a76340df4df6807cd414c4b88'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(335,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(335,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(335,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

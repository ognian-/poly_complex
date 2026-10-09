"""Reviewed strict literals; abstract certificates are not chosen sections."""
from autonomous_runtime import invoke,verify_manifest
DEPENDENCY_PATH='theory339-runtime-dependencies.json'
DEPENDENCY_SHA='cfef32293d5807de68356ecf5640ce19e564a7576a51f90c75852085f1f770f5'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(339,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(339,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(339,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

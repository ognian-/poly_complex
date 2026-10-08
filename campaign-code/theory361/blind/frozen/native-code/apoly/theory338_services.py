"""Reviewed strict literals; abstract certificates are not chosen sections."""
from autonomous_runtime import invoke,verify_manifest
DEPENDENCY_PATH='theory338-runtime-dependencies.json'
DEPENDENCY_SHA='fbe7fc74c7ffb8f25b0fcd6a54e58efc78e73b216180845b5c85b5eb0a162d32'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(338,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(338,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(338,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

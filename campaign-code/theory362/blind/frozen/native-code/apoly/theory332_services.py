"""Theory332 guarded supplied analyses, not source-record casts."""
from autonomous_runtime import invoke,verify_manifest
DEPENDENCY_PATH='theory332-runtime-dependencies.json'
DEPENDENCY_SHA='089b4964a66de05f8bacc022a02874f587050e294bfebb2cfa653a882694e3a1'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(332,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(332,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(332,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

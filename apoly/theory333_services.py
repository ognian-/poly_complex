"""Theory333 supplied receiver analyses; no historical record casts."""
from autonomous_runtime import invoke,verify_manifest
DEPENDENCY_PATH='theory333-runtime-dependencies.json'
DEPENDENCY_SHA='951c4abd113993964447aad625b349b1126fc113814bd5f6ea46c9517ce455ab'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(333,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(333,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(333,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

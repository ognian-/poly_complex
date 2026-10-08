"""Reviewed native literals; chosen ordinary arrows are not continuous casts."""
from autonomous_runtime import invoke,verify_manifest
DEPENDENCY_PATH='theory340-runtime-dependencies.json'
DEPENDENCY_SHA='d7d91e7150a65a9c880dab92718ec1fcd0ff606624434a71a3a33a76d33f7a1f'
def verify():verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
def overlap(p):return invoke(340,'overlap',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def pole(p):return invoke(340,'pole',p,DEPENDENCY_PATH,DEPENDENCY_SHA)
def uniform(p):return invoke(340,'uniform',p,DEPENDENCY_PATH,DEPENDENCY_SHA)

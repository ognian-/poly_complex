"""Installed365 memory guards; one native engine, no Source constructor."""
from copy import deepcopy
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import sys
from types import MappingProxyType, SimpleNamespace

ROOT=Path(__file__).resolve().parents[5]
HERE=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'apoly'))
from theory365_interfaces import engine, RULES, INTERFACES, SPECS
import theory365_services as services
import theory365_ports as ports
import theory365_live_search_current as backend

checks=[]
def check(name,condition):
    if not condition:raise AssertionError(name)
    checks.append(dict(name=name,passed=True))
def rejected(name,fn):
    try:fn()
    except (ValueError,TypeError) as exc:checks.append(dict(name=name,passed=True,error=str(exc)))
    else:raise AssertionError('memory hostile accepted: '+name)

review=json.loads((ROOT/'campaign-code/theory365/review/runtime/preactivation-final-review-v1.json').read_text())
for row in review['predicted_sole_activation_refs']:
    check('installed predicted hash '+row['path'],sha256((ROOT/row['path']).read_bytes()).hexdigest()==row['sha256'])
for staged in review['staged_manifest_refs']:
    target='theory365-runtime-dependencies.json' if 'runtime-dependencies.' in staged['path'] else 'theory365-search-revision-dependencies.json'
    check('installed staged manifest '+target,(ROOT/target).read_bytes()==(ROOT/staged['path']).read_bytes())
services.verify(); backend.verify_revision()
check('actual installed service/extension verification',True)
check('actual three declarations',len(RULES)==len(INTERFACES)==len(SPECS)==3)
original=ports.graph_metric
try:
    ports.graph_metric=lambda _:None
    rejected('installed adapter callable rebinding',services.verify)
finally:ports.graph_metric=original
original=ports._AUTHOR.graph_metric
try:
    ports._AUTHOR.graph_metric=lambda *_:None
    rejected('installed authored callable rebinding',services.verify)
finally:ports._AUTHOR.graph_metric=original
def mutate_receivers():services.RECEIVERS['graph_metric']=(None,'SourceCard','SourceCard')
rejected('installed receiver map immutable',mutate_receivers)
services.verify()

native=engine([])
check('actual installed native count',len(native._rules)==423 and len(native._interfaces)==435)
for name,source,target,_ in SPECS:
    check('actual native declaration '+name,native._rules[name].inputs==(source,)
          and native._rules[name].output==target
          and native._interfaces[name].input_types==(source,)
          and native._interfaces[name].output_type==target)

# A shell captures the actual native object only. Eager/source objects are inert
# stand-ins; this exercises memory comparisons, not the real Source constructor,
# full current-source authorization, filesystem snapshot, or query retrieval.
shell=object.__new__(backend.AtlasObjectBoundSearch)
shell.native=native; shell._closed=False; shell._failed=False
shell.config=deepcopy(backend.CURRENT); shell._pins=MappingProxyType(dict(native._pins))
shell._strict_source_extension=False
shell._eager=SimpleNamespace(pins={}); shell._current365_source=object()
shell._capture_runtime_contract(); shell._runtime_invariants()
check('captured actual native invariants',True)
old_config=deepcopy(shell.config)
try:
    shell.config['atlas']='unknown-atlas'
    rejected('captured configuration identity',shell._runtime_invariants)
finally:shell.config=old_config
old_pins=shell._pins
try:
    shell._pins=MappingProxyType({**old_pins,'invented-input':'0'*64})
    rejected('captured pin map cannot autoexpand',shell._runtime_invariants)
finally:shell._pins=old_pins
name=SPECS[0][0]; old_rule=native._rules[name]
try:
    native._rules[name]=replace(old_rule,fn=lambda *_:None)
    rejected('captured actual native receiver callable',shell._runtime_invariants)
finally:native._rules[name]=old_rule
old_method=native.execute
try:
    native.execute=lambda *_:None
    rejected('captured native operation callable',shell._runtime_invariants)
finally:native.execute=old_method
old_source=shell._current365_source
try:
    shell._current365_source=object()
    rejected('captured source identity',shell._runtime_invariants)
finally:shell._current365_source=old_source
old_eager=shell._eager
try:
    shell._eager=SimpleNamespace(pins={})
    rejected('captured eager identity',shell._runtime_invariants)
finally:shell._eager=old_eager
shell._runtime_invariants(); native._verify()
check('restored isolated objects verify',True)

receipt=dict(schema='Theory365IndependentInstalledMemoryControls-v1',automatic_promotions=0,
    passed=len(checks),controls=checks,native_engine_instances=1,Source_backend_instances=0,
    live_source_constructors=0,native_rules=423,native_interfaces=435,global_mutations=0,
    operative_pinned_files_mutated=0,bytecode_writes=False,
    limits=['No actual current Source/eager constructor, issued-source query, or metadata snapshot was exercised.',
            'Memory-shell capture has inert eager/source stand-ins; actual native object and installed service verification are real.',
            'All callable/rule changes are isolated-process memory mutations and restored.'])
with (HERE/'installed-memory-controls-receipt-v1.json').open('x') as f:f.write(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(passed=len(checks),native_engine_instances=1,Source_backend_instances=0)))

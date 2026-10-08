"""Four new literal interfaces, preserving every inherited rule prefix."""
import json
import theory321_runtime as runtime
import theory317_interfaces as a
import theory318_interfaces as b
import theory319_interfaces as c
import theory320_interfaces as d
import theory321_interfaces as e
import theory322_interfaces as f
import theory323_interfaces as g
import theory324_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule, InterfaceSpec, step, slot
from theory257_adjudication import ROOT, file_sha
from theory325_services import specialization, rdic, fold, hodge, verify

SPECS=(
 ('geometric-cyclic-trace','GeometricCyclicTraceInput','NativeGeometricCyclicTrace',specialization),
 ('isolated-crossing-cluster','IsolatedCrossingClusterInput','NativeIsolatedCrossingCluster',rdic),
 ('multiplicative-relative-cone','MultiplicativeRelativeConeInput','NativeMultiplicativeRelativeCone',fold),
 ('two-fibre-period-obstruction','TwoFibrePeriodInput','NativeTwoFibrePeriodAnalysis',hodge))
RAW_TYPES=frozenset(i for _,i,_,_ in SPECS)
RULES=tuple(Rule(n,(i,),o,wrap(fn),'T325-'+n+'-v1') for n,i,o,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)

def pins():
    verify(); r=parent.pins(); p='theory325-runtime-dependencies.json'
    r.update({v['path']:v['sha256'] for v in json.loads((ROOT/p).read_bytes())['pins']})
    for q in (p,'apoly/theory325_services.py','apoly/theory325_interfaces.py'):r[q]=file_sha(ROOT/q)
    return r

def engine(given,*,include_new=True):
    modules=(a,b,c,d,e,f,g,parent)
    return runtime.engine(given,
      extra_rules=sum((m.RULES for m in modules),())+(RULES if include_new else ()),
      extra_interfaces=sum((m.INTERFACES for m in modules),())+(INTERFACES if include_new else ()),
      extra_raw_types=frozenset().union(*(m.RAW_TYPES for m in modules))|(RAW_TYPES if include_new else frozenset()),
      extra_pins=pins())

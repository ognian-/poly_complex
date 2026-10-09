"""Six supplied producer/comparison interfaces; all parent operations preserved."""
import json
import theory321_runtime as runtime
import theory317_interfaces as a
import theory318_interfaces as b
import theory319_interfaces as c
import theory320_interfaces as d
import theory321_interfaces as e
import theory322_interfaces as f
import theory323_interfaces as g
import theory324_interfaces as h
import theory325_interfaces as i
import theory326_interfaces as j
import theory327_interfaces as k
import theory328_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory329_services import scroll,work2,marked,hodge,metric,completion,verify,DEPENDENCY_PATH

SPECS=(
 ('nonlinear-scroll-producer','NonlinearScrollInput','NativeScrollProducerSpan',scroll),
 ('proper-section-trace','ProperSectionTraceInput','NativeWork2SectionTrace',work2),
 ('marked-chain-cap-push','MarkedChainCapInput','NativeMarkedCapChain',marked),
 ('regulator-higher-comparison','RegulatorHigherInput','NativeRegulatorHigherComparison',hodge),
 ('patch-supported-Green','PatchSupportedGreenInput','NativePatchRangeGreen',metric),
 ('completion-fracture-cone','CompletionFractureInput','NativeCompletionFractureCone',completion))
RAW_TYPES=frozenset(r[1] for r in SPECS)
RULES=tuple(Rule(n,(s,),o,wrap(fn),'T329-'+n+'-v1') for n,s,o,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    verify();result=parent.pins()
    for r in json.loads((ROOT/DEPENDENCY_PATH).read_text())['pins']:
        if r['path'] in result and result[r['path']]!=r['sha256']:
            raise ValueError('conflicting inherited Theory329 dependency '+r['path'])
        result[r['path']]=r['sha256']
    for p in (DEPENDENCY_PATH,'apoly/theory329_services.py','apoly/theory329_interfaces.py'):
        expected=file_sha(ROOT/p)
        if p in result and result[p]!=expected:raise ValueError('changed Theory329 source pin '+p)
        result[p]=expected
    return result
def engine(given,*,include_new=True):
    modules=(a,b,c,d,e,f,g,h,i,j,k,parent)
    return runtime.engine(given,extra_rules=sum((m.RULES for m in modules),())+(RULES if include_new else ()),
      extra_interfaces=sum((m.INTERFACES for m in modules),())+(INTERFACES if include_new else ()),
      extra_raw_types=frozenset().union(*(m.RAW_TYPES for m in modules))|(RAW_TYPES if include_new else frozenset()),extra_pins=pins())

"""Eight explicit new analyses preserving every previously executable rule."""
import json
import theory317_runtime as runtime
import theory317_interfaces as older
import theory318_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory319_services import rdic,fold,geometry,hodge,transfer,metric,hyperkahler,producer,verify

SPECS=(
 ('weighted-stratified-totalization','StratifiedModuleInput','NativeStratifiedModuleAnalysis',rdic),
 ('period-retaining-cochain-fold','ParallelPeriodFoldInput','NativePeriodRetainingFold',fold),
 ('supported-triple-Thom-comparison','SupportedTripleInput','NativeSupportedTripleComparison',geometry),
 ('changed-isogeny-cycle-transport','ChangedIsogenyInput','NativeChangedIsogenyTransport',hodge),
 ('commutative-higher-projection','CommutativeProjectionInput','NativeCommutativeHigherProjection',transfer),
 ('rank-changing-metric-repair','RankChangingMetricInput','NativeRankChangingMetric',metric),
 ('hyperkahler-Dolbeault-obstruction','HyperkahlerDolbeaultInput','NativeHyperkahlerDolbeault',hyperkahler),
 ('Chern-support-normalization','ChernSupportInput','NativeChernSupportCheck',producer),
)
RAW_TYPES=frozenset(i for _,i,_,_ in SPECS)
RULES=tuple(Rule(n,(i,),o,wrap(fn),'T319-'+n+'-v1') for n,i,o,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)

def pins():
    verify();result=parent.pins();path='theory319-runtime-dependencies.json'
    result.update({r['path']:r['sha256'] for r in json.loads((ROOT/path).read_bytes())['pins']})
    for name in (path,'apoly/theory319_services.py','apoly/theory319_interfaces.py'):result[name]=file_sha(ROOT/name)
    return result

def engine(given,*,include_new=True):
    return runtime.engine(given,extra_rules=older.RULES+parent.RULES+(RULES if include_new else ()),
      extra_interfaces=older.INTERFACES+parent.INTERFACES+(INTERFACES if include_new else ()),
      extra_raw_types=older.RAW_TYPES|parent.RAW_TYPES|(RAW_TYPES if include_new else frozenset()),extra_pins=pins())

"""Nine reviewed supplied interfaces; all parent interfaces preserved."""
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
import theory327_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory328_services import cubic,quadric,incident,marked,spectral,trace,artin,hodge,geometric,verify

SPECS=(
    ('cubic-plane-compiler','CubicPlaneCompilerInput','NativeFullCubicPlaneClass',cubic),
    ('quadric-cycle-compiler','QuadricCycleCompilerInput','NativeCellularQuadricCycle',quadric),
    ('minimum-incident-filling','MinimumIncidentInput','NativeMinimumIncidentCertificate',incident),
    ('marked-graph-fibre-fold','MarkedGraphFoldInput','NativeMarkedCodimensionTwoFold',marked),
    ('nearzero-cluster-green','NearZeroClusterGreenInput','NativeNearZeroClusterGreen',spectral),
    ('nonabelian-cover-log','NonabelianCoverLogInput','NativeNonabelianTraceLog',trace),
    ('nonperfect-Artin-realization','NonperfectArtinInput','NativeNonperfectArtinSeparator',artin),
    ('native-relative-membrane','NativeRelativeMembraneInput','NativeAnchoredRelativeMembrane',hodge),
    ('projective-stack-metric','ProjectiveStackMetricInput','NativeProjectiveStackMetric',geometric))
RAW_TYPES=frozenset(ins for _,ins,_,_ in SPECS)
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T328-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)


def pins():
    verify();result=parent.pins();path='theory328-runtime-dependencies-v2.json'
    result.update({row['path']:row['sha256'] for row in json.loads((ROOT/path).read_bytes())['pins']})
    for p in (path,'apoly/theory328_services.py','apoly/theory328_interfaces.py'):result[p]=file_sha(ROOT/p)
    return result


def engine(given,*,include_new=True):
    modules=(a,b,c,d,e,f,g,h,i,j,parent)
    return runtime.engine(given,
        extra_rules=sum((m.RULES for m in modules),())+(RULES if include_new else ()),
        extra_interfaces=sum((m.INTERFACES for m in modules),())+(INTERFACES if include_new else ()),
        extra_raw_types=frozenset().union(*(m.RAW_TYPES for m in modules))|(RAW_TYPES if include_new else frozenset()),
        extra_pins=pins())

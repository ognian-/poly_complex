"""Seven bounded receivers; preserve every inherited rule and interface."""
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
import theory325_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory326_services import tropical,artin,hodge,spectral,trace,correction,wave41,verify
SPECS=(
 ('tropical-moment-cycle','TropicalMomentCycleInput','NativeTropicalMomentCycle',tropical),
 ('abelian-tower-variance','AbelianTowerVarianceInput','NativeAbelianTowerVariance',artin),
 ('Kummer-forcing-relative-repair','KummerForcingRelativeInput','NativeKummerForcingRelative',hodge),
 ('offdiagonal-cluster','OffdiagonalClusterInput','NativeOffdiagonalCluster',spectral),
 ('coupled-cover-logarithm','CoupledCoverLogInput','NativeCoupledCoverLog',trace),
 ('actual-domain-correction','ActualDomainCorrectionInput','NativeActualDomainCorrection',correction),
 ('marked-geometric-mechanism','MarkedGeometricMechanismInput','NativeMarkedGeometricMechanism',wave41))
RAW_TYPES=frozenset(i for _,i,_,_ in SPECS)
RULES=tuple(Rule(n,(i,),o,wrap(fn),'T326-'+n+'-v1') for n,i,o,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
 verify();r=parent.pins();p='theory326-runtime-dependencies.json'
 r.update({v['path']:v['sha256'] for v in json.loads((ROOT/p).read_bytes())['pins']})
 for q in (p,'apoly/theory326_services.py','apoly/theory326_interfaces.py'):r[q]=file_sha(ROOT/q)
 return r
def engine(given,*,include_new=True):
 modules=(a,b,c,d,e,f,g,h,parent)
 return runtime.engine(given,extra_rules=sum((m.RULES for m in modules),())+(RULES if include_new else ()),
  extra_interfaces=sum((m.INTERFACES for m in modules),())+(INTERFACES if include_new else ()),
  extra_raw_types=frozenset().union(*(m.RAW_TYPES for m in modules))|(RAW_TYPES if include_new else frozenset()),extra_pins=pins())

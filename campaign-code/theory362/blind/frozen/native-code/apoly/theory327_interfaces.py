"""Eight bounded native receivers, all inherited interfaces preserved."""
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
import theory326_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory327_services import filling,theta,hodge,spectral,trace,correction,artin,geometric,verify
SPECS=(
 ('incident-segment-synthesis','IncidentSegmentSynthesisInput','NativeIncidentSegmentCertificate',filling),
 ('theta-isogeny-lift','ThetaIsogenyLiftInput','NativeMarkedThetaIsogeny',theta),
 ('regular-coherent-receiver','RegularCoherentReceiverInput','NativeRegularCoherentAnalysis',hodge),
 ('mixed-cluster-response','MixedClusterResponseInput','NativeMixedClusterResponse',spectral),
 ('noncyclic-cover-logarithm','NoncyclicCoverLogInput','NativeNoncyclicCoverLog',trace),
 ('vector-cubic-correction','VectorCubicCorrectionInput','NativeVectorCubicCorrection',correction),
 ('derived-Artin-transport','DerivedArtinTransportInput','NativeDerivedArtinTransport',artin),
 ('boundary-stack-current','BoundaryStackCurrentInput','NativeBoundaryStackCurrent',geometric))
RAW_TYPES=frozenset(ins for _,ins,_,_ in SPECS)
RULES=tuple(Rule(n,(ins,),out,wrap(fn),'T327-'+n+'-v1') for n,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
 verify();r=parent.pins();p='theory327-runtime-dependencies.json'
 r.update({v['path']:v['sha256'] for v in json.loads((ROOT/p).read_bytes())['pins']})
 for q in (p,'apoly/theory327_services.py','apoly/theory327_interfaces.py'):r[q]=file_sha(ROOT/q)
 return r
def engine(given,*,include_new=True):
 modules=(a,b,c,d,e,f,g,h,i,parent)
 return runtime.engine(given,extra_rules=sum((m.RULES for m in modules),())+(RULES if include_new else ()),
  extra_interfaces=sum((m.INTERFACES for m in modules),())+(INTERFACES if include_new else ()),
  extra_raw_types=frozenset().union(*(m.RAW_TYPES for m in modules))|(RAW_TYPES if include_new else frozenset()),extra_pins=pins())

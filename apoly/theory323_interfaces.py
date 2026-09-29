"""Four new literal receivers, preserving all inherited execution paths."""
import json
import theory321_runtime as runtime
import theory317_interfaces as a
import theory318_interfaces as b
import theory319_interfaces as c
import theory320_interfaces as d
import theory321_interfaces as e
import theory322_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory323_services import specialization,rdic,fold,hodge,verify
SPECS=(
 ('nonmonogenic-trace-collision','NonmonogenicTraceInput','NativeNonmonogenicTrace',specialization),
 ('controlled-domain-spectrum','ControlledDomainInput','NativeControlledDomainSpectrum',rdic),
 ('rational-flux-comparison','RationalFluxInput','NativeRationalFluxComparison',fold),
 ('K3-degeneration-retraction','K3DegenerationInput','NativeK3DegenerationRetraction',hodge))
RAW_TYPES=frozenset(i for _,i,_,_ in SPECS)
RULES=tuple(Rule(n,(i,),o,wrap(fn),'T323-'+n+'-v1') for n,i,o,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
 verify();r=parent.pins();p='theory323-runtime-dependencies.json'
 r.update({v['path']:v['sha256'] for v in json.loads((ROOT/p).read_bytes())['pins']})
 for q in (p,'apoly/theory323_services.py','apoly/theory323_interfaces.py'):r[q]=file_sha(ROOT/q)
 return r
def engine(given,*,include_new=True):
 return runtime.engine(given,extra_rules=a.RULES+b.RULES+c.RULES+d.RULES+e.RULES+parent.RULES+(RULES if include_new else ()),
  extra_interfaces=a.INTERFACES+b.INTERFACES+c.INTERFACES+d.INTERFACES+e.INTERFACES+parent.INTERFACES+(INTERFACES if include_new else ()),
  extra_raw_types=a.RAW_TYPES|b.RAW_TYPES|c.RAW_TYPES|d.RAW_TYPES|e.RAW_TYPES|parent.RAW_TYPES|(RAW_TYPES if include_new else frozenset()),extra_pins=pins())


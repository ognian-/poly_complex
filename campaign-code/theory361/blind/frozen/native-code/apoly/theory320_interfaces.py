"""Six literal reviewed receivers, preserving all inherited execution paths."""
import json
import theory317_runtime as runtime
import theory317_interfaces as a
import theory318_interfaces as b
import theory319_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory320_services import joint,rdic,fold,hodge,transfer,metric,verify
SPECS=(
 ('elliptic-cycle-response','EllipticCycleResponseInput','NativeEllipticCycleResponse',joint),
 ('closed-interface-transmission','ClosedTransmissionInput','NativeClosedTransmission',rdic),
 ('weighted-triple-link-fold','WeightedTripleLinkInput','NativeWeightedTripleLink',fold),
 ('native-Chow-deck-reduction','NativeChowDeckInput','NativeChowDeckReduction',hodge),
 ('relative-filtered-homotopy','RelativeFilteredHomotopyInput','NativeRelativeFilteredHomotopy',transfer),
 ('reconstructed-constraint-unfolding','PerturbedRulerInput','NativePerturbedRuler',metric))
RAW_TYPES=frozenset(i for _,i,_,_ in SPECS)
RULES=tuple(Rule(n,(i,),o,wrap(fn),'T320-'+n+'-v1') for n,i,o,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
 verify();r=parent.pins();p='theory320-runtime-dependencies.json'
 r.update({v['path']:v['sha256'] for v in json.loads((ROOT/p).read_bytes())['pins']})
 for q in (p,'apoly/theory320_services.py','apoly/theory320_interfaces.py'):r[q]=file_sha(ROOT/q)
 return r
def engine(given,*,include_new=True):
 return runtime.engine(given,extra_rules=a.RULES+b.RULES+parent.RULES+(RULES if include_new else ()),
  extra_interfaces=a.INTERFACES+b.INTERFACES+parent.INTERFACES+(INTERFACES if include_new else ()),
  extra_raw_types=a.RAW_TYPES|b.RAW_TYPES|parent.RAW_TYPES|(RAW_TYPES if include_new else frozenset()),extra_pins=pins())

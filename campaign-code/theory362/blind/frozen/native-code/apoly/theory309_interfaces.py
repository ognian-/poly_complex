"""Three literal constructors; no inferred historical or geometric binding."""
import theory308_interfaces as old
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory309_selection_v2 import select_native_sharp
from theory309_retraction import certificate as retraction
from theory309_metric import integer_port_certificate as reduction

def selection(value):
    if type(value) is not dict or set(value)!={'tail','coefficient','receiver'}:
        raise ValueError('exact native sharp selection fields')
    if value['coefficient']!='F2' or value['receiver']!='actual-octic-native-sharp-class':
        raise ValueError('wrong native receiver or coefficient')
    return {'status':'constructed',**select_native_sharp(value['tail'])}

SPECS=(
 ('native-nonlinear-sharp-selection','NativeSharpSelectionInput','NativeSharpSelectionCertificate',selection),
 ('integral-K7-core-reduction','IntegralK7CoreInput','IntegralK7CoreCertificate',reduction),
 ('rational-factor-retraction','RationalFactorRetractionInput','RationalFactorRetractionCertificate',retraction))
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T309-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    code=['apoly/theory309_'+k+'.py' for k in ('interfaces','live_search_current','selection_v2','integral','metric','retraction')]
    paths=['theory309-integral.json','theory309-integral.md','theory309-metric.md','theory309-prym.md']
    return {**old.pins(),**dependency_pins(code),**{p:file_sha(ROOT/p) for p in paths}}
def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,extra_interfaces=interfaces,pins=pins())

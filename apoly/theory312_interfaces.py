"""Five reviewed supplied constructive interfaces, with retained guards."""
import theory311_interfaces as old
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory312_services import square,interchange,fold,graph,integral

SPECS=(
 ('geometric-representative-square','GeometricRepresentativeSquareInput','NativeGraphSquareWitness',square),
 ('cross-rank-interchange-law','CrossRankInterchangeInput','TypedInterchangeLawCertificate',interchange),
 ('strict-coherent-fold-test','StrictCoherentFoldInput','StrictCoherentFoldCertificate',fold),
 ('varying-graph-arithmetic','VaryingGraphArithmeticInput','NativeVaryingGraphRecipe',graph),
 ('nested-integral-fold','NestedIntegralFoldInput','NestedIntegralFoldCertificate',integral))
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T312-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)

def pins():
    code=['apoly/theory312_'+k+'.py' for k in ('interfaces','live_search_current','services',
          'graph_arithmetic','rank_laws','geometric_work2','integral_composition')]
    paths=['theory312-runtime-dependencies.json']
    return {**old.pins(),**dependency_pins(code),**{p:file_sha(ROOT/p) for p in paths}}

def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:
        rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,
                        extra_interfaces=interfaces,pins=pins())

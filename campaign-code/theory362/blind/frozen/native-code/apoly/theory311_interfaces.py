"""Four reviewed supplied interfaces with explicit receiver guards."""
import theory310_interfaces as old
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory311_services import cycle,minimum,ports,boundary
SPECS=(
 ('native-diagonal-Fermat-cycle','DiagonalFermatCycleInput','NativeRank128CycleRecipe',cycle),
 ('native-five-orbit-minimum','NativeFiveOrbitMinimumInput','NativeFiveOrbitMinimumCertificate',minimum),
 ('changed-metric-dual-ports','ChangedMetricDualPortsInput','ChangedMetricDualPortsCertificate',ports),
 ('named-Prym-boundary-recipe','NamedPrymBoundaryInput','NamedPrymBoundaryRecipe',boundary))
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T311-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    code=['apoly/theory311_'+k+'.py' for k in ('interfaces','live_search_current','services','hodge','residual','metric','metric_service','prym')]
    paths=['theory311-'+k+ext for k in ('hodge','residual','metric','prym') for ext in ('.md','.json')]+['theory311-runtime-dependencies.json']
    return {**old.pins(),**dependency_pins(code),**{p:file_sha(ROOT/p) for p in paths}}
def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,extra_interfaces=interfaces,pins=pins())

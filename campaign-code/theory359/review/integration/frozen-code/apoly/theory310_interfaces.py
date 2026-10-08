"""Four scoped receivers: recipes, native orbit, metric ports, matrix factors."""
import theory309_interfaces as old
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory310_hodge import compile_cycle_recipe
from theory310_runtime import minimum,ports
from theory310_normalization import normalize

def recipe(value):
    if type(value) is not dict or set(value)!={'coefficient','receiver','beta','left','right'}:
        raise ValueError('exact named curve-cycle recipe fields required')
    if type(value['left']) is not str or type(value['right']) is not str:
        raise ValueError('literal native channel names required')
    return {'status':'constructed','output_kind':'guarded-correspondence-recipe',
      **compile_cycle_recipe(value['beta'],value['left'],value['right'],
                            receiver=value['receiver'],coefficient=value['coefficient'])}

SPECS=(
 ('native-genus3-cycle-recipe','NativeGenus3CycleRecipeInput','NativeGenus3CycleRecipe',recipe),
 ('native-residual-minimum-six','NativeResidualMinimumInput','NativeResidualMinimumCertificate',minimum),
 ('native-K7-integer-port-gluing','NativeK7GluingInput','NativeK7GluingCertificate',ports),
 ('rank-one-rational-normalization','RankOneNormalizationInput','RankOneNormalizationCertificate',normalize))
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T310-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    code=['apoly/theory310_'+k+'.py' for k in ('interfaces','live_search_current','hodge','residual','minimum','metric','metric_service','runtime','normalization')]
    paths=['theory310-hodge.json','theory310-hodge.md','theory310-residual.json','theory310-residual.md','theory310-metric.json','theory310-metric.md','theory310-prym.md','theory310-proof-dependencies.json']
    return {**old.pins(),**dependency_pins(code),**{p:file_sha(ROOT/p) for p in paths}}
def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,extra_interfaces=interfaces,pins=pins())

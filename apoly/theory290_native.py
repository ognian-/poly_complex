"""Five supplied bounded services; evidence retrieval never supplies a binding."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory289_native import engine as parent_engine,pins as parent_pins
from theory257_adjudication import ROOT,file_sha
from theory290_mellin import multiwall
from theory290_search import check_filtered_extension,solve_second_cocycle
from theory290_etp import service as etp_service
from theory290_coherence import lattice_membership

def assembly(value):
    if type(value) is not dict or set(value)!={'matrix','target','coefficient'}:
        raise ValueError('exact matrix/target/coefficient input required')
    if value['coefficient']!='Z':raise ValueError('integral lattice only')
    a,b=value['matrix'],value['target']
    if (type(a) is not list or not 1<=len(a)<=5 or type(b) is not list or len(b)!=len(a)
        or any(type(r) is not list or not 1<=len(r)<=5 for r in a)
        or len({len(r) for r in a})!=1
        or any(type(x) is not int or abs(x)>10000 for r in a for x in r)
        or any(type(x) is not int or abs(x)>10000 for x in b)):
        raise ValueError('literal integral rectangular matrix <=5x5, entries <=10000')
    return {'schema':'Theory290IntegralAssemblyCertificate-v1',**lattice_membership(a,b),
        'input':value,'algebraic_column_provenance_checked':False,
        'scope':'integer lattice only; no geometric realization or Hodge test',
        'automatic_promotions':0}

def wrap(f):
    def execute(values):
        try:result=f(values[0])
        except (ValueError,TypeError,KeyError) as error:require(False,str(error))
        return out(result)
    return execute

RULES=(
 Rule('multiwall-gamma-contour-exact',('MultiwallGammaInput',),'MultiwallGammaCertificate',wrap(multiwall),'T290-multiwall-v1'),
 Rule('filtered-order-two-exact',('FilteredOrderTwoInput',),'FilteredOrderTwoCertificate',wrap(check_filtered_extension),'T290-order2-v1'),
 Rule('second-cocycle-solve-exact',('FilteredOrderTwoInput',),'SecondCocycleSolveCertificate',wrap(solve_second_cocycle),'T290-correction-v1'),
 Rule('etp-pinned-query',('ETPQueryInput',),'ETPPinnedOutcome',wrap(etp_service),'T290-ETP-v1'),
 Rule('integral-assembly-exact',('IntegralAssemblyInput',),'IntegralAssemblyCertificate',wrap(assembly),'T290-assembly-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in (
        'apoly/theory290_native.py','apoly/theory290_mellin.py','apoly/theory290_search.py',
        'apoly/theory290_etp.py','apoly/theory290_coherence.py','external/etp/theory290/manifest.json')}}
def engine(given):
    p=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=p.registry.raw_types|{r.inputs[0] for r in RULES}),
        extra_rules=tuple(r for n,r in p._rules.items() if n not in pr)+RULES,
        extra_interfaces=tuple(r for n,r in p._interfaces.items() if n not in pi)+INTERFACES,pins=pins())

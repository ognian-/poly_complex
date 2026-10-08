"""Two native literal receivers; source-scoped Chow stays a proof schema."""
import theory307_interfaces as old
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory308_carry import certificate as carry
from theory308_metric import k7_extension,homology_summary
import sympy as s
def cellular(v):
    if type(v) is not dict or set(v)!={'coefficient','receiver','degree','mode','port'}:raise ValueError('exact CW spring fields')
    if v['coefficient']!='Z' or v['receiver']!='addressed-K7-CW-spring':raise ValueError('wrong chain coefficient or native receiver')
    m=v['degree']
    if type(m) is not int or not 1<=m<=8:raise ValueError('literal degree1..8')
    if v['mode'] not in ('incidence','weight') or v['port'] not in ('facet','balanced'):raise ValueError('named mode/port required')
    p=s.eye(20)[:1,:]
    if v['port']=='balanced':p-=s.eye(20)[1:2,:]
    data=k7_extension(port=p,incidence_degree=m if v['mode']=='incidence' else 1,
      sphere_weights=(1,1,1 if v['mode']=='incidence' else m*m))
    return {**homology_summary(data),'status':'constructed','native_source':data['source'],
      'CW_realization':'companion pinch-map proof','regular_polyhedral_claimed':False,
      'original_K7_homology_equivalence_claimed':False,'automatic_promotions':0}
SPECS=(
 ('binary-code-carry','BinaryCodeCarryInput','BinaryCodeCarryCertificate',carry),
 ('native-K7-CW-spring','NativeK7CWSpringInput','NativeK7CWSpringCertificate',cellular))
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T308-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    code=['apoly/theory308_'+k+'.py' for k in ('interfaces','live_search_current','carry','metric')]
    return {**old.pins(),**dependency_pins(code),**{p:file_sha(ROOT/p) for p in ('theory308-carry.md','theory308-metric.md','theory173-k7-incidence-carrier.json')}}
def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,extra_interfaces=interfaces,pins=pins())

"""Three explicitly supplied conditional/native constructors, not source casts."""
import theory301_interfaces as old
from theory299_interfaces import fields,rational
from theory299_transport import serial
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory302_metric import recover
from theory302_hodge import skew_family
from theory302_native import construct

def interval_service(v):
    fields(v,('epsilon','codes','observations'),'conditional-native-triangle-spectral-enclosures')
    c=old.codes(v['codes'])
    if type(v['observations'])!=list or len(v['observations'])!=len(c):raise ValueError('one literal observation per code')
    rows=[]
    for row in v['observations']:
        if type(row)!=dict or set(row)!={'lambda','lambda_error','residue','residue_entry_error'}:raise ValueError('exact observation fields')
        rows.append({k:old.matrix(x) if k=='residue' else rational(x) for k,x in row.items()})
    out=recover(rational(v['epsilon']),c,rows)
    out['rows']=[{k:x.json() if hasattr(x,'json') else serial(x) for k,x in row.items()} for row in out['rows']]
    return {'schema':'Theory302IntervalCertificate-v1','input':v,'result':out,'automatic_promotions':0}

def join_service(v):
    fields(v,('blocks','upper_entries'),'fixed-fermat-octic-skew-join-family')
    if type(v['blocks'])!=list or not 1<=len(v['blocks'])<=4:raise ValueError('one to four named blocks')
    if type(v['upper_entries'])!=list or len(v['upper_entries'])>6:raise ValueError('bounded upper entries')
    packet=skew_family(tuple(v['blocks']),tuple(rational(x) for x in v['upper_entries']))
    packet['algebraic_constants']={'coefficient_extension':'Q(i,a,eta) embedded in C',
      'relations':['i^2=-1','a^4=2','eta^8=-1'],
      'root_convention':'one fixed choice of each root, used consistently across all blocks',
      'input_coefficient_Q_means':'skew parameters; equations need not be defined over Q'}
    return {'schema':'Theory302NativeSkewJoin-v1','input':v,'result':serial(packet),'automatic_promotions':0}

def words_service(v):
    fields(v,('precision','expression'),'native-completed-free-word-jets')
    return {'schema':'Theory302WordJetCertificate-v1','input':v,
      'result':construct({k:v[k] for k in ('precision','expression')}),'automatic_promotions':0}

RULES=(Rule('conditional-triangle-interval-recovery',('TriangleSpectralEnclosureInput',),'ConditionalTriangleEnclosures',wrap(interval_service),'T302-interval-v1'),
 Rule('native-octic-skew-join',('OcticSkewJoinInput',),'NativeOcticSkewJoin',wrap(join_service),'T302-join-v1'),
 Rule('native-completed-word-jet',('CompletedWordJetInput',),'NativeCompletedWordJet',wrap(words_service),'T302-word-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)

def pins():
    paths=['apoly/theory302_interfaces.py','apoly/theory302_live_search_current.py',
      'apoly/theory302_metric.py','apoly/theory302_hodge.py','apoly/theory302_native.py']
    return {**old.pins(),**dependency_pins(paths),**{p:file_sha(ROOT/p) for p in
      ('theory302-metric.md','theory302-hodge.md','theory302-native.md')}}

def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(r for k,r in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(r for k,r in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:
        rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,extra_interfaces=interfaces,pins=pins())

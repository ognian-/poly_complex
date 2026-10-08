"""Supplied native rational cochains and relative-shift contour services."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory290_native import engine as parent_engine,pins as parent_pins
from theory257_adjudication import ROOT,file_sha
from theory291_mellin import relative_shift
from theory291_coherence import Complex,GlobalCochain,global_b
from theory291_etp import law_certificate,interpreted_implication
from theory290_coherence import rational
K=Complex(((0,1,2),(1,2,3)))
LAWS={1,2,3,4,5,43,4380,4396,4435,4473,4512}

def receiver(value,fields):
    if type(value)is not dict or set(value)!=fields:raise ValueError('exact receiver fields required')
    if value['carrier']!='two-triangles' or value['coefficient']!='Q':
        raise ValueError('named two-triangle rational cochains only')

def etp_law(value):
    receiver(value,{'carrier','coefficient','operation','law_id'})
    if value['operation']!='Alexander-Whitney':raise ValueError('strict AW, not Whitney up-to-homotopy')
    law=value['law_id']
    if type(law)is not int or law not in LAWS:raise ValueError('selected literal law ID required')
    return {'schema':'Theory291AWLawCertificate-v1','input':value,**law_certificate(K,law),
        'underlying_set':'infinite Q^11','geometric_Hodge_binding':False,'automatic_promotions':0}

def etp_transport(value):
    receiver(value,{'carrier','coefficient','operation','premise','conclusion','model_class'})
    if value['operation']!='Alexander-Whitney':raise ValueError('strict AW operation required')
    if any(type(value[k])is not int or value[k] not in LAWS for k in ('premise','conclusion')):
        raise ValueError('selected literal law IDs required')
    return interpreted_implication(K,value['premise'],value['conclusion'],value['model_class'])

def transfer(value):
    receiver(value,{'carrier','coefficient','inputs','convention'})
    if value['convention']!='shifted-b':raise ValueError('retain shifted b convention')
    rows=value['inputs']
    if type(rows)is not list or not 1<=len(rows)<=4:raise ValueError('arity1..4 required')
    args=[]
    for row in rows:
        if type(row)is not dict or set(row)!={'degree','values'}:raise ValueError('homogeneous degree/values required')
        d=row['degree'];vs=row['values']
        if type(d)is not int or not 0<=d<=2 or type(vs)is not list or len(vs)!=len(K.faces(d)):
            raise ValueError('cochain degree/rank mismatch')
        if any(type(v)not in(int,str) for v in vs):raise ValueError('literal rational values')
        parsed=tuple(rational(v) for v in vs)
        if any(abs(v.numerator)>1000 or v.denominator>1000 for v in parsed):raise ValueError('rational bound1000')
        args.append(GlobalCochain(K,d,parsed))
    result=global_b(*args)
    return {'schema':'Theory291GluedTransferCertificate-v1','input':value,
        'arity':len(args),'degree':result.degree,'values':list(map(str,result.values)),
        'convention':'|sa|=|a|-1, b1=-d','overlap_checked':True,
        'strict_associativity_claimed':False,'geometric_cycle_producer':False,'automatic_promotions':0}

def wrap(f):
    def execute(values):
        try:result=f(values[0])
        except (ValueError,TypeError,KeyError,ZeroDivisionError) as error:require(False,str(error))
        return out(result)
    return execute
RULES=(
 Rule('relative-shift-gamma-exact',('RelativeShiftGammaInput',),'RelativeShiftGammaCertificate',wrap(relative_shift),'T291-relative-v1'),
 Rule('rational-cochain-law-exact',('RationalCochainLawInput',),'RationalCochainLawCertificate',wrap(etp_law),'T291-law-v1'),
 Rule('rational-cochain-etp-exact',('RationalCochainETPInput',),'RationalCochainETPCertificate',wrap(etp_transport),'T291-etp-v1'),
 Rule('glued-transfer-four-exact',('GluedTransferInput',),'GluedTransferCertificate',wrap(transfer),'T291-transfer-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in ('apoly/theory291_native.py',
      'apoly/theory291_mellin.py','apoly/theory291_coherence.py','apoly/theory291_etp.py')}}
def engine(given):
    p=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=p.registry.raw_types|{r.inputs[0] for r in RULES}),
      extra_rules=tuple(r for n,r in p._rules.items() if n not in pr)+RULES,
      extra_interfaces=tuple(r for n,r in p._interfaces.items() if n not in pi)+INTERFACES,pins=pins())

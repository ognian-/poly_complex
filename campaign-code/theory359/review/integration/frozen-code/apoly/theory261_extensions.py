"""Reviewed native receiver extensions; geometry cannot be inferred from scores."""
from copy import deepcopy
from theory258_constructors import require
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot
from theory261_lattices import construct as lattice_construct, cm_diagonal_packet
from theory261_cm_cycles import construct as cm_construct
from theory261_roos import construct as roos_construct
from theory261_hodge import punctured_p1_unit

RAW=('IntegralCharacterPacket','CMProduct','CMClass','HomotopyRoosInput',
     'GraphRoosInput','PuncturedLineUnitInput')


def envelope(result):
    return {'status':result['status'],'value':deepcopy(result.get('value',{'reason':result.get('reason','')}))}


def lattice_first(values):
    result=envelope(lattice_construct('lattice-stabilizer',values[0]))
    if result['status']=='constructed':
        result['value']={'packet':deepcopy(values[0]),'residual':result['value']}
    return result


def lattice_equality(values):
    value=values[0]
    require(type(value) is dict and set(value)=={'packet','residual'},'bound lattice computation required')
    reconstructed=lattice_construct('stabilizer-equality',value['packet'])
    require(reconstructed.get('value')==value['residual'],'lattice witness differs from bound input')
    return envelope(reconstructed)


def cm_basis(values):
    return envelope(cm_construct('cm-cycle-basis',values[0]))


def cm_synthesis(values):
    basis,target=values
    require(type(target) is dict and set(target)=={'carrier','coefficient','n','codimension','class'},
            'named CM class packet required')
    origin={k:v for k,v in target.items() if k!='class'}
    check=cm_construct('cm-cycle-basis',origin)
    require(check.get('status')=='constructed' and check['value']==basis,
            'cycle basis and target class must have identical carrier, degree and coefficient')
    return envelope(cm_construct('cm-cycle-synthesis',target))


def cm_diagonal_weights(values):
    p=values[0]
    require(p=={'carrier':'E=C/(Z+iZ)','coefficient':'Q','n':2,'codimension':1},
            'primitive diagonal comparison is only E squared in codimension one')
    r=cm_construct('cm-cycle-basis',p)
    require(r['status']=='constructed','actual CM divisor receiver failed')
    return {'status':'constructed','value':cm_diagonal_packet(),
            'cycle_evidence':'theory261-cm-cycle-theorem.md: primitive diagonal with both nonzero weights'}


def roos_map(values):
    r=roos_construct('homotopy_roos_map',values[0])
    return {'status':r['status'],'value':r}


def graph_roos(values):
    r=roos_construct('graph_roos_split',values[0])
    return {'status':r['status'],'value':r}


def punctured_unit(values):
    p=values[0]
    require(type(p) is dict and set(p)=={'constant','punctures','exponents'},'exact unit packet required')
    try:r=punctured_p1_unit(p['constant'],p['punctures'],p['exponents'])
    except ValueError as exc:return {'status':'rejected','value':{'reason':str(exc)}}
    return {'status':'constructed','value':r}


RULES=(
 Rule('lattice-stabilizer',('IntegralCharacterPacket',),'DiagonalizableResidual',lattice_first,'T261-character-kernel-v1'),
 Rule('stabilizer-equality',('DiagonalizableResidual',),'StabilizerEqualityOrResidual',lattice_equality,'T261-stabilizer-v1'),
 Rule('cm-cycle-basis',('CMProduct',),'CMCycleBasis',cm_basis,'T261-CM-divisor-products-v1'),
 Rule('cm-cycle-synthesis',('CMCycleBasis','CMClass'),'RationalAlgebraicCycle',cm_synthesis,'T261-CM-rational-synthesis-v1'),
 Rule('cm-diagonal-weights',('CMProduct',),'IntegralCharacterPacket',cm_diagonal_weights,'T261-CM-diagonal-v1'),
 Rule('homotopy-roos-map',('HomotopyRoosInput',),'FiniteRoosMap',roos_map,'T261-Roos-map-v1'),
 Rule('graph-roos-split',('GraphRoosInput',),'FiniteRoosContraction',graph_roos,'T261-Roos-graph-v1'),
 Rule('punctured-line-unit',('PuncturedLineUnitInput',),'UnitBoundaryCycle',punctured_unit,'T261-unit-boundary-v1'),
)

INTERFACES=(
 InterfaceSpec('stabilizer-equality',('IntegralCharacterPacket',),'StabilizerEqualityOrResidual',
   (step('stabilizer-equality',step('lattice-stabilizer',slot(0))),),
   (r'Do the weights of (.+?) cut out the target torus\??',)),
 InterfaceSpec('cm-cycle-basis',('CMProduct',),'CMCycleBasis',(step('cm-cycle-basis',slot(0)),),
   (r'Construct the divisor-product basis of (.+?)\.?',)),
 InterfaceSpec('cm-cycle-synthesis',('CMProduct','CMClass'),'RationalAlgebraicCycle',
   (step('cm-cycle-synthesis',step('cm-cycle-basis',slot(0)),slot(1)),),
   (r'Construct an algebraic cycle on (.+?) representing (.+?)\.?',)),
 InterfaceSpec('cm-diagonal-stabilizer',('CMProduct',),'StabilizerEqualityOrResidual',
   (step('stabilizer-equality',step('lattice-stabilizer',step('cm-diagonal-weights',slot(0)))),),
   (r'Compute the diagonal cycle stabilizer on (.+?)[.?]?',)),
 InterfaceSpec('homotopy-roos-map',('HomotopyRoosInput',),'FiniteRoosMap',
   (step('homotopy-roos-map',slot(0)),),(r'Correct the Roos map of (.+?)[.?]?',)),
 InterfaceSpec('graph-roos-split',('GraphRoosInput',),'FiniteRoosContraction',
   (step('graph-roos-split',slot(0)),),(r'Construct the derived graph split of (.+?)[.?]?',)),
 InterfaceSpec('punctured-line-unit',('PuncturedLineUnitInput',),'UnitBoundaryCycle',
   (step('punctured-line-unit',slot(0)),),(r'Construct the unit boundary of (.+?)[.?]?',)),
)


def engine(given):
    from pathlib import Path
    from hashlib import sha256
    root=Path(__file__).resolve().parents[1]
    pins={p:sha256((root/p).read_bytes()).hexdigest() for p in
      ('apoly/theory261_extensions.py','apoly/theory261_lattices.py','apoly/theory261_cm_cycles.py',
       'apoly/theory261_roos.py','apoly/theory261_hodge.py',
       'theory261-hodge-reopening.md','theory261-homotopy-roos.md',
       'theory261-character-stabilizers.md','theory261-cm-cycle-theorem.md')}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=RAW),extra_rules=RULES,
                        extra_interfaces=INTERFACES,pins=pins)

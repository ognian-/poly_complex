"""Reviewed native producers; historical records are never cast into operands."""
import ast
import hashlib
from pathlib import Path
from theory258_constructors import GuardError,require
from theory260_planner import out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory261_extensions import RULES as R261,INTERFACES as I261,RAW as T261
from theory262_search import RULES as R262,INTERFACES as I262,RAW as T262
from theory263_search import RULES as R263,INTERFACES as I263,RAW as T263
from theory264_search import RULES as R264,INTERFACES as I264,RAW as T264,clean
from theory265_inputs import make_sufficient_statistic,check_restricted_fold
from theory265_hodge import detector,surface_packet,produce_detector
from theory265_solid import DenominatorFamily
from theory265_ac_substitution import Factor,Witness,introduce_null_word
from theory265_ac_geometry import Polygon,realize

RAW=('ParameterTangent','MonodromyDetectorInput','SemistableSurfaceInput',
     'DenominatorFamilyInput','NormalClosureIntroduction','EmbeddedPolygon','LinearCokernelInput')

def exact(packet,fields):
    require(type(packet) is dict and set(packet)==set(fields),'exact native fields required: '+','.join(fields))

def call(fn,*args,**kwargs):
    try:return fn(*args,**kwargs)
    except ValueError as error:raise GuardError(str(error)) from error

def sufficient(values):return out(clean(call(make_sufficient_statistic,*values)['statistic']))
def restricted(values):return out(clean(call(check_restricted_fold,*values)))
def monodromy(values):
    p=values[0];exact(p,('matrix','projection','vector'))
    return out(call(detector,**p))
def annihilator(values):
    p=values[0];exact(p,('matrix','vector'))
    return out(call(produce_detector,**p))
def surface(values):
    p=values[0];exact(p,('family','central_t','unit_exponent'))
    return out(call(surface_packet,**p))
def denominators(values):
    p=values[0];exact(p,('p','c','r','s'))
    family=call(DenominatorFamily,**p)
    return out({'parameters':p,'classification':family.classification(),
                'authority':'proved classifier for this symbolic affine-exponent family only',
                'automatic_promotions':0})
def introduction(values):
    p=values[0];exact(p,('source','word','factors'))
    require(type(p['source']) is list and all(type(w) is list for w in p['source']) and
            type(p['word']) is list and type(p['factors']) is list,'literal word and factor lists required')
    factors=[]
    for f in p['factors']:
        exact(f,('row','sign','conjugator'));require(type(f['conjugator']) is list,'literal conjugator required')
        factors.append(Factor(f['row'],f['sign'],tuple(f['conjugator'])))
    certificate=call(introduce_null_word,tuple(map(tuple,p['source'])),Witness(tuple(p['word']),tuple(factors)))
    return out(clean(certificate))
def polygon(values):
    p=values[0];exact(p,('coordinates','triangles','tree','chords'))
    require(all(type(v) is list and all(type(x) is list for x in v) for v in p.values()),'literal polygon incidence lists required')
    obj=Polygon(**{k:tuple(map(tuple,v)) for k,v in p.items()})
    certificate,rotation=call(realize,obj)
    return out(clean({'certificate':certificate,'rotation':rotation}))

RULES=(
    Rule('sufficient-statistic',('PositiveFeatureMeasure','ParameterTangent'),'FiniteStatistic',sufficient,'T265-sufficient-v1'),
    Rule('restricted-fisher',('PositiveFeatureMeasure','FiniteStatistic','ParameterTangent'),'RestrictedFisherResidual',restricted,'T265-restricted-v1'),
    Rule('monodromy-detector',('MonodromyDetectorInput',),'CoinvariantDetection',monodromy,'T265-detector-v1'),
    Rule('semistable-surface',('SemistableSurfaceInput',),'SemistableRegulatorReceipt',surface,'T265-surface-v1'),
    Rule('denominator-family',('DenominatorFamilyInput',),'DenominatorComparison',denominators,'T265-denominator-v1'),
    Rule('ac-witness-introduction',('NormalClosureIntroduction',),'ACMoveCertificate',introduction,'T265-AC-witness-v1'),
    Rule('ac-polygon-realization',('EmbeddedPolygon',),'ACGeometricCertificate',polygon,'T265-AC-polygon-v1'),
    Rule('cokernel-annihilator',('LinearCokernelInput',),'MonodromyDetectorInput',annihilator,'T265-annihilator-v1'),
)
INTERFACES=(InterfaceSpec('construct-lossless-coinput',('PositiveFeatureMeasure','ParameterTangent'),'RestrictedFisherResidual',
    (step('restricted-fisher',slot(0),step('sufficient-statistic',slot(0),slot(1)),slot(1)),),
    (r'Construct a lossless statistic for (.+?) along (.+?)[.?]?',)),)+tuple(
    InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),),(pat,)) for r,pat in zip(RULES[2:7],(
        r'Detect the monodromy class (.+?)[.?]?',r'Construct the semistable surface (.+?)[.?]?',
        r'Classify the denominator family (.+?)[.?]?',r'Introduce the witnessed AC word (.+?)[.?]?',
        r'Realize the embedded AC polygon (.+?)[.?]?')))+(
    InterfaceSpec('construct-cokernel-detector',('LinearCokernelInput',),'CoinvariantDetection',
        (step('monodromy-detector',step('cokernel-annihilator',slot(0))),),
        (r'Construct a detector for (.+?)[.?]?',)),)

def implementation_pins():
    """Pin the static local import closure, not only thin Rule callbacks.

    These trusted receiver modules use static imports. This is not a claim to
    discover arbitrary dynamic dependencies or pin the external Python runtime.
    """
    root=Path(__file__).resolve().parents[1];pending=[Path(__file__).resolve()];seen={}
    while pending:
        path=pending.pop()
        if path in seen:continue
        raw=path.read_bytes();seen[path]=hashlib.sha256(raw).hexdigest()
        for node in ast.walk(ast.parse(raw)):
            names=([node.module] if isinstance(node,ast.ImportFrom) and node.module else
                   [a.name for a in node.names] if isinstance(node,ast.Import) else [])
            for name in names:
                local=root/'apoly'/(name.split('.')[0]+'.py')
                if local.is_file():pending.append(local)
    return {str(p.relative_to(root)):sha for p,sha in sorted(seen.items())}

def engine(given):
    return SearchEngine(ObjectRegistry(given,extra_raw_types=T261+T262+T263+T264+RAW),
        extra_rules=R261+R262+R263+R264+RULES,
        extra_interfaces=I261+I262+I263+I264+INTERFACES,pins=implementation_pins())

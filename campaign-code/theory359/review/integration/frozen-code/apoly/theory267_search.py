"""Theory267 object-bound constructors; source records never become operands."""
from copy import deepcopy
from dataclasses import asdict, replace
from pathlib import Path
import ast
import hashlib
import theory266_search as prev
from theory258_constructors import require
from theory260_planner import out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,digest
from theory265_search import exact,call
from theory264_search import clean
from theory267_hodge import support_descent
from theory267_solid import localization_class,superlinear_falsifier
from theory267_ac_masks import legal_mask
from theory267_ac_search import run as run_ac
import theory264_ac_receiver as ac

RAW=('SupportDescentInput','PolynomialLocalizationInput','CoefficientFalsifierInput',
     'ACMaskInput','ACExposureInput')


def support(values):
    p=values[0];exact(p,('contraction','detector'))
    return out({'input':deepcopy(p),'result':call(support_descent,**p)})


def support_witness(values):
    p=values[0];exact(p,('input','result'))
    expected=support([p['input']])['value']
    require(digest(p)==digest(expected),'forged supplied support packet')
    require(not p['result']['descends_to_image'],'no lost-support witness: detector descends')
    return out({'witness':p['result']['lost_witness'],'value':p['result']['witness_value'],
                'authority':'exact supplied-map obstruction, not a geometric support comparison'})


def localization(values):
    p=values[0];exact(p,('q',))
    return out({'input':deepcopy(p),'result':call(localization_class,**p),
                'authority':'proved integral-polynomial coefficient family, not arbitrary solid evaluation'})


def coefficient_witness(values):
    packet,p=values;exact(p,('p','denominator_power'))
    exact(packet,('input','result','authority'))
    require(digest(packet)==digest(localization([packet['input']])['value']),'forged localization packet')
    return out(call(superlinear_falsifier,packet['input']['q'],**p))


def state_words(value):
    require(type(value)is list and all(type(w)is list and all(type(a)is int for a in w) for w in value),
            'literal integer word arrays required')
    return tuple(map(tuple,value))


def masked(values):
    p=values[0];exact(p,('state','spec'))
    require(p['spec'] in (ac.ORDINARY,ac.STABLE),'unknown native mode')
    flags,cost=call(legal_mask,state_words(p['state']),p['spec'])
    return out({'input':deepcopy(p),'mask':list(flags),'costs':asdict(cost),
                'scope':'native legality only, not budget feasibility'})


def verified_mask(values):
    p=values[0];exact(p,('input','mask','costs','scope'))
    rebuilt=masked([p['input']])['value']
    require(digest(p)==digest(rebuilt),'serialized mask or cost metadata is forged')
    return out({'input':p['input'],'legal_ids':[i for i,v in enumerate(p['mask']) if v],
                'validation_recomputations':1,'recomputed_costs':rebuilt['costs'],
                'scope':'native mask rechecked; no path or reachability inferred'})


def exposed(values):
    p=values[0]
    exact(p,('source','arm','budget','named_budget','prefix_depth','prefix_states'))
    require(p['arm']=='exposing','this producer has stable empty-target exposing semantics only')
    for key,cap in [('budget',4096),('named_budget',20000),('prefix_depth',3),('prefix_states',64)]:
        require(type(p[key])is int and 0<=p[key]<=cap,'bounded literal quota required: '+key)
    source=state_words(p['source']);call(ac.validate_state,source,ac.ORDINARY)
    result=clean(call(run_ac,source,**{k:v for k,v in p.items() if k!='source'}))
    return out(result,'constructed' if result['status']=='found' else 'budget-stop')


def safe_transfer(values):
    packet,_=values
    keys=('injection','source_transport','target_transport','target_pairing')
    require(type(packet)is dict and all(k in packet for k in keys),'actual retraction input packet required')
    rebuilt=call(prev.polarized_retraction,**{k:packet[k] for k in keys})
    require(digest(packet)==digest(rebuilt),'retraction metadata/number type differs from reconstructed packet')
    answer=prev.transferred(values)
    answer['value']['validation_costs']['pairing_retraction_recomputations']=2
    answer['value']['validation_costs']['canonical_metadata_recomputations']=1
    return answer


RULES=(
 Rule('support-descent',('SupportDescentInput',),'SupportDescentResult',support,'T267-support-v1'),
 Rule('lost-support-witness',('SupportDescentResult',),'LostSupportWitness',support_witness,'T267-support-witness-v1'),
 Rule('polynomial-localization',('PolynomialLocalizationInput',),'PolynomialLocalizationClass',localization,'T267-polynomial-v1'),
 Rule('coefficient-growth-witness',('PolynomialLocalizationClass','CoefficientFalsifierInput'),'CoefficientGrowthWitness',coefficient_witness,'T267-growth-v1'),
 Rule('exact-AC-mask',('ACMaskInput',),'ACLegalMask',masked,'T267-mask-v1'),
 Rule('verify-AC-mask',('ACLegalMask',),'VerifiedACLegalMask',verified_mask,'T267-mask-verify-v1'),
 Rule('expose-and-compile-AC',('ACExposureInput',),'ExposedACCertificate',exposed,'T267-exposure-v1'),
)
INTERFACES=(
 InterfaceSpec('support-descent',('SupportDescentInput',),'SupportDescentResult',
  (step('support-descent',slot(0)),),(r'Check support descent (.+?)[.?]?',)),
 InterfaceSpec('lost-support-witness',('SupportDescentInput',),'LostSupportWitness',
  (step('lost-support-witness',step('support-descent',slot(0))),),(r'Find lost support (.+?)[.?]?',)),
 InterfaceSpec('polynomial-localization',('PolynomialLocalizationInput',),'PolynomialLocalizationClass',
  (step('polynomial-localization',slot(0)),),(r'Classify polynomial localization (.+?)[.?]?',)),
 InterfaceSpec('coefficient-growth-witness',('PolynomialLocalizationInput','CoefficientFalsifierInput'),'CoefficientGrowthWitness',
  (step('coefficient-growth-witness',step('polynomial-localization',slot(0)),slot(1)),),
  (r'Find coefficient growth for (.+?) with (.+?)[.?]?',)),
 InterfaceSpec('verified-AC-mask',('ACMaskInput',),'VerifiedACLegalMask',
  (step('verify-AC-mask',step('exact-AC-mask',slot(0))),),(r'Check exact AC mask (.+?)[.?]?',)),
 InterfaceSpec('expose-and-compile-AC',('ACExposureInput',),'ExposedACCertificate',
  (step('expose-and-compile-AC',slot(0)),),(r'Expose and compile AC (.+?)[.?]?',)),
)


def implementation_pins():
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
    return {str(p.relative_to(root)):h for p,h in sorted(seen.items())}


def engine(given):
    parent_rules=tuple(replace(r,fn=safe_transfer,contract_id='T267-canonical-retraction-metadata-v1') if r.name=='transfer-coinvariant-detector' else r for r in prev.RULES)
    return SearchEngine(ObjectRegistry(given,extra_raw_types=prev.T261+prev.T262+prev.T263+prev.T264+prev.T265+prev.RAW+RAW),
       extra_rules=prev.R261+prev.R262+prev.R263+prev.R264+prev.R265+parent_rules+RULES,
       extra_interfaces=prev.I261+prev.I262+prev.I263+prev.I264+prev.I265+prev.INTERFACES+INTERFACES,
       pins=implementation_pins())

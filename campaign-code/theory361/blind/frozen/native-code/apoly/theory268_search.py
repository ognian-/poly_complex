"""Guarded finite constructors from the Theory268 mathematical frontier."""
import ast
from copy import deepcopy
from dataclasses import asdict
from pathlib import Path
import hashlib
import sympy as sp
import theory267_search as prev
from theory258_constructors import require
from theory260_planner import out, RULES as PRIMITIVES
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot, digest, _interfaces
from theory265_search import exact, call
from theory264_search import clean
from theory268_hodge import toric_packet
from theory268_solid import denominator_witness
from theory268_ac_transport import swap
import theory264_ac_receiver as ac

RAW=('ToricResolutionInput','ToricCharacterInput','OuterDenominatorInput','ACSwapInput')

def fan(values):
    p=values[0];exact(p,('m',))
    return out({'input':deepcopy(p),'certificate':call(toric_packet,p['m'])})

def central(values):
    cert,p=values;exact(cert,('input','certificate'));exact(p,('character',))
    require(digest(cert)==digest(fan([cert['input']])['value']),'forged toric certificate')
    a=p['character'];require(type(a)is list and len(a)==4 and all(type(x)is int and 0<=x<=128 for x in a) and any(a),'nonzero nonnegative integral character required')
    m=cert['input']['m'];require((a[0]-sum(a[1:]))%m==0,'character does not descend to quotient lattice')
    multiplicities={k:sum(sp.Rational(x)*y for x,y in zip(v,a)) for k,v in cert['certificate']['rays'].items()}
    require(all(x.q==1 for x in multiplicities.values()),'nonintegral divisor multiplicity')
    mult={k:int(x) for k,x in multiplicities.items()};reduced=all(x<=1 for x in mult.values())
    return out({'character':a,'multiplicities':mult,'reduced':reduced,
      'scope':'supplied monomial on the constructed regular fan, not a global octic boundary',
      'certificate_recomputations':1},'constructed' if reduced else 'obstructed')

def denominator(values):
    p=values[0];exact(p,('kind','proposed_bound','p'))
    return out(call(denominator_witness,**p))

def rowswap(values):
    p=values[0];exact(p,('state','i','j'))
    state=prev.state_words(p['state']);call(ac.validate_state,state,ac.ORDINARY)
    require(sum(map(len,state))<=32,'bounded supplied row-swap length required')
    return out(clean(asdict(call(swap,state,p['i'],p['j'],spec=ac.ORDINARY))))

RULES=(
 Rule('toric-interior-fan',('ToricResolutionInput',),'ToricFanCertificate',fan,'T268-fan-v1'),
 Rule('toric-central-multiplicity',('ToricFanCertificate','ToricCharacterInput'),'ToricCentralMultiplicity',central,'T268-monomial-v1'),
 Rule('outer-denominator-witness',('OuterDenominatorInput',),'OuterDenominatorWitness',denominator,'T268-denominator-v1'),
 Rule('paid-AC-row-swap',('ACSwapInput',),'PaidACRowSwap',rowswap,'T268-native-swap-v1'))
INTERFACES=(
 InterfaceSpec('toric-interior-fan',('ToricResolutionInput',),'ToricFanCertificate',(step('toric-interior-fan',slot(0)),)),
 InterfaceSpec('toric-central-multiplicity',('ToricResolutionInput','ToricCharacterInput'),'ToricCentralMultiplicity',(step('toric-central-multiplicity',step('toric-interior-fan',slot(0)),slot(1)),)),
 InterfaceSpec('outer-denominator-witness',('OuterDenominatorInput',),'OuterDenominatorWitness',(step('outer-denominator-witness',slot(0)),)),
 InterfaceSpec('paid-AC-row-swap',('ACSwapInput',),'PaidACRowSwap',(step('paid-AC-row-swap',slot(0)),)))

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
    parent=prev.engine([]);base_rule_names={r.name for r in PRIMITIVES};base_interfaces={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|set(RAW)),
       extra_rules=tuple(r for n,r in parent._rules.items() if n not in base_rule_names)+RULES,
       extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in base_interfaces)+INTERFACES,
       pins=implementation_pins())

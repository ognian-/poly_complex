"""Native Theory314 rules with two genuine multi-stage derived receivers."""
import theory313_interfaces as old
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory314_services import nontate,nonproduct,hom,boundary_family,boundary_minimum,filtered,finite,quotient

SPECS=(
 ('degree-two-nonTate-cycle','DegreeTwoNonTateInput','NativeDegreeTwoIsogenyNonTateCycleRecipe',nontate),
 ('nonproduct-thom-chain','NativeThomCapGraphSquare','NativeNonProductAdmissibleThomBall',nonproduct),
 ('higher-Hom-five-jet','NonminimalHomFiveInput','NativeHigherHomFiveCertificate',hom),
 ('coupled-boundary-family','IntegralBoundaryDatum','NativeCoupledBoundaryFamily',boundary_family),
 ('integral-boundary-minimum','NativeCoupledBoundaryFamily','NativeIntegralBoundaryMinimum',boundary_minimum),
 ('filtered-bracket-memory','FilteredBracketInput','NativeFilteredBracketMemory',filtered),
 ('finite-boundary-completeness','FiniteCompletenessInput','NativeFiniteCompletenessCertificate',finite),
 ('quotient-differential-realization','QuotientDifferentialInput','NativeQuotientDifferentialCertificate',quotient))
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T314-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)+(
 InterfaceSpec('boundary-to-integral-minimum',('IntegralBoundaryDatum',),'NativeIntegralBoundaryMinimum',
               (step('integral-boundary-minimum',step('coupled-boundary-family',slot(0))),)),
 InterfaceSpec('graph-to-nonproduct-ball',('GeometricRepresentativeSquareInput',),'NativeNonProductAdmissibleThomBall',
               (step('nonproduct-thom-chain',step('thom-cap-graph-square',step('geometric-representative-square',slot(0)))),)),)

def pins():
    return {**old.pins(),**dependency_pins(['apoly/theory314_interfaces.py','apoly/theory314_services.py']),
            'theory314-runtime-dependencies.json':file_sha(ROOT/'theory314-runtime-dependencies.json')}

def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:
        rules+=RULES;interfaces+=INTERFACES
        raw|={'DegreeTwoNonTateInput','NonminimalHomFiveInput','IntegralBoundaryDatum',
              'FilteredBracketInput','FiniteCompletenessInput','QuotientDifferentialInput'}
    # Both new derived input sorts remain forbidden as alleged raw facts.
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,
                        extra_interfaces=interfaces,pins=pins())

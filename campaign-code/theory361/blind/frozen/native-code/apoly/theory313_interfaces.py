"""Four primitive receivers and a genuine two-stage graph-to-cap interface."""
import theory312_interfaces as old
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory313_services import nontate,thom,hom,spectral

SPECS=(
 ('nonTate-crosswise-cycle','NonTateCrosswiseInput','NativeNonTateCrosswiseRecipe',nontate),
 ('thom-cap-graph-square','NativeGraphSquareWitness','NativeThomCapGraphSquare',thom),
 ('nonminimal-hom-transport','NonminimalHomInput','NonminimalHomCertificate',hom),
 ('coupled-integral-spectral','CoupledIntegralSpectralInput','CoupledIntegralSpectralCertificate',spectral))
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T313-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)+(
 InterfaceSpec('graph-square-to-Thom-cap',('GeometricRepresentativeSquareInput',),
               'NativeThomCapGraphSquare',(step('thom-cap-graph-square',
                  step('geometric-representative-square',slot(0))),)),)

def pins():
    names=('interfaces','live_search_current','services','hodge','geometry','hom','metric')
    return {**old.pins(),**dependency_pins(['apoly/theory313_'+n+'.py' for n in names]),
            'theory313-runtime-dependencies.json':file_sha(ROOT/'theory313-runtime-dependencies.json')}

def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:
        rules+=RULES;interfaces+=INTERFACES
        raw|={'NonTateCrosswiseInput','NonminimalHomInput','CoupledIntegralSpectralInput'}
    # NativeGraphSquareWitness is derived, never accepted as an unproved raw input.
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,
                        extra_interfaces=interfaces,pins=pins())

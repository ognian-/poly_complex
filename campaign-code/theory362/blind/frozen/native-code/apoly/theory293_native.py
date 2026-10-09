"""Explicit guarded native histories, positive spectra, cycles and fourth maps."""
import sympy as s
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory260_planner import RULES as PRIMITIVES
from theory292_native import engine as parent_engine,pins as parent_pins,wrap
from theory290_coherence import rational
from theory293_circulation import lift
from theory293_mellin import gamma_power
from theory257_adjudication import ROOT,file_sha

def cycle_assembly(value):
    if type(value)is not dict or set(value)!={'carrier','coefficient','basis','coordinates'}:raise ValueError('exact named cycle assembly fields')
    if (value['carrier'],value['coefficient'],value['basis'])!=('Fermat-octic-T0-e-Hodge4','Q','A,B,C,D'):
        raise ValueError('actual T0 rational cycle basis, not arbitrary fibre/Betti input')
    xs=value['coordinates']
    if type(xs)is not list or len(xs)!=4 or any(type(x)not in(int,str) for x in xs):raise ValueError('four literal rational coefficients')
    a=[rational(x) for x in xs]
    if any(abs(x.numerator)>1000 or x.denominator>1000 for x in a):raise ValueError('rational bounds1000')
    return {'schema':'Theory293SpecialFibreAssembly-v1','input':value,
      'cycle_coefficients':dict(zip(['A','B','C','D'],map(str,a))),
      'self_intersection':str(32*sum(x*x for x in a)),
      'complementary_to_old_plane':a[0]==a[1]==0,
      'first_Hodge_response_vanishes':a[2]==a[3]==0,
      'unprovided_target_membership_certified':False,'integral_saturation_certified':False,
      'automatic_promotions':0}

def comparison_four(value):
    from theory293_coherence import service
    return service(value)

RULES=(Rule('native-fold-lift-exact',('NativeFoldLiftInput',),'NativeFoldLiftCertificate',wrap(lift),'T293-fold-v1'),
 Rule('gamma-spectral-heat-exact',('GammaSpectralHeatInput',),'GammaSpectralHeatCertificate',wrap(gamma_power),'T293-heat-v1'),
 Rule('special-fibre-cycle-assembly-exact',('SpecialFibreCycleInput',),'SpecialFibreCycleCertificate',wrap(cycle_assembly),'T293-cycles-v1'),
 Rule('cochain-comparison-four-exact',('CochainComparisonFourInput',),'CochainComparisonFourCertificate',wrap(comparison_four),'T293-comparison-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in ('apoly/theory293_native.py','apoly/theory293_circulation.py',
      'apoly/theory293_mellin.py','apoly/theory293_coherence.py','theory293-hodge.md')}}
def engine(given):
    p=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=p.registry.raw_types|{r.inputs[0] for r in RULES}),
      extra_rules=tuple(r for n,r in p._rules.items() if n not in pr)+RULES,
      extra_interfaces=tuple(r for n,r in p._interfaces.items() if n not in pi)+INTERFACES,pins=pins())

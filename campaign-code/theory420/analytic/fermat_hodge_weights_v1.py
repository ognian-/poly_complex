"""Exact equalweights for the actual degree16Fermat elliptic pullback."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(220)
def H(a):
 x=R(QQ(a)/8)
 return R.pi()*x.gamma()**2*(1-2*x).gamma()/((1-x).gamma()**2*(2*x).gamma())
h1,h3=H(1),H(3);assert(h1/h3-2).contains_zero()
s=R(2).sqrt();c1=s*h1;c3=2*s*h3;assert(c1/c3-1).contains_zero()
# Duplication: the quotient of Γ1/8Γ5/8 andΓ3/8Γ7/8.
lhs=R(QQ(1)/8).gamma()*R(QQ(5)/8).gamma()/(R(QQ(3)/8).gamma()*R(QQ(7)/8).gamma());rhs=s*R(QQ(1)/4).gamma()/R(QQ(3)/4).gamma();assert(lhs-rhs).contains_zero()
out=dict(schema='Theory420FermatHodgeWeights-v1',status='PASS-WRITTEN-EXACT-AND-INTERVAL',receiver='ActualFermatcurve C:z^8=x^8+1 and actualdegree16ellipticmap with f*omega=d dx/z²-d³x²dx/z⁶,d⁴-2d²+2=0',norm_convention='||omega||²=(i/2)integral omega wedge conjugate(omega)',source_mechanism='2609.22952v1 lines298-350 Gamma/Fubini implemented on changedcomplexplane normintegral; duplication and actualFermat pullback are receiver-local',norm_formula='H(a)=pi Gamma(a/8)^2 Gamma(1-a/4)/(Gamma(1-a/8)^2 Gamma(a/4)), a=1,3',complex_beta_proof='For 0<alpha,beta andalpha+beta<1, SchwingerGamma integrals andTonelli give integral_C |w|^(2alpha-2)|1-w|^(2beta-2)dA=pi Gamma(alpha)Gamma(beta)Gamma(1-alpha-beta)/(Gamma(1-alpha)Gamma(1-beta)Gamma(alpha+beta)). SetA=1-alpha,B=1-beta, integrateGaussian inw then t+u=v,t/v=s; thevGamma andsBeta factors give thedisplayedformula.',actual_cover_proof='w=x8 has64sheets awayfrombranchpoints and v_a=(1/8)w^(a/8-1)(1+w)^(-a/4)dw. The64sheetfactor cancels1/64fromthederivative. Setalpha=a/8,beta=1-a/4.',exact_Gamma_identity='H1/H3=[Gamma(1/8)Gamma(5/8)/(Gamma(3/8)Gamma(7/8))]^2[Gamma(3/4)/Gamma(1/4)]²=2 byduplication at1/8and3/8.',actual_equal_weight='|d|²=sqrt2,|d³|²=2sqrt2. Therefore||d v1||²=||d³v3||². Crosspairing0 becausex->zeta8*x isholomorphicunitary andactsbydistinctcharacterszeta8,zeta8³.',degree_normalized_weights='Eachcomponent hasnorm²=8||omega_E||²; thetotalpullbacknorm²=16||omega_E||² bytheactualdegree16map. Complexorientations retained.',interval_checks=dict(H1=str(h1),H3=str(h3),ratio=str(h1/h3),weighted_ratio=str(c1/c3),duplication_residual=str(lhs-rhs)),hostile='CMGaloisconjugacy byitself doesnotpreserveaHodgemetric. Exactweights followfromthisactualGamma-integral identity anddegree16map. No ordered2x2markedphase followsfromequalnorms.',remaining='Actualorderedcycle-pair phases/intersections andfull24BettiPhamnormalization, rational2x2coordinates, integraldenominatorsandbadfibers; no neworiginalWork2/K3marking.',automatic_promotions=0,native_composable=False)
(D/'fermat-hodge-weights-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exactFermatHodge ratio2;actualdegree16components eachweight8')

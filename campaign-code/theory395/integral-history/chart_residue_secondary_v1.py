from pathlib import Path
from itertools import combinations
import sympy as S,json
D=Path(__file__).parent;z,u,h=S.symbols('z u h');Fz=S.Rational(15,16)*(z-S.Rational(2,3)*z**3+z**5/5+S.Rational(8,15));Fu=S.Rational(3,4)*(u-u**3/3+S.Rational(2,3));eps=S.symbols('eps');az=S.expand(Fz.subs(z,-1+eps));au=S.expand(Fu.subs(u,-1+eps));assert az.coeff(eps,3)==S.Rational(5,4)and au.coeff(eps,2)==S.Rational(3,4)
# Minimal actual invariant Heisenberg algebra dx=dy=0,dz=xy; integral structure constants.
basis={k:list(combinations(range(3),k))for k in range(4)}
def wedge(a,b):
 if set(a)&set(b):return 0,()
 sg=(-1)**sum(i>j for i in a for j in b);return sg,tuple(sorted(a+b))
def d(a):
 out={}
 for pos,x in enumerate(a):
  if x!=2:continue
  sg,b=wedge(a[:pos],(0,1));sg2,c=wedge(b,a[pos+1:]);coeff=(-1)**pos*sg*sg2
  if coeff:out[c]=out.get(c,0)+coeff
 return{c:v for c,v in out.items()if v}
assert d((2,))=={(0,1):1}and d((0,2))=={}and d((1,2))=={}and d((0,1,2))=={}
sg,vol=wedge((0,2),(1,));assert sg==-1 and vol==(0,1,2)
out=dict(schema='Theory395ChartResidueSecondary-v1',tests=[7,39],actual_density_CDF_boundary={'z_minus_endpoint':str(az),'u_minus_endpoint':str(au),'inverse_z_leading':'(4x/5)^(1/3)','inverse_u_leading':'(4y/3)^(1/2)'},global_extension_obstruction='CDFs are smoothstrictly increasing on the open interval, but their inverses have derivative blowups x^-2/3 and y^-1/2 at the boundary. Therefore the actual densitychart cannot be used as a C1 diffeomorphism ofclosed recorderboxes or a smooth global overlap crossing thosefaces. This is an exact boundaryregularity failure, independentof a finitepointwise95column ranktest.',original_mark_guard='No actual95 geometricfunctions were supplied. Their originalshared-argument equations remain separate. The open cube iscontractible, so globalclosed3forms onit cannot carry nonzero periods onclosed3cycles withoutboundary/relative/gluingdata.',secondary_receiver={'carrier':'Actual Heisenberg nilmanifold invariantDGA overQ; x=dx,y=dy,z=-theta,dz=xy','H1_dimension':2,'H2_basis':['xz','yz'],'H3_basis':['xyz'],'ordinary_triple_H1_cups':'all0','Massey_x_x_y':'[xz], with indeterminacy0 because xH1+H1y consists of exactxy','Massey_then_cup_y':'-[xyz] nonzero, normalized integralvolume up toretainedorientation'},exact_checks={'d_z':d((2,)),'d_xz_zero':not d((0,2)),'d_yz_zero':not d((1,2)),'d_xyz_zero':not d((0,1,2))},cross_line_discovery='Rank2 H1 alone forbids a decomposable3foldcup detector but doesnotforbid a secondary-operation detector. This provides a concrete alternative source25/nonabelian mechanism for the residue/poly/foldcompiler backlog. The previous targetYt only hasdecomposableH3 and doesnot acquirethisMassey class.',hostile='Identifying this nonformalnilmanifoldDGA with a compactKahler model would violateformality; identifyingitwith theoriginalT4three-skeleton would violate theactual pi1/H3 mapobstruction. Need matching originalaffine/relativeMHSproducer.',next='Probe the actual original affine/logarithmic complex for a defined nontrivial Massey or relative secondary class with its marking/weights; if absent, pursue another nondecomposableproducer. Supply genuine95globalfunctions and boundaryoverlaps.',automatic_promotions=0)
# JSON keyscannotbetuples
out['exact_checks']['d_z']={'x^y':1}
(D/'chart-residue-secondary-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('boundary cubic/quadratic degeneration; actual rank2H1 Massey detector')

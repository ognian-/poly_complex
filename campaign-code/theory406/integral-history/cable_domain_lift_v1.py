from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);B=M[:,:81];ells=vector(QQ,[(1+QQ(j%3)/5)**-2 for j in range(324)]);z=json.load(open(D/'work2-next-branch-v1.json'));P=PolynomialRing(QQ,'t');mid=sum(map(QQ,z['global_interval']))/2;x=vector(QQ,[P(a)(mid)for a in z['full324']]);ends=[(list(B.row(j)).index(-1),list(B.row(j)).index(1))for j in range(324)];K=matrix.zero(QQ,81)
for ell,(a,b)in zip(ells,ends):K[a,a]+=ell/3;K[b,b]+=ell/3;K[a,b]+=ell/6;K[b,a]+=ell/6
v=(identity_matrix(QQ,81)+K).solve_right(B.T*x);assert v!=0;flux=vector(QQ,81);co=[];energy=0
for j,(a,b)in enumerate(ends):
 ell=ells[j];c=x[j]+ell*(2*v[a]+v[b])/6;l=-v[a];q=(v[a]-v[b])/(2*ell)
 assert c+l*ell/2+q*ell**2/3==x[j]
 assert -l==v[a] and -(l+2*q*ell)==v[b]
 flux[a]-=c;flux[b]+=c+l*ell+q*ell**2
 co.append([str(c),str(l),str(q)])
 # Mean-zero correction energy integral of (f-x)^2.
 cc=c-x[j];energy+=cc**2*ell+cc*l*ell**2+(l*l+2*cc*q)*ell**3/3+l*q*ell**4/2+q*q*ell**5/5
assert flux==v and energy>0
out={'schema':'Theory406OriginalMarkedCableOperatorDomainLift-v1','parameter':str(mid),'original_constant_current':list(map(str,x)),'actual_edge_lengths':list(map(str,ells)),'vertex_dstar_value':list(map(str,v)),'edge_polynomial_coefficients_c_l_q':co,'all324_edge_means_unchanged':True,'all85_original_marked_values':list(map(str,M.T*x)),'exact_interior_energy_increment':str(energy),'domain':'Each f_j is quadraticH2, -fprime endpoint values equal its actual signed fluxv. Thusdstarf is inDomd andf is inDom(ddstar) for the actual unit vertex-mass domain.','constructor':'K has local ell/6[[2,1],[1,2]] on each edge. Letv=(I+K)^-1 B^t x andf_j(s)=x_j+ell_j(2v_a+v_b)/6-v_as+(v_a-v_b)s²/(2ell_j). This defines an injective rational324-dimensional lift preserving everyedge mean andall85marks.','proof':'I+K ispositive definite bysum-of-squares ofthe positiveedge mass matrices; vertexflux equals B^tx-Kv=v. Edge means exactlyx; endpoint derivatives exactly-v.','hostile':'The oldconstantlift haszeroedge derivative andnonzeroflux andfails Dom(ddstar). The newimage isnot semigroup invariant: ddstarf isconstant, and generally thoseconstants are not inDom(ddstar).','remaining':'No originalphysicalsource domain/state/clock map, integralcoefficientpositiveflow orfullgradedcup identification. This is a declared actualcable domain repair withretainedmarks, not a finite-to-cable clockintertwiner.','automatic_promotions':0}
(D/'cable-domain-lift-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact324quadratic operator-domain lift,85marks preserved, positiveextraenergy')

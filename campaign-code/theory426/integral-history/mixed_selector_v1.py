"""Actual native mixed compact-profile integer choices via quotient cover descent."""
from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json,sys,os
D=Path(__file__).resolve().parent;R=D.parents[2];os.chdir(R);sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
V=VectorSpace(GF(3),4);axes=list(C.AXIS_SETS[3]);cycles=[C.boundary(4,{a:1},C.COMPLETED)for a in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in axes]
def ext3(B):return matrix(ZZ,[[B.matrix_from_rows_and_columns(I,J).det()for J in axes]for I in axes])
def lattice(H):
 annih=H.basis_matrix().right_kernel().basis_matrix() if H.dimension() else identity_matrix(GF(3),4)
 gens=matrix(ZZ,[[3*int(i==j)for j in range(4)]for i in range(4)]+[[int(x)for x in row]for row in annih]);return gens.row_module().basis_matrix()
def trans(k,c,g):
 out={}
 for a,n in c.items():
  v,I=C.decode_cell(k,a);w=tuple((v[i]+int(g[i]))%3 for i in range(4));out[C.cell_address(w,I)]=int(n)
 return out
def periods(c):return [sum(int(n)*int(c.get(a,0))for a,n in z.items())for z in cycles]
def build(m):
 m=vector(ZZ,m);g=gcd([27]+list(m));r=1+ZZ(g).valuation(3);r=min(4,r)
 chosen=None
 for H in V.subspaces(r):
  L=lattice(H);E=ext3(L.T)
  x=E.solve_right(m)
  if all(z in ZZ for z in x):chosen=(H,L,E,x);break
 assert chosen is not None;H,L,E,x=chosen;hh=[tuple(map(int,h))for h in H];representatives={}
 for i,v in enumerate(C.VERTICES):representatives[v]=min(tuple((v[j]+h[j])%3 for j in range(4))for h in hh)
 orbs=[]
 for I in axes:
  for rep in sorted(set(representatives.values())):orbs.append({C.cell_address(v,I):1 for v in C.VERTICES if representatives[v]==rep})
 A=matrix(ZZ,[periods(o)for o in orbs]).T;DD,U,W=A.smith_form();b=vector(ZZ,[0]*81+list(m));ub=U*b;y=vector(ZZ,A.ncols());rank=A.rank()
 for i in range(rank):assert ub[i]%DD[i,i]==0;y[i]=ub[i]//DD[i,i]
 assert all(v==0 for v in ub[rank:]);coef=W*y;J={}
 for a,o in zip(coef,orbs):
  for k in o:
   if a:J[k]=int(a)
 assert periods(J)==list(b)
 orbit={tuple(sorted(trans(3,J,h).items()))for h in C.VERTICES};assert len(orbit)==27//int(g)
 mean={a:QQ(sum(dict(z).get(a,0)for z in orbit))/len(orbit)for a in range(324)}
 assert all(mean[a]==QQ(m[axes.index(C.decode_cell(3,a)[1])])/27 for a in range(324))
 assert all(periods(dict(z))==list(b)for z in orbit)
 return {'profile':list(map(int,m)),'stabilizer_dimension':r,'stabilizer_basis':[list(map(int,h))for h in H.basis()],'actual_orbit_size':len(orbit),'minimum_Shannon_entropy':f'log({len(orbit)})','atom':[[a,n]for a,n in sorted(J.items())],'actual85_periods':list(map(int,b)),'mean_equals_invariant_profile':True,'integral_cover_cohomology_basis':[list(map(int,row))for row in E],'choice_register':'Finite commutative von Neumann algebra ell-infinity(actual orbit), uniform faithful normal state; group averaging is a normal conditional expectation. Distinct from originalPF/Work2physicalstate.'}
rows=[build(m)for m in [(1,1,0,0),(1,2,-1,3),(3,3,0,0),(9,18,0,0),(27,0,27,0),(0,0,0,0),(-6,3,9,0)]]
# Wrong diagonal subgroup is rejected even though pointwise integrality and orbit size match.
m=vector(ZZ,[1,1,0,0]);H=V.subspace([V([0,0,0,1])]);E=ext3(lattice(H).T);wrong=E.solve_right(m);assert any(x not in ZZ for x in wrong)
out=dict(schema='Theory426AllCompactProfileChoiceEntropy-v1',status='PASS',receiver='Original324 integral native3-cochains with all81 puncture periods zero and arbitrary four integral compact periods',general_law='For m in Z4, g=gcd(27,m0,m1,m2,m3), minimum G81-invariant integer-choice Shannon entropy is log(27/g). Equality is uniform on one minimum-size orbit. This extends the completed single compact ray only.',general_proof='An H-invariant cocycle descends to T4/H. If dim_F3(H)=r, the character lattice of this quotient has r Smith factors3 and4-r factors1. Its third exterior image has every coordinate divisible by3^(max(0,r-1)). Hence r<=1+v3(gcd(m)), capped4. Conversely an integral unimodular change of the four compact coordinates takes m to its gcd ray; transporting the ray-attaining subgroup and cocycle attains this bound. Equivalently enumerate212 subspaces and solve the explicit integral quotient cellular equations as the implementation does. The entropy decomposition over finite G81-orbits gives H(mu)>=log(27/g), with equality exactly for one minimum orbit.',changed_profiles=rows,hostile_wrong_stabilizer={'requested_profile':[1,1,0,0],'subgroup_basis':[[0,0,0,1]],'quotient_cohomology_coefficients':list(map(str,wrong)),'integral_descent_rejected':True},guard='Zero puncture is essential. Nonzero Work2 puncture profiles, all84 minimax, arbitrary Gibbs/VN entropy, physicalclock and C49 originalmarkedmaps remain separate. A normal state on this actual finite choice algebra does not identify the original diffuse receiver.',automatic_promotions=0)
(D/'mixed-selector-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',[(r['profile'],r['actual_orbit_size'])for r in rows])

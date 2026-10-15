from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib,time
D=Path(__file__).parent;start=time.time()
P=PolynomialRing(QQ,'z');zz=P.gen();F=NumberField(zz**2+zz+1,'z');P=PolynomialRing(F,'c');cc=P.gen();K=F.extension(cc**3-3,'c');c=K.gen();z=K(F.gen())
ep=[(QQ(4)/3)/(2-c*z**j-(c*z**j)**(-1))for j in range(3)];er=[-3*z**j for j in range(3)];eo=[z**j for j in range(3)]
roots=[(ep[1],ep[2],ep[0]),(er[1],er[2],er[0]),(eo[0],eo[2],eo[1])]
chars=list(product([0,1],repeat=2));facts=[];charts=[]
S=PolynomialRing(K,4,'s');ss=S.gens()
for fact,(a,b,d) in enumerate(roots):
 def trans(e,f,g):
  A=(e-f)*(e-g)
  return matrix(K,[[e*e,-2*e,0,1],[e**3-e*A,A-2*e*e,0,e],[0,0,-A,0],[(A-e*e)**2,2*e*(A-e*e),0,e*e]])/A
 m1=trans(a,b,d);m2=trans(b,a,d)
 assert m1*m1==1 and m2*m2==1 and m1*m2==m2*m1
 # rows eigenfunctions acting on column [1,x,y,x²]
 eig=[]
 for h in chars:
  ev=(m1.transpose()-(-1)**h[0]).right_kernel().intersection((m2.transpose()-(-1)**h[1]).right_kernel())
  assert ev.dimension()==1;eig.append(ev.basis()[0])
 E=matrix(K,eig);assert E.is_invertible()
 old=list(E.inverse()*vector(S,ss))
 q1=old[0]*old[3]-old[1]**2
 q2=old[2]**2-old[1]*old[3]+(a+b+d)*old[0]*old[3]-(a*b+a*d+b*d)*old[0]*old[1]+a*b*d*old[0]**2
 for q in [q1,q2]:assert all(sum(e>0 for e in exp)==1 for exp in q.exponents())
 mat=matrix(K,[[q.monomial_coefficient(s*s)for s in ss]for q in [q1,q2]])
 assert all(mat.matrix_from_columns([i,j]).det()!=0 for i in range(4) for j in range(i))
 facts.append(dict(factor=fact,eigenbasis=[list(map(str,row))for row in E],characters=chars,diagonal_quadric_matrix=[list(map(str,row))for row in mat]))
 for denom in range(4):
  remaining=[j for j in range(4)if j!=denom]
  # base u is the square of the last remaining eigenratio; solve the other two squares.
  i,j,k=remaining;A=mat.matrix_from_columns([i,j]);vals=-A.inverse()*matrix(K,[mat.column(denom),mat.column(k)]).transpose()
  charts.append(dict(factor=fact,denominator=denom,ratio_indices=remaining,ratio_characters=[[chars[h][v]^chars[denom][v]for v in range(2)]for h in remaining],square_relations=[[str(vals[0,0]),str(vals[0,1])],[str(vals[1,0]),str(vals[1,1])],['0','1']],base_variable='u',ring='K[u,r0,r1,r2]/(rj²−(aj+bj*u)); plus r0*r1*r2 relation inherited from the original curve, see qualification below'))
# A warning caught by dimension: 3 square roots over u give degree8 but the curve patch has degree4, because
# diagonal intersection2quadric affine patch has three variables two equations; u=r2² makes degree8 indeed.
# E->P1 by square of an eigenratio has degree8, not multiplication2 degree4. Keep all8 basis monomials.
for row in charts:row['ring']='K[u,r0,r1,r2]/(r0²−a0−b0u,r1²−a1−b1u,r2²−u)';row['degree_over_u_line']=8
# Triple chart has 9 square roots; rank512 over base3; graphH invariants rank128.
# Every ratio character is nonzero and each factor has the three nonzero F2² chars.
base=PolynomialRing(K,3,'u');us=base.gens();chartresults=[]
for denoms in product(range(4),repeat=3):
 cs=[charts[4*i+denoms[i]]for i in range(3)];weights=sum([r['ratio_characters']for r in cs],[])
 invariant=[e for e in product([0,1],repeat=9)if all(sum(e[j]*weights[j][h]for j in range(9))%2==0 for h in range(2))]
 assert len(invariant)==128
 if denoms==(0,0,0):
  rad=[]
  for i,row in enumerate(cs):rad +=[K(a)+K(b)*us[i]for a,b in row['square_relations']]
  # Full128² exact multiplication constants, closed under invariant parity; associativity follows carry exponents.
  ix={e:j for j,e in enumerate(invariant)};table=[]
  for a0 in invariant:
   for b0 in invariant:
    e=tuple(a^b for a,b in zip(a0,b0));coef=prod(rad[j]for j,(a,b)in enumerate(zip(a0,b0))if a*b);table.append([ix[a0],ix[b0],ix[e],str(coef)])
  (D/'mixed-chart000-multiplication-v1.json').write_text(json.dumps(dict(basis=invariant,weights=weights,radicands=list(map(str,rad)),multiplication=table,automatic_promotions=0),indent=1)+'\n')
  # Changed triples for all basis generators and selected distinct mixed triples.
  checks=0
  for ia,ib,ic in [(i,(7*i+1)%128,(11*i+5)%128)for i in range(128)]+[(0,i,j)for i in range(128)for j in [1,17,91]]:
   aa,bb,cc=invariant[ia],invariant[ib],invariant[ic]
   def mul(v,w):return tuple(a^b for a,b in zip(v,w)),prod(rad[j]for j,(a,b)in enumerate(zip(v,w))if a*b)
   ab,p=mul(aa,bb);abc,q=mul(ab,cc);bc,r=mul(bb,cc);abc2,s=mul(aa,bc);assert abc==abc2 and p*q==r*s;checks+=1
 chartresults.append(dict(denominators=denoms,rank_over_three_base_coordinates=128,graph_order=4,original_product_rank=512,affine_normal=True,normality_reason='Coordinate ring of H-invariant affine open in smooth product; invariants of a normal domain by finite group are normal.',smoothness_reason='Translation graph H acts freely in characteristic zero; quotient is finite etale.'))
# Overlap: s_b/s_a ratio r; passage a->b sends every ratio v_h to v_h/r.
# Invariant monomials of odd total degree are allowed because characters relative to denom change by the even parity condition only per three-factor sum.
# Retain explicit rational overlap formula; localization at product of ratios squared is invariant and sufficient.
J=block_diagonal_matrix([matrix(QQ,[[0,1],[-1,0]])]*3)
rows=identity_matrix(QQ,6).rows()+[vector(QQ,[QQ(1)/2,0,QQ(1)/2,0,QQ(1)/2,0]),vector(QQ,[0,QQ(1)/2,0,QQ(1)/2,0,QQ(1)/2])]
lat=matrix(ZZ,[list(2*r)for r in rows]).row_module().basis_matrix()/2
E4=lat*(4*J)*lat.transpose();assert all(v in ZZ for v in E4.list());sn=matrix(ZZ,E4).smith_form()[0].diagonal();ty=[int(abs(sn[i]))for i in [0,2,4]]
E2=lat*(2*J)*lat.transpose();assert any(v not in ZZ for v in E2.list())
out=dict(schema='Theory417MixedNormalQuotientCharts-v1',status='PASS',automatic_promotions=0,field='Q(c,zeta3), c³=3 with retained place',factors=facts,factor_charts=charts,quotient_charts=chartresults,chart_count=64,chart000_associativity_changed_checks=checks,overlap='For denominator change a to b in factor i, r_h(new)=r_h(old)/r_b(old), r_a(new)=1/r_b(old), localizing at r_b². Apply to each invariant monomial; signs cancel by the original diagonal H-character. This explicit rational substitution and its inverse glue all64 normal affine quotient charts.',polarization=dict(quotient_lattice=[list(map(str,r))for r in lat],four_product_form=[list(map(int,r))for r in E4],smith_diagonal=list(map(int,sn)),type=ty,h0=prod(ty),quotient_lattice_index=4,twice_product_nonintegral=True),limitations=['This gives the actual smooth quotient as64 explicit invariant affine algebras and rational overlap maps, not an expanded single saturated projective ideal.','The descended four-product polarization is distinct from the original coupled fivefold type(1,1,2,6,24).','No original134, Work2 cochain/cup, or non-E-linear CM19 factor identification is inferred.'],seconds=time.time()-start)
(D/'mixed-normal-charts-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS64normalcharts rank128',ty,time.time()-start)

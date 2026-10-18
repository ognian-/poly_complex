"""Explicit A2 correction for the globalGysin-to-originalcubical chain comparison."""
from sage.all import *
from pathlib import Path
from itertools import combinations
import json,sys
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
src=(D/'gysin_model_v2.py').read_text();ns={'__file__':str(D/'gysin_model_v2.py')};exec(src[:src.index('checks=0')],ns)
basis,deg,mul,diff=[ns[k]for k in['basis','deg','mul','diff']];bb={k:[a for a in basis if deg(a)==k]for k in range(5)};indices={k:{a:i for i,a in enumerate(bb[k])}for k in bb};counts=C.CELL_COUNTS[:4]
log=json.load(open(R/'campaign-code/theory431/integral-history/log-blowup-output-v2.json'));Beta=matrix(QQ,[[C.top_dual(0)['boundary',i].get(j,0)for j in range(324)]for i in range(1,81)])
def z(k):return zero_vector(QQ,counts[k]if 0<=k<4 else 0)
def zs(k):return zero_vector(QQ,len(bb[k])if 0<=k<5 else 0)
def base(k,a):
 v=zs(k);v[indices[k][a]]=1;return v
F={}
for k in range(5):
 cols=[]
 for q,m in bb[k]:
  v=z(k)
  if q=='t'and k<4:
   axes=tuple(j for j in range(4)if m&(1<<j))
   for j in range(counts[k]):
    if tuple(C.decode_cell(k,j)[1])==axes and all(C.decode_cell(k,j)[0][a]==2 for a in axes):v[j]=QQ(-1 if m&1 else 1)
  if q=='v'and m>0:v=-Beta.row(m-1)
  cols.append(v)
 F[k]=matrix(QQ,cols).T

def ff(k,a):return F[k]*a if k in F else z(k)
def ds(k,a):
 out=zs(k+1)
 if k not in bb:return out
 for i,x in enumerate(a):
  if x:
   da=diff(bb[k][i])
   if da:out[indices[k+1][da[1]]]+=x*da[0]
 return out

def hs(k,a):
 out=zs(k-1)
 if k not in bb:return out
 for i,x in enumerate(a):
  q,j=bb[k][i]
  if q=='e':out[indices[1]['u',j]]+=x
  if(q,j)==('t',15):out[indices[3]['v',0]]+=x
 return out

def ps(k,a):return a-ds(k-1,hs(k,a))-hs(k+1,ds(k,a))
def ms(p,a,q,b):
 out=zs(p+q)
 if p not in bb or q not in bb or p+q>4:return out
 for i,x in enumerate(a):
  if not x:continue
  for j,y in enumerate(b):
   if y:
    c=mul(bb[p][i],bb[q][j])
    if c:out[indices[p+q][c[1]]]+=x*y*c[0]
 return out
bounds={k:matrix(QQ,counts[k-1],counts[k],{(i,j):v for j,col in enumerate(C.boundary_columns(k))for i,v in col.items()},sparse=True)for k in[1,2,3]}
H={k:matrix(QQ,counts[k],counts[k-1],{(j,i):v for i in range(counts[k-1])for j,v in C.contraction(k-1,{i:1}).items()},sparse=True).T for k in[1,2,3]}
def dt(k,a):return bounds[k+1].T*a if 0<=k<3 else z(k+1)
def ht(k,a):return H[k]*a if k in H else z(k-1)
def pt(k,a):return a-dt(k-1,ht(k,a))-ht(k+1,dt(k,a))
def cup(p,a,q,b):
 if p<0 or q<0 or p+q>3:return z(p+q)
 out=z(p+q)
 for ad in range(len(out)):
  v,axes=C.decode_cell(p+q,ad)
  for aa in combinations(axes,p):
   bb0=tuple(x for x in axes if x not in aa);vv=tuple((v[i]+int(i in aa))%3 for i in range(4));sg=(-1)**sum(y<x for x in aa for y in bb0)
   out[ad]+=sg*a[C.cell_address(v,aa)]*b[C.cell_address(vv,bb0)]
 return out

def defect(p,a,q,b):return cup(p,ff(p,a),q,ff(q,b))-ff(p+q,ms(p,a,q,b))
def K(p,a,q,b):
 dd=defect(p,a,q,b);extra=defect(p-1,hs(p,a),q,b)+(-1)**p*defect(p,ps(p,a),q-1,hs(q,b))
 return ht(p+q,dd)+pt(p+q-1,extra)
checks=[]
for seed in[37,41]:
 for p,q in[(0,1),(1,1),(1,2),(2,1),(2,2),(0,3),(1,3),(3,1)]:
  a=vector(QQ,[QQ((seed*i+3)%11-5) for i in range(len(bb[p]))]);b=vector(QQ,[QQ((seed*(i+1)+2)%13-6) for i in range(len(bb[q]))]);d=defect(p,a,q,b);kk=K(p,a,q,b);rhs=dt(p+q-1,kk)+K(p+1,ds(p,a),q,b)+(-1)**p*K(p,a,q+1,ds(q,b));assert d==rhs and kk.denominator()==1,(seed,p,q)
  checks.append(dict(seed=seed,degrees=[p,q],defect_nonzero=bool(d),correction_nonzero=bool(kk),A2_identity=True))
# Concrete previouslynonmultiplicativeexceptionalpair; nonzerohighercorrection isessential.
u=base(1,('u',1));e=base(2,('e',1));v=base(3,('v',1));d=defect(1,u,2,e);rhs=dt(2,K(1,u,2,e))+K(2,e,2,e);assert d==rhs and d and K(2,e,2,e)
# The integralmap has a literal unimodular originalH3periodmatrix and reducesmod81.
labels=C.top_labels(0);cycles=C.top_basis(0);h3=[('t',m)for m in range(16)if int(m).bit_count()==3]+[('v',j)for j in range(1,81)]
PP=matrix(QQ,[[sum(ff(3,base(3,a))[j]*v for j,v in cycles[l].items())for l in labels]for a in h3]);assert PP.det()in[-1,1] and PP.denominator()==1
PQ=matrix(QQ,json.load(open(D/'gysin-model-output-v2.json'))['original_cochain_comparison']['actual_marked_H3_period_matrix']);difference=PQ-PP;assert difference.denominator()==3 and difference!=0
mod81=matrix(Integers(81),PP);assert mod81.det().is_unit()
den=PP.denominator()
out=dict(schema='Theory432IntegralGysinOriginalA2-v1',status='PASS',checks=checks,explicitformula='D=mu(F tensorF)-Fmu; K=h_target D + Pi_target D(h_source tensorid + Pi_source tensorh_source),withKoszulsignonsecondterm.',universalproof='dHtensor+Htensor d=id-Pi_source tensorPi_source. D isachainmap. Itsprojectiontocoho vanishesonclosedrepresentatives becauseF induces theactualcompactexterior/residuecohomologyringmap. Therefore HomdifferentialofK equalsD bytelescoping. The sourcecontraction is h(e_i)=u_i,h(omega)=v0; targeth isliteraloriginalcubicaldualcontraction.',exceptional_hostile=dict(nonzero_defect='D(u1,e1)=-Beta1',nonzero_K_e1_e1=True,omit_K_fails=True),integral_actual_marked_chain_comparison=dict(H3_period_matrix=[[str(x)for x in row]for row in PP],determinant=str(PP.det()),all_degrees_integral=True,A2_coefficients_integral=True,mod81_determinant_unit=True,difference_from_Hodge_marked_map_denominator=3,difference_from_Hodge_marked_map_rank=int(difference.rank()),same_Hodge_section=False,Steenrod_or_global_Postnikov_map=False),source='Morgan1978 globalGysin model; BandieraSchaetz1607.03654 bar/homotopylanguage; receiverlocal explicitHomcontractionproof',remaining='This newintegralchain/A2comparison replaces the rationalHodgesection byanexplicit integralmark and isnotchainhomotopic to it: theH3difference hasdenominator3andnonzerorank. GlobalfilteredlogCech, allhighercoherence,cup-i andactualP3/k4remain. IntegralGysinformula isnot automaticallyanintegralgeometricE-infinity model.',automatic_promotions=0)
(D/'gysin-integral-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS integralGysinoriginalA2',len(checks),'mod81unitdet',flush=True)

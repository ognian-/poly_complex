"""Exact cofactor DAG recipes with interval nonzero-minor certificates.

Rows are exact rational operations in the pinned curve coefficients, evaluated
at their retained algebraic places. No expanded compositum is constructed.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,time,sys
import numpy as np
from scipy.linalg import qr
D=Path(__file__).resolve().parent;ROOT=D.parents[3];t0=time.time()
PREC=int(sys.argv[1]) if len(sys.argv)>1 else 1536
CIF0=ComplexIntervalField(PREC);RF=RealIntervalField(PREC)
catpath='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json';selpath='campaign-code/theory417/root/marking/complete-relation-selection-v1.json'
cat=json.loads((ROOT/catpath).read_text())['generators'];sel=json.loads((ROOT/selpath).read_text())['selected']
Q=PolynomialRing(QQ,'w');w=Q.gen();X=PolynomialRing(QQ,'x');xx=X.gen()
S=PolynomialRing(CIF0,['t','u','z','V'],order='lex');t,u,z,V=S.gens()
za=QQbar.zeta(12);ii=CIF0(za**3);zeta3=CIF0(za**4);r3=CIF0(AA(3)**(QQ(1)/3))
boxes={(0,0):(-62,-61,None,None),(0,1):('-.864','-.862',None,None),(0,2):('-.461','-.459','-.142','-.141'),(0,3):('-.461','-.459','.141','.142'),(1,0):('-2.236','-2.235','-.171','-.169'),(1,1):('-2.236','-2.235','.169','.171'),(1,2):('-.607','-.605','-.607','-.605'),(1,4):('-.225','-.224','-.225','-.224')}
params={}; absolute={};place_records=[]
def grow(model,index):
 key=(model,index)
 if key in params:return params[key]
 cf=next(c['coefficient_field']for j,c in enumerate(cat[:96])if (0 if j<48 else 1)==model and c['coefficient_field']['g_root_index']==index)
 p=Q(cf['g_polynomial']);lo,hi,ilo,ihi=boxes[key]
 a=QQbar(AA.polynomial_root(p,RIF(lo,hi))) if ilo is None else QQbar.polynomial_root(p,CIF(RIF(lo,hi),RIF(ilo,ihi)))
 c=-sage_eval(cf['c_equation'],locals={'g':a,'c':QQbar(0)}) if model==0 else (a*a)**(QQ(1)/3)
 params[key]=(a,c);place_records.append(dict(model=model,root_index=index,g_interval=str(CIF0(a)),c_interval=str(CIF0(c))))
 return a,c

def kval(cf,model,index):
 key=(model,index)
 if key in absolute:return absolute[key]
 ga,_=grow(model,index); K0=CyclotomicField(12,'z12');zz=K0.gen();T=PolynomialRing(K0,'G');G=T.gen()
 gp=Q(cat[0 if model==0 else 48]['coefficient_field']['g_polynomial'])
 if model==0:
  emb=K0.hom([za],QQbar);fac=[f for f,e in T(gp).factor()if sum(emb(a)*ga**j for j,a in enumerate(f.list()))==0];assert len(fac)==1
  L=K0.extension(fac[0],'gg')
 else:
  base=json.loads((ROOT/'campaign-code/theory409/root/marking/second-field-output-v1.json').read_text())
  f=sage_eval(base['g_factor'],locals={'G':G,'z12':zz});L=K0.extension(f,'G')
 K=L.absolute_field('k');toL,_=K.structure()
 expected=cf.get('absolute_polynomial',cf.get('base_polynomial'));assert X(K.polynomial())==X(expected)
 def cb0(a):return sum((CIF0(c)*CIF0(za)**j for j,c in enumerate(a.list())),CIF0(0))
 beta=sum((cb0(c)*CIF0(ga)**j for j,c in enumerate(toL(K.gen()).list())),CIF0(0))
 absolute[key]=beta;place_records.append(dict(model=model,root_index=index,k_interval=str(beta),k_expression_in_g_z12=str(toL(K.gen())),absolute_polynomial=expected))
 return beta

def curve(index):
 if 174<=index<180:
  lead,lc,tail,B=curve(index-78)
  return lead,lc,tail,{e:-a for e,a in B.items()}
 c=cat[index];cf=c['coefficient_field'];env=dict(t=t,u=u,z=z,V=V,ii=ii,i=ii,zz3=zeta3,zeta3=zeta3,cube_root_3=r3,r=r3,rt2=CIF0(AA(2).sqrt()))
 if index<96:
  ga,ca=grow(0 if index<48 else 1,cf['g_root_index']);env.update(g=CIF0(ga),c=CIF0(ca))
 elif 'absolute_polynomial'in cf:
  root=cf['embedding']['g_root_index'];env['k']=kval(cf,0,root)
 elif 'base_polynomial'in cf:env['k']=kval(cf,1,0)
 q=S(sage_eval(c['ideal_generators'][0],locals=env));vb=S(sage_eval(c['ideal_generators'][1],locals=env))
 b0=vb.monomial_coefficient(V);assert not b0.contains_zero()
 B=-vb(V=0)/b0
 assert all(e[3]==0 for e in q.exponents()+B.exponents())
 qd={tuple(map(int,e[:3])):a for e,a in q.dict().items()};bd={tuple(map(int,e[:3])):a for e,a in B.dict().items()}
 # Fixed leading order u,t,z. Every literal nonzero coefficient must be certified.
 assert all(not a.contains_zero()for a in qd.values()),('ambiguous q coefficient',index)
 lead=max(qd,key=lambda e:(e[1],e[0],e[2]));lc=qd.pop(lead)
 return lead,lc,qd,bd

curves={};blocks={};labels={}
def exps(d):return [(a,b,d-a-b)for a in range(d+1)for b in range(d-a+1)]
def monobasis(d):return [(e,0)for e in exps(d)]+[(e,1)for e in exps(d-3)]
def restriction(index,sign,d):
 key=(index,sign,d)
 if key in blocks:return blocks[key],labels[key]
 if index not in curves:curves[index]=curve(index)
 lead,lc,qtail,B=curves[index];cache={}
 def red(e):
  if e in cache:return cache[e]
  if any(e[j]<lead[j]for j in range(3)):return {e:CIF0(1)}
  ans={};delta=tuple(e[j]-lead[j]for j in range(3))
  for f,a in qtail.items():
   ee=tuple(delta[j]+f[j]for j in range(3))
   for r,b in red(ee).items():ans[r]=ans.get(r,CIF0(0))-a/lc*b
  cache[e]=ans;return ans
 remainders=[]
 for e,vp in monobasis(d):
  if not vp:rem=red(e)
  else:
   rem={}
   for f,a in B.items():
    for r,b in red(tuple(e[j]+f[j]for j in range(3))).items():rem[r]=rem.get(r,CIF0(0))+sign*a*b
  remainders.append(rem)
 rexps=sorted(set(r for a in remainders for r in a));rows=[[a.get(r,CIF0(0))for a in remainders]for r in rexps]
 blocks[key]=rows;labels[key]=rexps
 return rows,rexps

def determinant(N):
 N=[row[:]for row in N];n=len(N);det=CIF0(1)
 for j in range(n):
  possible=[i for i in range(j,n)if not N[i][j].contains_zero()]
  assert possible,('interval pivot failure',j,n)
  pivot=max(possible,key=lambda i:abs(complex(N[i][j].center())))
  if pivot!=j:N[j],N[pivot]=N[pivot],N[j];det=-det
  a=N[j][j];det*=a
  for i in range(j+1,n):
   ratio=N[i][j]/a
   for k in range(j+1,n):N[i][k]-=ratio*N[j][k]
 return det
certificates=[]
for number,case in enumerate(sel):
 d=case['weighted_section_degree'];basis=monobasis(d);n=len(basis);assert n==d*d+2
 rows=[];refs=[]
 for sp in case['effective_support']:
  idx,sign=sp['catalog_index'],sp['sheet_sign'];rr,ee=restriction(idx,sign,d)
  rows+=rr;refs += [dict(catalog_index=idx,sheet_sign=sign,monomial=list(e))for e in ee]
 # Scale rows for pivot selection and numerical determinant stability. Exact DAG unscaled.
 scales=[max(abs(complex(a.center()))for a in row)for row in rows];assert all(a>0 for a in scales)
 approx=np.array([[complex(a.center())/scale for a in row]for row,scale in zip(rows,scales)])
 _,_,rp=qr(approx.T,pivoting=True,mode='economic');rr=list(map(int,rp[:n-1]))
 _,_,cp=qr(approx[rr,:],pivoting=True,mode='economic');cc=list(map(int,cp[:n-1]))
 # Rational power-of-two row scaling is exact and does not change nonvanishing.
 powers=[int(floor(log(scales[i],2)))for i in rr]
 mat=[[rows[i][j]/(QQ(2)**power)for j in cc]for i,power in zip(rr,powers)]
 det=determinant(mat);assert not det.contains_zero(),('zero determinant',number)
 certificates.append(dict(relation_number=number,relation=case,weighted_degree=d,number_of_sections=n,
 cofactor_matrix_row_references=[refs[i]for i in rr],certified_minor_columns=cc,nonzero_cofactor_index=next(j for j in range(n)if j not in cc),
 exact_row_scaling_powers2=powers,scaled_determinant_interval=str(det),zero_excluded=True))
 print('PASS cofactor',number,'degree',d,'minor',n-1,'elapsed',time.time()-t0,flush=True)

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_absolute()else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory417Principal174CofactorDAG-v1',status='ALL60_NONZERO_MINORS_CERTIFIED',automatic_promotions=0,
 inputs=[pin(ROOT/catpath),pin(ROOT/selpath),pin(ROOT/'campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json'),pin(Path(__file__))],precision_bits=PREC,places=place_records,certificates=certificates,
 exact_restriction_recipe='For indices174..179 use opposite sheets of96..101 as pinned in413. Parse pinned actual ideal (q,aV-b) in its declared algebraic field. Normalize B=b/a. Reduce each weighted section monomial t^a u^b z^c or Vt^a u^b z^c after V=sheet_sign*B modulo q, with leading order u,t,z. Select output monomial rows exactly as referenced.',
 exact_section_basis_recipe='degree d ordinary monomials exps(d) then V times exps(d-3), where exps enumerates a=0..d,b=0..d-a and c=d-a-b.',
 numerator_DAG='Assemble exact (d²+1)x(d²+2) unscaled row matrix. Coefficient j=(-1)^j det(delete column j); pair with weighted section basis.',
 denominator_DAG='Product of actual q_i over relation.negative, including linear branch factors. Its divisor is sum(C_i+opposite(C_i)).',
 geometric_argument_required='Actual NS relation implies effective support E linearly equivalent dH by Picard injectivity; complete H0(dH) and E gives kernel1. Nonzero cofactor defines E by ample degree, all named prime components distinct. Hence numerator/denominator has exactly requested signed divisor.',
 guards=['Written geometric argument and independent reconstruction required.','No original312 marking comparison or arbitrary period inverse.','All60 functions exact DAGs at selected algebraic places, not expanded compositum polynomials.'],elapsed_seconds=time.time()-t0)
p=D/'cofactor-complete-v2.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS all60 including final degree10',time.time()-t0)

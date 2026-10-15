"""Instantiate24 exact cofactor functions beyond the old rank90 constructor."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from scipy.linalg import qr
D=Path(__file__).parent
catp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
spanp=D/'pair-relation-span-v4.json'
cs=json.load(open(catp))['generators'];selection=json.load(open(spanp))['selected']
boxes={(0,0):(-62,-61,None,None),(0,1):('-.864','-.862',None,None),(0,2):('-.461','-.459','-.142','-.141'),(0,3):('-.461','-.459','.141','.142'),(1,0):('-2.236','-2.235','-.171','-.169'),(1,1):('-2.236','-2.235','.169','.171'),(1,2):('-.607','-.605','-.607','-.605'),(1,4):('-.225','-.224','-.225','-.224')}
keys=list(boxes);names=['g%s_%s'%k for k in keys]+['c1_%s'%k[1] for k in keys if k[0]==1]+['ii','rt2','zz3']
C=PolynomialRing(QQ,names);byname=dict(zip(names,C.gens()));Q=PolynomialRing(QQ,'w');w=Q.gen()
relations=[];exact_values=[];parameters={};BIF=ComplexIntervalField(512)
for key in keys:
 model,index=key;entry=next(a for a in cs[:96] if (0 if cs.index(a)<48 else 1)==model and a['coefficient_field']['g_root_index']==index)
 cf=entry['coefficient_field'];p=Q(sage_eval(cf['g_polynomial'],locals={'w':w}));gs=byname['g%s_%s'%key]
 relations.append(p(gs));lo,hi,ilo,ihi=boxes[key]
 ga=QQbar(AA.polynomial_root(p,RIF(lo,hi))) if ilo is None else QQbar.polynomial_root(p,CIF(RIF(lo,hi),RIF(ilo,ihi)))
 ca=-sage_eval(cf['c_equation'],locals={'g':ga,'c':QQbar(0)}) if model==0 else (ga*ga)**(QQ(1)/3)
 cc=-sage_eval(cf['c_equation'],locals={'g':gs,'c':C(0)}) if model==0 else byname['c1_%s'%index]
 if model==1:relations.append(cc**3-gs*gs)
 parameters[key]=(gs,cc,ga,ca);exact_values.append(ga)
exact_values += [parameters[k][3] for k in keys if k[0]==1]+[QQbar(I),QQbar(2).sqrt(),QQbar.zeta(3)]
ii,rt2,zz3=[byname[n] for n in ['ii','rt2','zz3']]
relations += [ii*ii+1,rt2*rt2-2,zz3*zz3+zz3+1]
J=C.ideal(relations);values=[BIF(a) for a in exact_values]
S=PolynomialRing(C,['t','u','z','V']);t,u,z,V=S.gens()
mons=[t**a*u**b*z**(4-a-b) for a in range(5) for b in range(5-a)]+[V*t,V*u,V*z]
needed=sorted(set(i for row in selection for i in row['effective_support']+row['negative']))
curves={};blocks={};interval_blocks={}
for index in needed:
 cf=cs[index]['coefficient_field'];key=(0 if index<48 else 1,cf['g_root_index']);g,c,_,_=parameters[key]
 env=dict(g=g,c=c,ii=ii,rt2=rt2,zz3=zz3,t=t,u=u,z=z,V=V)
 q,vmB=[S(sage_eval(a,locals=env)) for a in cs[index]['ideal_generators']]
 q=S({e:J.reduce(a) for e,a in q.dict().items()});B=V-vmB;Q0=u*u-q
 curves[index]=dict(q=str(q),V_minus_B=str(vmB));remainders=[]
 for m in mons:
  raw=m(V=B);nf=S(0)
  for e,a in raw.dict().items():
   et,eu,ez,ev=e;assert ev==0
   nf+=a*t**et*z**ez*u**(eu%2)*Q0**(eu//2)
  remainders.append(S({e:J.reduce(a) for e,a in nf.dict().items()}))
 exps=sorted(set(e for a in remainders for e in a.exponents()))
 rows=[[a.monomial_coefficient(S.monomial(*e)) for a in remainders] for e in exps]
 blocks[index]=dict(monomials=[list(map(int,e)) for e in exps],rows=[[str(a) for a in row] for row in rows])
 interval_blocks[index]=[[BIF(a(*values)) for a in row] for row in rows]
 print('restriction',index,flush=True)

certificates=[]
for number,case in enumerate(selection):
 rows=[];labels=[]
 for index in case['effective_support']:
  rows+=interval_blocks[index];labels += [[index,j] for j in range(len(interval_blocks[index]))]
 approx=np.array([[complex(a.center()) for a in row] for row in rows])
 _,_,rp=qr(approx.T,pivoting=True,mode='economic');rr=list(map(int,rp[:17]))
 _,_,cp=qr(approx[rr,:],pivoting=True,mode='economic');cc=list(map(int,cp[:17]))
 N=[[rows[i][j] for j in cc] for i in rr];det=BIF(1);swaps=0
 for j in range(17):
  possible=[i for i in range(j,17) if not N[i][j].contains_zero()];assert possible,(number,j)
  pivot=max(possible,key=lambda i:abs(complex(N[i][j].center())))
  if pivot!=j:N[j],N[pivot]=N[pivot],N[j];swaps+=1
  a=N[j][j];det*=a
  for i in range(j+1,17):
   ratio=N[i][j]/a
   for k in range(j+1,17):N[i][k]-=ratio*N[j][k]
   N[i][j]=BIF(0)
 if swaps%2:det=-det
 assert not det.contains_zero()
 certificates.append(dict(relation_number=number,relation=case,cofactor_matrix_row_references=[labels[j] for j in rr],certified_minor_columns=cc,nonzero_cofactor_index=next(j for j in range(18) if j not in cc),determinant_interval=str(det),zero_excluded=True,denominator_projection_indices=case['negative']))
 print('certified function',number,flush=True)

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
o=dict(schema='Theory416CofactorCatalog24-v1',status='ALL24_NONZERO_MINORS_CERTIFIED',automatic_promotions=0,
 pins=[pin(catp),pin(spanp),pin(__file__)],coefficient_symbols=names,coefficient_relations=list(map(str,relations)),exact_algebraic_places=[dict(symbol=n,descriptor=str(a),certified_interval=str(v)) for n,a,v in zip(names,exact_values,values)],curves=curves,restriction_blocks=blocks,weighted_degree4_basis=list(map(str,mons)),certificates=certificates,
 numerator_DAG='For each certificate assemble its17x18 matrix from restriction_blocks. Column j coefficient is (-1)^j times the determinant with column j removed. Sum coefficients times weighted_degree4_basis.',
 denominator_DAG='Product of q polynomials in curves at the two denominator_projection_indices.',
 written_proof_required='The actual NS relation, K3 Picard injectivity, complete H0(4H), four distinct prime conics and ample-degree exhaustion identify the full kernel and entire divisor. Minor certification alone is insufficient.',
 resulting_relation_rank=114,saturated_index=1,subcatalog132_relation_rank=114,full_catalog192_relation_rank=174,remaining_function_rank=60,
 guards=['All24 functions are exact determinant expressions at retained algebraic places; no expanded common number field.','Full remaining60 and original312 functions remain uninstantiated.','Geometric Picard and divisor arguments are written authority, not native or formal proof.'])
(D/'cofactor-catalog24-v1.json').write_text(json.dumps(o,indent=2)+'\n')
print('PASS24 exact cofactor DAGs with certified nonzero minors',flush=True)

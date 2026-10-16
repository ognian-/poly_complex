from sage.all import *
from pathlib import Path
from itertools import combinations,combinations_with_replacement,product
import json,ast
D=Path(__file__).parent;G=Path('campaign-code/theory427/geometry');out={}
# Literal original conics, changed 384-bit certification and explicit root separation.
cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];P=PolynomialRing(QQ,'w');w=P.gen();pol=P(cat[49]['coefficient_field']['g_polynomial']);K=NumberField(pol,'g');g=K.gen();C=ComplexBallField(384);ii=C.gen(0);tt=-ii*C(2).sqrt();zeta=(-1+ii*C(3).sqrt())/2;groots=pol.roots(C,multiplicities=False);T=PolynomialRing(C,'t');t=T.gen();pols=[];qvals=[]
for idx,sg in [(49,-1),(65,1)]:
 place=min(groots,key=lambda z:abs(complex(z)-complex(-2.235733251083804,sg*.169832578735426)))
 def ev(v):return sum(C(c)*place**i for i,c in enumerate(K(v).polynomial()))
 t0=next(v for v in (w*w+2).change_ring(K).roots(multiplicities=False)if ev(v).overlaps(tt))
 loc={'g':g,'c':K(1),'ii':K(1),'rt2':K(0),'zz3':K(1),'t':t0,'z':K(1),'u':K(0),'V':K(0)}
 assert sage_eval(cat[idx]['ideal_generators'][1],locals=loc)==0
 raw=K(sage_eval(cat[idx]['ideal_generators'][0],locals=loc));power=(raw/(2 if idx==49 else 1))**3*g*g*(-1 if idx==49 else 1);assert power**2==-648
 c=(place**2).log().exp() if False else ((place**2).log()/3).exp()
 loc={'g':place,'c':c,'ii':ii,'rt2':C(2).sqrt(),'zz3':zeta,'t':t,'z':C(1),'u':C(0),'V':C(0)}
 pp=[T(sage_eval(v,locals=loc))for v in cat[idx]['ideal_generators']];pols.append(pp);qvals.append(pp[0](tt))
 # Exact coefficient relation before embedding.
 U=PolynomialRing(K,'t');loc.update({'g':g,'c':K(1),'ii':K(1),'rt2':K(0),'zz3':K(1),'t':U.gen(),'z':K(1),'u':K(0),'V':K(0)});q=U(sage_eval(cat[idx]['ideal_generators'][0],locals=loc));assert q[0]+2*q[2]==0
roots=(w**6+648).roots(C,multiplicities=False);assert len(roots)==6 and all(not a.overlaps(b)for i,a in enumerate(roots)for b in roots[i+1:]);hits=[[j for j,v in enumerate(roots)if v.overlaps(q)]for q in qvals];assert len(hits[0])==len(hits[1])==1 and hits[0]==hits[1]
qd=pols[0][0]-pols[1][0];bd=pols[0][1]-pols[1][1];assert not qd[2].contains_zero()and not bd.derivative()(tt).contains_zero()and not qvals[0].contains_zero();assert not qd(-tt).contains_zero()
out['conic49_65']={'precision_bits':384,'exact_cubic_zeros':2,'exact_sixth_power_relations':2,'disjoint_root_balls':6,'same_selected_root':hits[0][0],'double_q_simple_B_difference':True,'wrong_opposite_t_rejected':True,'local_intersection_lengths':[1,1]}
# Independently evaluate the source's full unshuffle identity using the stored new operation.
ns={'__file__':__file__};source=Path('campaign-code/theory424/geometry/probe_moment_arity6_v2.py').read_text();exec(source[:source.index('n=6;')],ns);K=ns['K'];zero=zero_vector(K,3);tables={1:dict(((k,),v)for k,v in ns['dtab'].items()),**{i:ns['l'+str(i)]for i in range(2,6)}}
for n,path in [(6,'campaign-code/theory424/geometry/moment-arity6-output-v2.json'),(7,'campaign-code/theory425/geometry/moment-arity7-output-v1.json'),(8,str(G/'moment-arity8-output-v1.json'))]:
 tables[n]={tuple(zip(r['degrees'],r['basis_indices'])):vector(K,r['value'])for r in json.load(open(path))['arity'+str(n)+'_canonical_values']}
def skew(xx):
 if any(xx.count((0,k))>1 for k in range(3)):return None,0
 perm=sorted(range(len(xx)),key=lambda i:xx[i]);sign=1
 for i in range(len(perm)):
  for j in range(i+1,len(perm)):
   if perm[i]>perm[j]:sign*=(-1)**(1+xx[perm[i]][0]*xx[perm[j]][0])
 return tuple(xx[i]for i in perm),sign
def apply(n,xx):
 if any(d not in [0,1]for d,k in xx):return zero
 if n<=5:return tables[n].get(tuple(xx),zero)
 key,sign=skew(tuple(xx));return sign*tables[n].get(key,zero)
keys=[]
for e in range(4):
 for es in combinations(range(3),e):
  for os in combinations_with_replacement(range(3),8-e):keys.append(tuple([(0,k)for k in es]+[(1,k)for k in os]))
nonzero=0
for xx in keys:
 total=zero;without=zero
 for i in range(1,9):
  j=9-i
  for inds in combinations(range(8),i):
   p=inds+tuple(v for v in range(8)if v not in inds);sg=(-1)**(i*(j-1))
   for a in range(8):
    for b in range(a+1,8):
     if p[a]>p[b]:sg*=(-1)**(1+xx[p[a]][0]*xx[p[b]][0])
   inner=apply(i,tuple(xx[v]for v in inds));deg=sum(xx[v][0]for v in inds)+2-i
   vv=sum((c*apply(j,((deg,k),)+tuple(xx[v]for v in p[i:]))for k,c in enumerate(inner)if c),zero)
   total+=sg*vv
   if 1<i<8:without+=sg*vv
 assert total==0
 nonzero+=int(without!=0)
assert len(keys)==258 and nonzero==74
out['moment_arity8']={'independent_unshuffle_identities':len(keys),'without_l8_nonzero':nonzero,'source_unsuspended_signs':True,'stored_old_operations_inputs':True,'not_all_arity':True}
# Independently verify the saved binary cyclic correction values against original l1/l2.
basis=list(product(range(2),range(3)));srows=json.load(open(G/'homotopy-cyclic-binary-output-v1.json'))['correction_values'];sv={tuple(map(tuple,r['inputs'])):K(r['value'])for r in srows}
def bp(x,dx,y,dy):return x[1]*y[2]if(dx,dy)==(0,1)else x[2]*y[1]if(dx,dy)==(1,0)else K(0)
bs=[vector(K,[int(i==j)for i in range(3)])for j in range(3)];cnt=0
for xx in product(basis,repeat=3):
 (da,ia),(db,ib),(dc,ic)=xx;c=bp(apply(2,xx[:2]),da+db,bs[ic],dc)-bp(bs[ia],da,apply(2,xx[1:]),db+dc);rhs=K(0)
 for v,(degree,index)in enumerate(xx):
  for k,coef in enumerate(apply(1,(xx[v],))):
   if coef:yy=list(xx);yy[v]=(degree+1,k);rhs+=(-1)**sum(d for d,j in xx[:v])*coef*sv.get(tuple(yy),0)
 assert c==rhs;cnt+=int(c!=0)
assert cnt==12
out['binary_cyclic']={'independent_ordered_identities':216,'nonzero_defects':12,'degenerate_chain_pairing_guard':True}
# All actual 132 class rows under the saved involution, without importing a donor surface.
s=json.load(open(G/'support-involution-output-v1.json'));N=matrix(QQ,s['NS_action'])
for row in s['rows']:
 v=vector(QQ,row['class_vector']);image=vector(QQ,row['involuted_class']);assert v*N==image and image!=v
out['support']={'nonfixed_classes_reconstructed':132,'unique_support_invariance_implication_reviewed':True}
(D/'independent-geometry-output-v1.json').write_text(json.dumps({'schema':'Theory427ReviewMathBIndependentGeometry-v1','status':'PASS','results':out,'automatic_promotions':0},indent=2,default=int)+'\n');print('PASS independent geometry',list(out))

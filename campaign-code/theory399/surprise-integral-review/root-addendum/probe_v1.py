from sage.all import QQ,ZZ,GF,matrix,vector,PolynomialRing
from pathlib import Path
import json,itertools,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[3];RD=ROOT/'campaign-code/theory399/root'
load=lambda p:json.loads(p.read_text())
M=matrix(QQ,load(ROOT/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison']['columns']);B=M[:,:81]
L=matrix(QQ,load(ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json')['boundary_capacitance']);I=matrix.identity(QQ,81);ones=vector(QQ,[1]*81)
assert B.rank()==80 and B*ones==0
# Fresh actual graph partition with two triple blocks, then two distinct selections.
groups=[[6,7,8],[12,13,14]]+[[i]for i in range(81)if i not in {6,7,8,12,13,14}]
J=matrix(QQ,81,len(groups),lambda i,j:int(i in groups[j]));K=J*(J.T*J).inverse()*J.T
cases=[]
for S in [[7,13],[0,1]]:
 gram=K.matrix_from_rows_and_columns(S,S);assert gram.det()>0
 reduced=K-K.matrix_from_columns(S)*gram.inverse()*K.matrix_from_rows(S)
 selected=matrix.diagonal(QQ,[int(i in S)for i in range(81)]);full=reduced+selected
 assert reduced*reduced==reduced and full*full==full and full.rank()==K.rank()
 assert B*reduced*ones!=0
 if S==[0,1]:assert full==K and B*full*ones==0
 else:assert B*full*ones!=0
 cases.append({'selected':S,'Gram_det':str(gram.det()),'reduced_rank':int(reduced.rank()),'full_rank':int(full.rank()),'reduced_no_chain_partner':True,'full_equals_original':full==K,'full_constant_defect_nonzero':bool(B*full*ones)})
# Reconstruct root singleton counterexample exactly.
rg=[[0,1],[3,4]]+[[i]for i in range(81)if i not in {0,1,3,4}]
rj=matrix(QQ,81,len(rg),lambda i,j:int(i in rg[j]));rk=rj*(rj.T*rj).inverse()*rj.T
S=[2,5];rr=rk-rk.matrix_from_columns(S)*rk.matrix_from_rows_and_columns(S,S).inverse()*rk.matrix_from_rows(S)
assert rr+matrix.diagonal(QQ,[int(i in S)for i in range(81)])==rk
# Directly rebuild sixlabel form and test more than its firstmemory moment.
root=load(RD/'native-graph-and-torsion-v1.json')['six_state'];g=root['groups'];j=matrix(QQ,81,6,lambda i,c:int(i in g[c]));G=j.T*j;p=G.inverse()*j.T;a=p*L*j
assert a==matrix(QQ,root['generator']) and G==matrix(QQ,root['coarse_Gram'])
e=j*p;q=I-e;c=q*L*j;d=q*L*q
assert (p*L*q*L*j).rank()==5
v=matrix(QQ,81,0);ranks=[];stable=False;k=c
for step in range(8):
 candidate=v.augment(k);vn=candidate.matrix_from_columns(candidate.pivots());ranks.append(vn.ncols())
 print('sixlabel Krylov',step,ranks[-1],flush=True)
 if vn.ncols()==v.ncols():stable=True;break
 v=vn;k=d*k
reduced={}
if stable:
 hv=v.T*v;left=hv.inverse()*v.T;dm=left*d*v;cm=left*c;bm=p*L*v
 assert d*v==v*dm and G*bm==cm.T*hv and hv*dm==dm.T*hv
 assert (4*matrix.identity(QQ,6)+a-bm*(4*matrix.identity(QQ,v.ncols())+dm).inverse()*cm)*(p*(4*I+L).inverse()*j)==matrix.identity(QQ,6)
 enc=lambda x:[[str(q)for q in row]for row in x.rows()]
 reduced={'basis_in_original81coordinates':enc(v),'hidden_Gram':enc(hv),'hidden_generator':enc(dm),'input':enc(cm),'output':enc(bm),'z4_resolvent':True}
labels=[tuple(x)for x in root['labels']];extras=[]
for i in range(6):
 for j0 in range(i):
  if a[i,j0] and sum(abs(x-y)for x,y in zip(labels[i],labels[j0]))!=1:extras.append([i,j0,str(-(G*a)[i,j0])])
assert len(extras)==2
# Original actualF9point order and all one-dimensionalF5representations.
P=PolynomialRing(ZZ,'t');t=P.gen();weil=t**10+24*t**5+243;n=weil(1)*weil(-1);assert n==58960 and n.valuation(5)==1
F=GF(5);ad=[matrix(F,x)for x in load(RD/'native-graph-and-torsion-v1.json')['single_J11']['adjoint_generators']]
assert all(a**5==matrix.identity(F,3)for a in ad)
assert [u for u in F if u!=0 and u**5==1]==[F(1)]
coin=(ad[0]-matrix.identity(F,3)).augment(ad[1]-matrix.identity(F,3));assert coin.rank()==3
# Dualinvariant directsolve instead of onlycoinvar rank.
assert (ad[0].T-matrix.identity(F,3)).stack(ad[1].T-matrix.identity(F,3)).right_kernel().dimension()==0
out={'schema':'Theory399RootAddendumIndependentProbe-v1','automatic_promotions':0,'DPP':{'fresh_triple_partition_cases':cases,'root_singleton_full_conditioning_equals_original':True,'source_convention':'Reduced kernel samples additional T; the full conditioned sample is S union T and has kernel Kc+I_S.','scope':'No linearF withFB=BKc for reducedPalm nonemptyproperselectedblocks. For fullconditional kernel singletonblockconditioning is acertainevent and doesnotchangeK.'},'six_label':{'first_memory_moment_rank':5,'hidden_Krylov_ranks':ranks,'stabilized':stable,'minimal_linear_memory_dimension':v.ncols()if stable else None,'minimal_realization':reduced,'extra_edges':extras,'coarse_Gram_diagonal':[str(G[i,i])for i in range(6)],'native7edge_identification':False},'single_J11':{'F9_order':str(n),'rational5torsion_dimension':1,'adjoint_coinvariant_rank':3,'dual_invariant_dimension':0,'all1dimF5representations_trivial_on_generators':True,'uses_inherited_nonzero_antifrobenius_class':True,'scope':'FiniteF9rational5torsion/Albanese only; no allChow, allintegral, extensionfield orchar0impossibility'}}
(D/'probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS additive root probe')

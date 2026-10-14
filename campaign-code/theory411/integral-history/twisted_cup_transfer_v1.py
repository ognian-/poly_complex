from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,gzip
D=Path(__file__).parent;p=json.load(gzip.open('campaign-code/theory402/integral-history/laurent-completed-comparison-v1.json.gz','rt'));R=LaurentPolynomialRing(ZZ,['t0','t1','t2','t3']);ts=R.gens();bs=[list(combinations(range(4),k))for k in range(4)];chars=list(product([-1,1],repeat=4))
mat=lambda a:matrix(R,[[R(v)for v in r]for r in a]);Q=list(map(mat,p['literal_cellular_quotient_Q']));II=list(map(mat,p['explicit_inverse_chain_inclusion']));DD=list(map(mat,p['literal_original_differentials']))
def ev(M,ch):return matrix(ZZ,M.nrows(),M.ncols(),[v(*ch)for v in M.list()])
def dc(k,a,ch):
 if k==3:return vector(ZZ,0)
 return vector(ZZ,[sum((-1)**j*(ch[i]-1)*a[bs[k].index(I[:j]+I[j+1:])]for j,i in enumerate(I))for I in bs[k+1]])
def cup(k,a,l,b,chi,psi):
 out=[]
 for I in bs[k+l]:
  val=0
  for J in combinations(I,k):
   K=tuple(i for i in I if i not in J);inv=sum(j>z for j in J for z in K);val+=(-1)**inv*prod(psi[i]for i in J)*a[bs[k].index(J)]*b[bs[l].index(K)]
  out.append(val)
 return vector(ZZ,out)
rows=[];checks=0
for ch in chars:
 for k in range(4):assert ev(Q[k],ch)*ev(II[k],ch)==1
for chi in chars:
 for psi in chars:
  target=tuple(x*y for x,y in zip(chi,psi));tested=0
  for k in range(3):
   for l in range(3-k):
    for ia in range(len(bs[k])):
     for ib in range(len(bs[l])):
      a=vector(ZZ,[int(i==ia)for i in range(len(bs[k]))]);b=vector(ZZ,[int(i==ib)for i in range(len(bs[l]))]);ab=cup(k,a,l,b,chi,psi)
      assert dc(k+l,ab,target)==cup(k+1,dc(k,a,chi),l,b,chi,psi)+(-1)**k*cup(k,a,l+1,dc(l,b,psi),chi,psi);tested+=1
  checks+=tested;rows.append({'left_character':chi,'right_character':psi,'target_character':target,'basis_Leibniz_checks':tested})
# actual completed CW transferred product on a changed full cochain pair, including contractible summands.
chi=chars[2];psi=chars[11];target=tuple(x*y for x,y in zip(chi,psi));a=vector(ZZ,[i%5-2 for i in range(Q[1].ncols())]);b=vector(ZZ,[i%7-3 for i in range(Q[1].ncols())]);small=cup(1,ev(II[1],chi).T*a,1,ev(II[1],psi).T*b,chi,psi);ab=ev(Q[2],target).T*small
# The transferred product on the full complex is homotopy-unital only. Exhibit failure of strict unit.
proj=ev(Q[1],chi).T*ev(II[1],chi).T;w=next(identity_matrix(ZZ,proj.nrows()).column(i)for i in range(proj.nrows())if proj.column(i)!=identity_matrix(ZZ,proj.nrows()).column(i));assert proj*w!=w
out={'schema':'Theory411AllCharacterTwistedCupTransfer-v1','characters':chars,'rows':rows,'total_basis_Leibniz_checks':checks,'cup_formula':'For disjoint J,K with union I, coefficient sign(J,K)*psi(t_J)*a(J)*b(K); output local system chi*psi. This uses the actual torus cubical diagonal eJ tensor t_J eK.','completed_CW_transfer':'Use the actual402 Laurent SDR: restrict via II_chi transpose, cup on the coordinate torus, then pull via Q_(chi*psi) transpose. The contracted image is a strict character-graded DGA; on the full completed CW the transferred product is associative but only homotopy-unital.','changed_completed_pair':{'characters':[chi,psi],'left':list(a),'right':list(b),'degree2_product':list(ab)},'hostile_strict_full_unit':{'cochain':list(w),'unit_product':list(proj*w),'different':True},'remaining':'An explicit comparison with the original prescribed Heisenberg3-cell diagonal and175 based linking spheres/tethers; this transported diagonal does not identify unsupplied geometric cells. Full original compact/residue cups and geometric marking remain.','automatic_promotions':0};(D/'twisted-cup-transfer-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS all256characterpair cups',checks,'Leibniz basischecks; fullCW unit hostile')

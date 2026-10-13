"""Actual prime-five PF permutation lattice -> adjoint quotient and no split."""
from common_v1 import *
from itertools import product
from collections import Counter

def mul(a,b):return tuple(x%5 for x in(a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
def inv(a):return(a[3],-a[1]%5,-a[2]%5,a[0])
def mm(A,B):return[[sum(x*y for x,y in zip(row,col))%5 for col in zip(*B)]for row in A]
def sub(A,B):return[[(a-b)%5 for a,b in zip(x,y)]for x,y in zip(A,B)]
def rank(A):
 A=[r[:]for r in A];i=0
 for j in range(len(A[0])):
  k=next((k for k in range(i,len(A))if A[k][j]),None)
  if k is None:continue
  A[i],A[k]=A[k],A[i];u=pow(A[i][j],-1,5);A[i]=[u*x%5 for x in A[i]]
  for k in range(len(A)):
   if k!=i:
    u=A[k][j];A[k]=[(a-u*b)%5 for a,b in zip(A[k],A[i])]
  i+=1
  if i==len(A):break
 return i
def inverse(A):
 n=len(A);B=[A[i][:]+[int(i==j)for j in range(n)]for i in range(n)]
 for i in range(n):
  k=next(k for k in range(i,n)if B[k][i]);B[i],B[k]=B[k],B[i];u=pow(B[i][i],-1,5);B[i]=[u*x%5 for x in B[i]]
  for k in range(n):
   if k!=i:
    u=B[k][i];B[k]=[(a-u*b)%5 for a,b in zip(B[k],B[i])]
 return[r[n:]for r in B]
H=(1,0,0,4);E=(0,1,0,0);F=(0,0,1,0);I=[[int(i==j)for j in range(3)]for i in range(3)]
def ad(g):
 columns=[]
 for x in[H,E,F]:
  y=mul(mul(g,x),inv(g));assert(y[0]+y[3])%5==0;columns.append([y[0],y[1],y[2]])
 return[list(r)for r in zip(*columns)]
path='campaign-code/theory397/root/faithful-af-action-v1.json';record=read(path)
block=next(r for r in record['finite_receipts']if r['prime']==5)
assert(block['finitequotient_order'],block['matrix_dimension'],block['padding_fixedpoints'])==(120,216,96)
G=[g for g in product(range(5),repeat=4)if(g[0]*g[3]-g[1]*g[2])%5==1];index={g:i for i,g in enumerate(G)}
def perm(g):return[index[mul(g,h)]for h in G]+list(range(120,216))
A=(1,2,0,1);B=(1,0,2,1)
assert perm(A)==block['leftA_permutation']and perm(B)==block['leftB_permutation']
Q=[[ad(g)[i][0]for g in G]+[0]*96 for i in range(3)];assert rank(Q)==3
for g in G:
 p=perm(g);assert[[row[j]for j in p]for row in Q]==mm(ad(g),Q)
N=sub(ad(A),I);ranks=[rank(N),rank(mm(N,N)),rank(mm(mm(N,N),N))];assert ranks==[2,1,0]
p=perm(A);visited=set();lengths=[]
for j in range(216):
 if j in visited:continue
 k=j;length=0
 while k not in visited:visited.add(k);length+=1;k=p[k]
 assert k==j;lengths.append(length)
assert Counter(lengths)==Counter({1:96,5:24})
cols=[]
for j in range(216):
 if rank([[row[k]for k in cols+[j]]for row in Q])>len(cols):cols.append(j)
 if len(cols)==3:break
Qi=inverse([[row[k]for k in cols]for row in Q]);S=[[0]*3 for _ in range(216)]
for k,row in zip(cols,Qi):S[k]=row
assert mm(Q,S)==I
PS=[[0]*3 for _ in range(216)]
for j,k in enumerate(p):PS[k]=S[j]
defect=sub(PS,mm(S,ad(A)));assert any(any(row)for row in defect)
out=dict(schema='Theory397ActualPFSL2ModularQuotient-v1',status='EXACT-PASS',actual_prime5_block=pin(path),field='F5',basis=['H=diag(1,-1)','E12','E21'],quotient_matrix=Q,quotient_rank=3,kernel_dimension=213,all_group_elements=G,all120_equivariance_checks=True,root_A_adjoint=ad(A),unipotent_nilpotent_power_ranks=ranks,source_cyclic_jordan_blocks={'5':24,'1':96},target_cyclic_jordan_blocks={'3':1},equivariant_section_exists=False,no_section_proof='In characteristic5 each regular C5 orbit is one Jordan block J5 and each fixed point is J1. A C5-equivariant split would make the target a direct summand, so its single J3 block must occur among the source Jordan blocks. It does not. Jordan block multisets add under a direct sum, giving a contradiction.',positive_nonequivariant_section=dict(column_indices=cols,matrix=S,quotient_times_section_identity=True,unipotent_intertwining_defect_rank=rank(defect)),guards=['This is the F5 reduction of the actual216-dimensional diagonal permutation lattice, not the characteristic-zero PF operator algebra or its ordered state.','The adjoint basis and arithmetic H1 dual/contravariant convention require an explicit marked comparison before identifying modules.','The other nine arithmetic H2 directions and full22/31 chain action remain separate.','Averaging by1/120 is invalid in F5; no claim excludes another integral lattice, added Jordan modules or a changed receiver.'],next_exact_test='Bind this explicit adjoint quotient to the actual arithmetic H1/cup/Bockstein action with variance and basis fixed. Compute the extension class of its213-dimensional kernel; test whether a changed actual PF block/lattice supplies a permitted lift while retaining original state and filtration guards.',automatic_promotions=0,root_adoption_required=True,whole_parent_closed=False,paper_execution_credit=0)
save('sl2-pf-modular-quotient-v1.json',out)
print('EXACT-PASS actual216 -> sl2(F5) quotient; all120 equivariance; J3 cannot split from24J5+96J1.')

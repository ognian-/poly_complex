"""Exploration in the pinned native Gram, not an authority receipt."""
from sage.all import ZZ,QQ,GF,matrix,vector
from theory308_integral import receiver
d=receiver();Q=d['Q'];K=Q[:127,:127];B=Q[:127,127:]
print('K determinant',K.det(),'Smith',list(K.elementary_divisors()),flush=True)
print('diag',sorted(set(K.diagonal())),'Qdiag',sorted(set(Q.diagonal())),flush=True)
F=matrix(GF(2),d['L'][:,12:]);tail=F[127:,:]
Z=F*tail.right_kernel().basis_matrix().transpose()
print('zero-tail rank',Z.rank(),'toprank',Z[:127,:].rank(),'Kmod2kernel',127-matrix(GF(2),K).rank(),flush=True)
R=d['R'];P=R*d['E'].transpose()
print('ambient projection denom',P.denominator(),'frame code codim',d['H'].rank(),flush=True)
# Deterministic small literal representatives, with exact lattice norm.
for i in range(min(Z.ncols(),8)):
 v=vector(ZZ,Z.column(i));print('zt',i,'norm',v*Q*v/4,'weight',sum(v),flush=True)
print('Qdet',Q.det(),'Kdet',K.det(),flush=True)
M=(2*matrix.identity(ZZ,127)).stack(matrix(ZZ,Z[:127,:].transpose())).row_module().basis_matrix()
G=M*K*M.transpose()/4
print('residue superlattice det',G.det(),'denom',G.denominator(),'diagonal gcd',ZZ(list(G.diagonal())).gcd() if False else sorted(set(G.diagonal())),flush=True)
from sage.all import pari
U=matrix(ZZ,pari(G).qflllgram())
Gr=U.transpose()*G*U
print('LLL min',min(Gr.diagonal()),'norms',sorted(set(Gr.diagonal())),flush=True)
for i in range(127):
 if Gr[i,i] <= 6:
  v=U.column(i)*M
  print('shortzero',i,'norm',Gr[i,i],'parityhex',hex(sum((int(a)%2)<<j for j,a in enumerate(v))),'vector',list(map(int,v)),flush=True)
  break
from theory307_integral import exact_coset_enumeration
e=exact_coset_enumeration(Gr,[0]*127,4,node_limit=50000)
print('boundedzero-tail',e['complete'],e['nodes'],len(e['vectors_twice']),flush=True)

"""Receiver-local exploration; final proof uses exact decomposition."""
from sage.all import ZZ,QQ,matrix,vector,pari
from theory308_integral import receiver
from theory307_integral import exact_coset_enumeration
d=receiver();Q=d['Q'];I=[26,27,33,45];D=Q.inverse().matrix_from_rows_and_columns(I,I)
print('dualminor',D,'Schur',D.inverse(),flush=True)
v=vector(ZZ,175);v[26]=-1;v[27]=v[33]=v[45]=1
print('norm',v*Q*v/4,'pairings',list(Q*v/2),flush=True)
U=matrix(ZZ,pari(Q).qflllgram());G=U.transpose()*Q*U
p=list(map(int,vector(ZZ,U.inverse()*v)%2)) if False else [int(a)%2 for a in U.inverse()*v]
out=exact_coset_enumeration(G,p,4,node_limit=100000)
print('nativecoset',out['complete'],out['nodes'],len(out['vectors_twice']),flush=True)

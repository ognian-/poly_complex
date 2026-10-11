from sage.all import *
import json,pathlib,itertools,time
P=pathlib.Path(__file__).parent; K=CyclotomicField(11);z=K.gen();alpha=(z-z**-1)/11
J=matrix(ZZ,10,10,lambda i,j:(alpha*z**(i-j)).trace());B=J.inverse().change_ring(ZZ)
def mul(a):return matrix(ZZ,10,10,lambda i,j:(a*z**j).list()[i] if i<len((a*z**j).list())else 0)
D=[B]+[mul(1+z**k)*B*mul(1+z**k).transpose()-2*B for k in range(1,5)]
Z=zero_matrix(ZZ,10);mats=[block_matrix([[M,Z],[Z,Z]])for M in D]+[block_matrix([[Z,Z],[Z,M]])for M in D]
for k in range(10):
 R=mul(z**k); mats.append(block_matrix([[Z,B*R.transpose()],[R*B,Z]]))
b2=list(itertools.combinations(range(20),2));b4=list(itertools.combinations(range(20),4)); cols=list(itertools.combinations_with_replacement(range(20),2));print('construct',flush=True)
C=matrix(ZZ,len(b4),len(cols),lambda r,c:sum(s*(mats[cols[c][0]][i,j]*mats[cols[c][1]][k,l]+mats[cols[c][1]][i,j]*mats[cols[c][0]][k,l])for i,j,k,l,s in [(b4[r][0],b4[r][1],b4[r][2],b4[r][3],1),(b4[r][0],b4[r][2],b4[r][1],b4[r][3],-1),(b4[r][0],b4[r][3],b4[r][1],b4[r][2],1)]))
print('smith blocks',C.dimensions(),flush=True)
def block_smith(C):
 out=[];details=[]
 for k in range(5):
  ri=[i for i,b in enumerate(b4)if sum(x<10 for x in b)==k]
  ci=[j for j in range(C.ncols())if any(C[i,j] for i in ri)]
  M=C.matrix_from_rows_and_columns(ri,ci);T=M.smith_form(transformation=False)
  ds=[int(abs(T[i,i]))for i in range(min(T.dimensions()))if T[i,i]];out+=ds;details.append(dict(left_degree=k,shape=M.dimensions(),smith=ds))
  print('block',k,M.dimensions(),len(ds),{x:ds.count(x)for x in set(ds)},flush=True)
 # Each column has a single bidegree, so these direct summand Smiths describe the quotient independently.
 return out,details
sf,details=block_smith(C);print('rank',len(sf),'smithcounts',{x:sf.count(x)for x in set(sf)},flush=True)
# Divided square classes are actual cycles: for each pullback principal polarization D represented by a genuine theta pullback, use its theta^(2)/2 via W_{g-2}.
# At this stage integral saturation only, do not call every divided square algebraic.
Cs=matrix(ZZ,C)
for k,(i,j)in enumerate(cols):
 if i==j:Cs[:,k]=Cs[:,k]/2
sfs,divdetails=block_smith(Cs);print('divided-square-smith',{x:sfs.count(x)for x in set(sfs)},flush=True)
result=dict(divisor_count=20,products=len(cols),ambient_dimension=len(b4),rank=len(sf),smith=sf,blocks=details,divided_square_smith=sfs,divided_square_blocks=divdetails,divisor_matrices=[list(map(list,M.rows()))for M in mats],product_columns=[list(map(int,r))for r in C.rows()],product_labels=cols,exterior4_basis=b4,automatic_promotions=0)
P.joinpath('cm11-codim2-probe-v1.json').write_text(json.dumps(result,indent=2,default=int));print('done',flush=True)

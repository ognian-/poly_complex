"""Independent coefficients for selected actual divisor-product columns."""
from sage.all import *
from pathlib import Path
from itertools import combinations,combinations_with_replacement
import json,gzip
P=Path(__file__).parent;G=P.parent/'geometry'
K=CyclotomicField(11);z=K.gen();a=(z-z**-1)/11
J=matrix(ZZ,10,10,lambda i,j:(a*z**(i-j)).trace())
assert abs(J.det())==1 and J.transpose()==-J
B=J.inverse()
def mult(v):return matrix(ZZ,10,10,lambda i,j:(v*z**j).vector()[i])
D=[B]+[mult(1+z**i)*B*mult(1+z**i).transpose()-2*B for i in range(1,5)]
def div(f,i):return {(10*f+x,10*f+y):D[i][x,y]for x,y in combinations(range(10),2)}
def poi(f,g,k):
    A=B*mult(z**k).transpose()
    return {(10*f+x,10*g+y):A[x,y]for x in range(10)for y in range(10)}
def coeff(forms,label):
    result=0
    for first in combinations(range(6),2):
        left=[k for k in range(6)if k not in first]
        for second in combinations(left,2):
            third=tuple(k for k in left if k not in second)
            perm=first+second+third
            sign=(-1)**sum(perm[i]>perm[j]for i in range(6)for j in range(i+1,6))
            result+=sign*forms[0].get(tuple(label[k]for k in first),0)*forms[1].get(tuple(label[k]for k in second),0)*forms[2].get(tuple(label[k]for k in third),0)
    return result
out=[]
for name,columns in [('A2-33',[0,37,249,250,315,469]),('A3-222',[0,124,125,337,949,950,1268,1949])]:
    data=json.loads(gzip.decompress((G/(name+'-matrix-v1.json.gz')).read_bytes()));rows=[dict(x)for x in data['rows']]
    checked=[]
    for col in columns:
        if name=='A2-33':
            if col<250:
                i,rem=divmod(col,50);j,k=divmod(rem,10);forms=[div(0,i),div(1,j),poi(0,1,k)]
            else:
                inds=list(combinations_with_replacement(range(10),3))[col-250];forms=[poi(0,1,k)for k in inds]
        else:
            if col<125:
                i,rem=divmod(col,25);j,k=divmod(rem,5);forms=[div(0,i),div(1,j),div(2,k)]
            elif col<950:
                block,rem=divmod(col-125,275);pair,d=divmod(rem,5);j,k=list(combinations_with_replacement(range(10),2))[pair]
                f,g=[(1,2),(0,2),(0,1)][block];forms=[poi(f,g,j),poi(f,g,k),div(block,d)]
            else:
                i,rem=divmod(col-950,100);j,k=divmod(rem,10);forms=[poi(0,1,i),poi(0,2,j),poi(1,2,k)]
        nz=[i for i,r in enumerate(rows)if r.get(col,0)];zero=[i for i,r in enumerate(rows)if not r.get(col,0)]
        selected=sorted(set(nz[:5]+nz[-5:]+zero[:3]+[len(rows)//3,len(rows)//2,len(rows)-1]))
        for index in selected:
            value=coeff(forms,data['labels'][index]);assert value==rows[index].get(col,0),(name,col,index,value,rows[index].get(col,0))
        checked.append(dict(column=col,ambient_rows=selected,integer_exterior_coefficients_matched=True))
    out.append(dict(block=name,columns=checked))
(P/'independent-ambient-v1.json').write_text(json.dumps(dict(schema='Theory385GeometryAmbientCoefficientReview-v1',rows=out,polarization_unimodular=True,sampling_scope='Selected nonzero and zero entries in fourteen actual columns, including repeated Poincare products and all three column families; complete selected-row right-inverse products checked separately.',automatic_promotions=0),indent=2)+'\n')
print('PASS fourteen actual exterior-product columns')

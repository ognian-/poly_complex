from sage.all import *
from pathlib import Path
from itertools import product
from collections import Counter
import importlib.util, json, time

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
spec=importlib.util.spec_from_file_location('ci',ROOT/'campaign-code/theory435/octic/check_complete_intersection_v1.py')
ci=importlib.util.module_from_spec(spec);spec.loader.exec_module(ci)
L,R,x,F,z,c,s=ci.setup();x0,x1,x2,x3,x4,x5=x
A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4
t=c*c/s
fs=[x2*x2-c*A,x5*x5-c*B,U-t*V]
gs=[-sum(x2**(2*(3-j))*(c*A)**j for j in range(4)), -sum(x5**(2*(3-j))*(c*B)**j for j in range(4)),U+t*V]
assert sum(f*g for f,g in zip(fs,gs))==F
jac=R.ideal([q**7 for q in x]);H=[p for pair in zip(fs,gs)for p in pair]
D=jac.reduce(matrix(R,[[f.derivative(q)for q in x]for f in H]).det())
Q=-2048*s*(x0**4-x1**4)*(x3**4-x4**4)*x2*x5*(x2**4*x5**4-2*x0**2*x1**2*x3**2*x4**2)
prior=json.load(open(ROOT/'campaign-code/theory435/octic/ci-original-output-v1.json'))
assert D==R(prior['determinant_mod_JF'])
print('det terms',len(D.dict()),'S terms',len(Q.dict()),flush=True)

def orbit(P):
    terms=sorted(P.dict().items());chars=[tuple(int(a+1)for a in ex)for ex,co in terms]
    by_pattern={}
    for tail in product(range(8),repeat=5):
        w=(0,)+tail
        pat=tuple(sum(a*b for a,b in zip(alpha,w))%8 for alpha in chars)
        if pat not in by_pattern:by_pattern[pat]=w
    zs=[z**j for j in range(8)]
    coeffs=[co for ex,co in terms]
    polys=[vector(L,[co*zs[j] for co,j in zip(coeffs,pat)]) for pat in by_pattern]
    return chars,list(by_pattern.values()),polys

def flatten(v):
    return vector(QQ,[q for co in v for q in co.vector()])

def lattice(vs):
    M=matrix(QQ,[flatten(v)for v in vs]);den=M.denominator();N=matrix(ZZ,den*M)
    return N.row_module(),den,N

chS,wS,vsS=orbit(-4*Q);chA,wA,vsA=orbit(D)
print('orbit counts',len(wS),len(wA),flush=True)
LS,denS,MS=lattice(vsS);LA,denA,MA=lattice(vsA)
print('ranks',LS.rank(),LA.rank(),'den',denS,denA,flush=True)
print('S HNF pivots',LS.basis_matrix().pivots(),flush=True)
# Primitive pairing in determinant normalization.
def gram(vs,chars):
    idx={a:i for i,a in enumerate(chars)}
    complement=[idx.get(tuple(8-k for k in a)) for a in chars]
    return matrix(QQ,len(vs),len(vs),lambda i,j:-sum(vs[i][a]*vs[j][b]for a,b in enumerate(complement)if b is not None)/8**7)
GS=gram(vsS,chS);GA=gram(vsA,chA)
print('S Gram distinct',Counter(GS.list()),'A Gram distinct',Counter(GA.list()),flush=True)
print('S Gram SNF nonzero',[d for d in matrix(ZZ,GS).elementary_divisors()if d],flush=True)
print('A Gram SNF nonzero',[d for d in matrix(ZZ,GA).elementary_divisors()if d],flush=True)
# Exact intersection with the S character subspace inside the Aoki orbit lattice.
ix={a:i for i,a in enumerate(chA)}
outside=[8*i+j for i,a in enumerate(chA)if a not in chS for j in range(8)]
BA=LA.basis_matrix();ker=BA.matrix_from_columns(outside).left_kernel().basis_matrix();BE=ker*BA
assert BE.nrows()==8
MSfull=matrix(ZZ,len(vsS),len(chA)*8)
for i,a in enumerate(chS):
 for j in range(8):MSfull.set_column(8*ix[a]+j,MS.column(8*i+j))
E=BE.row_module();assert all(v in E for v in MSfull.rows())
CS=matrix(ZZ,[E.coordinate_vector(v)for v in MSfull.rows()])
print('S index in A intersection',abs(CS.row_module().basis_matrix().det()),'SNF',CS.elementary_divisors(),flush=True)
def unflatten(row):
 return vector(L,[sum(L.gen()**j*row[8*i+j]/denA for j in range(8))for i in range(len(chA))])
GE=gram([unflatten(v)for v in BE.rows()],chA)
print('E Gram',GE,flush=True)
print('E determinant',GE.det(),'SNF',matrix(ZZ,GE).elementary_divisors(),flush=True)
out={'S_characters':chS,'A_characters':chA,'S_phases':wS,'A_phases':wA,'S_rank':LS.rank(),'A_rank':LA.rank(),'S_orbit_size':len(wS),'A_orbit_size':len(wA)}
out.update(S_index_in_A_intersection=int(abs(CS.row_module().basis_matrix().det())),S_inclusion_smith=list(map(int,CS.elementary_divisors())),E_Gram=[list(map(int,v))for v in GE.rows()])
(HERE/'explore-output-v1.json').write_text(json.dumps(out,default=int,indent=2)+'\n')

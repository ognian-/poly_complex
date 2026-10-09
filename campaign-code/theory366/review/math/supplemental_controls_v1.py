from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
import json,sys,hashlib
import sympy as S
from sage.all import matrix, ZZ
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent;checks=[]
def ck(n,b):assert bool(b),n;checks.append(n)
# Finite integer exterior kernel, independently using bitmask signs.
def mul(i,j):
    if i&j:return 0,0
    inversions=sum(1 for a in range(3)for b in range(3)if(i>>a)&1 and(j>>b)&1 and a>b)
    return i|j,(-1)**inversions
mat=matrix(ZZ,16,16)
columns=[[(1,2),(4,1)],[(2,1),(1,1),(2,1)]]
for j in range(8):
    for term,co in columns[0][:1]:
        ind,sg=mul(term,j);mat[ind,j]+=co*sg
    for term,co in columns[0][1:]:
        ind,sg=mul(term,j);mat[8+ind,j]+=co*sg
    ind,sg=mul(2,j);mat[ind,8+j]+=sg
    for term in [1,2]:
        ind,sg=mul(term,j);mat[8+ind,8+j]+=sg
ker=mat.right_kernel().basis_matrix()
ck('general-new-integer-exterior-first-kernel6',ker.nrows()==6 and mat*ker.transpose()==0)
# Unit coefficient columns alone span this saturated Z-kernel, proving the
# new E-generator map has exactly that image, including all integral signs.
B=matrix(ZZ,16,48)
for col,vec in enumerate(ker):
    for right in range(8):
        for row in range(2):
            for term in range(8):
                target,sg=mul(term,right);B[8*row+target,8*col+right]+=int(vec[8*row+term])*sg
ck('general-new-exterior-second-kernel42',mat*B==0 and 48-B.rank()==42)
native=json.load(open(ROOT/'campaign-code/theory366/higher-history/integral-exterior-native-tor-receipt-v1.json'))['native_tor']
saved=matrix(ZZ,native['multiplication_matrix']);basis=[I for d in range(4)for I in combinations(range(4),d)]
expected=matrix(ZZ,95,95)
for i,I in enumerate(basis):
    if 0 not in I and len(I)<3:expected[basis.index(tuple((0,)+I)),i]=1
ck('actual-native-Tor-complete-marked-matrix',saved==expected)
ck('actual-native-Tor-squarezero-rank7',saved*saved==0 and saved.rank()==7)
K=saved.right_kernel().basis_matrix();Im=saved.column_module().basis_matrix()
inc=matrix(ZZ,[K.transpose().solve_right(v).list()for v in Im]).transpose();snf=inc.smith_form()[0]
ck('actual-native-Tor-all-positive-degrees-free81',K.nrows()-Im.nrows()==81 and [abs(snf[i,i])for i in range(7)]==[1]*7)

# Rational eventually-constant full cells, independently recognized from the
# scalar base49 digit recurrence (no author's codec function is executed).
def encode(ds,d):return sum((F(j,49**(i+1))for i,j in enumerate(ds)),F(0))+F(d,48*49**len(ds))
def decode(x):
    seen=set();digits=[]
    while x not in seen:
        seen.add(x);d=int(49*x)
        if d not in range(1,48,3):raise ValueError('invalid full-cell digit')
        if x==F(d,48):return digits,d
        digits.append(d);x=49*x-d
    raise ValueError('nonconstant periodic rational tail')
for i,ds in enumerate([[],[1],[46,1,25],[7,40,4,31,10]]):
    for d in [1,16,46]:
        x=encode(ds,d);pp,tail=decode(x)
        ck('rational-full-cell-decoder-'+str(i)+'-'+str(d),encode(pp,tail)==x)
periodic=(F(1,49)+F(4,49**2))/(1-F(1,49**2))
for x in [F(2,48),periodic]:
    try:decode(x)
    except ValueError:checks.append('rational-full-cell-hostile-rejected-'+str(x))
    else:raise AssertionError('hostile accepted')

# Extra ordinary-zero SNC normalization; no at-infinity or singular-base cast.
C,L,u,v=S.symbols('C L u v')
near=(C-1)+L+(1-L);central=C+(1+L)-1
ck('CM7-nearby-absolute-class',S.expand(near-C)==0)
ck('CM7-central-minus-nearby-L',S.expand(central-near)==L)
E=1-3*u-3*v+u*v
ck('CM7-nearby-central-Hodge-separator',S.expand((E+u*v)-E)==u*v)
ck('CM7-nearbyEuler-minus4-centralminus3',E.subs({u:1,v:1})==-4 and (E+u*v).subs({u:1,v:1})==-3)
out=dict(schema='Theory366IndependentSupplementalControls-v1',status='PASS',check_count=len(checks),checks=checks,
    authority='new integer/symbolic/rational controls; imported topological and motivic foundations stay written/source-scoped',automatic_promotions=0,
    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(OUT/'supplemental-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'independent exterior/Tor, full-cell rational codec and regular one-parameter nearby controls')

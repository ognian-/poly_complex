"""Changed receiver probes after the literal continuity audit; advisory only."""
from pathlib import Path
from itertools import permutations
import json, hashlib
from sage.all import QQ, PolynomialRing, QuadraticField, matrix

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
def pin(rel):
    p=ROOT/rel; b=p.read_bytes()
    return dict(path=rel,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

# A nonlinearly distorted orientation reversing overlap, rather than only
# the old constant reflection or the new orientation preserving chart.
R=PolynomialRing(QQ,names=('X','Y','Z')); X,Y,Z=R.gens(); K=R.fraction_field()
x=-7*X/(7-X); y=Y-x*x; z=Z-x*y
source_slots=[x,y,x*z,y,z,x,y,z]
m=49/(7-X)**2
def J(f,g,h):
    return matrix(K,[[a.derivative(t) for t in (X,Y,Z)]for a in (f,g,h)]).det()/m
def Q8(f):
    return J(J(f[0],f[1],f[2]),f[3],f[4])*J(f[5],f[6],f[7])
assert J(x,y,z)==-1
assert J(J(x,y,x*z),y,z)==1
assert Q8(source_slots)==-1
assert Q8(source_slots)**2==1
assert matrix(K,[[a.derivative(t)for t in(X,Y,Z)]for a in(x,y,z)]).det()==-m

# Matrix coefficients: test the previously untested noncentral third slot
# and an extra first-slot coefficient. Trace does not repair either failed
# candidate's ordinary operator identity in these changed inputs.
F=QuadraticField(-1,'i'); i=F.gen()
I=matrix.identity(F,2)
s1=matrix(F,[[0,1],[1,0]])
s2=matrix(F,[[0,-i],[i,0]])
s3=matrix(F,[[1,0],[0,-1]])
def sym3(a,b,c):
    return sum((v[0]*v[1]*v[2]for v in permutations((a,b,c))),matrix.zero(F,2))/6
ordered_swap_sum=(s1*s2*s3-s2*s1*s3).trace()
assert ordered_swap_sum==4*i
A,D,B=s3,s2,s1
leibniz_defect=sym3(A*D,B,I)-sym3(A,B,I)*D
assert leibniz_defect==A*(D*B-B*D)/2
assert leibniz_defect.trace()==-2*i
assert leibniz_defect!=matrix.zero(F,2)

# The literal plus/minus curve isomorphism and scalar descent cocycle.
S=PolynomialRing(F,names=('u','v')); u,v=S.gens()
minus=v*v-u**11+1
plus_after=(i*v)**2-(-u)**11-1
assert plus_after==-minus
assert (-i)*(-i)==-1 # conjugate(phi) followed by phi inverse on y.

out={
 'schema':'Theory401FinalSemanticReopeningProbes-v1',
 'orientation':{'receiver':'The actual new rational chart followed by first-coordinate reflection',
   'inverse_chart':list(map(str,(x,y,z))),'density':str(m),
   'input_domain':'X != 7; the density is positive on each real chart component',
   'first_bracket':-1,'nested_bracket':1,'Q8':-1,'paired_Q8':1,
   'result':'The orientation-line transition survives the full nonlinear overlap; scalarizing the odd block fails, while its independent two-block pairing glues.'},
 'noncommutative':{'ordered_trace_alternation_defect':str(ordered_swap_sum),
   'trace_antisymmetrized_Leibniz_defect':str(leibniz_defect.trace()),
   'general_Leibniz_defect':'For F=xA, D constant, G=yB, H=zI: J_alt(FD,G,H)-J_alt(F,G,H)D = A[D,B]/2.',
   'guards':['These are local matrix-valued fields and pointwise trace identities.',
      'No obstruction to all cyclic, integrated, bimodule or higher brackets is claimed.',
      'The actual original crossed algebra/state/core and native cellular map remain absent.']},
 'CM11_twist':{'isomorphism':'C_minus -> C_plus: (u,v) -> (-u,i v)',
    'equation_residual':'minus the original equation',
    'Galois_descent_cocycle':'hyperelliptic involution, hence scalar [-1] on H1',
    'completed_input':'Theory370 source-scoped central twist connected monodromy field K11; no noncentral or target descent claim'},
 'sources':[pin('campaign-code/theory364/rdic-density/global-orientation-Nambu-proof-v1.md'),
   pin('campaign-code/theory370/geometry/CM11-Hodge-marking-target-proof-v1.md'),
   pin('campaign-code/theory370/root/selected-records-input-v2.json'),
   pin('../poly-assist/sources/arxiv/2405.20394v5/source/IUMJ_accepted.tex')],
 'automatic_promotions':0,'new_native_ports':0,
 'authority':'Exact changed local probes plus written arguments; root adjudication required.'}
p=OUT/'reopening-probes-output-v1.json'; assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
print('PASS: nonlinear orientation overlap; two trace/Nambu hostiles; literal CM11 central twist.')

"""Actual C49 geometric intersection as source Heisenberg cocycle input."""
from pathlib import Path
from itertools import product
import json,hashlib
D=Path(__file__).parent;p=Path('campaign-code/theory423/root/ns-intersection-output-v1.json');z=json.loads(p.read_text());J=z['integral_pairing']
def pair(x,y):return sum(x[i]*J[i][j]*y[j]for i in range(6)for j in range(6))
def mul(a,b):return(a[0]+b[0]+pair(a[1],b[1]),tuple(x+y for x,y in zip(a[1],b[1])))
def inv(a):return(-a[0],tuple(-x for x in a[1]))
def comm(a,b):return mul(mul(mul(a,b),inv(a)),inv(b))
vec=[tuple(int(i==j)for i in range(6))for j in range(6)];rows=[]
for i,j in product(range(6),repeat=2):
 a,b=(7,vec[i]),(-3,vec[j]);c=comm(a,b);assert c[0]==2*J[i][j]and all(x==0 for x in c[1]);rows.append(dict(first=i,second=j,actual_intersection=J[i][j],central_commutator=c[0],diagonal_class_evaluation=-J[i][j]))
for x,y,t in [(vec[i],vec[j],vec[k])for i,j,k in product(range(6),repeat=3)]:assert mul(mul((1,x),(2,y)),(3,t))==mul((1,x),mul((2,y),(3,t)))
assert rows[3]['central_commutator']==-4 and rows[1]['central_commutator']==0
out=dict(schema='Theory424ActualC49HeisenbergDiagonal-v1',status='PASS',source='2401.04477v3 Section1 definition andTheorem1.1, punctured genus49 andn>=2',receiver='The six actual geometric lifted C49 cycles, after removing a disc disjoint from all six, with actual oriented pairingfrom423',coefficient_lattice='Z6 maps to H1(C49,Z); kernel not identified and restricted radical not promoted to homologyrelations.',cocycle='c(x,y)=x^T Jy onthe formal six-generator lattice, pulled backfrom actualintersection.',pairwise_checks=rows,associativity_checks=216,source_convention='Displayed product uses source intersection cocycle. Commutator aba^-1b^-1 has centralcoordinate2intersection. Reversing path-traversal convention reverses corresponding word/sign.',geometric_obstruction='Each Ai×Bj product torus in C49×C49 has diagonal-class evaluation+2. A map homotopic to that torus cannot landin Conf2, since the diagonal class restricts tozero onits complement. The source Heisenberg quotient independently gives centralcommutator−4 for braidclasses with these totalhomologyclasses, regardlessofcentral phase.',positive_control='Ai anddistinctAk have disjointactualrepresentatives andzero pairing; the423product square remains an actual collision-free relation.',remaining='Full98 geometric basis and original standard tethers/word assignments, originalWork2/poly/object cochain/cup maps and higherBM chain equivalences remain. No geometric standardCR word asserted.',automatic_promotions=0)
(D/'ns-heisenberg-geometric-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualC49 centralcommutator−4 anddiagonal+2,216cocyclechecks',flush=True)

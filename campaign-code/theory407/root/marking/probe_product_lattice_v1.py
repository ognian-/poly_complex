from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D = Path(__file__).parent
sym = json.load(open('campaign-code/theory405/root/marking/original-symmetry-lattice-v1.json'))
data = json.load(open('campaign-code/theory405/root/marking/decomposition-data-v2.json'))
cat = json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))
port = json.load(open('campaign-code/theory403/geometry/equation-portfolio-v1.json'))
M = lambda x: matrix(QQ, x)
Pi = M(data['transcendental_projector'])
P = M(cat['anti_projector_16_by16'])
R = identity_matrix(QQ, 16) - Pi - P
assert Pi*P == P*Pi == 0 and R*R == R and R.rank() == 4
Anti = M(cat['anti_basis_8_by16'])
S = matrix(QQ, [[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]])
Sigma = matrix(QQ, [[0,-1,0,0],[1,-1,0,0],[0,0,0,-1],[0,0,1,-1]])
Ct = M(data['C_transpose'])
B = Ct*S
Bs = B*Sigma.transpose()
assert Pi*B == B and Pi*Bs == Bs
# Coordinates: two ends, row-major K16 tensor F1,F2, row-major K16 tensor W4.
rows = []
for j in range(2):
    v = [QQ(0)]*98; v[j]=1; rows.append(v)
for i in range(8):
    for j in range(2):
        v = [QQ(0)]*98
        for k in range(16): v[2+2*k+j] = Anti[i,k]
        rows.append(v)
for B0 in [B,Bs]: rows.append([QQ(0)]*34+B0.list())
T = matrix(QQ, rows); assert T.rank()==20
H = matrix(QQ, [[0,1],[1,0]])
anti_gram = M(sym['anti_Gram'])
G = block_diagonal_matrix(H, anti_gram.tensor_product(H),matrix(QQ,[[48,-24],[-24,48]]))
assert G.nrows()==20 and G.det()==-113246208
# Independently recover the original K Gram from its full plus/minus bases.
E = M(sym['anti_basis_original16']).stack(M(sym['invariant_basis_original16']))
Gk = E.inverse()*block_diagonal_matrix(anti_gram,M(sym['invariant_Gram']))*E.inverse().transpose()
assert Ct.transpose()*Gk*Ct==12*S
G98 = block_diagonal_matrix(H,Gk.tensor_product(H),Gk.tensor_product(S))
assert T*G98*T.transpose()==G
# Fixed signed-product coefficient bound; hyperplane correction included.
K = M(cat['integral_cycle_right_inverse_96_by8'])*M(cat['coordinate_map_8_by16'])
K = K.stack(matrix(QQ,1,16,lambda _,j:-sum(K[i,j]for i in range(K.nrows()))))
bound = max(sum(abs(K[i,j])for i in range(K.nrows()))for j in range(16))
# Geometric graph equations are multihomogeneous. Coefficient c has weight0.
names=('c','i','omega','t','u','z','V','X','Y','e','T','Z','h')
pol = PolynomialRing(QQ,names=names)
weights=[(0,0,0),(0,0,0),(0,0,0),(1,0,0),(1,0,0),(1,0,0),(3,0,0),(0,2,0),(0,3,0),(0,1,0),(0,0,1),(0,0,2),(0,0,1)]
degrows=[]
for name in ['W0_ideal','sigma_W0_ideal']:
    for k,eq in enumerate(port[name]):
        # Keep every coefficient symbol; no specialization can cancel terms.
        f=pol(eq)
        degrees={tuple(sum(e[j]*weights[j][a]for j in range(len(names)))for a in range(3))for e in f.exponents()}
        assert len(degrees)==1,(name,k,degrees)
        degrows.append(dict(cycle=name,index=k,multidegree=list(next(iter(degrees)))))
maximum=[max(r['multidegree'][i]for r in degrows)for i in range(3)]
enc=lambda X:[[str(x)for x in row]for row in X.rows()]
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
out=dict(schema='Theory407OriginalProductLatticeCertificate-v1',status='PASS',automatic_promotions=0,
    source_input_coordinates=98,rational_hodge_dimension=28,equation_domain_dimension=20,
    constructed_basis_20_by98=enc(T),constructed_Gram=enc(G),Gram_determinant=str(G.det()),
    original98_Gram=enc(G98),exact_original_cup_comparison=True,
    unresolved_algebraic_projector=enc(R),unresolved_rank=4,
    unconstructed_Hodge_product_directions=8,full_original134=False,
    product_coefficient_bound=str(bound),product_bound_norm='l1 output including signed hyperplane versus l1 original16 input, per elliptic factor',
    whole_bound='|end0|+|end1|+K*sum(abs(divisor_tensors))+26*(abs(a)+abs(b)); a,b are the exact centered C,sigmaC coefficients.',
    graph_multidegrees=degrows,componentwise_graph_generator_degree_bound=maximum,
    graph_degree_bound_scope='Fixed existing graph ideal generators only; coefficients are degree zero, not a universal regularity or arbitrary-cycle bound.',
    certificate_inputs=[pin('campaign-code/theory405/root/marking/decomposition-data-v2.json'),pin('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'),pin('campaign-code/theory403/geometry/equation-portfolio-v1.json')])
(D/'product-lattice-certificate-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS rank20 of98; Hodge28; determinant',G.det(),'coefficient bound',bound,'graph multidegree bound',maximum)

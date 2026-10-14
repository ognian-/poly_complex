from sage.all import *
from pathlib import Path
from hashlib import sha256
import re,json
D=Path(__file__).parent;C=ComplexBallField(1024);B=RealBallField(1024);ii=C.gen(0)
def parse(s):
 m=re.fullmatch(r'(\[.*?\]|[^\[ ]+) \+ (\[.*?\]|[^\[ ]+)\*I',s)
 if m:return C(B(m[1]))+ii*C(B(m[2]))
 return C(B(s))
tr=json.loads((D/'original-pham-certified-transport-v2.json').read_text());U=matrix(C,[[parse(s) for s in row]for row in tr['matrix']])
assert not U.det().contains_zero()
z5=(2*C.pi()*ii/5).exp();z6=(2*C.pi()*ii/6).exp();phase=(C.pi()*ii/3).exp()
def beta3(a,b,c):
 return B(a).gamma()*B(b).gamma()*B(c).gamma()/B(a+b+c).gamma()
P1=matrix(C,4,20,lambda j,k:phase*beta3(QQ(j+1)/5,QQ(1)/6,QQ(1)/2)/30*(z5**((j+1)*(k//5+1))-z5**((j+1)*(k//5)))*(z6**(k%5+1)-z6**(k%5))*(-2))
P0=U*P1
old=json.loads(Path('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json').read_text());K=matrix(ZZ,old['actual_complement_basis_in_Pham_cycles']);PK=P0*K.transpose()
nonzero=[i for i,v in enumerate(PK.row(0)) if not v.contains_zero()];assert nonzero
n=nonzero[0];period=PK[0,n];c=B(3)**(B(1)/3);factor=-12/c**2;image=C(factor)*period
assert not image.contains_zero()
enc=lambda M:[[str(v) for v in row]for row in M.rows()]
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
o=dict(schema='Theory404ActualOriginalPhamPeriodComparison-v1',automatic_promotions=0,transport=pin(D/'original-pham-certified-transport-v2.json'),normalization_source=pin(D/'original-pham-gauss-manin-v1.json'),literal_basis=pin('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json'),literal_four_by_twenty_periods=enc(P0),literal_four_by_sixteen_periods=enc(PK),holmorphic_row=0,nonzero_holomorphic_columns=nonzero,chosen_cycle=dict(original_complement_index=n,twenty_integer_pham_coefficients=list(map(int,K.row(n))),surface_period=str(period),correspondence_push_period=str(image),identity='C^t_* Omega_A = -12/c² Omega_S; c=positive real cube_root3; integral homology cycle C_*lambda paired with Omega_A'),all_periods_complex_ball_enclosures=True,transport_determinant=str(U.det()),conservative_max_serialized_entry_radius=str(max(v.rad() for v in U.list())),radius_qualification='The earlier max_entry_radius field used lexical string max and must not be used. This numeric bound is computed conservatively from outward serialized input enclosures.',comparison_authority='New certified originalmarkedperiods composed with independently established exact geometric correspondence identity. Target integral is not independently integrated.',independent_target_integral=False,rational_four_by_sixteen_betti_matrix=False,integral_saturation=False)
(D/'actual-original-pham-period-comparison-v1.json').write_text(json.dumps(o,indent=2)+'\n');print('PASS actualmarkedcycle',n,'period',period,'push',image)

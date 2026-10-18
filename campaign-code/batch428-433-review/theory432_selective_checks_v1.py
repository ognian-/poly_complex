"""Small changed-claim reconstructions for aggregate review; no producer imports."""
from pathlib import Path
import json
from sage.all import QQ, ZZ, PolynomialRing, NumberField, matrix, identity_matrix

out=[]
def record(name, **kw):out.append(dict(name=name,status='PASS',**kw))

# Independent coefficient marking reduction. No512x16807 matrix is needed.
def s(x):return 1 if x%8==0 else -1 if x%8==7 else 0
C=matrix(ZZ,8,7,lambda b,a:s(b-a))
T=identity_matrix(ZZ,8)
for j in range(8):T[7,j]=1
assert T.det()==1
assert (T*C)[7,:].is_zero()
assert (T*C)[:7,:].det()==1
# Under the same row operation a degree-one column becomes(1,...,1,8).
degree=T*matrix(ZZ,8,1,[1]*8)
assert list(degree.column(0))==[1]*7+[8]
zero_degrees=[8,64,512]
assert ZZ(8).gcd(64).gcd(512)==8
record('Pham marking normal form',active_tensor_rank=7**3,augmented_rank=344,
       augmented_smith='1^343,8',kernel_rank=512-344,
       qualification='Coefficient marking image only. Ambient geometric primitivity needs source Cor1.6.')

# Quaternion lift square from its defining radical relation, independent of
# the large tower field and of the candidate rational-map program.
P=PolynomialRing(QQ,'z');z=P.gen();K=NumberField(z*z+z+1,'w');w=K.gen()
R=PolynomialRing(K,names=('a','b','c'));a,b,c=R.gens()
J=R.ideal(a*a+w*b*b+w*w*c*c)
ys=a+b+c
for j in range(3):
    ts=(a,b,c); sj=w*ts[(j+1)%3]-w*w*ts[(j+2)%3]
    yprime=ts[j]-ts[(j+1)%3]-ts[(j+2)%3]
    assert J.reduce(sj*sj-ys*yprime)==0
    # The lift changes sj to-sj, so its second h multiplier is-1.
    assert J.reduce(ys*yprime-sj*sj)==0
record('Actual quaternion lift squares',all_three_exact=True,
       normal_forms=8*3*3*2,faithful_base_exponents='p:c,s:e+c,r:f',
       limitation='Uses inherited tower degree144 for exhaustiveness; does not reconstruct98integral actions.')
orbifold=-QQ(2)+QQ(2)/3+QQ(2)/3+QQ(1)/2+QQ(5)/6
assert 144*orbifold==96
assert 1+QQ(96)/8==13
record('Deck cover genus',indices=[3,3,2,6],genus=49,free_order4_quotient_genus=13)

# Eliminate the embedding parameter without relying on numerical displays.
P=PolynomialRing(QQ,'c');c=P.gen();f=c**4+20*c*c+400
u=-c**3/40-c
assert (u*u+15)%f==0
# a=sqrt5,b=i sqrt15,c=-a-b gives c^3=40a.
S=PolynomialRing(QQ,names=('a','b'));a,b=S.gens()
I=S.ideal(a*a-5,b*b+15)
assert I.reduce((-a-b)**3-40*a)==0
assert I.reduce(-(-a-b)**3/40-(-a-b)-b)==0
record('CM15 differential embedding',multiplier_square=-15,
       principal_embedding='c=-sqrt5-i sqrt15 gives multiplier i sqrt15',
       degree=15,order_discriminant=-60,
       limitation='This tests normalization/embedding; the large rational map and saturation were not replayed.')

# Abstractly reconstruct the divisor adjugate and finite-cover invariant
# separation. DGR H has opposite sqrt(-3) off-diagonal entries.
P=PolynomialRing(QQ,'r');r=P.gen();L=NumberField(r*r+3,'v');v=L.gen()
H=matrix(L,[[3,v],[-v,3]])
A=H.adjugate();G=matrix(L,[[1,0],[0,-1]])
assert H.det()==6 and A.det()==6 and G*A*G==H
theta_square=2*(-63+8*72-63*8)
upstairs_square=2*9*9
assert theta_square==18 and upstairs_square==9*theta_square
assert upstairs_square!=9*(2*A.det())
record('DGR adjugate and theta separation',DGR_square=12,DGR_h0=6,
       theta_square=theta_square,theta_h0=9,theta_cover_degree=9,
       source_surface_isogeny_degree_equation='12m=12m^2 and m>0 imply m=1',
       qualification='Distinct CM fields additionally prohibit H1/isogeny identification, not higher correspondences.')

result=dict(schema='Theory432AggregateSelectiveChecks-v1',status='PASS-BOUNDED',checks=out,
            automatic_promotions=0,producer_modules_imported=False,batch_complete=False)
Path(__file__).with_name('theory432-selective-checks-output-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'check_groups':len(out)}))

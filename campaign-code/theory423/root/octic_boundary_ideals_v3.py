"""Expand the actual two horizontal boundary ideals and four cone ideals."""
from sage.all import QQ, PolynomialRing, NumberField
from pathlib import Path
import json

P=PolynomialRing(QQ,'C');C=P.gen()
K=NumberField(48*C**4+24*C**2-1,'c');c=K.gen()
a=(1/(4*c**2)-3)/2
Qd=PolynomialRing(K,'D');Kd=K.extension(Qd.gen()**2+8*a,'d');d=Kd.gen()
c,a=Kd(c),Kd(a);K=Kd
Lambda=-24*c*(1+a);beta2=d/Lambda
Q=PolynomialRing(K,'B');B=Q.gen()
L=K.extension(B**2-beta2**3,'gamma');gamma=L.gen()
R=PolynomialRing(L,names=('x','y','z','U','V','W'))
x,y,z,U,V,W=R.gens()
old=json.loads(Path('campaign-code/theory423/root/octic-tail-maps-output-v3.json').read_text())
N=[K(v) for v in old['degree6_isogeny']['R6_numerator']]
D=[K(v) for v in old['degree6_isogeny']['R6_denominator']]
H=[K(v) for v in old['degree6_isogeny']['derivative_numerator']]
r=K(old['degree6_isogeny']['r'])
Xt=2*U**2*(2*U**4+(14-8*a)*V**4)
Yt=4*U*(W**4+d*U**2*V**2)*(2*U**4+(14-8*a)*V**4)
Ft=W**8-U**8-V**8-14*U**4*V**4
rows=[]
for sigma in [1,-1]:
    Nh=sum(v*(4*sigma*x*x)**i*y**(12-2*i) for i,v in enumerate(N))
    Dh=sum(v*(4*sigma*x*x)**i*y**(10-2*i) for i,v in enumerate(D))
    Hh=sum(v*(4*sigma*x*x)**i*y**(20-2*i) for i,v in enumerate(H))
    Gx=Xt*y*y*Dh-V*V*W**4*beta2*(Nh-r*y*y*Dh)
    Gy=Yt*y**3*Dh**2-gamma*V**3*W**6*Hh*(8*sigma*x*z*z)
    Fs=z**4-sigma*(x**4+y**4)
    native=x**8+y**8+2*x**4*y**4+U**8+V**8+14*U**4*V**4-z**8-W**8
    assert native==-Fs*(z**4+sigma*(x**4+y**4))-Ft
    expected=[(4,0),(0,8),(12,6),(23,9)]
    for f,(left,right) in zip([Fs,Ft,Gx,Gy],expected):
        assert all(sum(e[:3])==left and sum(e[3:])==right for e in f.exponents())
    rows.append(dict(sigma=sigma,generators=[str(f) for f in [Fs,Ft,Gx,Gy]],
                     bidegrees=expected,term_counts=[len(f.monomials()) for f in [Fs,Ft,Gx,Gy]],
                     saturation_factor=str(y*V*W*Dh),
                     saturation='(generators):(y V W Dh)^infinity, then biprojectiveirrelevant saturation',
                     semantic='Exact graphclosure ontheactualquarticcomponent times C_14; homogeneousjoinuses thesamepolynomials.',
                     minimal_basis_computed=False))
out=dict(schema='Theory423OcticExpandedBoundaryIdeals-v1',status='PASS',automatic_promotions=0,
 root_adjudicated=False,qualifies_v1_v2='v1normalizationmixed; v2nativecoordinates onopposite t=-14 sheet. v3usesselected ds=dt originbranch witht=+14, dt4=-8sqrt3.',coefficient_field=dict(c='48c4+24c2-1=0,c>0',
     a='(1/(4c²)-3)/2=sqrt3',d='d²=-8a',gamma='gamma²=(d/Lambda)^3; Lambda=-24c(1+a); gamma=(dt/(lambda*ds))³ withretainedbranch'),
 horizontal_ideals=rows,
 cone_ideals=dict(eta='eta4=-1',generators=['x-eta*y','z','W8-U8-V8-14U4V4'],multiplicity=12),
 exact_native_containment_checked=True,
 guards=['The expandedgenerators are prescribed with saturation; no assertion that unsaturatedgenerators alreadydefine theclosure.',
         'No minimalwholeprojectiveGroebnerbasis claimed.',
         'Each horizontal support hasdegree256 byfinite-map intersection, andfourconeshavedegree8 withmultiplicity12.',
         'Branchgamma retained; itsopposite isaseparateisogeny graph.'])
p=Path('campaign-code/theory423/root/octic-expanded-boundary-ideals-v3.json');assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',term_counts=[r['term_counts'] for r in rows],
                     degrees=[4,8,18,32],native_containment=True)))

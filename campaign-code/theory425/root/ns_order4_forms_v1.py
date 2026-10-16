"""Actual order-four field automorphism and its complete holomorphic form action."""
from sage.all import *
import pathlib,json,hashlib
D=pathlib.Path(__file__).resolve().parent
src=D.parents[1]/'theory422'/'root'/'ns-elliptic-rr-output-v2.json'
data=json.load(open(src));K=QuadraticField(-1,'ii');ii=K.gen();P=PolynomialRing(K,'v');v=P.gen();F=P.fraction_field()
blocks=[];matrices=[]
for block in data['blocks']:
    eps=block['epsilon'];rows=[];images=[]
    for b in block['basis']:
        den=P(b['denominator']);a=P(b['a']);bb=P(b['b'])
        rows.append((F(a)/den,F(bb)/den))
        images.append((ii**eps*F(a(-v))/den(-v),-ii**eps*F(bb(-v))/den(-v)))
    common=lcm([x.denominator() for row in rows+images for x in row]);polys=[[P(x*common)for x in row]for row in rows+images]
    degree=max([p.degree()for row in polys for p in row]+[0])
    flatten=lambda row:[p[j]for p in row for j in range(degree+1)]
    B=matrix(K,[flatten(row)for row in polys[:len(rows)]])
    T=matrix(K,[flatten(row)for row in polys[len(rows):]])
    M=B.solve_left(T);assert M*B==T
    assert M*M==(-1)**eps*identity_matrix(K,len(rows))
    matrices.append(M)
    blocks.append(dict(epsilon=eps,s_exponent=block['s_exponent'],p_exponent=block['p_exponent'],matrix=[[str(x)for x in row]for row in M]))
M=block_diagonal_matrix(matrices);assert M.nrows()==49 and M**4==1
mult={str(z):int((M-z).right_kernel().dimension())for z in [K(1),K(-1),ii,-ii]}
assert list(mult.values())==[13,12,12,12],mult
# Verify the quotient field reconstruction over Q(i)(v,w,h,s,p) by reduction
# of all four tower equations in an exact polynomial quotient.
Q=PolynomialRing(K,names=('v','w','h','s','p','t'));vv,w,h,s,p,t=Q.gens()
rels=[w*w-(vv*vv+1)*(vv*vv+9),16*vv*t-(vv*vv+1)*w+8*vv,vv*h*h-t-1,t*s**3-1,t*p**3-2*t-1]
ideal=Q.ideal(rels);sub={vv:-vv,w:-w,h:ii*h,s:s,p:p,t:t}
assert all(ideal.reduce(f.subs(sub))==0 for f in rels)
u=vv*vv;z=vv*w
assert ideal.reduce(z*z-u*(u+1)*(u+9))==0
assert ideal.reduce(16*u*t-(u+1)*z+8*u)==0
assert ideal.reduce(u*h**4-(t+1)**2)==0
out=dict(schema='Theory425C49OrderFourHolomorphicAction-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,
    field_automorphism=['-v','-w','ii*h','s','p','t'],order=4,square='h-deck involution',realized_subgroup='C4 x C3 x C3, order36',
    blocks=blocks,eigenvalue_dimensions=mult,trace=str(M.trace()),
    quotient=dict(functions=['u=v^2','z=v*w','s','p'],equations=['z^2=u*(u+1)*(u+9)','16*u*t=(u+1)*z-8*u','s^3=1/t','p^3=(2*t+1)/t'],genus=13,
        guard='Geometric freeness and function-field generation are proved separately; equations denote the normalized compact curve, not a smooth affine chart at every pole.'),
    source=dict(path=str(src.relative_to(D.parents[2])),sha256=hashlib.sha256(src.read_bytes()).hexdigest(),bytes=src.stat().st_size),
    nonclaims=['No complete144 action, integral98 matrix of phi, original18/84/134, Work2 or K3 target map is supplied.','Order4 symmetry may be abstractly known; new output is literal original field and49-form realization.'])
(D/'ns-order4-forms-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',eigenvalue_dimensions=mult,trace=str(M.trace()))),flush=True)

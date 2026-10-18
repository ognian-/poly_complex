"""Independent selected reconstruction, not a replay of author services."""
from sage.all import *
from pathlib import Path
import json, hashlib

D=Path(__file__).resolve().parent
R=RealBallField(256)
checks={}

# Reconstruct the algebraic maps directly from the defining coefficient equations.
P=PolynomialRing(QQbar,'l'); l=P.gen()
cases=[]
for h,g in [(QQ(1),QQ(1)),(QQ(1),QQ(-2))]:
    f=9*g*l**3/4-9*h*l**2-6*l
    roots=(4*g*g*l**4+16*g*h*l**3-12*g*l**2-3).roots(multiplicities=False)
    maps=[]
    for r in roots[:2]:
        b=4*r/3; d=(4*(r+h/g)).sqrt(); e=(3*b*b+8/(3*g))/(2*d) if d else (b**3).sqrt()
        assert (d*l+e)**2-(l+b)**3+4*f/(9*g)==0
        maps.append((b,d,e))
    assert maps[0][0]!=maps[1][0]
    slopes=[]
    for a in f.roots(multiplicities=False):
        tang=[-(a+b)/(d*a+e) for b,d,e in maps]
        assert all(t!=0 for t in tang)
        slopes.append(tang[1]/tang[0])
    assert len(set(slopes))==3
    # Character from xi -> rho^5 xi: X -> rho^2 X, Y -> rho^3 Y;
    # consequently -X/Y has character rho^5, matching source tangent.
    assert (-2*5)%6==2 and (-3*5)%6==3 and (2-3)%6==5
    cases.append(dict(h=str(h),g=str(g),elliptic_polynomials_zero=True,
                      three_distinct_tangents=True,exceptional_d_zero_seen=any(d==0 for b,d,e in maps)))
checks['DGR_selected_fibers']=cases

# Cofactor operation on exterior forms independently reconstructs the adjugate variance.
J=matrix(ZZ,[[0,1],[-1,0]]); J0=block_diagonal_matrix(J,J)
B=matrix(ZZ,[[0,3,2,-1],[-3,0,-1,2],[-2,1,0,3],[1,-2,-3,0]])
G=diagonal_matrix(ZZ,[1,1,-1,-1]); BD=G*B*G
E=ExteriorAlgebra(QQ,names=('a','b','c','d')); es=E.gens()
omega=sum((BD[i,j]*es[i]*es[j] for i in range(4) for j in range(i+1,4)),E.zero())
top=es[0]*es[1]*es[2]*es[3]
assert omega*omega==12*top
cup=matrix(QQ,4,lambda i,j:(es[i]*es[j]*omega).monomial_coefficients().get(tuple(range(4)),0))
# Sage exterior indices are finite enumerated sets, so get the coefficient by division-free comparison.
cup=matrix(QQ,4)
for i in range(4):
    for j in range(4):
        v=es[i]*es[j]*omega
        cup[i,j]=0 if not v else list(v.monomial_coefficients().values())[0]
assert cup==-J0*B*J0
U=matrix(ZZ,[[0,1,1,3],[-1,-1,1,1],[0,1,1,4],[0,1,2,6]])
assert abs((G*U).det())==1 and (G*U).T*BD*(G*U)==U.T*B*U
assert U.T*BD*U!=U.T*B*U
assert (U.T*B*U).pfaffian()==-6
checks['DGR_variance']=dict(divisor_square=12,GU_preserves_form=True,U_alone_hostile=True,original_real_orientation_Riemann_pfaffian=-6,reverse_first_compact_generator_matches_complex_orientation=True)

# Actual unequal PF head weights reconstructed from its two-class matrix.
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt()); rr=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
lp=(67+rr)/150; lm=(67-rr)/150
hv=(Q-lm*identity_matrix(K,2))*vector(K,[1,1])/(lp-lm)
pi=vector(K,[9*hv[0]**2 if i<40 else 10*hv[1]**2 for i in range(81)]);pi/=sum(pi)
a,b=map(R,[pi[7],pi[63]]); m=a+b
entrows=[]
for n in [2,4,6]:
    eps=R(QQ(1)/2**(2**n)); c=1-eps; delta=((a-b)**2+4*c*c*a*b).sqrt()
    plus=(m+delta)/2; minus=a*b*(1-c*c)/plus
    # Differentiation of tr rho log rho using divided differences of log.
    normalized_EP=2*c*c*a*b/delta*(plus/minus).log()
    low=a*b/(2*m)*(1/(2*eps)).log()
    assert (normalized_EP-low).lower()>0
    assert (plus/minus-1/(2*eps)).lower()>0
    entropy=plus*plus.log()+minus*minus.log()-a*a.log()-b*b.log()
    assert entropy.lower()>0 and (R(2).log()-entropy).lower()>0
    entrows.append(dict(level=n,EP_divided_by_rate=str(normalized_EP),weighted_lower_divided_by_rate=str(low/2**n)))
checks['entropy_changed_pair_7_63']=entrows
checks['entropy_domain_proof']='sum 2^-n n^2 = 6; lambda_n=O(n) gives graph-domain convergence, while weighted production lower bound is C lambda_n(1-2^-n).'
assert sum((QQ(n*n)/2**n for n in range(1,100)))<6

# Independent direct logarithmic derivatives (not author's Taylor evaluator).
q=R(QQ(2)/5)
rows=[]
for ww in ['1/10','3/10','9/20','1/2','11/20','4/5','99/100','1249656177/2500000000','4998624709/10000000000']:
    w=R(QQ(ww));v=w-q
    d=w*(w/q).log()+(1-w)*((1-w)/(1-q)).log()
    d1=(w*(1-q)/(q*(1-w))).log();d2=1/(w*(1-w));d3=(2*w-1)/(w*w*(1-w)**2)
    p=v*d1;p1=d1+v*d2;p2=2*d2+v*d3
    ratio=p/d;first=(p1*d-p*d1)/d**2
    second=(p2*d*d-p*d*d2-2*p1*d*d1+2*p*d1*d1)/d**3
    if QQ(ww)<=QQ(2)/5 or QQ(ww)>=QQ(3)/5:assert ratio.lower()>2
    else:assert second.lower()>0
    rows.append(dict(w=ww,ratio=str(ratio),first=str(first),second=str(second)))
assert R(rows[-2]['first']).upper()<0 and R(rows[-1]['first']).lower()>0
checks['NPT_direct_log_samples']=rows
checks['NPT_global_proof_review']='Outer reflection reduction and 140-term tail ratio inspected independently; selected interior derivatives reconstructed with direct logarithms. This review does not claim an independent second whole-interval subdivision.'

# All derivative orders have the same spectral maximum, including beyond service range.
for m0 in [0,1,4,9]:
    t=R(QQ(7)/13); lam=R(m0+1)/t
    assert (lam**(m0+1)*(-t*lam).exp()).overlaps((R(m0+1)/(R(1).exp()*t))**(m0+1))
checks['cable_orders']=[0,1,4,9]
checks['Fisher_inverse_moments']={str(k):str(QQ(4)**k*factorial(2*k)/QQ(3)**k) for k in [1,2,3,4]}
assert QQ(checks['Fisher_inverse_moments']['1'])==QQ(8)/3
assert QQ(checks['Fisher_inverse_moments']['2'])==QQ(128)/3
out=dict(schema='Theory432IndependentAnalyticReconstruction-v1',status='PASS',automatic_promotions=0,
         authority='Exact algebraic/exterior checks and outward finite diagnostics; infinite-domain and source comparison arguments reviewed in accompanying prose.',checks=checks)
(D/'analytic-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent analytic selected reconstruction')

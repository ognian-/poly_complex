"""Certified actual elliptic Betti labels from fixed algebraic maps.

Integrality follows from the algebraic map and the target topological basis,
not from numerical near-integrality. Arb isolates the unique possible pair.
"""
from sage.all import *
from pathlib import Path
import json, time
D=Path(__file__).resolve().parent
R=RealBallField(240); C=ComplexBallField(240); ii=C.gen(0)
cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves']
Pq=PolynomialRing(QQ,'w'); w=Pq.gen()
Pa=PolynomialRing(C,'x'); x=Pa.gen()
pol=x*(x*x-1)*(x*x-4)
zeta=QQbar.zeta(6)
Omega=R(2)/3 * R(QQ(1)/6).gamma()*R(QQ(1)/2).gamma()/R(QQ(2)/3).gamma()
z6=C(zeta)
start_time=time.time()
integrals=[]
for gap in range(4):
    roots=list(map(QQ,[-2,-1,0,1,2]))
    row=[]
    for j in range(4):
        def f(u, analytic):
            z=1-u; S=u**6+z**6; t=u**6/S
            xx=roots[gap]+t
            if analytic and not S.real()>0: return C(NaN)
            result=6*S**(-QQ(1)/3)*xx**j
            for k in range(5):
                if k not in [gap,gap+1]:
                    d=(xx-roots[k]) if k<gap else (roots[k]-xx)
                    if analytic and not d.real()>0:return C(NaN)
                    result*=d**(-QQ(5)/6)
            return result
        v=C.integral(f,0,1,abs_tol=QQ(1)/10**35,rel_tol=QQ(1)/10**40,
                     eval_limit=200000,depth_limit=80,use_heap=True)
        assert v.real().is_finite() and v.imag().contains_zero()
        row.append(v.real())
    integrals.append(row)
    print('gap',gap,'certified',time.time()-start_time,flush=True)

maps=[]; betti=[]; cache={}
for idx in [24,27,48,51]:
    d=cat[idx]; field=d['field']; key=field['g_polynomial']
    if key not in cache:
        roots=sage_eval(key,locals={'w':w}).roots(QQbar,multiplicities=False)
        # Use the inherited isolating rectangle, avoiding expensive equality
        # tests between real parts of conjugate algebraic roots during sorting.
        target=C('-0.4601204697539663','-0.1413913215758675') if idx<36 else C('-2.235733251083804','-0.1698325787354260')
        selected=[C(z)for z in roots if abs(C(z)-target).upper()<QQ(1)/10**12]
        assert len(selected)==1
        g=selected[0]
        c=(-sage_eval(field['c_equation'],locals=dict(g=g,c=C(0)))) if idx<36 else (g*g)**(QQ(1)/3)
        cache[key]=(g,c)
    g,c=cache[key]
    env=dict(g=g,c=c,ii=ii,zz3=C(QQbar.zeta(3)),rt2=C(2).sqrt(),t=x,u=Pa(0),z=Pa(1),V=Pa(0))
    q=Pa(sage_eval(d['ideal_generators'][0],locals=env)); b=-Pa(sage_eval(d['ideal_generators'][1],locals=env))
    # The exact identity and degree are completed pinned410 inputs. This new
    # interval computation consumes that identity and tests its enclosure.
    assert all(v.contains_zero()for v in (b*b-q**3-pol).list())
    h=b*q.derivative()-QQ(2)/3*q*b.derivative()
    assert all(h[j].contains_zero()for j in range(4,len(h.list())))
    M=matrix(ZZ,2,20); certs=[]
    for gap in range(4):
        endpoint=sum((C(h[j])*integrals[gap][j] for j in range(4)),C(0))
        phase=(-ii*C.pi()*QQ(5)/6*(4-gap)).exp()
        cyc=ii*(1-z6)*phase*endpoint
        for k in range(5):
            normalized=cyc*z6**k/Omega
            n=normalized.imag()/z6.imag()
            m=normalized.real()-n*z6.real()
            mi=ZZ(m.mid().round()); ni=ZZ(n.mid().round())
            if not ((m-mi).contains_zero() and (n-ni).contains_zero() and m.lower()>mi-1 and m.upper()<mi+1 and n.lower()>ni-1 and n.upper()<ni+1):
                raise ValueError('non-isolated integer lattice pair '+str((idx,gap,k,m,n)))
            M[0,5*gap+k]=mi;M[1,5*gap+k]=ni
            certs.append(dict(gap=gap,sheet=k,period_ball=str(cyc*z6**k),m_ball=str(m),n_ball=str(n),integer_pair=[int(mi),int(ni)]))
    I=matrix(ZZ,json.load(open('campaign-code/theory410/analytic/curve-ribbon-output-v1.json'))['intersection_matrix'])
    cup=-M*I.inverse()*M.T
    assert abs(cup[0,1])==6
    assert M.smith_form()[0].diagonal()[:2]==[1,1]
    maps.append(dict(catalog_index=idx,coefficient_field_guard=field,Betti_matrix=[list(map(int,v))for v in M.rows()],cup=[list(map(int,v))for v in cup.rows()],Smith_factors=list(map(int,M.smith_form()[0].diagonal()[:2])),period_certificates=certs))
    betti.extend(M.rows())
    print('map',idx,'cup',cup[0,1],time.time()-start_time,flush=True)
B=matrix(ZZ,betti)
P=matrix(ZZ,json.load(open('campaign-code/theory409/integral-history/curve-work2-v1.json'))['new_nontrivial_compact_adapter']['cycle_map'])
T=matrix(ZZ,json.load(open('campaign-code/theory409/analytic/period-transport-output-v1.json'))['deck_matrix'])
assert B.rank()==8 and B*(T**2-T+1)==0
# Unique rational comparison on the primitive sector; integral coefficients are
# a separate property, reported explicitly.
A=B.T.solve_right(P.T).T
assert A*B==P
out=dict(schema='Theory411ActualEllipticBetti-v1',status='PASS',automatic_promotions=0,
 target='Eomega: Y^2=X^3-1, differential dX/Y',target_period_basis=['Omega=(2/3)Beta(1/6,1/2)','zeta6 Omega, Im zeta6>0'],Omega_ball=str(Omega),
 target_basis_justification='The real cycle above [1,infinity] and its order-three rotate have transverse intersection one up to orientation; these two branch-pair cycles give an integral basis. Replacing zeta3 Omega by zeta6 Omega adds Omega.',
 source_basis='delta(gap,k)=edge(gap,k)-edge(gap,k+1), exact upper-bank v phase exp(i*pi*(4-gap)/6), roots -2,-1,0,1,2',
 source_integral_balls=[[str(v)for v in row]for row in integrals],maps=maps,
 combined_Betti_matrix=[list(map(int,v))for v in B.rows()],combined_Smith_factors=list(map(int,B.smith_form()[0].diagonal()[:8])),combined_cup=[[str(a)for a in row]for row in (-B*I.inverse()*B.T).rows()],
 original_P_in_four_map_rows=[[str(a)for a in row]for row in A.rows()],comparison_denominator_lcm=int(A.denominator()),
 method='Exact algebraic maps ensure each closed-cycle period belongs to the proven target period lattice; rigorous Arb enclosures isolate its unique integer coordinates. No guessed integer promotion.',
 elapsed_seconds=time.time()-start_time,native_composable=False,
 guards=['Fixed lambda0 and exact complex place only; no generic-family elliptic map asserted.','Original P target normalization remains an explicitly declared CM complex basis, separate from mixed Eplus compiler marking.','No full134/higher-cochain/residue comparison follows from these curve H1 matrices.'])
(D/'elliptic-betti-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual80periodlabels; index',out['combined_Smith_factors'],'P denominator',A.denominator(),flush=True)

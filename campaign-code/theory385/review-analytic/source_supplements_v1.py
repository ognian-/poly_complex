"""Direct source/receiver probes missing from the primary action templates.

Sage exact algebra and directed enclosures; advisory only. No source is changed.
"""
from pathlib import Path
import sys,json,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
sys.path.insert(0,str(ROOT/'campaign-code/theory385/analytic'))
from common_v1 import *
from sage.all import matrix,vector,identity_matrix,PolynomialRing,QQbar,I

def deficit(s,e,r):
    a=ri(Q(14979762847,10**10));b=(3-a)/2;ds=[a,b,b];sig=[ri(s),2-ri(s)]
    def relative_entropy(t):
        d=[1+t*(z-1) for z in ds];ee=t*ri(e)
        x=d[1]*sig[0];y=d[2]*sig[1];rad=((x-y)**2+4*ee**2).sqrt()
        lp=(x+y+rad)/2;lm=(x+y-rad)/2
        return sum(z*z.log() for z in d)/3+(lp*lp.log()+lm*lm.log()-x*x.log()-y*y.log())/6
    D=relative_entropy(R(1))-relative_entropy(ri(r))
    H=sum((z-1)**2 for z in ds)/3+ri(e)**2*(sig[0].log()-sig[1].log())/(3*(sig[0]-sig[1]))
    Bdef=(1-ri(r)**2)*H
    Cbound=R(2);margin=D-Bdef/(2*Cbound)
    assert margin.lower()>0
    return dict(ancilla_weight=str(s),amplitude=str(e),channel_factor=str(r),C=2,
                entropy_defect=enc(D),BKM_defect=enc(Bdef),comparison_margin=enc(margin),
                domination_proof='sigma^-1/2 rho sigma^-1/2 <= (max d + e/min sigma) I <2I',
                positivity_proof='2x2 determinant b^2 s(2-s)-e^2>0; other diagonal blocks positive',
                tangent_limit='Delta_T(t)/t^2 -> (1-r^2)H_sigma(A)/2 by analytic log on faithful finite matrices')

def graph():
    # sqrt(14 sigma)=diag(1,2,3); rational scaling avoids opaque floating roots.
    sq=[1,2,3];S=matrix(QQ,[[1,Q(1,2),0],[Q(1,2),Q(5,4),Q(1,3)],[0,Q(1,3),Q(10,9)]])
    assert all(S[:j,:j].det()>0 for j in range(1,4))
    es=[(0,1),(1,2),(0,2)];Vs=[];D=matrix(QQ,3,3,[sq[i] if i==j else 0 for i in range(3) for j in range(3)])
    for j,k in es:
        V=matrix(QQ,3);V[j,k]=sq[j];V[k,j]=sq[k];Vs.append(V)
        assert V*D==D*V.transpose()
    B0=sum((S[a,b]*Vs[a].transpose()*Vs[b] for a in range(3) for b in range(3)),matrix(QQ,3))/14
    H=matrix(QQbar,3)
    for j in range(3):
        for k in range(3):
            if j!=k:H[j,k]=QQbar(I)*QQ(1)/2*QQ(sq[k]-sq[j])/QQ(sq[k]+sq[j])*B0[j,k]
    def L(X):return (B0*X+X*B0)/2-sum((S[a,b]*Vs[a].transpose()*X*Vs[b] for a in range(3) for b in range(3)),matrix(QQbar,3))/14-QQbar(I)*(H*X-X*H)
    basis=[]
    for j in range(3):
        for k in range(3):
            X=matrix(QQbar,3);X[j,k]=1;basis.append(X)
    def inner(X,Y):return (D*X.conjugate_transpose()*D*Y).trace()/14
    assert L(identity_matrix(QQbar,3))==0
    assert all(inner(X,L(Y))==inner(L(X),Y) for X in basis for Y in basis)
    hostile=matrix(QQ,[[1,2],[2,1]])
    assert hostile.det()==-3
    return dict(real_PSD_matrix=[list(map(str,row)) for row in S.rows()],principal_minors=[str(S[:j,:j].det()) for j in range(1,4)],edge_modular_relations_verified=3,KMS_equalities_verified=81,unital_generator=True,hostile_indefinite_matrix_determinant='-3',base_constants_and_original_graph_adapter='not supplied; no source MLSI or CMLSI bound transported')

def corners():
    # E81 twirls first M3: E(E_ij tensor E_ab)=delta_ij I3/3 tensor E_ab.
    # Work over all 81 complex matrix units, preserving actual second M3.
    E=matrix(QQ,81)
    idx=lambda i,a,j,b:(3*i+a)*9+(3*j+b)
    for i in range(3):
        for j in range(3):
            for a in range(3):
                for b in range(3):
                    if i==j:
                        for k in range(3):E[idx(k,a,k,b),idx(i,a,j,b)]=Q(1,3)
    C0=identity_matrix(QQ,81)-E
    assert E*E==E and E.rank()==9 and C0.rank()==72
    # A positive nontracial faithful ancilla makes cross-ancilla modes noncommuting.
    sig=[Q(1,6),Q(1,3),Q(1,2)]
    noncommuting=0;centered_cross=0
    for i in range(3):
        for j in range(3):
            for a in range(3):
                for b in range(3):
                    if i!=j:
                        centered_cross+=1
                        if sig[a]!=sig[b]:noncommuting+=1
    return dict(matrix_unit_count=81,E81_rank=9,centered_complex_dimension=72,
        kernel='I3 tensor M3 exactly; diagonal ancillary zero directions are retained',
        centered_cross_first_factor_units=centered_cross,noncommuting_centered_cross_units=noncommuting,
        other_centered_units='18 traceless first-diagonal combinations tensor the nine second-factor units',
        generator='A=lambda(I-E81); every centered mode eigenvalue lambda=Psi(3q)>0',
        BKM_guard='faithful reference I3 tensor diag(1/6,1/3,1/2); its divided differences are strictly positive',
        accessible_path='sigma+epsilon X for any self-adjoint centered X and |epsilon|<min(sigma)/||X||',
        hostile='Dropping E81 would turn nine exact zero directions into spurious positive modes',
        complete_ancillary_optimization=False,arbitrary_corner_source_stabilization=False)

def atomic_thorin():
    # u2: original log LT exponent integral exp(-y)log(1+3s/(4y^2))dy.
    rows=[]
    for s in [Q(1,2),Q(3,2)]:
        eps=Q(1,256);top=Q(16);n=16;lo=eps;low=R(0);high=R(0);atom=R(0);atoms=[]
        while lo<top:
            hi=min(2*lo,top);step=(hi-lo)/n
            for j in range(n):
                l=lo+j*step;r=l+step;m=(l+r)/2;w=(-ri(l)).exp()-(-ri(r)).exp()
                f=lambda y:(1+ri(3*s/(4*y*y))).log()
                low+=w*f(r);high+=w*f(l);atom+=w*f(m);atoms.append((str(m),enc(w)))
            lo=hi
        tail=ri(eps)*((1+ri(3*s/(4*eps*eps))).log()+2)+ri(3*s/(4*top*top))*(-ri(top)).exp()
        err=high-low+tail
        assert low.lower()>0 and atom.lower()>low.lower() and atom.upper()<high.upper()
        rows.append(dict(damping=str(s),positive_atom_count=len(atoms),atomic_exponent=enc(atom),original_exponent_enclosure=[enc(low)[0],enc(high+tail)[1]],exponent_error_bound=enc(err),Laplace_error_bound=enc(err),near_zero_plus_far_tail_bound=enc(tail),atoms_sha256=hashlib.sha256(json.dumps(atoms,sort_keys=True).encode()).hexdigest()))
    # Exact chart collisions; full vector equality is needed for fusion.
    scales=[(Q(1),Q(2)),(Q(1),Q(3))];alphas=[Q(1,3),Q(2,3)]
    c=[Q(1),Q(2)];q=lambda v:sum(x*y for x,y in zip(c,v))
    assert q(scales[0])!=q(scales[1])
    return dict(probes=rows,source_parameter='positive scale s=3/(4y^2), not rate',
        atom_fusion='alpha delta_s + beta delta_s=(alpha+beta)delta_s exactly',
        permutation='canonical full-vector weighted measure unchanged under permutation',
        equal_first_coordinate_hostile=dict(scales=[list(map(str,z)) for z in scales],first_coordinates_equal=True,probe_dot_products=[str(q(z)) for z in scales],full_atoms_distinct=True),
        constrained_Hessian='For a fixed distinct support and positive weights, the negative log-Laplace exponent is linear in weights; its weight Hessian is identically zero. This is not the MSDE or Fisher Hessian and gives no parameter-identification theorem.',
        intrinsic_original_law_identified=False,MSDE_envelope_Hessian_and_consistency='pending for an actual specified objective')

def contact_curvature():
    # Orthonormal frame [e1,e2]=k e3, g=h(dx²+dy²)+4/h alpha², k=2 h^-3/2.
    T=PolynomialRing(QQ,'k');k=T.gen()
    c=lambda i,j,l:k if (i,j,l)==(0,1,2) else -k if (i,j,l)==(1,0,2) else T(0)
    G=[[[ (c(i,j,l)-c(j,l,i)+c(l,i,j))/2 for l in range(3)]for j in range(3)]for i in range(3)]
    curv=lambda i,j,l,m:sum(G[j][l][a]*G[i][a][m]-G[i][l][a]*G[j][a][m]-c(i,j,a)*G[a][l][m] for a in range(3))
    Ric=matrix(T,[[sum(curv(i,j,l,i) for i in range(3)) for l in range(3)]for j in range(3)])
    assert Ric==matrix.diagonal([-k*k/2,-k*k/2,k*k/2])
    DR=[[[ -sum(G[a][i][b]*Ric[b,j]+G[a][j][b]*Ric[i,b] for b in range(3)) for j in range(3)]for i in range(3)]for a in range(3)]
    D2=[[[[-sum(G[a][b][v]*DR[v][i][j]+G[a][i][v]*DR[b][v][j]+G[a][j][v]*DR[b][i][v] for v in range(3)) for j in range(3)]for i in range(3)]for b in range(3)]for a in range(3)]
    grad=sum(v*v for a in DR for b in a for v in b);hess=sum(v*v for a in D2 for b in a for z in b for v in z)
    sc=Ric.trace();norm=sum(v*v for v in Ric.list());a2=(3*sc*sc+6*norm)/360
    assert a2==7*k**4/480
    return dict(Ricci_diagonal=list(map(str,Ric.diagonal())),scalar_curvature=str(sc),gradient_Ricci_squared=str(grad),Hessian_Ricci_squared=str(hess),
        heat_a2_over_volume=str(a2),source_a3_derivative_term_over_volume=str(-grad/840),source_a4_derivative_term_over_volume=str(hess/15120),
        metric='g_h=h(dx²+dy²)+4/h(dc-xdy)², original fixed central period1',structure_coefficient='k=2 h^-3/2',geometric_volume='2 sqrt(h)',
        central_closed_geodesic_length='2/sqrt(h); hence systole<=2/sqrt(h), without asserting global shortest equality',
        changed_h={'4':{'k':'1/4','central_length':'1','volume':'4','a2_over_volume':'7/122880'},'16':{'k':'1/32','central_length':'1/2','volume':'8','a2_over_volume':'7/503316480'}},
        heat_source_remaining='Full P3 and P4 curvature contractions and the source global assumptions remain unsupplied; no three-coefficient dichotomy is imported',
        hostile='A2 density and integrated a2 differ by the actual moving geometric volume; conditional spectral normalization is neither one')

def separated_gap():
    # h>=2 lies beyond hc=sqrt(4-2/pi), so the positive lowest gap is toral.
    rows=[]
    for h in [2,3]:
        tor=4*R.pi()**2/h;cen=R.pi()**2*h+2*R.pi()/h
        assert (cen-tor).lower()>0
        rows.append(dict(h=h,central_minus_toral=enc(cen-tor),toral_second_h_derivative=enc(8*R.pi()**2/h**3),physical_time_first_derivative=enc(-16*R.pi()**2/h**4)))
    return dict(probes=rows,full_clock_convexity='For lambda=c/h, d²Psi(lambda)/dh²=(c/h³)[2Psi_prime(lambda)+lambda Psi_second(lambda)]>0, since the original positive Thorin integrand is (lambda+2r)/(lambda+r)^2.',
        source_guard='Source concavity in its native Robin parameter does not become concavity in original contact h. Even the first partial sum is strictly convex here.',
        source_parameter_map_supplied=False,global_crossing_C1=False)

def deck_partition():
    # Six equal subintervals encode the actual scalar invariant-direction Z3 action.
    f=[Q(1)]*3+[Q(0)]*3
    E=lambda a:[sum(a[(j+k)%6] for k in [0,2,4])/3 for j in range(6)]
    P2=lambda a:[sum(a[:3])/3]*3+[sum(a[3:])/3]*3
    left=P2(E(f));right=E(P2(f));assert left!=right
    P3=lambda a:[sum(a[2*(j//2):2*(j//2)+2])/2 for j in range(6)]
    for i in range(6):
        a=[Q(int(j==i)) for j in range(6)];assert E(P3(a))==P3(E(a))
    return dict(mesh2_P_E=list(map(str,left)),mesh2_E_P=list(map(str,right)),mesh2_commutator_at_first_interval=str(left[0]-right[0]),mesh3_commutes_on_six_cell_basis=True,
        interpretation='Uniform N-cube averaging generally lacks exact deck-equivariance unless N is divisible by3. The refining normal CP estimates do not require equivariance; an E81-compatible comparison should use the aligned N=3k family and verify the matrix twirl too.',
        exact_multiplicativity='For heat-smoothed nontrivial projection b, S(b)-S(b)^2>0 at positive time; aligned deck symmetry does not turn the CP return into a star homomorphism.',full_Clifford_return_still_pending=True)

out=dict(schema='Theory385AnalyticDirectSourceSupplements-v1',action4=dict(defect_probes=[deficit(Q(1,3),Q(1,50),Q(2,3)),deficit(Q(2,3),Q(1,100),Q(1,3))],graph_guards=graph()),action5=corners(),action7=separated_gap(),action29=atomic_thorin(),action38=contact_curvature(),action45=deck_partition(),automatic_promotions=0,source_mirror_read_only=True)
(P/'direct-source-supplements-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS direct source4/5/7/29/38/45 receiver computations')

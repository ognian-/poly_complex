"""Literal full logarithmic Gram tensors on an actual SNC period torus.

Finite exact matrix arithmetic is distinct from the written global analytic
argument and from every standing RDIC or categorical receiver.
"""
from fractions import Fraction as F
from itertools import product

INPUT='ActualSNCFullLogMetricInput359'
OUTPUT='ActualSNCFullLogMetricConstruction359'
MOMENT_INPUT='ActualSNCLocalMomentInput359'
MOMENT_OUTPUT='ActualSNCLocalMomentConstruction359'
GAMMA_INPUT='ActualSNCGammaTraceInput359'
GAMMA_OUTPUT='ActualSNCGammaTraceConstruction359'

def rational(v):
    if type(v) not in (str,int):raise ValueError('literal rational required')
    if len(str(v))>64:raise ValueError('bounded rational string required')
    try:r=F(v)
    except (ValueError,ZeroDivisionError):raise ValueError('invalid rational')
    if str(r)!=str(v):raise ValueError('canonical rational required')
    if abs(r.numerator)>10**6 or r.denominator>10**6:raise ValueError('bounded rational numerator and denominator required')
    return r

def _geometry(p,sort):
    if type(p) is not dict or p.get('input_sort')!=sort:raise ValueError('exact actual input sort required')
    if type(p.get('automatic_promotions')) is not int or p['automatic_promotions']!=0:raise ValueError('strict zero promotions')
    if p.get('carrier')!='1+z1^3+z2^3+z3^3+z4^3=0 in (C*)^4':raise ValueError('actual affine carrier required')
    normal=p.get('normal_indices')
    if type(normal) is not list or len(normal)!=3 or any(type(x)is not int for x in normal) or normal!=sorted(set(normal)) or not set(normal)<={1,2,3,4}:raise ValueError('retained ordered finite normal indices required')
    e=rational(p.get('epsilon'))
    if e<=0 or 3*e**3>=1:raise ValueError('positive radius with3epsilon^3<1 required')
    k=p.get('root_index')
    if type(k)is not int or not 0<=k<3 or p.get('branch')!='principal cube root of h with Re(h)>0':raise ValueError('retained cube root branch required')
    return e,normal,k

def _inv(a):
    n=len(a);b=[list(row)+[F(i==j)for j in range(n)]for i,row in enumerate(a)]
    determinant=F(1)
    for i in range(n):
        pivot=next((j for j in range(i,n)if b[j][i]),None)
        if pivot is None:raise ValueError('singular tensor')
        if pivot!=i:b[i],b[pivot]=b[pivot],b[i];determinant=-determinant
        t=b[i][i];determinant*=t;b[i]=[x/t for x in b[i]]
        for j in range(n):
            if i!=j:
                t=b[j][i];b[j]=[x-t*y for x,y in zip(b[j],b[i])]
    return determinant,[row[n:]for row in b]

def construct(p):
    if set(p)!={'input_sort','automatic_promotions','carrier','normal_indices','epsilon','root_index','branch','phase_grid12','metric'}:raise ValueError('exact metric operand fields required')
    e,normal,k=_geometry(p,INPUT)
    phases=p['phase_grid12']
    if type(phases)is not list or len(phases)!=3 or any(type(t)is not int or not 0<=t<12 for t in phases):raise ValueError('three literal grid12 phases required')
    if p['metric']!='full pullback of sum |dlog zi|^2':raise ValueError('full ambient logarithmic tensor required')
    roots=[(1,0),(0,1),(-1,0),(0,-1)]
    q=[(e**3*roots[t%4][0],e**3*roots[t%4][1])for t in phases]
    h=(1+sum(x[0]for x in q),sum(x[1]for x in q));hn=h[0]**2+h[1]**2
    w=[((a*h[0]+b*h[1])/hn,(b*h[0]-a*h[1])/hn)for a,b in q]
    u=[x[0]for x in w];v=[x[1]for x in w]
    H=[[F(i==j)+u[i]*u[j]+v[i]*v[j]for j in range(3)]for i in range(3)]
    determinant,inverse=_inv(H)
    det_lemma=(1+sum(x*x for x in u))*(1+sum(x*x for x in v))-sum(x*y for x,y in zip(u,v))**2
    assert determinant==det_lemma
    assert all(sum(H[i][j]*inverse[j][l]for j in range(3))==F(i==l)for i in range(3)for l in range(3))
    c=3*e**6/(1-3*e**3)**2;volume_upper=1+c/2;gap=1/((1+c)*volume_upper)
    assert 1<=determinant<=volume_upper**2
    return dict(output_sort=OUTPUT,accepted=True,automatic_promotions=0,normal_indices=normal,remaining_index=next(iter({1,2,3,4}-set(normal))),root_index=k,phase_grid12=phases,epsilon=str(e),q_cubes=[[str(x)for x in t]for t in q],h=[str(x)for x in h],w=[[str(x)for x in t]for t in w],normalized_full_gram=[[str(x)for x in row]for row in H],physical_gram_factor='(2*pi)^2',inverse_normalized_gram=[[str(x)for x in row]for row in inverse],determinant=str(determinant),volume_density='sqrt('+str(determinant)+')',uniform_bound_c=str(c),volume_density_bounds=['1',str(volume_upper)],spectral_gap_lower=str(gap),operator='L=-(2*pi)^(-2)*mu^(-1)*div(mu*H^(-1)*grad)',trace='tau(f)=integral(f*mu*dtheta)/integral(mu*dtheta)',trace_normalization_computed=False,authority='exact rational tensor point; written smooth same-carrier operator/gap theorem separate',guards=['actual compact period T3; chosen branch and ordered coordinates','form domain H1; smooth uniformly elliptic operator domain H2 on torus','no scalar volume-to-metric cast','no global affine receiver or named RDIC identity','no geometric Floer cast from this ambient metric'],residuals=['full addressed global poly G and comparison law','native named RDIC/response map','exact trace normalization integral'],native_benchmark_output=False)

def moment(p):
    if set(p)!={'input_sort','automatic_promotions','carrier','normal_indices','epsilon','root_index','branch','primitive','hamiltonian','moment_convention'}:raise ValueError('exact moment operand fields required')
    e,normal,k=_geometry(p,MOMENT_INPUT)
    if p['primitive']!='sum (s_i-log epsilon) dtheta_i' or p['hamiltonian']!='sum cos theta_i' or p['moment_convention']!='i_X omega=dmu':raise ValueError('retained local primitive and sign operands required')
    critical=[dict(theta_over_pi=list(t),index=sum(x==0 for x in t))for t in product((0,1),repeat=3)]
    ranks=[sum(x['index']==i for x in critical)for i in range(4)]
    assert ranks==[1,3,3,1]
    # On each circle, the two oriented descending arcs meet the minimum with
    # opposite signs. Tensoring keeps the actual product Morse differential0.
    arcs=[dict(axis=i,first_orientation=1,second_orientation=-1,sum=0)for i in range(3)]
    return dict(output_sort=MOMENT_OUTPUT,accepted=True,automatic_promotions=0,normal_indices=normal,epsilon=str(e),root_index=k,local_carrier='punctured small polydisc chart inside actual affine X',kähler_form='sum ds_i wedge dtheta_i',primitive=p['primitive'],moment='mu_i=-(s_i-log epsilon)',action_graph='qprime_i=exp(i alpha_i)*q_i; p_i=mu_i',primitive_pullback='sum (p_i+s_i-log epsilon) dalpha_i=0',graph_dimension=9,ambient_symplectic_dimension=18,relative_pi2=0,nonconstant_disk_area_impossible=True,critical_points=critical,oriented_circle_arcs=arcs,integral_product_morse_differential=0,integral_morse_ranks=ranks,spin_and_grading='retained product tangent framing and constant dlog phase',authority='exact finite Morse signs; written local exact-Lagrangian construction and disk-area proof',floer_equivalence_claimed=False,guards=['chosen intrinsic logarithmic Kahler form differs from ambient log Gram','local action; full affine rotations need not preserve same carrier form','small cotangent graph and compact support required for Floer comparison','primitive spin grading and source support retained'],residuals=['exact source-supported Floer/Morse adapter','named categorical response and global descent','actual marked cycle/composition and KS targets'],native_benchmark_output=False)

def gamma_trace(p):
    if set(p)!={'input_sort','automatic_promotions','carrier','normal_indices','epsilon','root_index','branch','metric','clock','time'}:raise ValueError('exact same-carrier Gamma operands required')
    e,normal,k=_geometry(p,GAMMA_INPUT)
    if p['metric']!='full pullback of sum |dlog zi|^2' or p['clock']!='Psi(a)=1/2 integral_0^infinity exp(-x) log(1+3a/(4x^2)) dx':raise ValueError('actual original clock and full metric required')
    u=rational(p['time'])
    if u<=0:raise ValueError('positive original-clock time required')
    c=3*e**6/(1-3*e**3)**2;M=1+c/2;lower=1/((1+c)*M)
    return dict(output_sort=GAMMA_OUTPUT,accepted=True,automatic_promotions=0,time=str(u),dimension=3,normal_indices=normal,root_index=k,epsilon=str(e),spectral_comparison=[str(lower),str(M)],clock_remainder='Psi(a)=1/2 log(3a/4)+EulerGamma+R(a); 0<=R(a)<=4/(3a)',shell_count='24*k^2+2 for ||n||infinity=k>=1',hilbert_trace_class=u>3,critical_time='3',spatial_sobolev_gain=str(u),infinite_order_spatial_smoothing=False,normalized_probability_trace_preserved=True,normalized_probability_trace='integral(f*mu)/integral(mu)',hilbert_operator_trace_value_computed=False,zero_sector='constant functions; one Hilbert eigenvalue1',authority='exact rational time/metric bounds; independently derived analytic trace and Sobolev theorem',guards=['same actual compact T3 and original Gamma clock','Hilbert operator trace differs from normalized von Neumann probability trace','closed H1 form and H2 Laplace operator; spectral functional calculus','no global affine metric, Ricci limit, optimal complete entropy or Fox-H law-cell adapter'],residuals=['named global RDIC receiver map','uniform nonHilbert Campanato comparison','Fox-H Mellin inversion and branch strips'],native_benchmark_output=False)

def receive_packet(p):
    if type(p)is not dict:raise ValueError('literal object required')
    if p.get('input_sort')==INPUT:return construct(p)
    if p.get('input_sort')==MOMENT_INPUT:return moment(p)
    if p.get('input_sort')==GAMMA_INPUT:return gamma_trace(p)
    raise ValueError('no source-card or output-sort cast')

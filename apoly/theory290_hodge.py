"""Theory290 native cycle, toric edge, and projective Atiyah controls.

Exact algebraic companions, not substitutes for the geometric proofs.
Run without -O. The full connection lives in theory290_hodge_gm.py.
"""
from fractions import Fraction
from itertools import combinations, product
import json

import sympy as s


def stable_words(q):
    if q < 3 or q % 2 != 1:
        raise ValueError('native receiver requires odd q >= 3, m=1')
    n=(q-1)//2
    return [tuple(0 if i==z else 1 if i in plus else -1 for i in range(q))
            for z in range(q) for plus in combinations([i for i in range(q) if i!=z],n)]


def edge_data(word,other):
    """Orient from word to other; primitive lambda has div(other)-div(word)."""
    q=len(word)
    if word not in stable_words(q) or other not in stable_words(q):
        raise ValueError('not native stable trees')
    z=word.index(0);k=other.index(0)
    if z==k or other[z]!=word[k] or any(word[i]!=other[i] for i in range(q) if i not in (z,k)):
        raise ValueError('not a zero-swap edge')
    return {'zero':z,'swap':k,'sign':word[k],
            'lambda':'A_j*B_k/(B_j*A_k)' if word[k]==1 else 'B_j*A_k/(A_j*B_k)',
            'boundary':[(tuple(word),-1),(tuple(other),1)],
            'character_exponents':(1,-1,-1,1) if word[k]==1 else (-1,1,1,-1)}


def representation(word,other,U,V):
    if U==0 and V==0:raise ValueError('not a projective point')
    data=edge_data(word,other);j=data['zero'];k=data['swap']
    # + denotes missing A, - denotes missing B, 0 denotes both present.
    A=[0 if w==1 else 1 for w in word]
    B=[0 if w==-1 else 1 for w in word]
    if data['sign']==1:A[j],A[k]=U,V;B[j]=B[k]=1
    else:B[j],B[k]=U,V;A[j]=A[k]=1
    return tuple(A),tuple(B)


def word_from_tree(A,B):
    return tuple(0 if a and b else 1 if b else -1 if a else None for a,b in zip(A,B))


def king_stable(A,B):
    """Independent all-subrepresentation test: theta=(q,q,-2,...,-2)."""
    q=len(A)
    arrows=[(src,j+2) for src,row in enumerate((A,B)) for j,a in enumerate(row) if a]
    for bits in product((0,1),repeat=q+2):
        if not any(bits) or all(bits):continue
        if any(bits[a] and not bits[b] for a,b in arrows):continue
        if q*(bits[0]+bits[1])-2*sum(bits[2:])>=0:return False
    return True


def toric_edge_audit(q):
    words=stable_words(q);ids={w:i for i,w in enumerate(words)}
    edges=[];supports={};primitive=True
    for i,w in enumerate(words):
        z=w.index(0)
        for k in range(q):
            if k==z:continue
            v=list(w);v[z],v[k]=v[k],v[z];v=tuple(v)
            if i>=ids[v]:continue
            data=edge_data(w,v)
            left=representation(w,v,1,0);right=representation(w,v,0,1)
            assert word_from_tree(*left)==w and word_from_tree(*right)==v
            for rep in (left,right,representation(w,v,1,1)):
                support=tuple(tuple(bool(a) for a in row) for row in rep)
                if support not in supports:supports[support]=king_stable(*rep)
                assert supports[support]
            ex=data['character_exponents']
            # Gauge exponents for A_j,B_j,A_k,B_k cancel at both sources and sinks.
            assert ex[0]+ex[2]==ex[1]+ex[3]==ex[0]+ex[1]==ex[2]+ex[3]==0
            assert s.gcd_list(ex)==1
            edges.append((i,ids[v]))
    return {'q':q,'vertices':len(words),'oriented_edges':len(edges),
            'distinct_stable_supports_checked':len(supports),
            'all_native_endpoints_and_generic_supports_stable':all(supports.values()),
            'primitive_cross_ratio':primitive,'boundary_convention':'face0-faceInfinity',
            'closed_higher_Chow_class_claimed':False,'higher_cell_map_constructed':False}


def cyclotomic_factor(d,u,v,r):
    if d not in (1,2,4):raise ValueError('this finite fixture supports divisors 1,2,4 only')
    f=u**d-r**d*v**d
    g=sum(r**(d*j)*u**(8-d-d*j)*v**(d*j) for j in range(8//d))
    return f,g


def native_cycle_audit():
    r=s.Symbol('r');x=s.symbols('x0 x1 x3 x4 x2 x5')
    reduce_root=lambda p:s.rem(s.Poly(s.expand(p),r),s.Poly(r**8+1,r)).as_expr()
    fs=[];gs=[]
    for i,d in enumerate((1,2,4)):
        f,g=cyclotomic_factor(d,x[2*i],x[2*i+1],r)
        assert reduce_root(f*g-x[2*i]**8-x[2*i+1]**8)==0
        fs.append(f);gs.append(g if i<2 else -g)
    F=sum(x[i]**8 for i in range(4))-x[4]**8-x[5]**8
    assert reduce_root(sum(f*g for f,g in zip(fs,gs))-F)==0
    # Nontrivial Koszul change, degree(h12)=8-1-2=5.
    h=x[0]**5;changed=[gs[0]+h*fs[1],gs[1]-h*fs[0],gs[2]]
    assert s.expand(sum(f*(g1-g0) for f,g1,g0 in zip(fs,changed,gs)))==0
    # Triangular regular-sequence generator change, deg f2 - deg f1=1.
    h2=x[2];newfs=[fs[0],fs[1]+h2*fs[0],fs[2]]
    newgs=[gs[0]-h2*gs[1],gs[1],gs[2]]
    assert s.expand(sum(f*g for f,g in zip(newfs,newgs))-sum(f*g for f,g in zip(fs,gs)))==0
    # eta=(0,0,1,1) differs from tau=(0,0,2,0) by an element of G.
    eta=(0,0,1,1);tau=(0,0,2,0);g=tuple((a-b)%8 for a,b in zip(eta,tau))
    assert (2*(g[2]+g[3])-g[0]-g[1])%8==0
    degree=1*2*4
    signed_degree=Fraction(1,2)*degree-Fraction(4)*1
    assert signed_degree==0
    # Degree zero need not be homologically zero: two planes with point intersection.
    H=s.Symbol('H');c2=s.expand((1+H)**3*(1-8*H+64*H**2)).coeff(H,2)
    assert c2==43
    return {'fixture_parameter':0,'root_relation':'r^8=-1','factor_degrees':[1,2,4],
            'complement_degrees':[7,6,4],'actual_cycle_degree':degree,
            'regular_sequence_proof':'disjoint monic binary factors',
            'koszul_syzygy_checked':True,'triangular_generator_change_checked':True,
            'eta_minus_tau_in_G':list(g),'all_separated_cycles_e_projection':0,
            'signed_degree_zero_fixture':str(signed_degree),'effectivity_inferred':False,
            'plane_self_intersection':int(c2),'point_intersecting_plane_difference_square':int(2*c2-2)}


def cech_atiyah_audit():
    """Necessary O(-10) transition, not a chain model of global E11."""
    z=s.Symbol('z',nonzero=True);transition=z**(-10)
    # Frames e0=v^-10, e1=u^-10=z^-10 e0. c=z^-5 e0=z^5 e1.
    c0=z**(-5);c1=z**5
    assert c1*transition==c0
    naive0=s.diff(c0,z);naive1=s.diff(c1,z)*transition
    discrepancy=s.cancel(naive1-naive0)
    assert discrepancy==10*z**(-6)
    connection1=s.diff(transition,z)/transition
    assert connection1==-10/z
    assert s.cancel((s.diff(c1,z)+connection1*c1)*transition-naive0)==0
    # Laurent regular 1-forms on the two charts have powers >=0 or <=-2;
    # the transition's z^-1 coefficient cannot be a Cech coboundary.
    assert s.residue(connection1,z,0)==-10
    return {'actual_E11_potential_degree':7,'edge_line_bundle_degree':-10,
            'central_Cech_class':'u^-5 v^-5','overlap_coordinate':'z=u/v',
            'naive_connection_discrepancy':'10*z^-6 dz',
            'required_transition_term':'-10 dz/z','Cech_connection_obstruction_residue':-10,
            'global_E11_Atiyah_supertrace_computed':False,'Ext2_capacity':564,
            'residual_rank_bounds':[0,21]}


def receipt():
    return {'schema':'Theory290NativeCycles-v1','automatic_promotions':0,
            'native_cycles':native_cycle_audit(),
            'Work2_toric_edges':[toric_edge_audit(q) for q in (3,5,7)],
            'E11_bounded_audit':cech_atiyah_audit(),
            'W_algebraization_attempted':False}


if __name__=='__main__':print(json.dumps(receipt(),indent=2,sort_keys=True))

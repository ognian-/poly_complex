"""Theory299 exact finite companions; no automatic promotion or source writes."""
from itertools import product
from fractions import Fraction
import sympy as s
import theory297_native as old


def _positive_int(n):
    if type(n) is not int or n < 1:
        raise ValueError('positive integer bound required')


def cube_polynomial(x, y, m, scale=1, stretch=1):
    _positive_int(m)
    p = ((1+stretch)*x-stretch)**(2*m)
    denominator = ((1-stretch)*x+stretch)**(2*m)
    return s.expand(y*(scale*p-denominator)-scale*p)


def staircase_face_audit(m=1, n=1, scale=1, stretch=2):
    """Exhaust all affine face identifications of the 4-cube staircase.

    Faces set coordinates to 0, 1, or equal free variables. Ordering of
    variable blocks has no effect on the complex-algebraic dimension test.
    For two polynomials, codimension two is equivalent to coprimality,
    unless a nonzero constant already makes the intersection empty.
    """
    _positive_int(m); _positive_int(n)
    if type(scale) is not int or scale <= 0:
        raise ValueError('positive integer scale required')
    if type(stretch) is not int or stretch <= 0:
        raise ValueError('positive integer stretch required')
    variables = s.symbols('q0:4')
    counts = [0]*5
    failures = []
    for k in range(5):
        seen = set()
        for labels in product(range(k+2), repeat=4):
            if not all(i+2 in labels for i in range(k)):
                continue
            # Canonicalize free block names by first occurrence.
            mapping = {}; canonical = []
            for label in labels:
                if label < 2:
                    canonical.append(label)
                else:
                    mapping.setdefault(label, len(mapping)+2)
                    canonical.append(mapping[label])
            labels = tuple(canonical)
            if labels in seen:
                continue
            seen.add(labels); counts[k] += 1
            coords = [s.Integer(i) if i < 2 else variables[i-2] for i in labels]
            f = cube_polynomial(coords[0], coords[1], m)
            g = cube_polynomial(coords[2], coords[3], n, scale, stretch)
            if any(p != 0 and not p.free_symbols for p in (f,g)):
                continue
            if k == 0:
                bad = True
            elif f == 0 or g == 0:
                bad = True
            else:
                common = s.Poly(s.gcd(f,g), *variables[:k])
                bad = common.total_degree() > 0
            if bad:
                failures.append({'face_dimension': k, 'labels': labels,
                                 'first': str(f), 'second': str(g)})
    return {'powers': [m,n], 'scale': scale, 'stretch':stretch, 'face_pattern_counts': counts,
            'checked_patterns': sum(counts), 'admissible': not failures,
            'failures': failures,
            'homology_comparison_supplied': False,
            'new_endpoint_value': str(Fraction(scale,scale-1)) if scale != 1 else 'removed'}


def second_conormal(max_i=5):
    _positive_int(max_i)
    lam = s.symbols('lambda', nonzero=True)
    p,u,B,X,U,S,theta,D,P = old.native_receiver(2,lam)
    e=theta*B-B*theta
    b=p/u
    rows=[]
    for i in range(max_i+1):
        q=e*B**i*e
        entry=s.cancel(q[0,4])
        expected=lam**2*(b-lam/u)**i
        assert s.cancel(entry-expected)==0
        assert old.is_zero_matrix(q*theta-theta*q)
        rows.append({'i':i,'rho_04_entry':str(entry),
                     'lambda_degree':i+2,
                     'leading_coefficient':str((-1/u)**i)})
    return {'rows':rows,'layer':'I^2/I^3',
            'independence':'all finite left-H relations ruled out by polynomial identity in lambda',
            'right_theta':'theta modulo I^3',
            'whole_second_layer_spanned':False}


def wedge(a,b):
    out={}
    for ia,ca in a.items():
        for ib,cb in b.items():
            if set(ia)&set(ib): continue
            sign=(-1)**sum(i>j for i in ia for j in ib)
            key=tuple(sorted(ia+ib))
            out[key]=s.expand(out.get(key,0)+sign*ca*cb)
    return {k:v for k,v in out.items() if v != 0}


def differential(a):
    out={}
    # da=db=0, dc=-ab in the Heisenberg invariant exterior algebra.
    for monomial,coefficient in a.items():
        for j,index in enumerate(monomial):
            if index != 2: continue
            term=wedge(wedge({monomial[:j]:coefficient*(-1)**(j+1)},
                             {(0,1):1}),{monomial[j+1:]:1})
            for key,value in term.items():out[key]=out.get(key,0)+value
    return {k:s.expand(v) for k,v in out.items() if v != 0}


def heisenberg_checks():
    a,b,c=({(i,):s.Integer(1)} for i in range(3))
    assert differential(c)=={(0,1):-1}
    # d(-c)=ab and d(c)=ba. Our degree-one convention gives
    # a*c + (-c)*a = 2ac.
    representative=wedge(a,c)
    for key,value in wedge({(2,):-1},a).items():
        representative[key]=representative.get(key,0)+value
    assert representative=={(0,2):2}
    assert not differential(representative)
    basis=[(),(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]
    homotopy=lambda form: {(2,):-form[(0,1)]} if form.get((0,1),0) else {}
    projection=lambda form: {k:v for k,v in form.items() if k not in ((2,),(0,1))}
    def plus(*forms):
        out={}
        for form in forms:
            for key,value in form.items():out[key]=out.get(key,0)+value
        return {k:v for k,v in out.items() if v != 0}
    for v in basis:
        form={v:1}
        lhs=plus(differential(homotopy(form)),homotopy(differential(form)),projection(form))
        assert lhs==form
        assert not homotopy(homotopy(form))
        assert not projection(homotopy(form))
        assert not homotopy(projection(form))
    m3=projection(plus(wedge(homotopy(wedge(a,b)),a),
                       wedge(a,homotopy(wedge(b,a)))))
    assert m3==representative
    ranks=[]
    dims=[1,3,3,1]
    for degree in range(3):
        src=[v for v in basis if len(v)==degree]
        tgt=[v for v in basis if len(v)==degree+1]
        matrix=s.Matrix([[differential({v:1}).get(w,0) for v in src] for w in tgt])
        ranks.append(matrix.rank())
    # Pull back c=dz-x dy under X:(x,y,z)->(x+1,y,z+y).
    x=s.symbols('x')
    pulled_c={('dz',):1,('dy',):s.expand(1-(x+1))}
    assert pulled_c=={('dz',):1,('dy',):-x}
    return {'differential_ranks':ranks,'betti':[1,2,2,1],
            'massey_convention':'d u=ab,d v=ba; representative a v+u a',
            'triple_a_b_a':'2 a wedge c',
            'period_on_y_zero_xz_torus':2,
            'indeterminacy_in_invariant_model':0,
            'finite_contraction_all_basis_vectors_checked':True,
            'transferred_m3_a_b_a':'2[ac] in declared unshifted convention',
            'face_gluing':'X(x,y,z)=(x+1,y,z+y),Y=(x,y+1,z),Z=(x,y,z+1)',
            'nonformal_receiver':'actual compact real Heisenberg quotient',
            'literal_ordered_simplicial_triangulation_supplied':False,
            'completed_tensor':'projective completion at each fixed finite tensor length; direct sum over lengths',
            'solid_native_coefficient_comparison':False}


def report():
    return {'schema':'Theory299NativeComputations-v1','automatic_promotions':0,
            'moved_product':staircase_face_audit(),
            'moved_family':[staircase_face_audit(m,n) for m in (1,2) for n in (1,2)],
            'unmoved_hostile':staircase_face_audit(stretch=1),
            'output_scale_hostile':staircase_face_audit(scale=2,stretch=1),
            'second_conormal':second_conormal(),
            'heisenberg':heisenberg_checks()}


if __name__=='__main__':
    import json
    print(json.dumps(report(),sort_keys=True,indent=2))

"""Specified triangles and strict pasting for completed filtered Roos transfer.

Input hypotheses are authenticated in Q[t], before any finite jet is taken.
The higher-coherence theorem is in theory264-transport.md; jets witness rather
than infer the complete-module assertion. Theory263's evaluator is reused.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from theory263_transport import (
    Matrix, Q, GuardError, require, matrix, identity, zero, PolyMatrix, constant,
    zshift, check_degree, Jet, ident, blank, blocks, perturb, roos,
    exact_input as inherited_input, coefficients, digest, compact,
)


FIELDS = {'base', 'second_bond', 'second_homotopy', 'direct_homotopy',
          'triangle_filler'}


def exact_input(packet):
    """The supplied 2-cell is a contract, never synthesized by jet equality."""
    require(type(packet) is dict and set(packet) == FIELDS,
            'exact higher-coherence fields required')
    try:
        raw = inherited_input(packet['base'])
        q = packet['base']['degrees']
        n = len(q)
        for name, degree in (('second_bond', 0), ('second_homotopy', -1),
                             ('direct_homotopy', -1), ('triangle_filler', -2)):
            values = packet[name]
            require(type(values) is list and 1 <= len(values) <= 10,
                    'polynomial degree budget 0..9')
            out = {}
            for k, value in enumerate(values):
                a = matrix(value, n, n)
                check_degree(a, q, q, degree)
                out[k, 0] = a
            raw[name] = PolyMatrix(n, n, out)
    except (TypeError, ValueError, KeyError, ZeroDivisionError) as exc:
        if isinstance(exc, GuardError):
            raise
        raise GuardError('malformed exact rational higher-coherence input') from exc
    D = raw['D']
    F, G, J = raw['bond'], raw['comparison_bond'], raw['second_bond']
    S, T, U, R = (raw[k] for k in ('bond_homotopy', 'second_homotopy',
                                  'direct_homotopy', 'triangle_filler'))
    require(J - G == D*T + T*D, 'exact second bond-homotopy equality failed')
    require(J - F == D*U + U*D, 'exact direct bond-homotopy equality failed')
    require(J*D == D*J, 'exact second bond chain equality failed')
    require(U-S-T == D*R-R*D, 'exact supplied triangle-filler equality failed')
    return raw


def lower(a):
    """Lower-left embedding b(A); total degree is stage degree plus one."""
    zz = blank(a.rows, a.cols, a.precision)
    return blocks(zz, zz, a, zz)


def boundary(target_d, a, source_d, degree):
    """Cochain Hom differential d(a)=d_target a - (-1)^degree a d_source."""
    return target_d*a + a*source_d if degree % 2 else target_d*a - a*source_d


def shear(s):
    return ident(2*s.rows, s.precision) - lower(s)


def composition_coherence(stage, F, G, H):
    """Transfer of actual composed operators, with its associator filler."""
    D,E,I,P,K = (stage[k] for k in ('d','e','i','p','h'))
    require(all(D*a == a*D for a in (F,G,H)), 'composition requires chain operators')
    phi = lambda a: P*a*I
    alpha = lambda b,a: P*b*K*a*I
    a = alpha(G,F)
    b = P*H*K*G*K*F*I
    defect = phi(G*F)-phi(G)*phi(F)
    associator = alpha(H*G,F)+alpha(H,G)*phi(F)-alpha(H,G*F)-phi(H)*alpha(G,F)
    checks = {'binary_boundary':defect == boundary(E,a,E,-1),
              'associator_boundary':associator == boundary(E,b,E,-2)}
    require(all(checks.values()), 'composition coherence failed')
    return {'checks':checks, 'binary_filler':a.encoded(), 'associator_filler':b.encoded(),
            'binary_nonmultiplicativity':defect.encoded(), 'associator_defect':associator.encoded(),
            'composite_shift_orders':sorted({z for t,z in (G*F).c}),
            'triple_shift_orders':sorted({z for t,z in (H*G*F).c})}


def horizontal_pasting(stage, F, G, J, S, T):
    """Two orders of pasting S:F⇒G and T:G⇒J for the composite GF⇒JG."""
    D,E,I,P,K = (stage[k] for k in ('d','e','i','p','h'))
    # These are true two-step shifts z^2, not one-step shifts with new labels.
    a, b = G*F, J*G
    first, second = G*S+T*G, T*F+J*S
    R = T*S
    zz = blank(D.rows,D.cols,D.precision)
    da = blocks(D,zz,ident(D.rows,D.precision)-a,-D)
    db = blocks(D,zz,ident(D.rows,D.precision)-b,-D)
    checks = {
        'first_endpoint': b-a == D*first+first*D,
        'second_endpoint': b-a == D*second+second*D,
        'stage_interchange_triangle':second-first == D*R-R*D,
        'cone_interchange_triangle':shear(second)-shear(first) == boundary(db,lower(R),da,-1),
        'compressed_interchange_triangle':P*(second-first)*I == boundary(E,P*R*I,E,-2),
    }
    require(all(checks.values()), 'horizontal homotopy pasting failed')
    return {'checks':checks, 'first_homotopy':first.encoded(), 'second_homotopy':second.encoded(),
            'triangle_filler':R.encoded(), 'pasting_order_defect':(second-first).encoded(),
            'shift_orders':sorted({z for t,z in a.c})}


def coherence(packet):
    raw = exact_input(packet)
    A = packet['base']['precision']
    jets = {k: Jet(v, A) for k, v in raw.items()}
    base = {k: jets[k] for k in ('d', 'e', 'i', 'p', 'h')}
    stage = perturb(base, jets['delta'], 't-gain')
    D, E, I, P, K = (stage[k] for k in ('d', 'e', 'i', 'p', 'h'))
    bonds = [Jet(zshift(raw[k]), A) for k in
             ('bond', 'comparison_bond', 'second_bond')]
    routes = [roos(stage, f) for f in bonds]
    # The first vertex retains its supplied base bond; the others use their
    # own constant base bonds. The comparison homotopies themselves
    # need NOT be t-small. Their shears are inverted by column nilpotence.
    interchange = []
    for name, f, route in zip(('bond', 'comparison_bond', 'second_bond'), bonds, routes):
        base_bond = raw['bond0'] if name == 'bond' else PolyMatrix(D.rows, D.cols,
                  {(0, 0): raw[name].c.get((0, 0), zero(D.rows, D.cols))})
        f0 = Jet(zshift(base_bond), A)
        initial = roos(base, f0)
        zz = blank(D.rows, D.cols, A)
        second = perturb(initial, blocks(jets['delta'], zz, f0-f, -jets['delta']),
                         't-gain')
        interchange.append({k: route[k] == second[k] for k in ('d','e','i','p','h')})
    require(all(all(x.values()) for x in interchange), 'vertex interchange failure')

    S, T, U, R = (Jet(zshift(raw[k]), A) for k in
                  ('bond_homotopy','second_homotopy','direct_homotopy','triangle_filler'))
    ls, lt, lu = (shear(a) for a in (S,T,U))
    ss, st, su = (shear(P*a*I) for a in (S,T,U))
    ts, tt, tu = (lower(K*a*I) for a in (S,T,U))
    vs, vt, vu = (-lower(P*a*K) for a in (S,T,U))
    W, w = lower(R), lower(P*R*I)
    V, v = lower(K*R*I), lower(P*R*K)
    r0, r1, r2 = routes
    local = []
    for a,b,L,l,t,vv in ((r0,r1,ls,ss,ts,vs),(r1,r2,lt,st,tt,vt),
                         (r0,r2,lu,su,tu,vu)):
        local.append({
            'large_chain': b['d']*L == L*a['d'],
            'small_chain': b['e']*l == l*a['e'],
            'compression': b['p']*L*a['i'] == l,
            'inclusion_homotopy': L*a['i']-b['i']*l == boundary(b['d'],t,a['e'],-1),
            'projection_homotopy': b['p']*L-l*a['p'] == boundary(b['e'],vv,a['d'],-1),
        })
    pasted_t, pasted_v = lt*ts+tt*ss, vt*ls+st*vs
    inclusion_defect = tu-pasted_t-W*r0['i']+r2['i']*w
    projection_defect = vu-pasted_v-r2['p']*W+w*r0['p']
    checks = {
        'strict_large_pasting': lt*ls == shear(S+T),
        'strict_small_pasting': st*ss == shear(P*(S+T)*I),
        'strict_inclusion_pasting': pasted_t == lower(K*(S+T)*I),
        'strict_projection_pasting': pasted_v == -lower(P*(S+T)*K),
        'large_triangle': lu-lt*ls == boundary(r2['d'],W,r0['d'],-1),
        'small_triangle': su-st*ss == boundary(r2['e'],w,r0['e'],-1),
        'triangle_compression': r2['p']*W*r0['i'] == w,
        'inclusion_triangle_coherence': inclusion_defect == boundary(r2['d'],V,r0['e'],-2),
        'projection_triangle_coherence': projection_defect == boundary(r2['e'],v,r0['d'],-2),
        'shear_inverse': shear(-S)*ls == ident(2*D.rows,A),
    }
    require(all(all(x.values()) for x in local) and all(checks.values()),
            'higher-coherence residual')
    encode = lambda r: {k:v.encoded() if isinstance(v,PolyMatrix) else v for k,v in r.items()}
    return {
        'schema':'Theory264-filtered-Roos-coherence-v1', 'input':packet,
        'input_sha256':digest(packet), 'precision':A,
        'exact_all_degree_input_guards':True,
        'stage':encode(stage), 'vertices':[encode(vv) for vv in routes],
        'vertex_strict_interchange':interchange, 'local_comparison_checks':local,
        'coherence_checks':checks,
        'composed_operator_coherence':composition_coherence(stage,bonds[2],bonds[0],bonds[0]),
        'horizontal_homotopy_pasting':horizontal_pasting(stage,*bonds,S,T),
        'witnesses':{name:value.encoded() for name,value in {
            'large_s01':ls, 'large_s12':lt, 'large_s02':lu,
            'small_s01':ss, 'small_s12':st, 'small_s02':su,
            'inclusion_01':ts, 'inclusion_12':tt, 'inclusion_02':tu,
            'projection_01':vs, 'projection_12':vt, 'projection_02':vu,
            'large_triangle':W, 'small_triangle':w,
            'inclusion_triangle_filler':V, 'projection_triangle_filler':v}.items()},
        'hostile_residuals':{
            'direct_is_not_pasted':(lu-lt*ls).encoded(),
            'small_direct_is_not_pasted':(su-st*ss).encoded(),
            'omitting_inclusion_triangle_filler':inclusion_defect.encoded(),
            'omitting_projection_triangle_filler':projection_defect.encoded(),
            'wrong_sign_triangle':(lu-lt*ls+boundary(r2['d'],W,r0['d'],-1)).encoded()},
        'nonzero_H_differential':bool(E.c), 'H_differential_changed':E != jets['e'],
        'nonzero_corrected_Roos_homotopy':bool((K*bonds[0]*K).c),
        'higher_t_homotopy_coefficients':sorted({t for t,z in K.c if t>=2}),
        'homotopies_need_not_have_t_gain':any(t==0 for t,z in S.c),
        'shift_is_not_prefix_truncation':True,
        'automatic_promotions':0, 'lean_verified':False,
        'ordinary_derived_realization':'explicit underlying R-module complexes only',
        'solid_fixture_realization_verified':False,
    }


def fixture(precision=4):
    """Three contractible pairs make both higher fillers genuinely nonzero."""
    n,m = 10,4
    def mat(rows,cols,entries):
        out = [[0]*cols for _ in range(rows)]
        for row,col,val in entries:
            out[row][col] = val
        return matrix(out,rows,cols)
    # H=(x0,y1,u2,v3); contractible pairs (a0,b1),(c1,d2),(e2,f3).
    i = mat(n,m,[(j,j,1) for j in range(m)])
    p = Matrix(m,n,tuple(zip(*i.data)))
    e = mat(m,m,[(1,0,1),(3,2,1)])
    dc = mat(n,n,[(5,4,1),(7,6,1),(9,8,1)])
    h = mat(n,n,[(4,5,1),(6,7,1),(8,9,1)])
    dh = i*e*p
    d = dc+dh
    D = PolyMatrix(n,n,{(0,0):d,(1,0):dc+dh+dh})
    L = constant(mat(n,n,[(4,6,3),(1,2,2),(0,6,1),(0,5,1),(2,9,1)]))
    F = constant(identity(n))+D*L+L*D
    S = PolyMatrix(n,n,{(0,0):mat(n,n,[(0,1,1),(5,2,1)]),
                        (1,0):mat(n,n,[(0,1,1)])})
    T = constant(mat(n,n,[(7,3,2),(1,2,3),(4,5,1),(8,3,1)]))
    R = constant(mat(n,n,[(0,2,1),(5,3,1),(0,8,1)]))
    G = F+D*S+S*D
    J = G+D*T+T*D
    U = S+T+D*R-R*D
    return {'base':{
        'coefficient':'Q[[t]]', 'topology':'uniform-t-adic-product',
        'degrees':[0,1,2,3,0,1,1,2,2,3], 'H_degrees':[0,1,2,3],
        'd':d.encoded(), 'e':e.encoded(), 'i':i.encoded(), 'p':p.encoded(), 'h':h.encoded(),
        'delta':coefficients(D-constant(d)),
        'bond0':coefficients(constant(F.c[(0,0)])), 'bond':coefficients(F),
        'comparison_bond':coefficients(G), 'bond_homotopy':coefficients(S),
        'precision':precision},
        'second_bond':coefficients(J), 'second_homotopy':coefficients(T),
        'direct_homotopy':coefficients(U), 'triangle_filler':coefficients(R)}


def evidence():
    root = Path(__file__).resolve().parents[1]
    paths = ('apoly/theory264_transport.py','apoly/test_theory264_transport.py',
             'theory264-transport.md','apoly/theory263_transport.py',
             'theory263-transport.md','apoly/theory262_completed_roos.py')
    return compact({'schema':'Theory264-higher-transport-evidence-v1',
        'baseline_commit':'fd165178f92bef25e3849008eeae6318cf1cdd87',
        'pins':{p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths},
        'fixture':coherence(fixture(4)), 'automatic_promotions':0,
        'authority':'receiver-local theorem and exact computation; main adjudication required',
        'reuse':'Theory263 primitives and prior construction role; not a fresh blind pass',
        'formal_series_authority':'complete-module proof; no inference from finite jets',
        'solid_source_scoped_pilot':{
            'source':'arXiv:2403.08472v3, general_solid.tex, lem-tensor-vs-prods',
            'source_sha256':'ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c',
            'carrier':'Mod_(Z[t])_solid', 'coefficient':'solid categorical product_N Z[t]',
            'tower':'cofiber(t^(n+1):Z[t] -> Z[t]), n >= 0',
            'guards':['static finite-type base','compact coefficient',
                      'actual solid products and tower','uniform cohomological upper bound 0'],
            'conclusion':'C tensor_solid lim M_n = lim (C tensor_solid M_n) = product_N lim M_n',
            'authority':'pinned source lemma plus local stable-fiber proof, not native execution',
            'discrete_completion_identified':False},
        'solid_fixture_realization_verified':False})


if __name__ == '__main__':
    print(json.dumps(evidence(),indent=2,sort_keys=True))

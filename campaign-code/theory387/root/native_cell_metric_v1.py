"""Actual Work2 cube, period-tangent metric, and unit Schur cancellations.

The constant metric realizes a tangent model on actual addressed cells. The
physical Fermat period embedding has a varying tensor, retained separately.
"""
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import json
import sys
from sage.all import QQ, ZZ, matrix, vector

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C

def encode(M):return [[str(q) for q in row] for row in M.rows()]
def pin(path):
    b=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())

def tensor(eps,phases):
    # phases are integer multiples of1/12; q_i^3=eps^3*i^phases_i.
    re=[1,0,-1,0];im=[0,1,0,-1]
    a=vector(QQ,[eps**3*re[k%4] for k in phases])
    b=vector(QQ,[eps**3*im[k%4] for k in phases])
    ha,hb=1+sum(a),sum(b);den=ha**2+hb**2
    u=(ha*a+hb*b)/den;v=(ha*b-hb*a)/den
    H=matrix.identity(QQ,3)+u.column()*u.row()+v.column()*v.row()
    area4=(u*u)*(v*v)-(u*v)**2
    assert H.det()==1+u*u+v*v+area4
    return H,u,v,area4

def cancellation(D,G,labels,mu,kappa):
    a=D[kappa,mu]
    assert a in [1,-1], 'integral unit pivot only'
    n=D.nrows();h=matrix(QQ,n);h[mu,kappa]=1/a
    P=matrix.identity(QQ,n)-D*h-h*D
    ix=[i for i in range(n) if i not in [mu,kappa]]
    J=matrix.identity(QQ,n).matrix_from_columns(ix)
    inc=P*J;proj=J.transpose()*P;small=proj*D*inc
    assert D*D==0 and small*small==0
    assert proj*inc==matrix.identity(QQ,n-2)
    assert inc*proj==P and D*inc==inc*small and proj*D==small*proj
    assert matrix.identity(QQ,n)-inc*proj==D*h+h*D
    assert all(q in ZZ for q in inc.list()+proj.list()+small.list()+h.list())
    removed=matrix(QQ,[D.column(mu)/a,matrix.identity(QQ,n).column(mu)]).transpose()
    T=inc.augment(removed)
    assert abs(T.det())==1 and proj*removed==0
    pulled=T.transpose()*G*T
    A=pulled[:n-2,:n-2];coupling=pulled[:n-2,n-2:];V=pulled[n-2:,n-2:]
    effective=A-coupling*V.inverse()*coupling.transpose()
    assert G.det()==V.det()*effective.det()
    assert effective==(proj*G.inverse()*proj.transpose()).inverse()
    metric_section=G.inverse()*proj.transpose()*effective
    assert proj*metric_section==matrix.identity(QQ,n-2)
    defect=D*metric_section-metric_section*small
    assert proj*defect==0
    adj=G.inverse()*D.transpose()*G
    adj_small=effective.inverse()*small.transpose()*effective
    L=D*adj+adj*D;Ls=small*adj_small+adj_small*small
    kept=[labels[i] for i in ix]
    result={'pivot_high_cell':labels[mu],'pivot_low_cell':labels[kappa],
        'pivot':int(a),'remaining_cells':kept,'boundary':encode(small),
        'integral_chain_inclusion':encode(inc),'integral_chain_projection':encode(proj),
        'integral_chain_homotopy':encode(h),'metric_minimizing_section':encode(metric_section),
        'metric_section_chain_defect':encode(defect),'metric_section_is_chain_map':bool(defect==0),
        'corrected_incidence_entries':int(sum(q!=0 for q in (small-D.matrix_from_rows_and_columns(ix,ix)).list())),
        'retained_section_gram':encode(A),'vertical_gram':encode(V),
        'coupling':encode(coupling),'effective_gram':encode(effective),
        'determinant_before':str(G.det()),'determinant_vertical':str(V.det()),
        'determinant_effective':str(effective.det()),
        'hodge_trace_before':str(L.trace()),'hodge_trace_after':str(Ls.trace()),
        'harmonic_dimension_before':n-L.rank(),'harmonic_dimension_after':n-2-Ls.rank(),
        'integral_homotopy_identities':True,'schur_metric_factorization':True}
    return small,effective,kept,result

def main():
    eps=QQ(1)/4;phases=[0,1,2]
    H,u,v,area4=tensor(eps,phases);F=H/9
    top=C.cell_address((0,0,0,0),(0,1,2))
    cells={3:{top}}
    for k in [3,2,1]:
        cells[k-1]={b for a in cells[k] for b in C.boundary(k,{a:1})}
    assert [len(cells[k]) for k in range(4)]==[8,12,6,1]
    labels=[(k,a) for k in range(4) for a in sorted(cells[k])]
    addresses={label:i for i,label in enumerate(labels)}
    D=matrix(QQ,len(labels));weights=[]
    for k,a in labels:
        _,axes=C.decode_cell(k,a)
        weights.append(F.matrix_from_rows_and_columns(axes,axes).det() if axes else QQ(1))
        if k:
            for b,q in C.boundary(k,{a:1}).items():D[addresses[k-1,b],addresses[k,a]]=q
    assert D*D==0 and all(w>0 for w in weights)
    G=matrix.diagonal(QQ,weights)
    vertices=[vector(QQ,x) for x in product([0,1],repeat=3)]
    DD=matrix(QQ,[[(x-y)*F*(x-y) for y in vertices] for x in vertices])
    simplices=[]
    for order in permutations(range(3)):
        points=[vector(QQ,[0,0,0])]
        for a in order:
            nxt=vector(QQ,list(points[-1]));nxt[a]+=1;points.append(nxt)
        E=matrix(QQ,points[1:]);gram=E*F*E.transpose()
        indices=[vertices.index(x) for x in points]
        CM=matrix(QQ,5)
        for i in range(4):
            CM[0,i+1]=CM[i+1,0]=1
            for j in range(4):CM[i+1,j+1]=DD[indices[i],indices[j]]
        assert CM.det()/288==gram.det()/36==F.det()/36
        simplices.append({'axis_order':order,'vertex_indices':indices,
            'orientation':int(E.det()),'gram':encode(gram),'volume_squared':str(gram.det()/36)})
    # Every supplied cell is literally from the retained original3-skeleton.
    face=C.cell_address((0,0,1,0),(0,1))
    D1,G1,labels1,first=cancellation(D,G,labels,addresses[3,top],addresses[2,face])
    choice=None
    for mu,(km,_) in enumerate(labels1):
        if km!=2:continue
        for kappa,(kk,_) in enumerate(labels1):
            if kk==1 and D1[kappa,mu] in [1,-1] and sum(D1[kappa,j]!=0 for j in range(D1.ncols()))>1:
                candidate=cancellation(D1,G1,labels1,mu,kappa)
                if candidate[3]['corrected_incidence_entries']:
                    choice=candidate;break
        if choice:break
    assert choice is not None
    D2,G2,labels2,second=choice
    # Grid aliasing is a literal feature of the3-subdivision and exponent3.
    for offset in product(range(3),repeat=3):
        HH,*_=tensor(eps,[k+4*t for k,t in zip(phases,offset)])
        assert HH==H
    changed,*_=tensor(eps,[1,1,2])
    assert changed!=H and changed.det()!=H.det()
    # Closed coordinate3-torus used by the explicit physical period embedding.
    cycle=C.coordinate_inclusion(3,{(0,1,2):1})
    assert len(cycle)==27 and not C.boundary(3,cycle)
    payload={'schema':'Theory387NativeCellMetric-v1','automatic_promotions':0,
      'authority':'exact computational and written candidate; independent review pending',
      'receiver':'Literal addressed coordinate3cube and coordinate3torus in retained original Work2 skeleton',
      'epsilon':str(eps),'phase_units_one_twelfth':phases,'coordinate_order':[0,1,2],
      'normalized_period_tensor':encode(H),'cell_parameter_tangent_metric':encode(F),
      'u':list(map(str,u)),'v':list(map(str,v)),'four_times_triangle_area_squared':str(area4),
      'determinant':str(H.det()),'cell_labels':labels,'cell_counts':[8,12,6,1],
      'signed_boundary':encode(D),'declared_chain_metric':encode(G),
      'chain_metric_rule':'Squared tangent parallelepiped volume for each actual cell; a declared positive chain metric, not a canonical Hodge star.',
      'cube_squared_distances':encode(DD),'six_route_simplices':simplices,
      'unit_cancellations':[first,second],
      'grid_aliasing':{'all27_grid_vertices_same_tensor':True,'interior_phase':[1,1,2],
                       'interior_tensor':encode(changed),'interior_determinant':str(changed.det())},
      'coordinate_period_cycle':[[int(a),int(q)] for a,q in sorted(cycle.items())],
      'physical_map':'theta_i=phase_i/12+t_i/3 locally; q_i=epsilon*exp(2pi*i*theta_i), z_3=eta*(1+sum q_i^3)^(1/3), eta^3=-1; principal branch Re h>0.',
      'physical_compact_log_period_column':[1,0,0,0],
      'physical_period_normalization':'Ordered (012,013,023,123) dlog triples divided by (2pi*i)^3. The missing-coordinate dlog is globally exact on this torus.',
      'evidence_inputs':[pin('theory359-metric-moment.md'),pin('apoly/theory348_integral.py'),pin('campaign-code/theory387/root/source-to-execution-freeze-v1.json')],
      'nonclaims':['The constant tangent model is not the full curved-cell metric or its finite volume.',
         'The second algebraic cancellation is not a geometric free-face collapse.',
         'No full85/95-period map from the whole original complex is supplied.',
         'The real3-torus is not a smooth projective surface or a Hodge-cycle producer.',
         'Homotopy equivalence does not preserve the full positive Hodge spectrum.']}
    target=Path(__file__).with_name('native-cell-metric-v1.json')
    target.write_text(json.dumps(payload,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'cell_counts':payload['cell_counts'],'detH':str(H.det()),'area4':str(area4),
        'corrected_incidences':[r['corrected_incidence_entries'] for r in [first,second]],
        'metric_sections_are_chain_maps':[r['metric_section_is_chain_map'] for r in [first,second]],
        'harmonic_dimensions':[first['harmonic_dimension_before'],first['harmonic_dimension_after'],second['harmonic_dimension_after']],
        'constant_grid_hides_interior_variation':True}),flush=True)

if __name__=='__main__':main()

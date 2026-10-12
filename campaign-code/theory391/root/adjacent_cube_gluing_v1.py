"""Exact local scale gluing on two actual addressed Work2 cubes.

The shared-face obstruction and repaired tangential filtration concern this
literal finite subcomplex. They do not supply the full85/95 attachment.
"""
from pathlib import Path
from itertools import product
import argparse, json, sys
from sage.all import QQ, ZZ, matrix
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C

def need(ok,why):
    if not ok: raise ValueError(why)
def enc(A): return [[str(x) for x in row] for row in A.rows()]
def no_duplicates(pairs):
    out={}
    for key,value in pairs:
        need(key not in out,'duplicate JSON key')
        out[key]=value
    return out
def cells(top,dim):
    result={(dim,top)};layer={top}
    for k in range(dim,0,-1):
        layer={b for a in layer for b in C.boundary(k,{a:1})}
        result|={(k-1,b) for b in layer}
    return result
def differential(labels):
    ix={c:i for i,c in enumerate(labels)};D=matrix(ZZ,len(labels))
    for j,(k,a) in enumerate(labels):
        if k:
            for b,v in C.boundary(k,{a:1}).items():D[ix[k-1,b],j]=v
    need(D*D==0,'actual signed boundary square');return D
def synthesis(labels,axes,origin,normal_mode):
    """All matrices are embedded by actual addresses, including wrap-around."""
    local=normal_mode in ('left','right')
    normal=('a','d','e') if local else (('v0','v1','v2','e0','e1') if normal_mode=='relative' else ('a3','d0','d1','e0','e1'))
    words=list(product(normal,*[('a','d','e') for _ in axes[1:]]))
    ix={c:i for i,c in enumerate(labels)};A=matrix(ZZ,len(labels),len(words))
    def choices(s,isnormal):
        if not isnormal or local:
            shift=1 if isnormal and normal_mode=='right' else 0
            if s=='e':return [(shift,True,1)]
            return [(shift,False,-1 if s=='d' else 1),(shift+1,False,1)]
        if s=='a3':return [(k,False,1) for k in range(3)]
        if s[0]=='v':return [(int(s[1]),False,1)]
        if s[0]=='e':return [(int(s[1]),True,1)]
        k=int(s[1]);return [(k,False,-1),(k+1,False,1)]
    for j,w in enumerate(words):
        for combo in product(*[choices(s,i==0) for i,s in enumerate(w)]):
            o=list(origin);face=[];value=1
            for ax,(pos,edge,c) in zip(axes,combo):
                o[ax]=(origin[ax]+pos)%3;value*=c
                if edge:face.append(ax)
            a=C.cell_address(tuple(o),tuple(face));A[ix[len(face),a],j]+=value
    return A,words
def homology(D,labels):
    answer=[]
    for k in range(max(x[0] for x in labels)+1):
        a=[i for i,x in enumerate(labels) if x[0]==k]
        b=[i for i,x in enumerate(labels) if x[0]==k-1]
        c=[i for i,x in enumerate(labels) if x[0]==k+1]
        answer.append(len(a)-D.matrix_from_rows_and_columns(b,a).rank()-D.matrix_from_rows_and_columns(a,c).rank())
    return list(map(int,answer))
def execute(z):
    need(type(z)is dict and set(z)=={'schema','axes','origin'},'exact gluing input fields')
    need(z['schema']=='AdjacentCubeScaleGluingInput-v1','schema')
    axes=z['axes'];origin=z['origin']
    need(type(axes)is list and 1<=len(axes)<=3 and all(type(a)is int for a in axes) and axes==sorted(set(axes)) and all(0<=a<4 for a in axes),'increasing actual1..3 axes')
    need(type(origin)is list and len(origin)==4 and all(type(a)is int and 0<=a<3 for a in origin),'actual four-coordinate origin0..2')
    n=len(axes);right=list(origin);right[axes[0]]=(right[axes[0]]+1)%3
    L=cells(C.cell_address(tuple(origin),tuple(axes)),n)
    R=cells(C.cell_address(tuple(right),tuple(axes)),n)
    labels=sorted(L|R);shared=sorted(L&R);D=differential(labels)
    need(len(labels)==5*3**(n-1) and len(shared)==3**(n-1),'two cubes have exactly one common face')
    A,wl=synthesis(labels,axes,origin,'left');B,wr=synthesis(labels,axes,origin,'right')
    S=matrix(ZZ,len(labels),len(shared))
    # The shared tangential symmetric lattice is obtained from the left cube
    # by replacing its normal a/d with the exact middle endpoint.
    tang=list(product(('a','d','e'),repeat=n-1))
    for j,w in enumerate(tang):
        S.set_column(j,(A.column(wl.index(('a',)+w))+A.column(wl.index(('d',)+w)))/2)
    la=A.column_module();lb=B.column_module();face=S.column_module()
    need(la.intersection(lb)==(2*S).column_module(),'integral intersection is twice the shared symmetric lattice')
    summed=la+lb;basis=summed.basis_matrix().transpose()
    need(basis.nrows()==basis.ncols()==len(labels),'sum has full rank')
    exponent=5*(n-1)*3**(n-2) if n>=2 else 0
    sum_index=abs(basis.det());need(sum_index==2**(3**(n-1)+exponent),'exact sum lattice index')
    # Full local averaging on the same face disagrees after actual inclusion.
    avgl=A.column(wl.index(('a',)*n))/2**n
    avgr=B.column(wr.index(('a',)*n))/2**n
    need(avgl!=avgr,'local full averages fail shared-face compatibility')
    rel,words=synthesis(labels,axes,origin,'relative');inv=rel.change_ring(QQ).inverse()
    levels=[max([j for j,s in enumerate(w) if j and s!='a'],default=0) for w in words]
    rel_checks=[]
    for level in range(n):
        E=rel*matrix.diagonal(QQ,[int(k<=level) for k in levels])*inv
        need(E*E==E and E*D==D*E,'tangential filtration is a chain projector')
        for local,ww in ((A,wl),(B,wr)):
            local_levels=[max([j for j,s in enumerate(w) if j and s!='a'],default=0) for w in ww]
            need(E*local==local*matrix.diagonal(QQ,[int(k<=level) for k in local_levels]),'same tangential scale on both actual inclusions')
        rel_checks.append(dict(level=level,rank=int(E.rank()),chain_defect_rank=int((D*E-E*D).rank()),both_inclusions_compatible=True))
    globalA,globalwords=synthesis(labels,axes,origin,'global')
    global_index=abs(globalA.det());need(global_index==3**(3**(n-1))*2**exponent,'ternary normal global average has different integral lattice')
    need(abs(rel.det())==2**exponent,'tangential-only integral lattice')
    need(homology(D,labels)==[1]+[0]*n,'actual union is acyclic above degree zero')
    return dict(schema='AdjacentCubeScaleGluingResult-v1',status='checked',automatic_promotions=0,native_composable=False,
        axes=axes,origin=origin,cells=[list(x) for x in labels],signed_boundary=enc(D),cell_count=len(labels),shared_face_count=len(shared),
        local_full_average_shared_face_defect=[str(x) for x in avgl-avgr],local_full_average_glues=False,
        integral_intersection_factor=2,integral_Mayer_Vietoris_sequence='0 -> 2*B_face -> L_left direct-sum L_right -> L_sum -> 0',
        summed_lattice_index=str(sum_index),summed_lattice_H0_image_index=2**n,
        repaired_tangential_filtration=rel_checks,relative_lattice_index=str(abs(rel.det())),relative_H0_image_index=2**(n-1),
        global_normal_average_lattice_index=str(global_index),global_normal_average_H0_image_index=3*2**(n-1),
        rational_homology=homology(D,labels),
        guards=['Actual retained Work2 addressed subcomplex; no full85/95 geometric attachment.',
                'Tangential repair leaves the whole normal path complex; it changes the averaging choice.',
                'Local full averages do not descend to the pushout despite commuting with each local boundary.',
                'Integral lattice and H0 indices are distinct from rational chain compatibility.',
                'No metric orthogonality, probability state or infinite operator-domain transport inferred.'])
def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:r=execute(json.loads(Path(a.input).read_text(),object_pairs_hook=no_duplicates))
    except (ValueError,TypeError,KeyError,ZeroDivisionError) as e:r=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
    print(json.dumps(r,sort_keys=True));raise SystemExit(0 if r['status']=='checked' else 2)
if __name__=='__main__':main()

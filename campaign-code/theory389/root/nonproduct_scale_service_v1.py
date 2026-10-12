"""Declared finite averaging and retained-chain probes on actual historical cells."""
import argparse,json,sys
from pathlib import Path
from math import comb
from sage.all import QQ,matrix
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory387/root'))
sys.path.insert(0,str(ROOT/'apoly'))
from metric_profile_service_v1 import encode,need,no_duplicates
from theory180_frontier_clients import gasket
import theory348_metric as actual

def boundary(vertices,edges):
    ix={v:i for i,v in enumerate(vertices)};B=matrix(QQ,len(vertices),len(edges))
    for j,(a,b) in enumerate(edges):B[ix[a],j]=-1;B[ix[b],j]=1
    return B

def block_average(n,groups):
    E=matrix(QQ,n,n)
    need(sorted(x for group in groups for x in group)==list(range(n)),'partition covers coordinates exactly')
    for group in groups:
        for a in group:
            for b in group:E[a,b]=QQ(1)/len(group)
    need(E*E==E and E==E.transpose(),'orthogonal literal conditional average')
    return E

def gasket_probe(level,tie):
    v,e,_=gasket(level);w,f,_=gasket(level+1);B=boundary(v,e);C=boundary(w,f)
    vi={x:i for i,x in enumerate(v)};wi={x:i for i,x in enumerate(w)};ei={x:i for i,x in enumerate(e)};fi={x:i for i,x in enumerate(f)}
    i0=matrix(QQ,len(w),len(v));i1=matrix(QQ,len(f),len(e));groups=[];used=set()
    for j,x in enumerate(v):i0[wi[(2*x[0],2*x[1])],j]=1
    for j,(a,b) in enumerate(e):
        aa=tuple(2*x for x in a);bb=tuple(2*x for x in b);mid=(a[0]+b[0],a[1]+b[1]);group=[]
        for l,r in ((aa,mid),(mid,bb)):
            edge=tuple(sorted((l,r)));idx=fi[edge];sign=1 if (l,r)==edge else -1
            i1[idx,j]=sign;group.append(idx);used.add(idx)
        groups.append(group)
    groups += [[j] for j in range(len(f)) if j not in used]
    need(C*i1==i0*B,'actual geometric refinement chain map')
    owner=[]
    for x in w:
        dist=[]
        for y in v:
            a,b=x[0]-2*y[0],x[1]-2*y[1];dist.append(a*a+a*b+b*b)
        candidates=[j for j,d in enumerate(dist) if d==min(dist)]
        owner.append(candidates[0] if tie=='first' else candidates[-1])
    p0=matrix(QQ,len(v),len(w),lambda a,b:int(a==owner[b]));p1=matrix(QQ,len(e),len(f))
    for j,(a,b) in enumerate(f):
        va,vb=v[owner[wi[a]]],v[owner[wi[b]]]
        if va!=vb:
            edge=tuple(sorted((va,vb)));need(edge in ei,'chosen local collapsed endpoints are adjacent')
            p1[ei[edge],j]=1 if (va,vb)==edge else -1
    need(p0*i0==matrix.identity(QQ,len(v)) and p1*i1==matrix.identity(QQ,len(e)),'integral chain retraction on refinement')
    need(B*p1==p0*C,'actual retained retraction chain identity')
    E0=block_average(len(w),[[j for j,a in enumerate(owner) if a==i] for i in range(len(v))]);E1=block_average(len(f),groups)
    defect=C*E1-E0*C
    P0=i0*p0;P1=i1*p1
    need(C*P1==P0*C and P0*P0==P0 and P1*P1==P1,'chosen integral projector commutes')
    ranks=dict(coarse_H1=len(e)-B.rank(),fine_H1=len(f)-C.rank(),retained_new_H1=len(f)-len(w)-len(e)+len(v))
    need(ranks['retained_new_H1']==3**(level+1) and defect!=0,'new cycles and naive averaging defect')
    return dict(carrier='Theory180 finite gasket graph',level=level,tie_choice=tie,vertices=v,edges=e,fine_vertices=w,fine_edges=f,coarse_boundary=encode(B),fine_boundary=encode(C),refinement_degree0=encode(i0),refinement_degree1=encode(i1),integral_retraction_degree0=encode(p0),integral_retraction_degree1=encode(p1),expectation_degree0=encode(E0),expectation_degree1=encode(E1),graded_commutator=encode(defect),graded_commutator_rank=defect.rank(),chosen_projector_commutes=True,chosen_projector_is_orthogonal=bool(P0==P0.transpose() and P1==P1.transpose()),homology=ranks,kernel_acyclic=False,averaging_is_new_declared_choice=True)

def torus_average(degree,mode):
    n=actual.FULL_COUNTS[degree];entries={}
    for j in range(n):
        origin,axes=actual.cells._decode(degree,j)
        options=range(3) if mode=='translation' else ([0,1] if origin[0] in [0,1] else [2])
        for x in options:
            o=list(origin);o[0]=x;entries[actual.cells._address(tuple(o),axes),j]=QQ(1)/len(options)
    return matrix(QQ,n,n,entries,sparse=True)

def torus_probe(t):
    Bs={k:matrix(QQ,actual.FULL_COUNTS[k-1],actual.FULL_COUNTS[k],{(i,j):c for j,col in enumerate(actual.columns(k)) for i,c in col},sparse=True) for k in range(1,5)}
    receipts={}
    for mode in ('translation','pair01'):
        Es=[torus_average(k,mode) for k in range(5)];rows=[]
        for k,B in Bs.items():
            F=B*Es[k]-Es[k-1]*B;rank=F.rank()
            expected=0 if mode=='translation' else 54*comb(3,k-1)
            need(rank==expected,'actual signed addressed commutator rank')
            entries=sorted((int(a),int(b),str(x)) for (a,b),x in F.dict().items())
            rows.append(dict(degree=k,rank=int(rank),nonzero_entries=len(entries),first_witness=entries[0] if entries else None))
        receipts[mode]=rows
    E=torus_average(3,'translation');n=actual.FULL_COUNTS[3];G=matrix.identity(QQ,n,sparse=True);Gi=matrix(G)
    G[0,0]=1+t*t;G[0,1]=G[1,0]=t
    Gi[0,1]=Gi[1,0]=-t;Gi[1,1]=1+t*t
    need(G*Gi==matrix.identity(QQ,n),'actual rank-two metric inverse')
    metric_defect=G*E-E*G
    adj_defect=Gi*Bs[3].transpose()*torus_average(2,'translation')-E*Gi*Bs[3].transpose()
    L=Gi*Bs[3].transpose()*Bs[3]+Bs[4]*Bs[4].transpose()*G
    lap_defect=L*E-E*L
    # Theory348 puts G on COCHAINS. Its original Hodge operator has the
    # opposite metric placements from the declared chain-metric comparison.
    coadj_defect=Bs[3]*G*E-torus_average(2,'translation')*Bs[3]*G
    Lco=Bs[3].transpose()*Bs[3]*G+Gi*Bs[4]*Bs[4].transpose()
    colap_defect=Lco*E-E*Lco
    need(all((F==0)==(t==0) for F in (metric_defect,adj_defect,lap_defect,coadj_defect,colap_defect)),'actual metric and Hodge operator coupling')
    sparse=lambda A:[(int(a),int(b),str(x)) for (a,b),x in sorted(A.dict().items()) if x]
    return dict(carrier='Theory348 addressed retained3-skeleton and completed4-torus',parameter=str(t),commutator_receipts=receipts,translation_average_chain_compatible=True,metric_adjoint_defect=sparse(metric_defect),declared_chain_metric_boundary_adjoint_defect=sparse(adj_defect),declared_chain_metric_degree3_laplacian_defect=sparse(lap_defect),actual_cochain_incoming_adjoint_defect=sparse(coadj_defect),actual_cochain_degree3_laplacian_defect=sparse(colap_defect),variance='Historical G is a cochain metric. The chain-metric comparison is separately labelled; its dual cochain metric would be G^-1.',chain_and_metric_guards_separate=True,binary_partition_is_declared_comparison=True,original_actual_cells=True)

def execute(z):
    need(type(z) is dict and set(z)=={'schema','carrier','level','tie_choice','metric_parameter'},'exact nonproduct scale fields')
    need(z['schema']=='NonproductScaleProbeInput-v1','NonproductScaleProbeInput-v1 required')
    need(type(z['level']) is int and 0<=z['level']<=2,'gasket coarselevel0..2')
    need(z['tie_choice'] in ('first','last'),'explicit retained tie choice')
    need(type(z['metric_parameter']) is str and len(z['metric_parameter'])<=64,'bounded rational metric parameter string')
    t=QQ(z['metric_parameter']);need(abs(t)<=QQ(1)/4,'actual metric interval')
    need(z['carrier'] in ('gasket','torus'),'actual gasket or torus receiver')
    r=gasket_probe(z['level'],z['tie_choice']) if z['carrier']=='gasket' else torus_probe(t)
    return dict(schema='NonproductScaleProbeResult-v1',status='checked',automatic_promotions=0,native_composable=False,result=r,guards=['Averaging maps are explicitly chosen on the actual finite cells, not inferred from binary vocabulary.','Integral retained retractions can commute with the chain differential while failing orthogonality.','Dropping newly retained cycles is not a homotopy equivalence.','A chain-compatible average can fail to commute with the metric adjoint and Laplacian.','No infinite fractional Hodge theorem or original physical generator map follows.'])

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:out=execute(json.loads(Path(a.input).read_text(),object_pairs_hook=no_duplicates))
    except (ValueError,TypeError,KeyError,ZeroDivisionError) as e:out=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
    print(json.dumps(out,sort_keys=True))
    raise SystemExit(0 if out['status']=='checked' else 2)
if __name__=='__main__':main()

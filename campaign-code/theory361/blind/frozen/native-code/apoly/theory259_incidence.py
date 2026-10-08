"""Exact finite incidence receivers. No atlas lookup, inferred map, or promotion.

The three receivers intentionally have different notions of preservation.
Integral incidence restriction, partial trace action, and monic graph DPO
must not be conflated merely because all have labelled incidence data.
"""
from itertools import combinations
from copy import deepcopy
from theory258_constructors import (GuardError,require,fields,sequence,integer,
    matrix,identity,zero,inverse,rational_chain_contraction)


def incidence_fold(p):
    fields(p,'order partition')
    q=sequence(p['partition']);n=len(q)
    require(n<=64,'finite pilot cap: at most 64 elements')
    raw=sequence(p['order']);z0=matrix(raw,n,n,True)
    require(all(v in (0,1) for row in z0.data for v in row),'order entries must be zero or one')
    require(all(z0.data[i][i]==1 for i in range(n)),'reflexive order required')
    require(all(i==j or not(z0.data[i][j] and z0.data[j][i]) for i in range(n) for j in range(n)),'antisymmetry required')
    require(all(not(z0.data[i][j] and z0.data[j][k]) or z0.data[i][k] for i in range(n) for j in range(n) for k in range(n)),'transitivity required')
    require(all(integer(v)>=0 for v in q),'nonnegative block indices required')
    require(all(v<n for v in q),'block indices must be smaller than the element count')
    k=max(q,default=-1)+1
    require(set(q)==set(range(k)),'partition must use every named nonempty block')
    z=matrix([[raw[x][y] for x in range(n)] for y in range(n)],n,n,True)
    inc=matrix([[int(q[x]==a) for a in range(k)] for x in range(n)],n,k,True)
    zi=z*inc
    for c in range(k):
        ys=[y for y in range(n) if q[y]==c]
        for y in ys[1:]:
            for a in range(k):
                if zi.data[ys[0]][a]!=zi.data[y][a]:
                    return {'status':'obstructed','coefficient':'Z','obstruction':{
                      'source_block':a,'target_block':c,'targets':[ys[0],y],
                      'downset_counts':[int(zi.data[ys[0]][a]),int(zi.data[y][a])]},
                      'scope':'zeta does not preserve the supplied block-constant submodule'}
    b=matrix([[int(x) for x in zi.data[q.index(c)]] for c in range(k)],k,k,True)
    zi_inv=inverse(z);bi=inverse(b)
    assert zi==inc*b and zi_inv*inc==inc*bi
    assert all(v.denominator==1 for row in bi.data for v in row)
    nil=b+-identity(k);power=identity(k)
    for _ in range(n):power=power*nil
    assert power==zero(k,k)
    return {'status':'constructed','coefficient':'Z','element_count':n,'block_count':k,
      'indicator':inc.encoded(True),'zeta':z.encoded(True),'moebius':zi_inv.encoded(True),
      'restricted_zeta':b.encoded(True),'restricted_moebius':bi.encoded(True),
      'nilpotence_bound':n,'block_order_required':False,'division_by_block_sizes':False,
      'preserved':'block-constant functions and their zeta/Moebius transforms',
      'not_preserved_by_claim':['original poset','isotropy','all operations','native geometric realization']}


def partial_trace_chains(p):
    fields(p,'states actions independent max_cells')
    n=integer(p['states']);acts=sequence(p['actions']);m=len(acts);cap=integer(p['max_cells'])
    require(0<=n<=64 and m<=10 and 0<cap<=100000,'finite state/label/cell bounds required')
    for a in acts:
        sequence(a);require(len(a)==n,'one partial action value per state required')
        require(all(v is None or (type(v) is int and 0<=v<n) for v in a),'partial action value outside states')
    indep=set()
    for pair in sequence(p['independent']):
        sequence(pair);require(len(pair)==2,'independence pair required')
        a,b=map(integer,pair);require(0<=a<m and 0<=b<m and a!=b,'irreflexive label independence required')
        edge=tuple(sorted((a,b)));require(edge not in indep,'duplicate unordered independence pair');indep.add(edge)
    def apply(a,s):return None if s is None else acts[a][s]
    for a,b in sorted(indep):
        for s in range(n):
            ab=apply(b,apply(a,s));ba=apply(a,apply(b,s))
            if ab!=ba:
                return {'status':'obstructed','coefficient':'Z','obstruction':{'labels':[a,b],'state':s,'ab':ab,'ba':ba,
                  'kind':'domain-mismatch' if (ab is None)!=(ba is None) else 'endpoint-mismatch'},
                  'scope':'the supplied partial maps do not define the requested trace action'}
    basis=[];used=0
    for d in range(m+1):
        degree=[]
        for labels in combinations(range(m),d):
            if any(pair not in indep for pair in combinations(labels,2)):continue
            for s in range(n):
                t=s
                for a in labels:t=apply(a,t)
                if t is not None:degree.append((s,labels))
        used+=len(degree)
        if used>cap:return {'status':'budget-stop','coefficient':'Z','required_at_least':used,'max_cells':cap,
          'scope':'no absence or homology conclusion after the enumeration cap'}
        basis.append(degree)
    while len(basis)>1 and not basis[-1]:basis.pop()
    ds=[]
    for d in range(1,len(basis)):
        idx={x:i for i,x in enumerate(basis[d-1])};raw=[[0]*len(basis[d]) for _ in basis[d-1]]
        for j,(s,labels) in enumerate(basis[d]):
            for i,a in enumerate(labels):
                rest=labels[:i]+labels[i+1:];sign=(-1)**i
                raw[idx[(acts[a][s],rest)]][j]+=sign
                raw[idx[(s,rest)]][j]-=sign
        ds.append(raw)
    ranks=list(map(len,basis))
    for d in range(1,len(ds)):
        assert matrix(ds[d-1],ranks[d-1],ranks[d],True)*matrix(ds[d],ranks[d],ranks[d+1],True)==zero(ranks[d-1],ranks[d+1])
    contraction=rational_chain_contraction({'ranks':ranks,'boundaries':ds,'coefficient':'Q'})
    return {'status':'constructed','coefficient':'Z','chain':{'ranks':ranks,'boundaries':ds,'coefficient':'Z'},
      'basis':[[{'state':s,'labels':list(labels)} for s,labels in row] for row in basis],
      'rational_homology_ranks':contraction['homology_ranks'],
      'domain_and_endpoint_independence_checked':True,'integer_homology_not_inferred_from_rational_ranks':True}


def graph(raw,vertex_cap=128,edge_cap=512):
    fields(raw,'vertices edges');n=integer(raw['vertices']);edges=sequence(raw['edges'])
    require(0<=n<=vertex_cap and len(edges)<=edge_cap,'finite graph pilot size bound')
    out=[]
    for edge in edges:
        sequence(edge);require(len(edge)==2,'directed edge endpoint pair required')
        u,v=map(integer,edge);require(0<=u<n and 0<=v<n,'edge endpoint outside graph');out.append((u,v))
    return n,out


def embedding(raw,source,target):
    fields(raw,'vertices edges');sn,se=source;tn,te=target
    vs=sequence(raw['vertices']);es=sequence(raw['edges'])
    require(len(vs)==sn and len(es)==len(se),'graph map shape mismatch')
    require(all(0<=integer(v)<tn for v in vs) and all(0<=integer(e)<len(te) for e in es),'graph map outside target')
    require(len(set(vs))==len(vs) and len(set(es))==len(es),'monic graph maps required')
    require(all(te[es[i]]==(vs[u],vs[v]) for i,(u,v) in enumerate(se)),'graph incidence not preserved')
    return vs,es


def monic_graph_dpo(p):
    fields(p,'interface left right host interface_to_left interface_to_right match boundary')
    k=graph(p['interface']);l=graph(p['left']);r=graph(p['right']);g=graph(p['host'])
    klv,kle=embedding(p['interface_to_left'],k,l);krv,kre=embedding(p['interface_to_right'],k,r)
    mv,me=embedding(p['match'],l,g)
    boundary=sequence(p['boundary']);require(all(0<=integer(v)<g[0] for v in boundary),'exposed boundary outside host')
    dv={mv[v] for v in range(l[0]) if v not in klv}
    de={me[e] for e in range(len(l[1])) if e not in kle}
    dangling=[e for e,(u,v) in enumerate(g[1]) if e not in de and (u in dv or v in dv)]
    if dangling:return {'status':'obstructed','coefficient':'finite directed multigraphs',
      'obstruction':{'kind':'dangling','retained_incident_edges':dangling,'deleted_vertices':sorted(dv)}}
    lost=sorted(set(boundary)&dv)
    if lost:return {'status':'obstructed','coefficient':'finite directed multigraphs',
      'obstruction':{'kind':'exposed-interface-deletion','vertices':lost},
      'scope':'plain graph complement may exist, but not with the supplied boundary retained'}
    keepv=[v for v in range(g[0]) if v not in dv];keepe=[e for e in range(len(g[1])) if e not in de]
    gv={v:i for i,v in enumerate(keepv)};ge={e:i for i,e in enumerate(keepe)}
    d={'vertices':len(keepv),'edges':[[gv[u],gv[v]] for e in keepe for u,v in [g[1][e]]]}
    rv={krv[i]:gv[mv[klv[i]]] for i in range(k[0])}
    for v in range(r[0]):
        if v not in rv:rv[v]=len(keepv)+sum(x>=len(keepv) for x in rv.values())
    out_edges=deepcopy(d['edges']);re={kre[i]:ge[me[kle[i]]] for i in range(len(k[1]))}
    for e,(u,v) in enumerate(r[1]):
        if e not in re:re[e]=len(out_edges);out_edges.append([rv[u],rv[v]])
    h={'vertices':len(keepv)+r[0]-k[0],'edges':out_edges}
    kr={'vertices':[rv[i] for i in range(r[0])],'edges':[re[i] for i in range(len(r[1]))]}
    kd={'vertices':[gv[mv[klv[i]]] for i in range(k[0])],'edges':[ge[me[kle[i]]] for i in range(len(k[1]))]}
    # Two bounded inputs can glue to twice the input size. This postcondition
    # must not mistake valid output growth for a malformed input or obstruction.
    embedding(kr,r,graph(h,256,1024));embedding(kd,k,graph(d))
    return {'status':'constructed','coefficient':'finite directed multigraphs','complement':d,'result':h,
      'complement_to_host':{'vertices':keepv,'edges':keepe},'interface_to_complement':kd,
      'right_to_result':kr,'complement_to_result':{'vertices':list(range(len(keepv))),'edges':list(range(len(keepe)))},
      'result_boundary':[gv[v] for v in boundary],
      'deleted_host_vertices':sorted(dv),'deleted_host_edges':sorted(de),
      'scope':'two graph pushout squares for supplied monic rule/match, retaining the supplied vertex boundary',
      'unrestricted_hypergraph_or_SCFA_claim':False}


CONSTRUCTORS={'incidence_fold':incidence_fold,'partial_trace_chains':partial_trace_chains,'monic_graph_dpo':monic_graph_dpo}

def construct(kind,payload):
    try:
        require(type(kind) is str and kind in CONSTRUCTORS,'unknown finite incidence receiver')
        result=CONSTRUCTORS[kind](payload)
    except GuardError as e:result={'status':'rejected','reason':str(e)}
    return {**result,'constructor':kind,'schema':'Theory259FiniteIncidence-v1','automatic_promotions':0,
      'authority':'finite supplied-input construction only'}

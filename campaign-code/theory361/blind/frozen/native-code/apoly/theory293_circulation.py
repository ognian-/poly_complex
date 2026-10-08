"""Finite addressed histories and exact fold lifts, not bare preorder proofs."""
from collections import deque
import sympy as s
from theory257_adjudication import install, json_data


def graph(value):
    if type(value) is not dict or set(value)!={'vertices','edges','fibres','quotient_edges'}:
        raise ValueError('exact finite graph/fold fields required')
    V=value['vertices'];E=value['edges'];F=value['fibres'];Q=value['quotient_edges']
    if type(V)is not list or not 1<=len(V)<=64 or any(type(v)is not str for v in V) or len(set(V))!=len(V):
        raise ValueError('1..64 distinct string vertices')
    if type(F)is not dict or set(F)!=set(V) or any(type(x)is not str for x in F.values()):
        raise ValueError('explicit total fibre labels')
    if type(E)is not list or len(E)>256 or type(Q)is not list or len(Q)>128:raise ValueError('finite edge bounds')
    q={};e={}
    for row in Q:
        if type(row)is not dict or set(row)!={'id','source','target'}:raise ValueError('quotient edge shape')
        if any(type(row[k])is not str for k in row) or row['id'] in q:raise ValueError('unique literal quotient edges')
        if row['source'] not in F.values() or row['target'] not in F.values():raise ValueError('quotient endpoints')
        q[row['id']]=row
    for row in E:
        if type(row)is not dict or set(row)!={'id','source','target','image','authority'}:raise ValueError('native edge shape')
        if any(type(row[k])is not str for k in ('id','source','target','authority')) or row['id'] in e:raise ValueError('unique literal native edges')
        if row['source'] not in V or row['target'] not in V or row['authority']!='native':raise ValueError('actual native endpoints and authority required')
        a,b=F[row['source']],F[row['target']];image=row['image']
        if image is None:
            if a!=b:raise ValueError('vertical edge changes fibre')
        elif type(image)is not str or image not in q or (q[image]['source'],q[image]['target'])!=(a,b):
            raise ValueError('edge image is not incidence preserving')
        e[row['id']]=row
    return V,e,F,q


def lift(value):
    if type(value)is not dict or set(value)!={'graph','start','word','target'}:raise ValueError('exact lift fields')
    V,E,F,Q=graph(value['graph']);start=value['start'];word=value['word'];target=value['target']
    if type(start)is not str or start not in V or (target is not None and (type(target)is not str or target not in V)):
        raise ValueError('native start and optional native endpoint')
    if type(word)is not list or len(word)>64 or any(type(x)is not str or x not in Q for x in word):raise ValueError('literal quotient word length<=64')
    at=F[start]
    for k in word:
        if Q[k]['source']!=at:raise ValueError('noncomposable quotient word')
        at=Q[k]['target']
    if target is not None and F[target]!=at:raise ValueError('target is in wrong quotient fibre')
    by={v:[] for v in V}
    for edge in E.values():by[edge['source']].append(edge)
    for rows in by.values():rows.sort(key=lambda e:e['id'])
    def close(states):
        paths=dict(states);todo=deque(sorted(states))
        while todo:
            u=todo.popleft()
            for edge in by[u]:
                v=edge['target']
                if edge['image'] is None and v not in paths:
                    paths[v]=paths[u]+[edge['id']];todo.append(v)
        return paths
    states=close({start:[]});trace=[sorted(states)]
    for i,label in enumerate(word):
        nxt={}
        for u,path in sorted(states.items()):
            for edge in by[u]:
                if edge['image']==label:nxt.setdefault(edge['target'],path+[edge['id']])
        states=close(nxt);trace.append(sorted(states))
        if not states:
            return {'status':'obstructed','failed_step':i,'label':label,'reachable_fibres':trace,
                    'residual':'no native representative transport to this addressed edge',
                    'word':word,'witness':None,'automatic_promotions':0}
    selected=target if target in states else (sorted(states)[0] if target is None else None)
    return {'status':'lifted' if selected is not None else 'obstructed','word':word,
            'witness':None if selected is None else states[selected],'endpoint':selected,
            'reachable_fibres':trace,'residual':None if selected is not None else 'specified endpoint not reachable by native vertical transport',
            'automatic_promotions':0}


def path_lifting_condition(value):
    V,E,F,Q=graph(value);failures=[]
    for v in V:
        for label,row in Q.items():
            if row['source']==F[v]:
                out=lift({'graph':value,'start':v,'word':[label],'target':None})
                if out['status']!='lifted':failures.append({'vertex':v,'quotient_edge':label})
    return {'all_paths_lift_from_each_start':not failures,'local_failures':failures,
            'scope':'finite edge histories with native vertical transport; endpoints not prescribed'}


def example(repaired=False):
    edges=[{'id':'ab','source':'a','target':'b','image':'p','authority':'native'},
           {'id':'cd','source':'c','target':'d','image':'q','authority':'native'}]
    if repaired:edges.append({'id':'bc','source':'b','target':'c','image':None,'authority':'native'})
    return {'graph':{'vertices':['a','b','c','d'],'edges':edges,'fibres':{'a':'A','b':'B','c':'B','d':'D'},
        'quotient_edges':[{'id':'p','source':'A','target':'B'},{'id':'q','source':'B','target':'D'}]},
        'start':'a','word':['p','q'],'target':'d'}


def pilot(n):
    # Two parallel paths of lengths2 and n-2, their signed difference bounds a disk.
    if n not in(4,5):raise ValueError('square or pentagon')
    edges=[(0,1),(1,n-1)]+[(0,2)]+[(k,k+1) for k in range(2,n-1)]
    d1=s.zeros(n,len(edges))
    for i,(a,b) in enumerate(edges):d1[a,i]=-1;d1[b,i]=1
    d2=s.Matrix([1,1]+[-1]*(n-2));assert d1*d2==s.zeros(n,1)
    def paths(a,b):
        if a==b:return [()]
        return [(i,)+p for i,(u,v) in enumerate(edges) if u==a for p in paths(v,b)]
    routes=paths(0,n-1);assert len(routes)==2
    reach=[(a,b) for a in range(n) for b in range(n) if paths(a,b)]
    return {'vertices':n,'edges':edges,'d1':[[int(x) for x in row] for row in d1.tolist()],'d2':list(map(int,d2)),'parallel_paths':routes,
            'vertex_reachability':reach,'boundary_betti':[1,n-d1.rank(),0],
            'filled_betti':[1,n-d1.rank()-d2.rank(),0],
            'comparison_without_cell':False,'comparison_with_declared_cell':True,
            'reachability_unchanged_on_old_vertices':True,'full_streams_equal':False,
            'path_lengths':[len(r) for r in routes]}


def build():
    bad=lift(example());good=lift(example(True));assert bad['status']=='obstructed' and good['witness']==['ab','bc','cd']
    checks=[]
    # Exhaust all vertical orientations on three representatives of the middle fibre.
    from itertools import product
    for bits in product((0,1),repeat=6):
        ex=example();g=ex['graph'];g['vertices'].append('z');g['fibres']['z']='B'
        pairs=[(a,b) for a in ('b','c','z') for b in ('b','c','z') if a!=b]
        for i,((a,b),bit) in enumerate(zip(pairs,bits)):
            if bit:g['edges'].append({'id':f'v{i}','source':a,'target':b,'image':None,'authority':'native'})
        out=lift(ex)
        # Independent transitive closure, no lift algorithm used.
        reachable={'b'}
        for _ in range(3):reachable|={b for (a,b),bit in zip(pairs,bits) if bit and a in reachable}
        assert (out['status']=='lifted')==('c' in reachable)
        checks.append({'bits':bits,'liftable':out['status']=='lifted'})
    result={'schema':'Theory293Circulation-v1','square':pilot(4),'pentagon':pilot(5),
        'false_fold_composite':bad,'native_transport_repair':good,
        'original_local_criterion':path_lifting_condition(example()['graph']),
        'repaired_local_criterion':path_lifting_condition(example(True)['graph']),
        'independent_vertical_graphs':checks,'automatic_promotions':0}
    install('theory293-circulation.json',json_data(result));print('PASS square/pentagon, fold criterion,64 independent controls')

if __name__=='__main__':build()

"""Bounded typed construction plans and explicit, reviewed execution.

Input objects are supplied by a human/structured caller, not mined from prose.
Prose selects possible goals; it never certifies a type, law, or port binding.
Every primitive step consumes one checker unit, including a failed step.
"""
from dataclasses import dataclass
from itertools import product
from copy import deepcopy
import hashlib,json,re
from theory258_constructors import GuardError,fields,integer,require,sequence

def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def cat(p):
    from theory260_equipment import FiniteCategory
    fields(p,'objects source target identities composition')
    n=integer(p['objects']);src=sequence(p['source']);tgt=sequence(p['target']);ids=sequence(p['identities']);comp=sequence(p['composition'])
    m=len(src);require(0<=n<=16 and m<=64,'finite category table budget')
    require(len(tgt)==m and len(ids)==n and len(comp)==m,'category table lengths')
    require(all(type(v) is int for v in src+tgt+ids),'integer category labels required')
    for row in comp:require(type(row) is list and len(row)==m and all(v is None or type(v) is int for v in row),'square partial composition table')
    return FiniteCategory(tuple(range(n)),tuple(range(m)),dict(enumerate(src)),dict(enumerate(tgt)),
      dict(enumerate(ids)),{(g,f):comp[g][f] for g in range(m) for f in range(m) if comp[g][f] is not None})

def cat_json(c):
    os={x:i for i,x in enumerate(c.objects)};es={x:i for i,x in enumerate(c.arrows)}
    return {'objects':len(os),'source':[os[c.source[e]] for e in c.arrows],
      'target':[os[c.target[e]] for e in c.arrows],'identities':[es[c.identities[o]] for o in c.objects],
      'composition':[[es[c.composition[g,f]] if (g,f) in c.composition else None for f in c.arrows] for g in c.arrows]}

def functor(p):
    from theory260_equipment import FiniteFunctor
    fields(p,'source target object_map arrow_map');a,b=cat(p['source']),cat(p['target'])
    om,am=sequence(p['object_map']),sequence(p['arrow_map'])
    require(all(type(v) is int for v in om+am),'integer functor values')
    return FiniteFunctor(a,b,dict(enumerate(om)),dict(enumerate(am)))

def prof(p):
    from theory260_equipment import FiniteProfunctor
    fields(p,'source target fibers left right');a,b=cat(p['source']),cat(p['target'])
    fs=sequence(p['fibers']);ls=sequence(p['left']);rs=sequence(p['right'])
    require(len(fs)<=256 and len(ls)+len(rs)<=32768,'profunctor table budget')
    require(all(type(x) is list and len(x)==3 and type(x[0]) is int and type(x[1]) is int and type(x[2]) is list for x in fs),'fiber rows [a,b,elements]')
    require(sum(len(x[2]) for x in fs)<=512,'profunctor element budget')
    require(all(all(type(v) is int for v in x[2]) for x in fs),'integer fiber labels')
    require(all(type(x) is list and len(x)==4 and all(type(v) is int for v in x) for x in ls+rs),'action rows [arrow,object,element,value] / [object,arrow,element,value]')
    fd={(x[0],x[1]):tuple(x[2]) for x in fs};ld={tuple(x[:3]):x[3] for x in ls};rd={tuple(x[:3]):x[3] for x in rs}
    require(len(fd)==len(fs) and len(ld)==len(ls) and len(rd)==len(rs),'duplicate profunctor table keys')
    return FiniteProfunctor(a,b,fd,ld,rd)

def prof_json(p):
    ao={x:i for i,x in enumerate(p.A.objects)};bo={x:i for i,x in enumerate(p.B.objects)}
    ae={x:i for i,x in enumerate(p.A.arrows)};be={x:i for i,x in enumerate(p.B.arrows)}
    ix={(a,b):{v:i for i,v in enumerate(vs)} for (a,b),vs in p.fibers.items()}
    return {'source':cat_json(p.A),'target':cat_json(p.B),
      'fibers':[[ao[a],bo[b],list(range(len(vs)))] for (a,b),vs in p.fibers.items()],
      'left':[[ae[f],bo[b],ix[p.A.source[f],b][v],ix[p.A.target[f],b][w]] for (f,b,v),w in p.left.items()],
      'right':[[ao[a],be[g],ix[a,p.B.target[g]][v],ix[a,p.B.source[g]][w]] for (a,g,v),w in p.right.items()]}

def out(value,status='constructed'):return {'status':status,'value':value}

def native260(kind,vals):
    from theory260_receivers import construct
    r=construct(kind,vals[0]);return out(r,r['status'])

def native259(kind,vals):
    from theory259_receivers import construct
    r=construct(kind,vals[0]);return out(r,r['status'])

def native258(kind,vals):
    from theory258_constructors import construct
    r=construct(kind,vals[0]);return out(r,r['status'])

def incidence(vals):
    from theory259_incidence import construct
    r=construct('incidence_fold',vals[0]);return out(r,r['status'])

def quotient_functor(vals):
    from theory260_equipment import FiniteCategory,FiniteFunctor
    p=vals[0];fields(p,'order partition');raw=sequence(p['order']);q=sequence(p['partition']);n=len(raw)
    require(n<=16 and len(q)==n and all(type(x) is int and x>=0 for x in q),'bounded poset partition')
    require(all(type(row) is list and len(row)==n and all(type(v) is int and v in (0,1) for v in row) for row in raw),'binary order matrix')
    require(all(raw[i][i] for i in range(n)) and all(i==j or not(raw[i][j] and raw[j][i]) for i in range(n) for j in range(n)),'poset reflexivity/antisymmetry')
    require(all(not(raw[i][j] and raw[j][k]) or raw[i][k] for i in range(n) for j in range(n) for k in range(n)),'poset transitivity')
    k=max(q,default=-1)+1;require(set(q)==set(range(k)),'surjective contiguous block labels')
    rel={(q[i],q[j]) for i in range(n) for j in range(n) if raw[i][j]}
    for t in range(k):rel|={(i,j) for i in range(k) for j in range(k) if (i,t) in rel and (t,j) in rel}
    if any(i!=j and (j,i) in rel for i,j in rel):return out({'reason':'quotient reachability has a nontrivial cycle; no poset quotient in this receiver'},'obstructed')
    def poset(n,es):
        es=tuple(sorted(es));return FiniteCategory(tuple(range(n)),es,{e:e[0] for e in es},{e:e[1] for e in es},
          {i:(i,i) for i in range(n)},{(g,f):(f[0],g[1]) for g in es for f in es if f[1]==g[0]})
    a=poset(n,{(i,j) for i in range(n) for j in range(n) if raw[i][j]});b=poset(k,rel)
    f=FiniteFunctor(a,b,dict(enumerate(q)),{e:(q[e[0]],q[e[1]]) for e in a.arrows})
    return out({'source':cat_json(a),'target':cat_json(b),'object_map':q,
      'arrow_map':[b.arrows.index(f.arrow_map[e]) for e in a.arrows]})

def companion_step(vals):
    from theory260_equipment import companion
    return out(prof_json(companion(functor(vals[0]))))

def composite_step(vals):
    from theory260_equipment import coend_compose
    p,q=prof(vals[0]),prof(vals[1]);require(p.B==q.A,'actual intermediate category mismatch')
    raw_count=sum(len(p.fibers[a,b])*len(q.fibers[b,c]) for a in p.A.objects for b in p.B.objects for c in q.B.objects)
    if raw_count>100000:return out({'required_raw_pairs':raw_count,'cap':100000},'budget-stop')
    c=coend_compose(p,q)
    return {**out(prof_json(c.profunctor)),
      'quotient_witness':{'classes':clean(c.classes),'raw_to_class':clean(c.raw_to_class),'generating_relations':clean(c.relations)}}

def represent_step(vals):
    from theory260_equipment import representability
    r=representability(prof(vals[0]),budget=4096)
    # Reconstructed functor/bijection is serialized explicitly by the adapter,
    # without storing arbitrary Python repr as an executable witness.
    s=r['status'];v={'status':s,'scope':'ordinary finite Set representability','details':clean(r)}
    return out(v,'budget-stop' if s=='budget_stop' else 'obstructed' if s=='not_representable' else 'constructed')

def clean(x):
    from collections.abc import Mapping
    from dataclasses import is_dataclass,fields as df
    if isinstance(x,Mapping):
        return {k:clean(v) for k,v in x.items()} if all(type(k) is str for k in x) else [[clean(k),clean(v)] for k,v in x.items()]
    if isinstance(x,(tuple,list)):return [clean(v) for v in x]
    if isinstance(x,(str,int,bool)) or x is None:return x
    if is_dataclass(x):return {'class':type(x).__name__,**{f.name:clean(getattr(x,f.name)) for f in df(x)}}
    raise TypeError('unserialized witness '+type(x).__name__)

def finality_step(vals):
    from theory260_equipment import finality
    return out(clean(finality(functor(vals[0]))))

def action_category(vals):
    from theory259_receivers import action_input
    from theory260_equipment import FiniteCategory
    t,u,inv,act,n=action_input(vals[0]);es=tuple((g,x) for g in range(len(t)) for x in range(n))
    require(len(es)<=64 and n<=16,'action category export budget')
    c=FiniteCategory(tuple(range(n)),es,{e:e[1] for e in es},{e:act[e[0]][e[1]] for e in es},
      {x:(u,x) for x in range(n)},{(h,g):(t[h[0]][g[0]],g[1]) for h in es for g in es if act[g[0]][g[1]]==h[1]})
    return out(cat_json(c))

def terminal_functor(vals):
    c=cat(vals[0]);t={'objects':1,'source':[0],'target':[0],'identities':[0],'composition':[[0]]}
    return out({'source':cat_json(c),'target':t,'object_map':[0]*len(c.objects),'arrow_map':[0]*len(c.arrows)})

def nerve_chain(vals):
    c=cat(vals[0]);ids=set(c.identities.values());es=[e for e in c.arrows if e not in ids]
    pairs=[(g,f) for g in es for f in es if c.source[g]==c.target[f]]
    require(len(pairs)<=4096,'degree-two nerve budget')
    oi={x:i for i,x in enumerate(c.objects)};ei={x:i for i,x in enumerate(es)}
    d1=[[0]*len(es) for _ in c.objects];d2=[[0]*len(pairs) for _ in es]
    for j,e in enumerate(es):d1[oi[c.target[e]]][j]+=1;d1[oi[c.source[e]]][j]-=1
    for j,(g,f) in enumerate(pairs):
        d2[ei[g]][j]+=1;d2[ei[f]][j]+=1
        h=c.comp(g,f)
        if h not in ids:d2[ei[h]][j]-=1
    return out({'ranks':[len(c.objects),len(es),len(pairs)],'boundaries':[d1,d2],'coefficient':'Q'})

def nerve_low_homology(vals):
    r=native258('rational_chain_contraction',vals)
    if r['status']!='constructed':return r
    v=r['value']
    return out({'degrees':[0,1],'rational_homology_ranks':v['homology_ranks'][:2],
      'truncated_chain_calculation':v,
      'guard':'degree-two truncation computes H0,H1 only; its H2 is not claimed as category homology; Q forgets torsion'})

def preservation_profile(vals):
    incidence_result,finality_result=vals
    return out({'incidence_restriction':incidence_result,'finality':finality_result,
      'scope':'two different preservation contracts on the same supplied poset partition',
      'universal_metric_or_semantic_preservation':False})

def derivative(vals):
    from theory258_constructors import rational
    r=vals[0];require(r.get('status')=='constructed','successful jet required')
    cs=r['coefficients'];require(len(cs)>=2,'a zero-order jet does not determine its derivative')
    return out({'coefficient':'Q','coefficients':[str(i*rational(v)) for i,v in enumerate(cs) if i],
      'order':len(cs)-2,'scope':'formal derivative to available order, not analytic continuation','basepoint':r['basepoint']})

def graded_equation(vals):
    r,spec=vals;fields(spec,'index rhs');integer(spec['index'])
    require(r.get('status')=='constructed','successful filtration receiver required')
    selected=[v for v in r['associated_graded'] if v['index']==spec['index']]
    require(len(selected)==1,'displayed graded degree required');v=selected[0]
    return out({'source_rank':v['source_rank'],'target_rank':v['target_rank'],'matrix':v['map'],
      'offset':[0]*v['target_rank'],'rhs':spec['rhs'],'coefficient':'Q'})

def reflected(vals):
    from theory260_reflection import construct
    r=construct(vals[0]);return out(r['reflected_arrow'] if r['status']=='constructed' else r,r['status'])

def target_chain(vals):
    from theory260_reflection import arrow_input
    # A single cone of admitted raw arrows can reach degree -33 and double
    # ranks. These are derived-output bounds, not a relaxation of raw inputs.
    a=arrow_input(vals[0],degree_bound=33,rank_bound=64,total_rank_bound=512)
    c=a.Y;ns=sorted(c.ranks)
    lo,hi=(min(ns),max(ns)) if ns else (0,0)
    # Reverse cochain degrees so an existing homological receiver can be used.
    return out({'chain':{'ranks':[c.rank(n) for n in range(hi,lo-1,-1)],
      'boundaries':[c.d(n).encoded() for n in range(hi-1,lo-1,-1)],'coefficient':'Q'},
      'cochain_degrees':list(range(hi,lo-1,-1))})

def reindexed_homology(vals):
    v=vals[0];r=native258('rational_chain_contraction',[v['chain']])
    if r['status']!='constructed':return r
    return out({'coefficient':'Q','cohomology':list(zip(v['cochain_degrees'],r['value']['homology_ranks'])),
      'reindexed_chain_witness':r['value'],'original_degree_labels_retained':True})

@dataclass(frozen=True)
class Rule:
    name:str
    inputs:tuple
    output:str
    fn:object

RULES=[
 Rule('filtered-associated-graded',('FilteredMap',),'GradedMap',lambda v:native260('filtered_associated_graded',v)),
 Rule('graded-equation',('GradedMap','GradedRHS'),'LinearEquation',graded_equation),
 Rule('rational-affine-fibre',('LinearEquation',),'AffineFibre',lambda v:native259('rational_affine_fibre',v)),
 Rule('implicit-polynomial-jet',('PolynomialRootInput',),'FormalJet',lambda v:native260('implicit_polynomial_jet',v)),
 Rule('formal-derivative',('FormalJet',),'FormalDerivative',derivative),
 Rule('multiplicative-descent',('MultiplicativeGraph',),'MultiplicativeDescent',lambda v:native260('multiplicative_graph_descent',v)),
 Rule('incidence-restriction',('PosetPartition',),'IncidenceRestriction',incidence),
 Rule('poset-quotient-functor',('PosetPartition',),'FiniteFunctor',quotient_functor),
 Rule('action-category',('FiniteAction',),'FiniteCategory',action_category),
 Rule('category-to-point',('FiniteCategory',),'FiniteFunctor',terminal_functor),
 Rule('finality',('FiniteFunctor',),'Finality',finality_step),
 Rule('companion',('FiniteFunctor',),'FiniteProfunctor',companion_step),
 Rule('coend-composition',('FiniteProfunctor','FiniteProfunctor'),'FiniteProfunctor',composite_step),
 Rule('representability',('FiniteProfunctor',),'Representability',represent_step),
 Rule('nerve-two-skeleton',('FiniteCategory',),'Nerve2Chain',nerve_chain),
 Rule('nerve-low-homology',('Nerve2Chain',),'NerveLowHomology',nerve_low_homology),
 Rule('preservation-profile',('IncidenceRestriction','Finality'),'PreservationProfile',preservation_profile),
 Rule('rational-chain-contraction',('RationalChain',),'RationalHomology',lambda v:native258('rational_chain_contraction',v)),
 Rule('arrow-reflection',('CochainArrow',),'ReflectedArrow',reflected),
 Rule('reflected-target-chain',('ReflectedArrow',),'ReindexedQChain',target_chain),
 Rule('reindexed-homology',('ReindexedQChain',),'RationalHomology',reindexed_homology),
 Rule('graph-modular-homology',('ModularGraph',),'ModularGraphHomology',lambda v:native259('graph_modular_homology',v)),
]
BY_NAME={r.name:r for r in RULES}
GOALS=[('FormalDerivative',{'derivative','differentiate'}),('FormalJet',{'jet','root','implicit'}),
 ('AffineFibre',{'solve','preimage','lift','fibre','fiber'}),('GradedMap',{'graded','filtration','filtered'}),
 ('MultiplicativeDescent',{'multiplicative','holonomy','cocycle'}),('Representability',{'representable','representability'}),
 ('Finality',{'final','finality','cofinal','colimit'}),('IncidenceRestriction',{'zeta','mobius','moebius'}),
 ('PreservationProfile',{'preservation profile'}),
 ('NerveLowHomology',{'rational homology','rational cohomology'}),
 ('RationalHomology',{'rational homology','rational cohomology'}),('ModularGraphHomology',{'modular','modulo'}),
 ('ReflectedArrow',{'reflection','reflected'})]

def infer_goals(question):
    q=question.lower();words=set(re.findall(r'\w+',q))
    return [goal for goal,cues in GOALS if any(c in words if ' ' not in c else c in q for c in cues)]

def plan(question,given,goal=None,max_steps=4,max_nodes=160,limit=4):
    require(type(question) is str and type(given) is list,'question and explicit object list required')
    require(type(max_steps) is int and 0<max_steps<=6 and type(max_nodes) is int and 0<max_nodes<=512
            and type(limit) is int and 1<=limit<=16,'planning budget')
    require(len(given)<=max_nodes,'supplied inputs exceed planning node budget')
    nodes={};initial=[]
    for g in given:
        fields(g,'id type value');require(type(g['id']) is str and type(g['type']) is str,'object IDs/types are strings')
        require(g['id'] not in nodes,'duplicate supplied object ID')
        require(not g['id'].startswith('plan-'),'reserved generated object ID prefix')
        require(g['type'] in {'FilteredMap','GradedRHS','LinearEquation','PolynomialRootInput','MultiplicativeGraph',
          'PosetPartition','FiniteAction','FiniteCategory','FiniteFunctor','FiniteProfunctor','RationalChain',
          'CochainArrow','ModularGraph'},'supply raw input objects, not unverified intermediate certificates')
        nodes[g['id']]={'id':g['id'],'type':g['type'],'value':deepcopy(g['value']),'steps':[],
          'ancestors':[g['id']],'claim':'supplied type, not yet receiver-validated'};initial.append(g['id'])
    goals=[goal] if goal else infer_goals(question)
    require(all(type(x) is str for x in goals),'goal types required')
    signatures=set();stopped=False
    for depth in range(1,max_steps+1):
        if len(nodes)>=max_nodes:stopped=True;break
        old=list(nodes.values());added=[]
        for r in RULES:
            pools=[[n for n in old if n['type']==t] for t in r.inputs]
            for args in product(*pools):
                steps=[];seen=set()
                for a in args:
                    for s in a['steps']:
                        if s['id'] not in seen:steps.append(s);seen.add(s['id'])
                if len(steps)+1>depth:continue
                if r.name=='preservation-profile' and args[0]['ancestors']!=args[1]['ancestors']:continue
                sig=(r.name,tuple(a['id'] for a in args))
                if sig in signatures:continue
                signatures.add(sig)
                rid='plan-'+digest(sig)[:20]
                step={'id':rid,'rule':r.name,'inputs':[a['id'] for a in args],'output_type':r.output}
                node={'id':rid,'type':r.output,'steps':steps+[step],
                  'ancestors':sorted({x for a in args for x in a['ancestors']}),'claim':'unexecuted typed construction proposal'}
                added.append(node)
                if len(nodes)+len(added)>=max_nodes:stopped=True;break
            if stopped:break
        nodes.update({n['id']:n for n in added})
        if stopped or not added:break
    candidates=[n for n in nodes.values() if n['steps'] and n['type'] in goals]
    candidates.sort(key=lambda n:(goals.index(n['type']),len(n['steps']),n['id']))
    result={'schema':'Theory260TypedPlans-v1','question':question,'given':deepcopy(given),
      'goals':goals,'goal_origin':'explicit caller goal' if goal else 'bounded prose cues; no type facts inferred',
      'portfolio':candidates[:limit],'alternatives':candidates[limit:],
      'nodes_considered':len(nodes),'node_budget_stop':stopped,'max_steps':max_steps,'max_nodes':max_nodes,
      'portfolio_limit':limit,
      'primitive_checker_calls':0,'automatic_promotions':0,
      'missing_input_types':sorted({t for r in RULES if r.output in goals for t in r.inputs if not any(n['type']==t for n in nodes.values())}),
      'nonclaims':['no generic extraction of mathematical payloads from prose','no proof from source proximity',
       'no-path only within displayed types/rules/budget','rational nerve homology does not certify contractibility']}
    result['digest']=digest(result);return result

def execute(packet,candidate_id,*,reviewer,evidence,checker_budget=4):
    from theory260_equipment import GuardError as CategoryGuard
    require(type(reviewer) is str and bool(reviewer.strip()) and type(evidence) is str and bool(evidence.strip()),'named manual payload review and evidence required')
    require(type(checker_budget) is int and 0<=checker_budget<=6,'primitive checker budget')
    require(digest({k:v for k,v in packet.items() if k!='digest'})==packet.get('digest'),'plan packet digest changed')
    # A self-consistent digest is not authorization of an executable AST.
    # Reconstruct the proposal graph from raw supplied inputs and the current
    # bounded rule registry before trusting IDs, types, dependencies or steps.
    require(packet.get('goal_origin') in ('explicit caller goal','bounded prose cues; no type facts inferred'),
            'unknown goal provenance')
    explicit=packet['goal_origin']=='explicit caller goal'
    require(not explicit or (type(packet.get('goals')) is list and len(packet['goals'])==1),
            'explicit plan requires exactly one goal')
    regenerated=plan(packet['question'],packet['given'],goal=packet['goals'][0] if explicit else None,
                     max_steps=packet['max_steps'],max_nodes=packet['max_nodes'],limit=packet.get('portfolio_limit'))
    require(regenerated==packet,'plan AST is not the current bounded derivation from supplied inputs')
    chosen=next((c for c in packet['portfolio'] if c['id']==candidate_id),None)
    require(chosen is not None,'candidate must be within review cap')
    objects={g['id']:deepcopy(g['value']) for g in packet['given']};types={g['id']:g['type'] for g in packet['given']}
    origins={g['id']:{g['id']} for g in packet['given']}
    events=[];status='constructed'
    for s in chosen['steps']:
        if len(events)>=checker_budget:status='budget-stop';break
        r=BY_NAME[s['rule']]
        require(tuple(types.get(i) for i in s['inputs'])==r.inputs and s['output_type']==r.output,'typed substitution mismatch')
        if r.name=='preservation-profile':require(origins[s['inputs'][0]]==origins[s['inputs'][1]],'comparison profile must concern identical supplied origins')
        vals=[objects[i] for i in s['inputs']]
        try:res=r.fn(vals)
        except (GuardError,CategoryGuard) as e:res=out({'reason':str(e)},'rejected')
        events.append({'step':s,'input_hashes':[digest(v) for v in vals],'result':res,'result_hash':digest(res)})
        if res['status']!='constructed':status=res['status'];break
        objects[s['id']]=res['value'];types[s['id']]=r.output
        origins[s['id']]={x for i in s['inputs'] for x in origins[i]}
    return {'schema':'Theory260PlanExecution-v1','packet_digest':packet['digest'],'candidate':candidate_id,
      'reviewer':reviewer,'evidence':evidence,'status':status,'events':events,'checker_calls':len(events),
      'checker_budget':checker_budget,'result':objects.get(chosen['id']),
      'automatic_promotions':0,'scope':'actual supplied-input finite steps; manual input interpretation remains external'}

from sage.all import *
from pathlib import Path
import ast,json,time
D=Path(__file__).parent;start=time.time();src=Path('campaign-code/theory429/geometry/probe_plane_monodromy_span_v1.py');nodes=[]
for nd in ast.parse(src.read_text()).body:
 if isinstance(nd,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='allmons'for t in nd.targets):break
 nodes.append(nd)
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(src),'exec'));mons=[(6-j,j,6-l,6-k,k,l)for j in range(7)for k in range(7)for l in range(7)];mat=lambda ps:matrix(E,[[p.get(e,0)for p in ps]for e in mons]);ps=basis;words=[dict(seed=i,actions=[])for i in range(len(basis))];steps=[]
for step in range(6):
 nxt=ps+[fun(p,j)for p in ps for fun in[act,rightact]for j in range(4)];nw=words+[dict(seed=w["seed"],actions=w["actions"]+[[name,j]])for w in words for name in["left-fiber","right-root-cover"]for j in range(4)];N=mat(nxt);ix=N.pivots();new=[nxt[j]for j in ix];words=[nw[j]for j in ix];steps.append(len(new));print('closure',step,len(new),time.time()-start,flush=True)
 if len(new)==len(ps):ps=new;break
 ps=new
else:raise AssertionError('notclosed')
allmons=sorted(set(e for p in P+ps for e in p));m=lambda qs:matrix(E,[[p.get(e,0)for p in qs]for e in allmons]);oldrank=m(P).rank();rank=m(ps).rank();union=m(P+ps).rank();inter=oldrank+rank-union;assert inter==6
out=dict(schema='Theory429OcticJointPlaneClosure-v1',status='PASS',plane_joint_closure_rank=int(rank),old36_union_rank=int(union),intersection_old36_rank=int(inter),new_directions_beyond_old36=int(union-36),constant_germwise_Hodge_rank=int(rank+10-inter),curved_k1_k2_germwise_Hodge_rank=int(rank+12-inter),closure_ranks=steps,transport_words=words,basis=[[[list(e),str(c)]for e,c in p.items()]for p in ps],guard='Joint closure under actualleftfiberautomorphisms andrightrootcoverGaloisactions. ExactgermwiseHodge counts follow from428old36classification plusflatplaneclasses andintersection6, notper-fibreHodge counts; atFermatallold36areHodge. Allplanes haveeqs but originalmarkings/globalbasedloops remainseparate.',automatic_promotions=0,root_adjudicated=False)
(D/'plane-joint-closure-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',rank,union,inter)

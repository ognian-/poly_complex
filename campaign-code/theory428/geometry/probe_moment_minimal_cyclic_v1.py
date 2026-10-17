from pathlib import Path
import ast,json
old=Path('campaign-code/theory424/geometry/probe_moment_arity6_v2.py');nodes=[]
for nd in ast.parse(old.read_text()).body:
 if isinstance(nd,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='n'for t in nd.targets):break
 nodes.append(nd)
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(old),'exec'));D=Path(__file__).parent
hom=lambda v,deg:vector(K,[-(v[1]+g*v[0])/(2*g),0,v[0]/g])if deg==1 else Z
xx=((0,1),(1,2),(1,2));bare=l3.get(xx,Z);corr=Z
for p in shuffles(3,2):
 aa=[xx[t]for t in p[:2]];vv=l2.get(tuple(aa),Z);deg=sum(a[0]for a in aa);hv=hom(vv,deg);rest=[(deg-1,0),xx[p[2]]];corr+=sign(p,xx)*op(l2,rest,(0,deg-1,hv))
print('bare',bare,'tree',corr,'projected±',bare[2]-corr[2],bare[2]+corr[2])
out=dict(status='PASS-EXPLICIT-FIRST-MINIMAL-COMPARISON',input='E0,F1,F1',bare_l3=list(map(str,bare)),two_binary_tree_sum=list(map(str,corr)),projected_difference=str(bare[2]-corr[2]),projected_sum_other_sign=str(bare[2]+corr[2]),guard='Thecyclicsource requiresperfectdegree-3 pairing; presentbeta ischaindegenerate ofdegree-1. Signnormalization ofminimalmodel mustmatchthesource before anynonzeroobstructionclaim.',automatic_promotions=0)
(D/'moment-minimal-cyclic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')

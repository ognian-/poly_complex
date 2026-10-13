from pathlib import Path
from itertools import product
import json,runpy,sys
from sage.all import QQ,matrix,vector
D=Path(__file__).parent;ns=runpy.run_path('campaign-code/theory393/root/phase_prefix_inclusions_v1.py');stage,ros,lam,mass=[ns[k]for k in['stage','ros','lam','mass']];a,_=stage(0);b,_=stage(3);c,_=stage(6)
key=lambda p:(p['degree'],p['start'],p['blue'],p['red']);aidx={key(p):i for i,p in enumerate(a)};bidx={key(p):i for i,p in enumerate(b)};groups={i:[]for i in range(len(a))};groups2={i:[]for i in range(len(b))}
for j,p in enumerate(b):
 n,m=[l-3 for l in p['degree']];i=aidx[((n,m),p['start'],p['blue'][:n],p['red'][:m])];groups[i].append(j);assert p['weight']/a[i]['weight']==QQ(1)/6 and p['grade']==a[i]['grade']
for j,p in enumerate(c):
 n,m=[l-3 for l in p['degree']];i=bidx[((n,m),p['start'],p['blue'][:n],p['red'][:m])];groups2[i].append(j);assert p['weight']/b[i]['weight']==QQ(1)/6 and p['grade']==b[i]['grade']
assert all(len(v)==6 for v in groups.values())and all(len(v)==6 for v in groups2.values())
# Sourceformulaonly, no executionofpriorconstructor oroverwritinghistoricaloutputs.
s=Path('campaign-code/theory393/integral-history/path_laplacian_v1.py').read_text();env={'matrix':matrix,'vector':vector,'QQ':QQ,'Q':lambda a,b=1:QQ(a)/QQ(b),'product':product};exec(s[s.index('def execute('):s.index('a=execute(')],env);calc=env['execute'];L6=matrix(QQ,calc([2,3])['Laplacian']);outputs=[]
for schedule in[[2,3,2,3],[2,3,2,2]]:
 z=calc(schedule);LL=matrix(QQ,z['Laplacian']);N=LL.nrows();J=matrix(QQ,N,6,lambda i,j:int(i//(N//6)==j));assert LL*J==J*L6 and J*vector(QQ,[1]*6)==vector(QQ,[1]*N);mu=vector(QQ,[QQ(1)/N]*N);assert mu*J==vector(QQ,[QQ(1)/6]*6)
 outputs.append(dict(schedule=schedule,leaf_count=N,intertwining_zero=True,state_pushforward=['1/6']*6,replication=N//6))
o=dict(schema='Theory394ConditionalAFIntertwining-v1',tests=[67,2],actual_root_stages=[len(a),len(b),len(c)],all_prefix_fibres=len(groups)+len(groups2),three_step_conditional_branching=6,all_actual_PF_weight_ratios='1/6',all_grades_retained=True,all_nine_period_summands_preserved=True,source_operator_intertwinings=outputs,explanation='Atactualbalanced3stepAFinclusion,everyoldprefixhasexactly6legalretainedtails,eachPFconditionalweight1/6. Onconditionaldiagonalprefixobservables, rootembeddingisreplication; sourcecylinderLaplacianintertwines thisrefinement becausenewdetaillevelsannihilateoldprefixfunctions. Exactmatricescheck6->36 and6->24 withfullstate normalization.',scope='The35two-colourstartinglabelsremain distinct;875fourcolourlabelsindexconditionalcopies. RootactualAFhasonlythedeclaredtwo-colour35endpointgraph. The4colourL24extension isaconditionalprefixadapter, notanidentifiedfull4colourAF/graphCstarororiginalphysicalmetric.',matrix_algebra_guard='TheLaplacianisdefinedoncommutativediagonalprefixobservables. Itsintertwiningdoesnotextendit automaticallytoalloffdiagonalAFmatrixunitsoridentifytheglobalgaugegenerator/index5expectation.',next='Supplyoffdiagonaloperator/domainextensionandoriginalphysicalPFmetric; comparethegiven875startingprefixeswithanactual4colourbalancedAFsystembeforeglobaloperatorclaim.',automatic_promotions=0)
(D/'conditional-af-intertwining-v1.json').write_text(json.dumps(o,sort_keys=True,indent=2)+'\n');print('AFstages',o['actual_root_stages'],'exact6tail',o['all_prefix_fibres'])

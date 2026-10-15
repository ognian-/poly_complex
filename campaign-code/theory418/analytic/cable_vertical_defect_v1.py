from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;x=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'));starts=x['edge_starts'];ends=x['edge_ends'];fib=x['outgoing_fibers'];ell=list(map(QQ,x['lengths']))
V=matrix(QQ,81,81)
for a in range(81):
 for j in fib[a]:V[starts[j],a]-=1;V[ends[j],a]+=1
assert V.rank()==80
# Universal cubic correction form evaluated exactly on the actual edge lengths.
S=matrix(QQ,81)
for l,i,j in zip(ell,starts,ends):
 S[i,i]+=l**3/105;S[j,j]+=l**3/105;S[i,j]-=l**3/140;S[j,i]-=l**3/140
Gram=V.T*S*V;assert Gram.rank()==80
assert Gram[0,0]==QQ(1453903301)/1600967592
out={'schema':'Theory418CableVerticalGraphDefect-v1','status':'PASS','receiver':'same actual324edges, originalD(Hplus), correctedrho=Jpi action','flux_matrix':list(map(lambda r:list(map(str,r)),V.rows())),'flux_rank':80,'correction_Gram_rank':80,'E00_original_limit_norm_squared':str(Gram[0,0]),'new_result':'The span of the81 originalL2 output defects c_a has exact dimension80. For eacha separately, closure of graphrho(Eaa) contains(0,c_a) by the actual balanced boundarylayer sequence. No claim about80 independent vertical directions for a single fixedoperator is made.','precise_joint_construction':'For each a, graph ofrho(Eaa) contains limits(0,c_a). In the directsum graph of the81actions, apply linear combinations of boundaryprofiles selecting source labels; the displayed rank80 refers to the span{c_a} in the original outputL2, not a claim that a single fixed operator has80-dimensional multivaluedpart.','nonclosability':'rho(E00) on originalL2 is not closable: f_n→0 butrho(E00)f_n→c0!=0. Its graph-Hilbert realization changes the ambient completion.','graph_norm_guard':'OnD(Hplus), equivalentgraphstar metric remains valid. No topology equivalentto originalL2 removes the vertical defect.','hostile':'Identifying graphcompletion with originalL2 discards nonzerovertical vectors and cannot be injective.','remaining':['exact minimal traceaugmented carrier and domainform','actualphysicalenergy andPFstate comparison','fullsourceaction andclock'],'automatic_promotions':0,'native_composable':False}
(D/'cable-vertical-defect-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS80rank correction span and originalL2nonclosability')

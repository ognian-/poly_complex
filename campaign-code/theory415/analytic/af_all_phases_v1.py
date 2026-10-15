"""A simultaneously full central-support compression of all nine AF phases."""
from sage.all import *
from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent;sys.path.insert(0,str(Path('campaign-code/theory393/root').resolve()))
from phase_prefix_inclusions_v1 import stage
p,groups=stage(3);representatives={}
for end in sorted(groups): representatives.setdefault((end[0][1],end[1][1]),end)
assert len(representatives)==9
rows=[];all_indices=[]
for phase,end in sorted(representatives.items()):
    ids=groups[end];chosen=[next(j for j in ids if p[j]['grade']==g) for g in [-2,-1,0,1,2]]
    chosen.append(next(j for j in ids if p[j]['grade']==0 and j not in chosen))
    assert len(set(chosen))==6
    weights=[p[j]['weight'] for j in chosen]
    grades=[p[j]['grade'] for j in chosen]
    assert grades==[-2,-1,0,1,2,0]
    all_indices+=chosen
    rows.append({'phase':list(phase),'endpoint':str(end),'prefix_indices':chosen,'prefix_degrees':[list(p[j]['degree']) for j in chosen],'grades':grades,'conditional_PF_weights':list(map(str,[w/sum(weights) for w in weights])),'compression_mass':str(sum(weights)),'all_five_original_grade_corners_met':True})
assert len(set(all_indices))==54
mass=sum(p[j]['weight'] for j in all_indices)
for row in rows: row['global_compression_phase_weight']=str(sum(p[j]['weight'] for j in row['prefix_indices'])/mass)
out={'schema':'Theory415AllPhaseAFCompression-v1','status':'PASS','actual_stage':3,'rows':rows,'total_prefixes':54,'original_grade_corners_met':45,'global_compression_mass':str(mass),'construction':'For each of the nine actual factor phases choose the displayed six matrix units at its named endpoint. Their sum q is full in M and in N, because it meets each of the nine ambient factor summands and each of the 45 grade factor summands. The actual partial isometries give qMq = directsum_(nine phases) M6(R_phase), and qNq = directsum_(nine phases)(R+R+M2(R)+R+R).','expectation':'q E(x) q=E(qxq), with the exact grade pinching and actual conditioned PF weights. All phase labels and the doubled grade-zero block remain.','new_scope':'This simultaneous full projection yields Morita correspondences Mq and Nq to their corners and covers all 45 original grade factors, unlike the former single-phase compression. It does not identify the whole unital inclusion with the smaller corner.','source_guard':'Suzuki source requires a free H-minimal/F2-amenable Cantor action; no such action follows from full corner support. The source-action and state-preserving obstruction remain.','remaining':'An original unital expectation/graph/source-action comparison, compatible across whole factors, and physical metric/clock maps remain.','automatic_promotions':0,'native_composable':False}
(D/'af-all-phases-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all nine phases and all 45 original grade factors met by the full projection')

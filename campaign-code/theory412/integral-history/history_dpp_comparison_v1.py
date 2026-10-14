from pathlib import Path
from fractions import Fraction as Q
import json,sys
D=Path(__file__).parent;sys.path.insert(0,'campaign-code/theory411/integral-history');import partition_dispatcher_v1 as P
rows=[]
for group0 in [list(range(27)),list(range(0,81,3)),list(range(1,81,4))]:
 group1=[i for i in range(81)if i not in group0];groups=sorted([group0,group1],key=min);left,right=groups
 w={i:sum(P.TRANSITION[i][j]for j in left)for i in right};mass=sum(w.values());assert mass>0
 post={i:Q(w[i],mass)for i in right};dpp={i:Q(1,len(right))for i in right};tv=sum(abs(post[i]-dpp[i])for i in right)/2
 assert tv>0
 witness=next(i for i in right if post[i]!=dpp[i]);rows.append({'partition':groups,'original_history':[0,1],'initial_law':'uniformonall81vertices','Markov_conditional_endpoint':{str(i):str(v)for i,v in post.items()},'DPP_conditional_endpoint':'uniformonrightblockafterconditioningonepointinleftblock','total_variation':str(tv),'witness_vertex':witness,'Markov_probability':str(post[witness]),'DPP_probability':str(dpp[witness])})
out={'schema':'Theory412ActualHistoryConditionalDPPLawComparison-v1','status':'PASS','automatic_promotions':0,'rows':rows,'source_rank_guard':'ProjectionDPPfromdisjointnormalizedblockvectorshasonepointperblock; conditioningoneleftpointisfullrowrankand leavesuniformrightblockintensity. ThisisthesourceconditionalSchurcomplementreceiver.','new_result':'Threechangedactualpartitions showtheoriginalWork2MarkovhistoryendpointlawisnotthesourceconditionalDPP law; exactTVwitnessesretainactualtransitionweights. Samepartition/coarsecoordinatesdonotidentifyprobabilitymodels.','hostile':'SubstituteDPPuniformrightlawforactualMarkovposterior: thedisplayedvertexprobabilityfails. ThisdoesnotexcludeacouplingoradifferentnonprojectionDPPwithadditionalparameters.','remaining':'Constructanexplicitfinehistorysource-lawadapterorretainseparateprobabilitytypes; nativecompilerportsandphysicalclock remain.'}
(D/'history-dpp-comparison-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual3history/DPP laws distinct',[r['total_variation']for r in rows])

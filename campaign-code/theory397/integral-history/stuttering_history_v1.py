from pathlib import Path
from itertools import combinations
import json,gzip,math
D=Path(__file__).parent;s=json.load(gzip.open(D/'two-independent-selectors-v1.json.gz','rt'));rows=[]
for n,m in[(2,3),(3,4),(4,4)]:
 words=[]
 for ix in combinations(range(n+m),n):
  word=''.join('A'if i in ix else'B'for i in range(n+m));words.append(word)
 assert len(set(words))==math.comb(n+m,n);rows.append(dict(A=n,B=m,coarse_endpoint=[n,m],retained_history_count=len(words),retained_histories=words))
clock=[]
for i in[0,80,81,1458,2915]:
 r=s['rows'][i];cuts=r['native']['cuts'];L=r['native']['steps'];assert len(cuts)==2 and cuts[-1]==L
 intervals=[[0,cuts[0]-1,0],[cuts[0],cuts[1]-1,1],[cuts[1],cuts[1],2]];assert sum(b-a+1 for a,b,k in intervals)==L+1;clock.append(dict(atom=i,initialized_word=r['word'],primitive_step_count=L,macro_cut_section=[0]+cuts,monotone_ordinal_map_intervals=intervals,full_inverse=r['native']['full_inverse']))
out=dict(schema='Theory397RetainedHistoryStutteringCorrespondence-v1',test=53,all_shuffle_families=rows,actual_native_clock_maps=clock,exact_stuttering='For eachactualinitializednativeinput, q:[0,L]->[0,2] isthenondecreasingmapwiththecomputedcutfibres; s=[0,cut1,cut2] isamonotonesection andq s=id. Fibresarecontractibleintervals. Theretainedlabelconsistsoftheentireinitialword andactualprimitiveexecution, so thisisatrace-labelledcorrespondence.',all_history_obstruction='Foranyn,m>0 thebinomial(n+m,n) shufflewords haveidenticalcoarseendpointandpairwisedifferentfullhistoryterminalstates. A2cellintheoriginalpath2categoryrequiresparallel1arrowswiththesamesourceandtarget. Consequently no two distinctshufflepathscanbecomeanoriginal2cellwhilean injectivefullhistoryterminalobserver ispreserved.',changed_enrichment='An actiongroupoid ofshufflepermutations can addinvertiblearrowsbetweenhistorylabels and makeahistory-equivariantcomparison. Itchanges thearrowsandrequiresequivariance oftheobserver, notobserverequality; itisnotanoriginalnative2cellcompiler.',attaching_guard='Acontractibleordinalclockfibre doesnotalterthedegreeoftheindependentw^mcell. Newactualsource20nonproductrelatorsandRAAGnilattachments aresuppliedseparately; rootscup/barcomparisonmustconsumeeachliteralword.',physical_guard='q usesactualprimitiveinstructionsteps, nottheoriginalphysicalflow. Nooriginalforceorhittingtimeintertwining follows.',next='Constructanallowedhistory-equivarianthigherreceiverwithitsliteralnewarrows and comparetheactualattachingword/diagonal; retainoriginalfullhistoryquestionwhen onlyequivarianttransportisavailable.',automatic_promotions=0)
(D/'stuttering-full-history-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('allshufflehistoryobstruction;5actualclockquotients')

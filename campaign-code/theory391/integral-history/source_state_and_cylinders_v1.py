from pathlib import Path
from itertools import product,combinations
from fractions import Fraction as Q
from collections import defaultdict,Counter
import json,runpy
D=Path(__file__).parent
save=lambda n,o:(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),sort_keys=True,indent=2)+'\n')
old=json.load(open('campaign-code/theory390/integral-history/new-cylinder-from-uncovered-remainder-v1.json'));conditions={int(k):v for k,v in old['initial_conditions'].items()};unvisited=min(conditions)-1;mass=Q(old['bernoulli_disclosure_mass']);rows=[]
for bit in[0,1]:
 co=dict(conditions);co[unvisited]=bit;rows.append(dict(conditions=co,split_bit=unvisited,value=bit,Bernoulli_mass=str(mass*(Q(5,9)if bit==0 else Q(4,9))),physical_tube_bound=old['physical_distance_bound_both_endpoints']))
assert sum(Q(r['Bernoulli_mass'])for r in rows)==mass
save('next-unvisited-cylinder-split-v1',dict(schema='Theory391CylinderRefinement-v1',tests=[6],old_cylinder_conditions=conditions,children=rows,cover='Thetwochildrenpartitiontheoldnewlycoveredcylinderexactly; eachisasubsetandthereforeinheritsbothcertifiedendpointtubesandtheiroriginalroutejets.',physical_integration='For an actual itineraryaccess map iota fromthegeometriccarrier, thechildmass is integral 1_{iota^-1(child)} mu / integral mu. The newangularCDFaccess map constructs a different declaredangularword; equating itsbitswithsourceindices'+str(unvisited)+' requires the missingiota. Hence no Bernoulliproduct is passedoff as thephysical integral.',remaining='Theolduncoveredeventoutside thisparentcylinderstillneedsroutes; originalgeometriciotaandchildindicatorfibresare missing.'))
# Literal fine-state kernel on actual fivevertexgraphs, not a verbal analogy.
N=5;edges=list(combinations(range(N),2));color=(0,0,1,1,1);groups=defaultdict(list)
def stats(mask,classes):
 return tuple(tuple(sum(bool(mask>>i&1)for i,e in enumerate(edges)if v in e and e[1-e.index(v)]in C)for C in classes)for v in range(N))
classes=[tuple(i for i,c in enumerate(color)if c==b)for b in[0,1]]
for mask in range(1<<len(edges)):
 deg=stats(mask,classes);nxt=tuple((int(d[1]>d[0])if d[1]!=d[0]else color[i])for i,d in enumerate(deg));newclasses=[tuple(i for i in range(N)if(color[i],nxt[i])==c)for c in product(range(2),repeat=2)];profile=stats(mask,newclasses);groups[deg].append((mask,nxt,profile))
chosen=next((deg,ls)for deg,ls in groups.items()if len({z[2]for z in ls})>1);deg,ls=chosen;dist=Counter(z[2]for z in ls);assert len({z[1]for z in ls})==1
save('actual-fine-graph-kernel-v1',dict(schema='Theory391FineGraphKernel-v1',source_actions=[17,33],vertices=N,edge_order=edges,initial_word=color,retained_degree_profile=deg,conditional_graphs=[z[0]for z in ls],same_next_partition=ls[0][1],next_profile_distribution=[dict(profile=k,probability=str(Q(v,len(ls))))for k,v in dist.items()],exact_enumeration=1<<len(edges),proof='For thefixedequitableblockdegreeprofile, sourceK1samples eachinternal/bipartiteblockgraphuniformlyandindependently. Everyadmissiblegraphhasthesameprobability, soexactenumerationgives thedisplayedconditional law. Thecurrentprofile determinesnextpartition, but the finerretaineddegreeprofile remainsrandom withthecomputednontrivial distribution.',recorder_adapter='Theactualtagworkword00111doesnotencodegraphdegrees or theconditionalgraphdraw. Its deterministictagstepcannot beassertedtointertwine thisnondegeneratenext-profilekernel without supplyingextragraphstate/randomness. This is anexactreceiverlocal originalsourcepredicate test, not merely sharedterminology.'))
# A source old-position status observer on two actualcolliding native inputs.
s=Path('campaign-code/theory383/integral-history/source_controls_v1.py').read_text();ns={};exec(s[s.index('def schedule(w)'):s.index('\nws=')],ns);schedule=ns['schedule'];S=runpy.run_path('campaign-code/theory390/integral-history/native_tag_service_v1.py');rr=[]
for word in['0101101','0001101']:
 out=S['execute']({'schema':'Theory390TagRecorderInput-v1','word':word});forest=''.join('EH'if c=='1'else'HH'for c in word);scores=tuple(3 if forest[i:i+2]=='EH'else -1 for i in range(len(forest)));rr.append(dict(input_word=word,output_word=out['output_word'],source_forest_segment='L'+forest+'L',source_literal_scores=scores,old_position_schedule=schedule(scores),full_history_digest=out['native_trace_sha256']))
assert rr[0]['output_word']==rr[1]['output_word']and rr[0]['old_position_schedule']!=rr[1]['old_position_schedule']
save('native-old-position-status-v1',dict(schema='Theory391NativeOldPosition-v1',source_actions=[16],rows=rr,claim='The literal sourceI/O/candidate/acceptedstatus retainsdifferentold-position decisions on two actualnativeinputhistories with identicalworkoutput. Fullhistoryrecovers thedeletedbit; work-onlyoutputcannotcarry thesourceobserver.',remaining='An equivariantgraphorforesttonativerecorderintertwiner remainsseparate; numericalscore equality doesnot identifyfullstatus.'))
print('splitbit',unvisited,'graphconditional',len(ls),'profiles',len(dist),'nativecollision')

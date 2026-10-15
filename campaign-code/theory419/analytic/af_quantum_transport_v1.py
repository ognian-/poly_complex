from sage.all import *
from pathlib import Path
import sys,json
D=Path(__file__).parent;sys.path.insert(0,str(Path('campaign-code/theory393/root').resolve()))
from phase_prefix_inclusions_v1 import stage,ros
p,g=stage(3);q,h=stage(4)
idx={(z['degree'],z['start'],z['blue'],z['red']):i for i,z in enumerate(q)}
images=[]
for z in p:
 tails=[(i,j,(e[1],f[1]))for i,e in enumerate(ros[0][1])for j,f in enumerate(ros[1][1])if(e[0],f[0])==z['end']]
 ids=[idx[((z['degree'][0]+1,z['degree'][1]+1),z['start'],z['blue']+(i,),z['red']+(j,))]for i,j,w in tails]
 assert sum(q[i]['weight']for i in ids)==z['weight'];assert all(q[i]['grade']==z['grade']for i in ids);images.append(ids)
assert sorted(i for ids in images for i in ids)==list(range(len(q)))
old=json.load(open('campaign-code/theory418/analytic/af-quantum-completion-output-v1.json'))
chosen=set(i for row in json.load(open('campaign-code/theory415/analytic/af-all-phases-output-v1.json'))['rows']for i in row['prefix_indices']);chosen_next=set(j for i in chosen for j in images[i]);rows=[]
for z in old['rows']:
 i,j=z['bridge_matrix_unit'];assert i in chosen and j not in chosen
 bridge=list(zip(images[i],images[j]));assert bridge and all(q[a]['end']==q[b]['end']and q[a]['grade']==q[b]['grade']for a,b in bridge)
 assert all(a in chosen_next and b not in chosen_next for a,b in bridge)
 # iota preserves every matrix unit relation because the tail labels are
 # identical for common endpoints and distinct tails give orthogonal factors.
 witnesses=[]
 for a,b in bridge:
  end=q[a]['end'];grade=q[a]['grade'];allids=[k for k in h[end]if q[k]['grade']==grade];I=[k for k in allids if k in chosen_next];J=[k for k in allids if k not in chosen_next]
  assert a in I and b in J and len(I)+len(J)==len(allids)
  witnesses.append(dict(endpoint=end,grade=grade,retained=len(I),discarded=len(J),missing_real_coherences=2*len(I)*len(J)))
 rows.append(dict(phase=z['phase'],old_bridge=[i,j],new_bridge_summands=bridge,descendant_blocks=witnesses))
# Pinching commutes exactly with the changed inclusion:
# coefficient of Eij survives iff i,j have equal chosen membership, and
# every corresponding pair of children has exactly that same membership.
for i,ids in enumerate(images):assert all((i in chosen)==(j in chosen_next)for j in ids)
out=dict(schema='Theory419AFQuantumStageTransport-v1',status='PASS',old_stage=3,new_stage=4,old_prefixes=len(p),new_prefixes=len(q),old_projection_rank=len(chosen),new_projection_rank=len(chosen_next),rows=rows,conditional_expectation='Phi_P(X)=PXP+(1-P)X(1-P); iota Phi_P=Phi_iota(P) iota holds on every matrix unit and hence the entire actual finite stage.',state='Exact PF path weights are preserved by tail sums on every actual prefix.',inductive_result='Starting with the actual P3, define Pk=iota3k(P3). The compatible pinching expectations extend contractively to the declared AF inductive limit. Each inherited bridge transports as the displayed nonzero sum of cross-corner matrix units; coherence is not lost by this declared inclusion.',source='2609.15902v1 conditional expectation and pinching carrier; source2610.01460 free-group action hypotheses explicitly remain unsatisfied by this declared phase AF system.',hostiles=['Replacing Pk by unrelated54-prefix projections at every stage breaks the displayed compatibility','Deleting all bridge summands gives pinching, not the full matrix inclusion','The three central phase components preclude applying a simple-AF conclusion directly'],remaining=['Embedding the declared tagged AF limit into the original graph/recorder algebra with overlap relations','actual weaker F2 action and amenability','original PF/cable/physical clock comparison and infinite entropy domain'],automatic_promotions=0,native_composable=False)
(D/'af-quantum-transport-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS full actual stage3to4 inclusion and compatible pinching',len(p),len(q),flush=True)

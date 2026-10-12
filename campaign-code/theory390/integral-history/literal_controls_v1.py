from pathlib import Path
from itertools import product
import json,runpy,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory383/integral-history/source_controls_v1.py').read_text();ns={};exec(s[s.index('def schedule(w)'):s.index('\nws=')],ns);schedule=ns['schedule']
service=runpy.run_path(str(D/'native_tag_service_v1.py'));rows=[]
for w in['00101','01101']:
 out=service['execute'](dict(schema='Theory390TagRecorderInput-v1',word=w));scores=tuple(3 if c=='1'else -1 for c in w);old=schedule(scores);after=schedule(tuple(3 if c=='1'else -1 for c in out['output_word']));rows.append(dict(input_word=w,output_word=out['output_word'],source_score_trajectory=old,source_observer_after_work_only_fold=after,retained_inverse_checked=out['retained_inverse_checked'],trace_sha256=out['native_trace_sha256']))
assert rows[0]['output_word']==rows[1]['output_word']and rows[0]['source_score_trajectory']!=rows[1]['source_score_trajectory']
# Literal changed upper triangular SL2 group over F7: pairs(a,b) represent[a,b;0,a^-1].
G=[(a,b)for a in range(1,7)for b in range(7)]
def mul(g,h):a,b=g;c,d=h;return(a*c%7,(a*d+b*pow(c,-1,7))%7)
def inv(g):a,b=g;return(pow(a,-1,7),-b%7)
comms={mul(mul(mul(g,h),inv(g)),inv(h))for g,h in product(G,repeat=2)};assert comms=={(1,b)for b in range(7)}
out=dict(schema='Theory390LiteralRetainedStatusAndBorel-v1',source_actions=[16,17,20,33],actual_native_retained_status=rows,source_status_proof='Both exact recorder executions have the same final work word, but their original-position source I/O/candidate/accepted trajectories differ. The second deleted bit is recovered by the actual retained q|symbol history checked in the native service. Thus the source old-position/status observer factors through full retained history, and fails through the work-only output. This is an adapter to the actual changed tag recorder, not a claim that numerical scores alone determine status.',graph_source_guard='The source fine-graph degree-profile operator is not identified with this recorder. Its literal graph-to-native intertwiner remains absent even though both show a conditional-state distinction.',changed_Borel=dict(field=7,order=len(G),literal_commutator_elements=sorted(comms),abelianization='C6',integral_H2=0,mod3_H2='F3',proof='For1→C7→B→C6→1, the action onH1(C7,Z)=Z/7 is multiplication by the square of a primitiveF7unit, of order3 and with(a²−1)invertible. In totaldegree2, H2(C6,Z)=H2(C7,Z)=0 and H1(C6,Z/7)=0 because6 is invertiblemod7. Thus H2(B,Z)=0. Universal coefficients giveH2(B,F3)=Tor(C6,F3)=F3. This is not H2(B,Z)tensorF3.',actual_full_SL2_filtered_complex=False,incoming_d2_not_supplied=True),automatic_promotions=0)
(D/'literal-native-status-and-Borel-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('native source status collision, literal42elementBorel andmod3Tor')

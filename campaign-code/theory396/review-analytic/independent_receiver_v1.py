"""Independent exact receiver and input-integrity checks, no primary imports."""
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
import json,hashlib
from sage.all import QQ,AA,matrix,vector,RealIntervalField
OUT=Path(__file__).parent;lane=Path('campaign-code/theory396/analytic');R=RealIntervalField(210)
checked=[]
for row in json.loads((lane/'seal-v1.json').read_text())['files']:
 p=Path(row['path']);raw=p.read_bytes();assert len(raw)==row['bytes'] and hashlib.sha256(raw).hexdigest()==row['sha256'];checked.append(row)
sourcepins=[]
for row in json.loads((lane/'source-read-pins-v1.json').read_text()):
 p=Path(row['path']);raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256'];sourcepins.append(row)
# Solve the actual 2-state Doob problem directly in AA; no primary projector input.
Q=matrix(AA,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
r=AA(1609).sqrt();ev=(67+r)/150;ev2=(67-r)/150
v=vector(AA,[Q[0,1],ev-Q[0,0]]);assert Q*v==ev*v
P=matrix(AA,2,2,lambda i,j:Q[i,j]*v[j]/(ev*v[i]));one=vector(AA,[1,1]);assert P*one==one
pi=vector(AA,[P[1,0]/(P[0,1]+P[1,0]),P[0,1]/(P[0,1]+P[1,0])]);assert pi*P==pi
assert min(list(pi)+P.list())>QQ(1)/4 and 0<ev2/ev<QQ(1)/3
h=-sum(R(pi[i])*R(P[i,j])*R(P[i,j]).log()for i in range(2)for j in range(2));assert h.lower()>0
# Gapless original h-partition plus independent output bit in all graph fibres.
p=Path('campaign-code/theory396/integral-history/native-biased-selector-v1.json');native=json.loads(p.read_text());intervals=[];fibres=defaultdict(list)
for row in native['rows']:
 lo,hi=map(Fraction,row['h_interval']);assert (hi-lo)/2==Fraction(1,324)
 intervals.append((lo,hi));fibres[tuple(row['graphs'])].append((row['selector'],row['bit']))
 assert row['native']['status']=='accepted' and row['native']['full_inverse']
intervals.sort();assert intervals[0][0]==-1 and intervals[-1][1]==1
assert all(intervals[i][1]==intervals[i+1][0]for i in range(323))
assert len(fibres)==36
for pairs in fibres.values():assert sorted(pairs)==[(i,int(i<4))for i in range(9)]
assert not any(Fraction(k,9)==Fraction(16,81)for k in range(10))
# Sharp radial integrability and capacity thresholds, exact examples straddling both boundaries.
thresholds=[]
for beta in [QQ(2),QQ(5)/2,QQ(3),QQ(4),QQ(5)]:
 thresholds.append({'beta':str(beta),'L2':bool(beta>2),'minimal_d':bool(beta>=4),'norm_integrand_power':str(beta-3),'cutoff_resistance_power':str(3-beta)})
# Algebraic skew-connection identity on a rational unit vector/tangent.
s=vector(QQ,[QQ(3)/5,QQ(4)/5]);ds=vector(QQ,[QQ(-4)/5,QQ(3)/5]);A=s.column()*ds.row()-ds.column()*s.row()
assert A.transpose()==-A and A*s==-ds
# Rotation between theta=0 and theta with sin=3/5 is not cone preserving.
rot=matrix(QQ,[[QQ(4)/5,QQ(-3)/5],[QQ(3)/5,QQ(4)/5]])
assert (rot*vector(QQ,[0,1]))[0]<0
out={'schema':'Theory396IndependentReceiversReview-v1','seal_files_verified':len(checked),'source_pins_verified':len(sourcepins),'source_hashes':sourcepins,'canonical_Markov':{'stationary_exact':True,'all_probabilities_gt_1_4':True,'subdominant_ratio_lt_1_3':True,'entropy_interval':[str(h.lower().exact_rational()),str(h.upper().exact_rational())]},'native':{'rows':324,'gapless_h_partition':True,'fibres':36,'one_bit_joint_law_exact':True,'two_bit_denominator_fails':True,'native_executor_not_rerun':'Execution and inverse records consumed as pinned integral-lane input; law and partition independently reconstructed.'},'radial_threshold_controls':thresholds,'connection_exact_identity_and_order_hostile':True,'status':'PASS','automatic_promotions':0}
(OUT/'independent-receivers-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS seals',len(checked),'sources',len(sourcepins),'Markov, native324/36, radial controls and connection')

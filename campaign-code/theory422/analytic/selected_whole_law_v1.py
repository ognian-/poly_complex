"""Global same-law separator within the original unselected k1,r2 two-parameter family."""
from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent
s=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(s);s.loader.exec_module(clock);R=clock.R;C=clock.C
rows=[]
for u in [QQ(2),QQ(3),QQ(4)]:
 b=QQ(3)/4;m=u/2;p=1-(-u*clock.psi(C(1))).exp().real();up=u+2;bp=1/(1/b+QQ(1)/4)
 # Large-s leading exponent and first correction uniquely force u',b'.
 selected_cusp=R(u)*R(b).sqrt()/p;candidate_cusp=R(up)*R(bp).sqrt();gap=selected_cusp-candidate_cusp
 assert not gap.contains_zero()
 rows.append(dict(u=str(u),b=str(b),selection_shape='1',normalizer=str(p),forced_unselected_u=str(up),forced_unselected_b=str(bp),selected_cusp_coefficient_without_pi_over2=str(selected_cusp),candidate_cusp_coefficient_without_pi_over2=str(candidate_cusp),nonzero_gap=str(gap),same_law_impossible_in_k1_r2_family=True))
out=dict(schema='Theory422SelectedWholeLawSeparator-v1',status='PASS-ANALYTIC-ASYMPTOTICS-AND-INTERVAL-SEPARATION',receiver='Actual a=1 selection of original k1,r2 Gamma clock at u=2,3,4,b=3/4; comparison to ALL unselected k1,r2 laws with positive uprime,bprime',rows=rows,derivation=['psi_b(s)=onehalf log(bs)+EulerGamma+1/(bs)+O(s^-2) as s->+infinity, by expectation expansion with exponential Y moments. Hence L_u,b(s)=K s^-m(1-u/(bs)+O(s^-2)).','N(s)=[L(s)-L(s+1)]/[1-L(1)] =constant*s^(-m-1)[1-(m+1)(1/2+2/b)/s+O(s^-2)]. Any equal unselected law therefore has uprime=u+2 and 1/bprime=1/b+1/4.','At s down0, psi_b(s)/sqrt(s)->pi sqrt(b)/2 by scaling Y=sqrt(bs)z and dominated convergence of log(1+1/z²). Thus unselected cusp is u*pi sqrt(b)/2.','Selection a1 subtracts L(s+1), analytic near0. After normalizing, selected cusp is u*pi sqrt(b)/(2p). The displayed certified gaps reject the only possible unselected candidates.'],scope='Global parameter exclusion within k1,r2, not merely localchart exclusion. Original four-parameter k,r-variable family and its81 charts remain distinct; no universal selected-law nonidentifiability claim.',remaining='A genuine selected-to-original same-law map or obstruction allowing k,r changes, global81chart selection/injectivity, continuous densityscore/Fisher/RKHS and original k2chart comparison.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'selected-whole-law-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS global same-law exclusion in k1,r2 family for3 changed selected laws')

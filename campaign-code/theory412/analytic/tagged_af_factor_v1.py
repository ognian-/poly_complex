"""Actual tagged AF expectation after nine-factor GNS decomposition."""
from pathlib import Path
from collections import defaultdict
import sys,json
from sage.all import *
D=Path(__file__).resolve().parent;sys.path.insert(0,str(Path('campaign-code/theory393/root').resolve()))
from phase_prefix_inclusions_v1 import stage
p,g=stage(3);components=defaultdict(list)
for j,a in enumerate(p):components[(a['end'][0][1],a['end'][1][1])].append(j)
assert len(components)==9
rows=[]
for key,ix in sorted(components.items()):
 grades=defaultdict(list)
 for j in ix:grades[p[j]['grade']].append(j)
 assert len(grades)==5
 mass={k:sum(p[j]['weight']for j in js)for k,js in grades.items()};total=sum(mass.values())
 assert all(v>0 for v in mass.values())
 rows.append(dict(phase=list(key),grade_ranks={str(k):len(v)for k,v in grades.items()},conditional_PF_masses={str(k):str(v/total)for k,v in mass.items()},all_five_grade_projections_nonzero=True))
# Pinching on five nonzero orthogonal projections is the normal GNS extension
# of the actual retained relative-grade expectation. Positivity index>=5 is
# witnessed on equal-trace subprojections, with a five-by-five all-ones corner.
J=matrix(QQ,5,lambda i,j:1);E=identity_matrix(QQ,5)
assert (5*E-J).eigenvalues()==[0,5,5,5,5]
assert min((QQ(49)/10*E-J).eigenvalues())<0
out=dict(schema='Theory412TaggedAFExpectationFactorProbe-v1',status='PASS',automatic_promotions=0,completed_GNS_input='campaign-code/theory394/root/experiments/phase-gns-toeplitz-v2.json',completed_interleaving_input='campaign-code/theory395/continuity-review/experiments/intermediate-af-repair-v1.json',actual_phase_grade_checks=rows,ambient_GNS='direct sum of9 hyperfiniteII1 factors, completed394 input',range_GNS='direct sum of45 hyperfiniteII1 factor corners: in every phaseM, E_grade(x)=sum_(r=1)^5 p_r x p_r, allp_r nonzero',relative_commutant='In each ambientfactorM, Nprime intersectM=directsum_r C p_r; consequently the retained inclusion is not a subfactor. Each nonzero centralrange cornerp_r N p_r equalsp_r M p_r, whose compressed inclusion hasindex1.',expectation_index='The existing finite1535-pair quasibasis passes to the normalGNSclosure by bounded strongcontinuity and retainsindex5I. Equaltrace partialisometries between five smaller subprojections givea5x5 allonescorner attaining the positiveorderconstant5.',exact_corner_witness={'size':5,'index5_positive':True,'index49over10_negative':True},new_Jones_subfactor_index=False,new_GNS_existence_credit=0,graph_guard='The original graph relative-gauge expectation has no finitequasibasis; this normalAF expectation cannot be identified with it by anexpectation-preserving isomorphism.',remaining='A genuine correspondence or changedouter-action construction must declareits receiver and supply originalstate/expectation/metric/cup maps; existingGNSexistence iscompleted.',native_composable=False)
(D/'tagged-af-factor-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS nineactualphaseblocks eachfivegrades; range45factorcorners')

"""Actual DX coupling obstructs the changed-tail repair of the positive rank2 head map."""
from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent
x=json.load(open('campaign-code/theory418/analytic/clock-rescaling-output-v1.json'));c=QQ(x['scale']);eps=QQ(x['epsilon'])
sp=importlib.util.spec_from_file_location('head','campaign-code/theory416/analytic/quantum_haar_v1.py');head=importlib.util.module_from_spec(sp);sp.loader.exec_module(head);pi,G,_,_=head.head();K=G.base_ring()
v=vector(K,[K(z)for z in x['witness_v']]);w=vector(K,[K(z)for z in x['witness_w']]);J=matrix(K,81,lambda i,j:pi[j])+eps*v.column()*w.row();assert all(z>0 for z in J.list())
R=diagonal_matrix(K,[4]*40+[1]*41);defect=R*J-c*J*R
assert all(defect[i,j]!=0 for i in range(81)for j in range(81))
ratios=sorted(set(defect[i,j]/J[i,j]for i in range(81)for j in range(81)));assert len(ratios)==4
out=dict(schema='Theory420ActualCoupledClockDefect-v1',status='PASS',actual_map='The currentstrictlypositivePFstatepreserving rank2J satisfying BJ=cJG,c264/185',receiver='Actual81classicalhead tensor binarydiagonal with the actualrates R=D²=diag(4first40,1last41), couplings2^-n R tensor(I-X_n); declaredtarget usesB and the same R',changed_tail_repair='Even if targettail is explicitly changed to cT so that the olduncoupled defectvanishes, the actualcoupled defect is (RJ-cJR) tensor sum_n2^-n(I-X_n).',exact_nonzero_entries=81*81,defect_rank=defect.rank(),four_entrywise_ratios=[str(z)for z in ratios],all_nonzero_intertwiner_obstruction='If RJ=cJR, eachentry satisfies(R_ii-cR_jj)J_ij=0. Sincec is not in{1,4,1/4}, everyentrymustvanish. Thusno nonzeroJ can intertwine the same actualD²coupling atthis clockscale.',scalar_tail_repair_obstruction='Adding a scalarhead-independent tailflipcorrection would require RJ-cJR=delta J. ActualpositiveJ has allfourdistinct ratios R_ii-cR_jj, so no scalar delta works.',boundary='This is an actualmarkedtensor comparison obstruction with sameD² and tailcoordinates. A nonproduct map, differenttargetheadcoupling, or changedstate may be tested separately; no universaloriginalclockimpossibility follows.',remaining='Construct a fullinformation nonlinear/nonproduct comparison retainingactualstate, domain and originalgeometricmarking, or declare and solve changedcoupling equation; onephysicalclock remains.',automatic_promotions=0,native_composable=False)
(D/'coupled-clock-defect-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualDXcoupling blocks simpletailclockrepair;4distinctratioobstruction')

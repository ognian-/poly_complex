from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent
x=json.load(open('campaign-code/theory418/analytic/clock-rescaling-output-v1.json'));c=QQ(x['scale']);eps=QQ(x['epsilon'])
s=importlib.util.spec_from_file_location('head','campaign-code/theory416/analytic/quantum_haar_v1.py');head=importlib.util.module_from_spec(s);s.loader.exec_module(head);pi,G,_,_=head.head();K=G.base_ring()
v=vector(K,[K(z)for z in x['witness_v']]);w=vector(K,[K(z)for z in x['witness_w']]);J=matrix(K,81,lambda i,j:pi[j])+eps*v.column()*w.row();R=diagonal_matrix(K,[4]*40+[1]*41)
r=J.rank();stack=J.stack(J*R);assert r==2 and stack.rank()>r
z=next(z for z in J.right_kernel().basis()if J*R*z!=0);assert J*z==0
out=dict(schema='Theory421ChangedTargetCouplingObstruction-v1',status='PASS',receiver='The actual PF-positive rank2 head comparison J of418, original D²=diag(4first40,1last41)',rank_J=int(r),rank_stacked_J_JR=int(stack.rank()),exact_kernel_vector=[str(a)for a in z],exact_JR_vector=[str(a)for a in J*R*z],result='There exists no target linear head operator Rprime whatsoever satisfying Rprime J=c J R for this J and nonzero c. Indeed choose z in kerJ with JRz nonzero; left side vanishes and right does not. Thus changing only the target head coupling cannot repair the actual tensor comparison.',scope='This uses the same J tensor identity-tail map. A new full-information J, added head coordinates, or nonproduct intertwiner is not excluded.',remaining='Construct a comparison retaining enough information so kerJ is invariant under every source coupled observable; original state, geometry and physical clock remain.',automatic_promotions=0)
(D/'clock-target-kernel-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS arbitrarytargetcoupling obstructed rank',r,stack.rank())

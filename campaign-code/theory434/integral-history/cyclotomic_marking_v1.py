"""Source19205 polynomial-Smith mechanism on actual433 integral98 deck lattice."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];p=json.load(open(R/'campaign-code/theory433/integral-history/nielsen-integral-model-output-v1.json'));Z=matrix(ZZ,p['central_involution_matrix']);I=identity_matrix(ZZ,98);assert Z*Z==I
rows=[]
for sg in[-1,1]:
 M=I+sg*Z;S=M.smith_form(transformation=False);nz=[int(abs(S[i,i]))for i in range(98)if S[i,i]];rank=len(nz)
 for n in[1,2,3,5]:
  N=M**n;assert N==2**(n-1)*M;S=N.smith_form(transformation=False);vals=[int(abs(S[i,i]))for i in range(98)if S[i,i]];assert vals==[2**(n-1)*x for x in nz]
  rows.append(dict(sign=sg,power=n,rank=rank,free_cokernel_rank=98-rank,nonzero_Smith=vals,torsion_cokernel=[x for x in vals if x>1],exact_power_identity=True))
torsion_witnesses=[]
for n in[1,3]:
 M=(I+Z)**n;S,U,V=M.smith_form();j=next(i for i in range(98)if S[i,i]>1);order=int(S[j,j]);e=vector(ZZ,98,{j:1});w=U.inverse()*e;f=V*e;assert M*f==order*w and (U*w)[j]==1
 rational_filler=vector(QQ,f)/order;assert M*rational_filler==w
 torsion_witnesses.append(dict(power=n,order=order,class_representative=list(map(int,w)),integral_filler_of_multiple=list(map(int,f)),rational_filler_denominator=int(rational_filler.denominator()),integral_boundary_rejected_by_Smith_coordinate=True,rationalization_kills_class=True))
# Rational plus/minus eigenspaces do not preserve the original integral lattice.
rational_plus_rank=(Z+I).rank();assert rational_plus_rank==50;actual=[r for r in rows if r['sign']==1 and r['power']==1][0];assert actual['nonzero_Smith']!=[2]*50
out=dict(schema='Theory434ActualIntegral98CyclotomicSmith-v1',status='PASS-CONDITIONAL-TUPLE-LATTICE',rows=rows,changed_actual_torsion_witnesses=torsion_witnesses,Postnikov_source_guard='Source21953 rational completeLie integration cannot reconstruct these actual integral polynomial-deck cokernel torsion classes. These are explicit two-term deck quotients, not asserted originalP3 or globalk4.',actual_first_plus_Smith=actual['nonzero_Smith'],actual_first_minus_Smith=[r for r in rows if r['sign']==-1 and r['power']==1][0]['nonzero_Smith'],rational_diagonalization_hostile_rejected=True,source_adapter='Polynomial evaluations f(Z) for f=1+t,1-t and changed powers; minimal polynomial(t-1)(t+1) squarefree but integral eigenlattice index2^48 prevents an integral companion/direct-sum substitution. Direct Smith plus exact power identity supplies receiver-local result without assuming companion-lattice theorem.',central_direct_sum_index=p['central_direct_sum_index'],intersection_form_missing=False,conditional_intersection_evidence="campaign-code/theory434/integral-history/conditional-intersection-output-v1.json",actual_based_ribbon_marking=False,guard='The actual433 tuple-conditioned lattice is retained, not assigned to actual curve98. Conditional integralintersection is separately constructed in434; Smith cokernels do not identify its polarization with the actualoriginalribbonmark. Source squarefree matrix-powers valuations can suggest scaling but actual integral lattice checks decide.',automatic_promotions=0)
(D/'cyclotomic-marking-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual98 polynomial Smith',[(r['sign'],r['power'],r['rank'],r['torsion_cokernel'][:3])for r in rows],flush=True)

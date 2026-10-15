"""Actual rational compact Haar metric and its positive-Hodge distinction."""
from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
p=json.load(gzip.open('campaign-code/theory419/root/marking/ns-cellular-haar-matrices-v1.json.gz','rt'));raw=json.load(gzip.open('campaign-code/theory419/root/marking/ns-cellular-prym-matrices-v1.json.gz','rt'))
E=[matrix(QQ,r)for r in p['H1_averages']];J=matrix(QQ,raw['cover']['intersection']);I=identity_matrix(QQ,98)
P=[E[0]]+[E[j]-E[j-1]for j in range(1,5)];M=sum((A.T*A for A in P),matrix(QQ,98))
assert sum(P)==I and all(A*A==A for A in P)
assert all(A.T*M==M*A for A in E)
# M positive follows x^TMx=sum||P_i x||² and sumP_i=I; no costly eigenvalue approximation.
K=J.inverse()*M;defect=K*K+I;assert defect!=0
entry=next((i,j,defect[i,j])for i in range(98)for j in range(98)if defect[i,j]!=0)
out=dict(schema='Theory420ActualPrymHodgeMetric-v1',status='PASS-GEOMETRIC-EXISTENCE-AND-EXACT-HOSTILE',receiver='Actual compact NS144 genus49 curve H1rank98, rational Haar means from actual rightdecksubgroups and degree2^86Prymaddition',actual_Haar_ranks=[A.rank()for A in E],rational_positive_metric='M=sum_i P_i^T P_i for orthogonal algebraic detailidempotents; x^TMx=sum||P_ix||²>0. All actual E_i are Mselfadjoint.',rational_metric_Hodge_compatibility_rejected=dict(test='(J^-1 M)^2=-I',nonzero_entry=[int(entry[0]),int(entry[1]),str(entry[2])]),genuine_geometric_metric='Let C be the actualsmoothcomplexcompactNScover. On realH1 identify harmonicforms and use G(u,v)=integral_C u wedge star(v). Holomorphicdeckmaps are conformal and commute withstar on1forms; they preserveG. Thus eachactualHaaraverage is Gorthogonal and allactualdetails are pairwiseGorthogonal.',Prym_result='The actual normpullback and connectedPrym anti-part are Hodge substructures. Their rational Haar decomposition is orthogonal for the genuine geometric G, with original polarization/isogenyscalings retained. Existence does not calculate Gentries in the98basis.',variance_guard='Matrices supplied are homology-coordinate endomorphisms. The corresponding metric is the dual harmonic metric onH1; cohomology uses contragredient transport. No unidentified transpose substitutes a periodmap.',remaining='Compute actualperiods/positiveHodgestarmatrix in the originalintegral98basis, actualfactorforms and explicitperiodmaps; preserve degree2^86gluing and finitekernel. OriginalWork2/K3/octic24markings and clocks remain separate.',automatic_promotions=0,native_composable=False)
(D/'prym-hodge-metric-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualHaar geometricHodgeexistence; explicitrationalpositive metric isnotHodge')

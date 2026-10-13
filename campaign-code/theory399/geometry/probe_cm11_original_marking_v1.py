from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
old=json.load(open('campaign-code/theory396/geometry/c11-derham-v1.json'))
new=json.load(open(P/'cm11-cech-gauge-v1.json'))
T=matrix(QQ,new['cech_to_MW_matrix']);D=diagonal_matrix(QQ,[1]*5+[2]*5);To=T*D
J=matrix(QQ,new['cup_matrix']);Jo=matrix(QQ,old['cup_matrix_over_Z3'])
assert -D.transpose()*J*D==Jo
R=PolynomialRing(QQ,'x');x=R.gen();C=HyperellipticCurve(x**11-1);M=C.matrix_of_frobenius(3,prec=12);TT=To.change_ring(M.base_ring());F=TT.inverse()*M*TT
Fm=matrix(GF(3),10,10,[GF(3)(v.residue())for v in F.list()]);oldF=matrix(GF(3),old['Frobenius_mod3'])
print('actual original marking reduction',Fm==oldF)
assert Fm==oldF
V=3*F.inverse();Vm=matrix(GF(3),10,10,[GF(3)(v.residue())for v in V.list()]);assert Vm==matrix(GF(3),old['Verschiebung_mod3'])
assert min(v.valuation()for v in(F.transpose()*Jo*F-3*Jo).list())>=9
out={'schema':'Theory399OriginalCM11MarkingComparison-v1','original_input':'campaign-code/theory396/geometry/c11-derham-v1.json','new_to_original_cocycle':'eta_j(original)=2 beta_j(new); original omega_i unchanged','old_residue_trace_convention':'residue at infinity, so negative of sum of residues at the two x=0 points used in normalized new display','basis_change_original_to_new':[list(map(int,r))for r in D.rows()],'original_Cech_to_MW_matrix':[list(map(str,r))for r in To.rows()],'original_cup_matrix':[list(map(int,r))for r in Jo.rows()],'exact_cup_convention_comparison':True,'actual_F_mod3_equals_original':True,'actual_V_mod3_equals_original':True,'precision':12,'original_F_columns':[[{'row':j,'value':str(F[j,i]),'valuation':int(F[j,i].valuation())}for j in range(10)if F[j,i]]for i in range(10)],'original_V_columns':[[{'row':j,'value':str(V[j,i]),'valuation':int(V[j,i].valuation())}for j in range(10)if V[j,i]]for i in range(10)],'cup_defect_valuation':str(min(v.valuation()for v in(F.transpose()*Jo*F-3*Jo).list())),'authority':'Exact original retained Cech basis and trace-convention transport; actual finite-precision MW Frobenius in that marking, not all-precision formal proof or physical-state chain map.','automatic_promotions':0}
(P/'cm11-original-marking-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS original Cech marking F,V and cup')

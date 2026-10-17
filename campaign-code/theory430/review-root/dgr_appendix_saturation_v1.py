"""Separate irrelevant torsion from projective components in the literal printed ideal."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
appendix_definition_path=D/'dgr_appendix_equations_v2.py';b=appendix_definition_path.read_bytes();exec(compile(b.decode().split('# Direct identities')[0],str(appendix_definition_path),'exec'))
S=PolynomialRing(QQ,names=('z0','z1','z2','z3','z4','z5'),order='degrevlex');z=S.gens();rows=[]
for h,g in [(1,1),(2,5)]:
 E=equations(z,h,g);J=S.ideal(E);irr=S.ideal(z);sat=J.saturation(irr)[0];sat0=J.saturation(S.ideal(z[0]))[0]
 assert sat==sat0
 HS=J.hilbert_series();HSS=sat.hilbert_series();tt=HS.parent().gen();assert HS-HSS==tt**4
 # Only one graded socle class in degree4; all coordinate multiples vanish modJ.
 extras=[f for f in sat.gens()if J.reduce(f)!=0];extras.sort(key=lambda f:(f.total_degree(),len(f.monomials()),str(f)));missing=J.reduce(extras[0]);missing/=missing.lc();assert missing.total_degree()==4
 assert missing not in J and all(zv*missing in J for zv in z)
 assert S.ideal(E+[missing])==sat
 mon=sorted(((sum(z))**4).monomials(),key=str)
 cv=lambda f:vector(QQ,[f.monomial_coefficient(m)for m in mon])
 cubics=[c*zv for c in E[:4]for zv in z];C=matrix(QQ,[cv(f)for f in cubics]);Q=C;keep=[];ranktrace=[]
 for i,f in enumerate(E[4:],1):
  nxt=Q.stack(matrix(QQ,[cv(f)]));new=nxt.rank();ranktrace.append(dict(quartic=i,before=Q.rank(),after=new))
  if new>Q.rank():keep.append(i);Q=nxt
 assert Q.rank()==29 and Q.stack(matrix(QQ,[cv(missing)])).rank()==30
 corrected=E[:4]+[E[3+i]for i in keep]+[missing]
 assert S.ideal(corrected)==sat
 rows.append(dict(H=h,G=g,printed_ideal_generators=10,saturation_by_irrelevant_equals_saturation_by_z0=True,hilbert_series_difference=str(HS-HSS),saturated_hilbert_series=str(HSS),saturated_hilbert_polynomial=str(sat.hilbert_polynomial()),cubics_times_variables_rank=int(C.rank()),printed_degree4_rank=int(Q.rank()),saturated_degree4_rank=30,independent_printed_quartics=keep,quartic_rank_trace=ranktrace,missing_quartic=str(missing),missing_quartic_not_in_printed_ideal=True,all_six_coordinate_multiples_in_printed_ideal=True,corrected_generator_count=len(corrected),corrected_ideal_equals_saturation=True,corrected_generators=[str(f)for f in corrected],saturation_exponent=int(J.saturation(irr)[1]),guards=['The difference is a one-dimensional irrelevant-ideal torsion module supported at the cone vertex, not an extra projective component.','Saturation and Hilbert data do not by themselves prove smoothness, primality, source-image equality or a literal marking.']))
 print('fiber',h,g,'printed rank',Q.rank(),'cubic multiples rank',C.rank(),'keep',keep,'correctedgens',len(corrected),'missing',missing,flush=True)
out=dict(schema='Theory430DGRPrintedIdealSaturation-v1',status='PASS-WITH-EXPLICIT-IDEAL-CORRECTION',definition_pin=dict(path=str(appendix_definition_path.relative_to(D.parents[2])),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()),rows=rows,source_scope='Exactly the printed AppendixC a=0 equations at H1G1 andH2G5. Universal vanishing was separately checked.',automatic_promotions=0)
(D/'dgr-appendix-saturation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS sourceprintedideal torsion classified',flush=True)

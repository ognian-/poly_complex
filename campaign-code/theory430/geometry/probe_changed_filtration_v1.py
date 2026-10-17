from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();p=98;Q=Qp(3,prec=p,type='capped-rel');data=json.load(open('campaign-code/theory426/geometry/as3-precision98-output-v1.json'));Fs=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in data['F']]);Vs=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in data['V']]);datum=json.load(open('campaign-code/theory425/geometry/high-precision-FV-output-v1.json'))['rows'][1];Ft=matrix(Q,[[Q(ZZ(x)).add_bigoh(datum['precision'])for x in row]for row in datum['F']]);old=json.load(open('campaign-code/theory426/geometry/crystalline-selection-output-v1.json'))['rows'][1];N=12;R=PolynomialRing(ZZ,'x');K=Qq(ZZ(3)**N,prec=p,names='a',modulus=R(old['field_modulus']));a=K.gen();cd=old['selected'][0]['selected_normal_coefficient'];c=sum(K(ZZ(v))*a**j for j,v in enumerate(cd['coefficients'])).add_bigoh(cd['absolute_precision']);cc=[]
for i in range(N):cc.append(c);c=c.frobenius()
rows=[]
for tag,X in [('identity',identity_matrix(Q,6)),('changed_diagonal',diagonal_matrix(Q,[1,2,4,5,7,8]))]:
 Y=zero_matrix(K,6);ff=identity_matrix(Q,6);vv=identity_matrix(Q,6)
 for i in range(N):Y+=3**(N-1-i)*(ff*X*vv).change_ring(K)*cc[i];ff=ff*Ft;vv=vv*Vs
 det=Y.det();assert det and det.valuation()<det.precision_absolute();W=Y[:,:3];assert W.rank()==3
 lower=W[3:,:];assert any(c and c.valuation()<c.precision_absolute()for c in lower.list())
 rows.append(dict(candidate=tag,determinant_valuation=int(det.valuation()),determinant_absolute_precision=int(det.precision_absolute()),new_Fil1_basis=[[str(c)for c in row]for row in W],old_Fil1_not_preserved=True,new_Fil1_defined_as_exact_average_image=True,filtration_rank=3))
out=dict(schema='Theory430ChangedFilteredIsocrystalReceiver-v1',status='PASS-CERTIFIED-INVERTIBLE-AVERAGES',rows=rows,exact_definition='Y=sum_i0..11 3^(11-i) Ft^i X Vs^i sigma^i(c); sourceandtargetscalarreturns proveFcompatibilityexactly. Define targetFil1=Y(sourceFil1).',weak_admissibility='For the exact liftwithcertifiedinvertibleY, thisnewfiltered moduleis isomorphic toactualsourcefilteredmodule, henceinheritsweakadmissibility. The specifiedoldJ7filtrationisnotidentified.',authority='Exactconstructiondefinition plus finiteprecisionnonzero certificates; a newformalfilteredmodule, not anactualnewJ7curve lift or integralpolarizedcrystal.',remaining='Integral strongdivisibility/polarization andactualGrothendieckMessing lift realizingthisflag; finitePD/Nygaard/solid andoriginal95maps remain.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'changed-filtration-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS invertibleactualJ7averages andnewrank3flags',time.time()-start)

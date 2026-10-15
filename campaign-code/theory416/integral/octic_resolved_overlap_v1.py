from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('u','v','a','b'));u,v,a,b=R.gens();K=R.fraction_field();rows=[]
for i in range(8):
 q=u**i*v**(i+1);z=u*v;t=u**(8-i)*v**(7-i)
 if i==0:up=K(u+a);vp=K(v)
 else:H=K(1+a*u**(i-1)*v**i);up=K(u)*H**(i+1);vp=K(v)/H**i
 assert up**i*vp**(i+1)==q and up*vp==z+a*q
 assert up**(8-i)*vp**(7-i)==K(t)+sum(binomial(8,k)*a**k*q**(k-1)*z**(8-k)for k in range(1,9))
 if i==0:upp=up+b;vpp=vp
 else:HH=1+b*up**(i-1)*vp**i;upp=up*HH**(i+1);vpp=vp/HH**i
 targetu=up(a=a+b);targetv=vp(a=a+b);assert upp==targetu and vpp==targetv
 rows.append({'chart':i,'u_prime':str(up),'v_prime':str(vp),'triple_overlap_additive':True})
assert R.ideal((u-a)**8,v)!=R.ideal(u**8,v)
out={'schema':'Theory416ActualOcticResolvedOverlap-v1','status':'PASS','automatic_promotions':0,'actual_receiver':'InheritedA7chart qt=z8 andactualoriginalspecialslice8C; legalnormalconecoordinatechange qprime=q,zprime=z+a*q fromTheory411','all8_resolved_chart_transitions':rows,'strict_marked_thickening':'On qendchart0, uprime=u+a,vprime=v. The originalslice u8=0 transports to(uprime-a)^8=0, not uprime8=0. Its exceptional length8point movesfrom0toa.','class_guard':'The exceptionalchainclassesmayremainfixed underthisnearidentitylift,buttheactualmarkedthickeningposition isadditionalgluingdata. EqualCartanmatrix/discriminant/lengthdoesnotidentifytheoriginalmarks.','all24_original_column_probe':'Each ofthe24globalcolumnsneedstheactualglobalambienttransition andwhichlocalstrictmarkitcarries. Thisexplicitresolvedoverlap suppliesa necessarypolynomialpullbacktest; applyingidentitytoeverycolumnfails ontheactual qendthickeningwhen a!=0.','remaining':'Unrestrictedfamilyambientchartsand24namedglobalpullbackcolumns; thislegalsame-slicefamilydoesnotmanufacturethosemissingmaps.','source':'2609.18454normal-conecompatibility; exactnewresolvedchartlift ratherthanreducedcenter ordeterminantonlycomparison.'}
(D/'octic-resolved-overlap-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual8A7resolvedoverlap group law; markedlength8point translation')

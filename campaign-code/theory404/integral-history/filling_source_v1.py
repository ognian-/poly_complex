from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/signed_composition_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('def pwr(')],ns);C=ns['C'];d1=ns['bdy'](2,[1]*4).T;d2=ns['bdy'](3,[1]*4).T;old=json.load(open(D/'work2-fill-v1.json'));fprime=vector(QQ,old['actual486_integral_filler']);z=vector(QQ,old['integral_zero_period_difference']);co=[]
for I in C.AXIS_SETS[2]:
 v=vector(QQ,486)
 for a in range(486):
  w,J=C.decode_cell(2,a,C.RETAINED)
  if J==I and all(w[j]==2 for j in I):v[a]=1
 assert d2*v==0;co.append(v)
g=sum((QQ(i-3)/7*v for i,v in enumerate(co)),vector(QQ,486));h=vector(QQ,[QQ((j%7)-3)/7 for j in range(324)]);f=fprime+g-d1*h;ft=f-g+d1*h;assert ft==fprime and d2*f==z;bound=max(abs(v)for v in g)+4*max(abs(v)for v in h);actual=max(abs(v)for v in ft-f);assert actual<=bound<=QQ(5)/2
out={'schema':'Theory404SourceIntegralFillingCorrection-v1','source':'2610.02987 chainext.tex Proposition integralcohomologicalfillings,lines956–1029','receiver':'Actual original3periodic4torus3skeleton, degrees1/2/3 and exactchangedwall486filler','known_integral_coboundary':'The exactnewWork2wall difference alreadyhas supplied integral486filler; sourceguard ismet.','finite_lifting_volume_bound':'L2^Q≤1/2: integral H2 basis is the six disjoint-axis cutcocycles; round each rationalperiod coefficient tohalf-unit, yielding a cocycle withsupnorm≤1/2. This uses actual freeH2 anddoesnotboundunrelatedreceivers.','boundary_norm':'||partial2||_l1=4','source_uniform_bound':'1/2*4+1/2=5/2 (epsilon unnecessary for this chosen boundedsection)','input_f':list(map(str,f)),'bounded_g':list(map(str,g)),'half_unit_h':list(map(str,h)),'actual_max_correction':str(actual),'computed_triangle_bound':str(bound),'integral_output_equals_known_wall_filler':True,'hostile':'On Z --2--> Z, f=1/2 has integraldeltaf=1 but1notin2Z; sourceguard rejects lackofintegralfiller.','remaining':'Stabilizer-equivariant choice andfull84-dimensional Work2 fan, globalnativegeometricattachment andotherliftingvolumes remain.','automatic_promotions':0}
(D/'filling-source-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS sourceactualwall correction',actual,'bound',bound,'uniform5/2')

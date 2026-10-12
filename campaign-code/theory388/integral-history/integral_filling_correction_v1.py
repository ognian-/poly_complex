from pathlib import Path
from fractions import Fraction as Q
import sys,json,gzip
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
# Theactualmarkedoriginalcomplexandchangedwallneighbourhood, witha genuineintegerprimitive.
J={31:2,147:-3};dh=C.delta(2,J);assert dh
h={17:Q(1,2),63:Q(-1,2)};d_h=C.delta(1,h)
def dual(I):
 out={}
 for a in range(486):
  v,K=C.decode_cell(2,a)
  if K==I and all(v[i]==2 for i in I):out[a]=Q(1)
 assert not C.delta(2,out);return out
z1,z2=dual((0,2)),dual((2,3));rows=[]
for da,eta in[(Q(-1,100000),Q(0)),(Q(1,100000),Q(1,10000))]:
 a=Q(113,250)+da;b=(83-48*a)/131+eta;g=C.add((z1,a),(z2,b));f=C.add((J,1),(g,1),(d_h,-1));correct=C.add((f,1),(g,-1),(d_h,1));assert correct==J and C.delta(2,f)==dh;norm=max(abs(v)for v in C.add((J,1),(f,-1)).values());bound=Q(2)+max(abs(v)for v in g.values());assert norm<=bound
 rows.append({'a':str(a),'b':str(b),'f':[[int(i),str(v)]for i,v in sorted(f.items())],'cocycle_g':[[int(i),str(v)]for i,v in sorted(g.items())],'half_unit_h':[[int(i),str(v)]for i,v in sorted(h.items())],'integral_correction':[[i,v]for i,v in J.items()],'delta_f_actual_integer_coboundary':[[i,v]for i,v in sorted(dh.items())],'correction_supnorm':str(norm),'explicit_source_bound':str(bound),'delta_unchanged':True})
# Everyactual85periodcycleannihilatesthechangedintegralgauge.
s=Path('campaign-code/theory384/integral-history/work2_offdiagonal_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[]')],ns);cycles=ns['cycles'];assert len(cycles)==85;pair=[sum(dh.get(i,0)*v for i,v in c.items())for c in cycles];assert pair==[0]*85
out={'schema':'Theory388IntegralFillingCorrection-v1','rows':rows,'actual_boundary2_operator_l1_norm':4,'half_unit_bound':'||h||∞=1/2, ||delta h||∞<=2','all85_gauge_periods':pair,'source_mechanism':'f=J+g−delta h withJintegral,gclosed,||h||∞<=1/2; f−g+delta h=J. Thisisa genuineintegralcoboundaryinput. AddingdeltaJtothenewWork2cochainpreservesall85periodsandreindexesintegralgaugechoices.','lifting_volume_guard':'Explicitg normisawitnessforthisclass, notaclaimofoptimalglobalL_k orarbitrary84selector.','automatic_promotions':0}
(D/'integral-filling-correction-v1.json').write_text(json.dumps(out,default=str,indent=2)+'\n');print('source19 actualintegralcoboundary, halfunit, all85periodgaugez')

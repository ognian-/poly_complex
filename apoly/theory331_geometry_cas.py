"""Exact ideal/degree companion; not smoothness replay or Hodge exhaustion."""
import json
from sage.all import QQ,PolynomialRing
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 R=PolynomialRing(QQ,6,'x');x0,x1,x2,x3,x4,x5=R.gens()
 source=json.loads((ROOT/'theory329-scroll-receiver.json').read_text());F=R(source['integral_cubic'])
 q1=x0*x2-x1*x1;q2=x0*x4-x1*x3;q3=x1*x4-x2*x3
 J=R.ideal(q1,q2,q3);L=R.ideal(x0,x1);I=R.ideal(q1,q2)
 assert I==J.intersection(L)
 F0=F.subs({x5:0});Q=(F-F0)//x5
 assert J.reduce(F0)==0 and J.reduce(F)==J.reduce(x5*Q)
 S=J+R.ideal(x5);U=J+R.ideal(Q);V=L+R.ideal(F);Z=I+R.ideal(F)
 rows=[]
 for name,ideal in [('cone',J),('scroll',S),('residual',U),('linear-section',V),('complete-intersection',Z)]:
  hp=ideal.hilbert_polynomial();dimension=ideal.dimension()
  degree=hp.leading_coefficient()*__import__('math').factorial(dimension-1)
  rows.append({'name':name,'affine_cone_dimension':int(dimension),'projective_dimension':int(dimension-1),
    'Hilbert_polynomial':str(hp),'degree':str(degree),'groebner_basis':list(map(str,ideal.groebner_basis()))})
 assert [int(r['degree']) for r in rows]==[3,3,6,3,12]
 # None of the principal factors is identically zero on an irreducible
 # component of the relevant fundamental three-cycle: dimension tests.
 carriers=[('quadric carrier',R.ideal(F,q2),q1,x0*x2),
  ('H0 carrier',R.ideal(F,x0),q2,x1*x3),('H2 carrier',R.ideal(F,x2),q2,x1*x3)]
 guards=[]
 for name,W,n,d in carriers:
  assert W.dimension()==4
  assert (W+R.ideal(n)).dimension()==3 and (W+R.ideal(d)).dimension()==3
  guards.append({'carrier':name,'numerator_cut_dimension':3,'denominator_cut_dimension':3,'ambient_cone_dimension':4})
 assert U.dimension()==3 and (U+R.ideal(x5)).dimension()==2
 out={'schema':'Theory331NativeGeometryCAS-v1','receiver':{'path':'theory329-scroll-receiver.json','sha256':file_sha(ROOT/'theory329-scroll-receiver.json')},
  'F0_in_cone_ideal':True,'quadric_complete_intersection_equals_cone_intersection_plane':True,
  'Q':str(Q),'ideal_profiles':rows,'rational_function_divisor_guards':guards,
  'residual_not_entirely_old_scroll':True,'authority':'exact rational ideal identities/degrees plus separate geometric cycle proof',
  'full_Hodge_span_inferred':False,'automatic_promotions':0}
 install('theory331-geometry-cas.json',json_data(out));print('PASS native residual degree6, CI degree12 and divisor guards')
if __name__=='__main__':build()

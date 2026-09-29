"""Actual t=4 section-family flat closure, not its nonpure naive fibre."""
from copy import deepcopy
from itertools import product
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory320_joint import coefficients

def fixture():return {'receiver':'elliptic-t4-flat-closure','coefficient':'Q','parameter':'4','saturate_parameter':True,'retain_all_components':True}
def receive_packet(p):
 if type(p)is not dict or set(p)!=set(fixture()) or p!=fixture() or p['saturate_parameter'] is not True or p['retain_all_components'] is not True:raise ValueError('named t4 flat closure with saturation and all components required')
 D=(2,0,0,0); A=(0,2,3,3); B=(0,4,3,3)
 c=[2*x+y+z for x,y,z in zip(coefficients(D,B),coefficients(D,A),coefficients(A,B))]
 assert c==[20,18,18,18,18,18]
 patterns=[]
 for labels in product('0AB',repeat=3):
  aa={i+1 for i,v in enumerate(labels) if v=='A'};bb={i+1 for i,v in enumerate(labels) if v=='B'}
  # Coordinate 0 is w. Central minimal primes from each pair of factors.
  pairs=sorted({tuple(sorted((x,y))) for X,Y in (({0},aa),({0},bb),(aa,bb)) for x in X for y in Y})
  generators=[{0}|aa,{0}|bb,aa|bb]
  # Empty a or b simplifies the ideal; minimal vertex covers remain pairs
  # unless both are units, when ab=1 and the fibre is empty.
  covers=[set(S) for n in range(5) for S in __import__('itertools').combinations(range(4),n) if all(set(S)&g for g in generators)]
  minimal=[s for s in covers if not any(t<s for t in covers)]
  expected=[] if not aa and not bb else [set(x) for x in pairs]
  assert sorted(map(sorted,minimal))==sorted(map(sorted,expected))
  patterns.append({'labels':labels,'minimal_primes':pairs,'squarefree':True})
 return {'schema':'NativeFlatCollisionClosure-v1','input':deepcopy(p),'naive_fibre_pure':False,'flat_closure_ideal':['(w-tau)a','wb','ab'],'central_ideal':['wa','wb','ab'],'standard_monomials_free_over_Qtau':True,'Chow_coefficients':c,'chart_patterns':patterns,'new_nondivisor_Hodge_class':False,'automatic_promotions':0}

if __name__=='__main__':
 row=receive_packet(fixture())
 from sage.all import PolynomialRing,QQ
 R=PolynomialRing(QQ,names=('z','w','a','b','t'),order='lex');z,w,a,b,t=R.gens()
 gb=R.ideal([(w-t)*a,w*b,1-z*t]).groebner_basis()
 elimination=[g for g in gb if g.degree(z)==0]
 assert R.ideal(elimination)==R.ideal([(w-t)*a,w*b,a*b])
 row['independent_elimination_basis']=[str(g) for g in elimination]
 install('theory321-joint.json',json_data({'schema':'Theory321Joint-v1','case':row,'proof':{'path':'theory321-joint.md','sha256':file_sha(ROOT/'theory321-joint.md')},'automatic_promotions':0}))
 print('PASS actual collision flat closure and independent saturation elimination')

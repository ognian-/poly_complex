from sage.all import *
from pathlib import Path
from itertools import product
from fractions import Fraction
import json,gzip,importlib.util
D=Path(__file__).parent;out={}
# Original octic unit elimination verified independently in a fraction coefficient field.
A=PolynomialRing(QQ,names=('a','u','v','x','y'));a,u,v,x,y=A.gens();K=A.fraction_field();R=PolynomialRing(K,names=('q','B','C','D'));q,B,C,E=R.gens();I=R.ideal(-B*a*u*x+C*C*q,-B*a*v*y+E*E*q);delta=C*C-E*E*u*x/(v*y)
assert I==R.ideal(B-q*E*E/(a*v*y),q*delta);sat=I.saturation(R.ideal(q))[0];assert sat==R.ideal(B-q*E*E/(a*v*y),delta)
delta2=E*E-C*C*v*y/(u*x);assert delta2==-v*y/(u*x)*delta
T=PolynomialRing(QQ,names=('c','d'));c,d=T.gens();assert T.ideal(c*c,d*d).vector_space_dimension()==4
out['octic']={'unit_elimination_and_q_saturation':True,'unit_overlap_factor':'-vy/(ux)','a0_transverse_length':4,'u0_length':2,'global_exceptional_identification_claimed':False}
# DPP law versus the actual saved column Markov kernel.
p=Path('campaign-code/theory403/root-cantor/integer_filter_v1.py');sp=importlib.util.spec_from_file_location('originalfilter',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);trans,den,clock=m.transition();rows=[]
for r in json.load(open('campaign-code/theory412/integral-history/history-dpp-comparison-v1.json'))['rows']:
 left,right=r['partition'];mass=[sum(trans[i][j]for j in left)for i in right];total=sum(mass);post=[QQ(a)/total for a in mass];tv=sum(abs(a-QQ(1)/len(right))for a in post)/2;assert str(tv)==r['total_variation']
 assert all(str(a)==r['Markov_conditional_endpoint'][str(i)]for i,a in zip(right,post));assert tv>0;rows.append(str(tv))
out['dpp']={'three_exact_total_variations':rows,'column_stochastic_orientation_checked':all(sum(trans[i][j]for i in range(81))==den for j in range(81)),'common_partition_law_identification_rejected':True}
# Read actual oriented C4 primitives and independently compute their coboundaries.
z=json.load(open('campaign-code/theory412/integral-history/q8-oriented-restriction-v1.json'));old=json.load(gzip.open('campaign-code/theory411/integral-history/q8-periodicity-v1.json.gz','rt'));mult=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'))['quotient_multiplication'];e=old['identity'];F={tuple(r[:4]):r[4]for r in old['normalized_bar_degree4_sparse']}
for r in z['rows']:
 G=r['powers'];N=G[1:];b=dict(zip(product(N,repeat=3),r['primitive_u_minus_coefficient_square']));coef=r['coefficient_of_canonical_c1_square_mod4'];assert coef==3
 for t in product(N,repeat=4):
  bd=b.get(t[1:],0)+b.get(t[:-1],0)
  for j in range(3):bd+=(-1)**(j+1)*b.get(t[:j]+(mult[t[j]][t[j+1]],)+t[j+2:],0)
  square=((G.index(t[0])+G.index(t[1]))//4)*((G.index(t[2])+G.index(t[3]))//4)
  assert bd==F.get(t,0)-coef*square
assert z['units_taking_saved_u_to_defining_SU2_c2_on_all_C4']==[1,5]
out['cyclic_orientation']={'all243_degree4_faces':True,'residual_units':[1,5],'unique_orientation_claimed':False}
(D/'independent-local-output-v1.json').write_text(json.dumps({'schema':'Theory412IndependentLocalReview-v1','status':'PASS','automatic_promotions':0,'families':out},indent=2)+'\n');print('PASS independent octic, original law and cyclic orientation')

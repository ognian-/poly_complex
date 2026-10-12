"""Changed Beta-prime polynomial Stein law, exact moments and stopping-time exhaustion."""
import json,sys,math
from fractions import Fraction as F
import sympy as S
def strict(d):
 if set(d)!={'schema','a','b','trials','output_bits','stream_labels','input_law'} or d['schema']!='Theory390BetaPrimeStein-v1':raise ValueError('strict law schema')
def run(d):
 strict(d)
 if not isinstance(d['a'],str) or not isinstance(d['b'],str):raise ValueError('exact rational shape strings')
 a=F(d['a']);b=F(d['b']);J=d['trials'];K=d['output_bits'];labels=d['stream_labels']
 if type(J)is not int or type(K)is not int or not 1<=K<=J<=128 or not 0<a<=1 or not 0<b<=2 or labels!=['gamma-numerator','gamma-denominator'] or d['input_law']!='iid-Bernoulli4/9-after-event20/81':raise ValueError('positive independent-law/label/stopping guard')
 t=S.symbols('t');aa=S.Rational(a.numerator,a.denominator);bb=S.Rational(b.numerator,b.denominator);phis=[S.Poly((1-t)**(k-1)*(aa*(1-t)+(1-bb-k)*t),t)for k in [2,3,4]]
 def moment(j):return S.rf(aa,j)/S.rf(aa+bb,j)
 def expect(poly):return S.factor(sum(c*moment(e[0])for e,c in poly.terms()))
 means=[expect(p)for p in phis];assert means==[0,0,0];G=S.Matrix(3,3,lambda i,j:expect(phis[i]*phis[j]));minors=[S.factor(G[:i,:i].det())for i in [1,2,3]];assert all(v>0 for v in minors)
 p=F(4,9);succ=2*p*(1-p);fail=sum(F(math.comb(J,j))*succ**j*(1-succ)**(J-j)for j in range(K));acceptedword=F(1,2)**K
 return {'status':'checked-Beta-prime-polynomial-Stein-and-stopped-iid-streams','a':str(a),'b':str(b),'law':'X=G_a/G_b, independentcommonrateGamma; T=X/(1+X)~Beta(a,b)','new_receiver':'Beta-prime ratio family, compact polynomial observers inT; no finiteThorin-fit substitution','Stein_operator':'x(1+x)fprime+[a+(1-b)x]f','observers':'f_k=(1+x)^-k,k=2,3,4','transformed_features':[str(p.as_expr())for p in phis],'exact_feature_means':list(map(str,means)),'weighted_Gram':[[str(v)for v in row]for row in G.tolist()],'positive_principal_minors':list(map(str,minors)),'independent_two_leg_expectation':'zeroouterproduct byindependence andboundedfeatures','shared_leg_hostile':'sameleg givesstrictlypositiveGram above, notzero','infinite_undamped_mean':b<=1,'conditioned_iid_event':'bit0=1,bit2=0; useonlyunusedcoordinates','stopping_time':'stopwhenK accepted01/10pairsseen; unrevealediidpairtail remainsiid bydisjointcylinderdecomposition','K_fair_word_probability':str(acceptedword),'exact_exhaustion_after_J_pairs':str(fail),'expected_input_bits_for_K':str(F(2*K)/succ),'disjoint_stream_labels':labels,'physical_geometric_access':'notprovided; geometricconditionalCDF isaseparateproducer withnewstate','ranking':'symbolictypedproposalconstructed; supervisedmodelabsent, so learnedarmabstains andno gain claimed','automatic_promotions':0,'native_composition':False}
if __name__=='__main__':
 try:print(json.dumps(run(__import__('checks_v1').load_json(sys.argv[1])),indent=2))
 except Exception as e:print(json.dumps({'status':'rejected','error':str(e),'automatic_promotions':0}));sys.exit(2)

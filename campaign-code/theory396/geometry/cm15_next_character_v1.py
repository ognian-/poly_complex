from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;K=CyclotomicField(15);z=K.gen();p=json.load(open('campaign-code/theory393/geometry/ramified-cm-types-v1.json'))['CM15_ramified'];L=matrix(QQ,p['integral_Lie_basis']);bas=[matrix(K,3,[K(list(row[8*j:8*(j+1)]))for j in range(9)])for row in L];lam=vector(GF(5),json.load(open('campaign-code/theory395/geometry/ramified-character-and-coefficients-v1.json'))['actual_CM15_depth2_character']['coordinate_row']);piv=L.pivots();Li=L.matrix_from_columns(piv).inverse()
def flat(M):return vector(QQ,sum((list(v)+[0]*(8-len(list(v)))for v in M.list()),[]))
vals=[];coords=[]
for i in range(32):
 for j in range(i+1,32):
  b=flat(bas[i]*bas[j]-bas[j]*bas[i]);v=vector(QQ,[b[k]for k in piv])*Li;assert v*L==b
  w=lam.dot_product(v.change_ring(GF(5)));coords.append(v)
  if w:vals.append((i,j,int(w)))
print('nonzerobrackets',vals[:10],len(vals))
out={'schema':'Theory396CM15NextCharacter-v1','automatic_promotions':0,'actual_receiver':'Retainedintegral32rankSU(H)LiealgebraoverZ5','bracket_pairs_tested':496,'nonzero_lambda_brackets':vals,'bracket_span_rank_mod5':matrix(GF(5),coords).rank(),'source_mechanism':'Thehonestunitarysplitting source sayssplittingcharacterschangevia determinant; onSU thisratioistrivial. TheconstructedK2character mustthereforepassactualcongruenceabelianization beforeanycomparison.','K1_extension_possible_after_bracket_test':not bool(vals),'if_nonzero':'Forchi2(exp25Y)=zeta5^lambda(Y), thecommutator[exp5X,exp5Y] haslog/25=[X,Y] mod5. AnyK1characterkillsthiscommutator. Nonzerolambda([X,Y])thereforeobstructs extensionalreadytoK1 andhencetoK0.','if_zero':'No bracketobstructionatthislayer; exactgrouprelations/higherlayers stillrequired.','is_original_splitting_ratio':False,'original_CM15_four_H1_cup_maps':False,'remaining':'Retainthisactualcongruenceobstructionorpartial andidentifytheoriginalhonestWeilchart; originalrationalBetti/Hecke/filter andfourH1/cupmaps remainseparate.'}
assert not vals
oldrow=next(x for x in json.load(open('campaign-code/theory394/geometry/ramified-coinvariants-v1.json'))['rows']if x['prime']==5)
rows=[];labs=[]
for e in oldrow['actual_elements']:
 g=matrix(K,[[K(x) for x in row]for row in e['matrix']]);gi=g.inverse()
 for i,X in enumerate(bas):
  b=flat(g*X*gi-X);v=vector(QQ,[b[k]for k in piv])*Li;assert v*L==b
  rows.append(v);labs.append((e['label'],i))
A=matrix(QQ,rows);ll=vector(QQ,list(map(int,lam)));b=A*ll
assert all(x.numerator()%5==0 and x.denominator()%5!=0 for x in b)
AA=A.change_ring(GF(5));rhs=(-b/5).change_ring(GF(5));Aug=AA.augment(rhs.column());inds=Aug.transpose().pivots();small=AA.matrix_from_rows(inds);br=vector(GF(5),[rhs[i]for i in inds]);w=next(v for v in small.left_kernel().basis()if v*br);w=w/(w*br)
assert w*small==0 and w*br==1
out['actual_K1_extension']={'character':'chi1(exp(5Y))=zeta25^(lambda_lift(Y) mod25)','reason':'All496bracketsareannihilatedbylambda mod5, soBCH/5 correction (5/2)[Y,Z] haslambda_lift divisibleby25; highertermsalso vanishmod25. Thisextendschi2 onK2.','order':25,'K0_invariant':False}
out['K0_extension_obstruction']={'adjoint_rows':A.nrows(),'rank_mod5':int(AA.rank()),'augmented_lift_rank':int(Aug.rank()),'selected_actual_rows':[labs[i]for i in inds],'left_obstruction_coefficients':list(map(int,w)),'left_times_coefficients':0,'left_times_rhs':1,'all_order25_lifts_rejected':True,'conclusion':'Theactualchi2 cannotextendtoanycharacterofagroupcontainingK1andthese34K0elements. AnyextensionistrivialonK3 andwouldgiveanAdinvariantlinearfunctionalmod25reducingtolambda; thedisplayed0=1certificateexcludesit.','full_original_chart_identification':False}

P.joinpath('cm15-next-character-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')

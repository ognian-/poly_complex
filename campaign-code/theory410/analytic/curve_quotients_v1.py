from sage.all import ZZ,QQ,matrix,identity_matrix
from pathlib import Path
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
o=json.loads((ROOT/'campaign-code/theory409/analytic/period-transport-output-v1.json').read_text());A=matrix(QQ,o['deck_matrix']);I=identity_matrix(QQ,20)
E2=sum((A**(2*k)for k in range(3)),matrix(QQ,20))/3
E3=(I+A**3)/2
E6=I-E2-E3
assert E2.rank()==4 and E3.rank()==8 and E6.rank()==8 and E2*E3==0
assert all(E*E==E for E in[E2,E3,E6])
assert (A*A-A+I)*E6==0
out={'schema':'Theory410ActualCurveQuotientSectors-v1','automatic_promotions':0,'maps':[{'target':'D2:y²=P(t)','map':'(t,v)->(t,v³)','degree':3,'genus':2,'deRham_characters':[3],'holomorphic_forms':['dt/v³','t dt/v³'],'Betti_invariant_rank':4},{'target':'D3:w³=P(t)','map':'(t,v)->(t,v²)','degree':2,'genus':4,'deRham_characters':[2,4],'holomorphic_forms':['dt/v²','dt/v⁴','t dt/v⁴','t² dt/v⁴'],'Betti_invariant_rank':8}],'primitive_sixth_factor':{'rational_rank':8,'characters':[1,5],'holomorphic_rank':4,'CM_field':'Q(zeta6)','isogeny_type':'E_zeta^4','reason':'Theentireq5characterisholomorphicandq1anti-holomorphic; everyQ(zeta6)linear subspaceisaHodgesubstructure.'},'projectors':[{'name':n,'rank':E.rank(),'matrix':[[str(x)for x in row]for row in E.rows()],'entry_denominator_lcm':int(E.denominator())}for n,E in[('D2_pullback',E2),('D3_pullback',E3),('primitive6',E6)]],'source_adapter':'FinitequotientdeRham invariants in source2609.26768 are instantiated onactualfinitealgebraiccovermaps. Averagingisrational, denominators2/3/6 areexplicit; normalizedaveragingisnotanintegralmarking.','target_guard':'AnactualEplusmapfactoringthroughD3liesinq2/q4, notq3andnotprimitive6. Itsindividualholomorphicline mustbecomputedfromtheliteralmap. TheCMWork2quotientalonecannotprovideanonCMEplusfactor.','native_composable':False}
(D/'curve-quotients-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualdegree2/3quotients and rational4+8+8sector decomposition')

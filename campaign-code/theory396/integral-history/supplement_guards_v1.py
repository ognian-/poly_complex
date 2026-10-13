from pathlib import Path
from fractions import Fraction as Q
import json
D=Path(__file__).parent
# ActualorthonormalHeisenbergframe for16dx²+16dy²+256theta² has[E1,E2]=E3.
ric=[Q(-1,2),Q(-1,2),Q(1,2)];der=[Q(1),Q(1),Q(2)];assert der[2]==der[0]+der[1]and all(ric[i]==Q(-3,2)+der[i]for i in range(3))
out=dict(schema='Theory396SupplementReceiverGuards-v1',nilmanifold=dict(orthonormal_bracket='[E1,E2]=E3 forE1=X/4,E2=Y/4,E3=Z/16',Ricci_diagonal=list(map(str,ric)),Einstein=False,nilsoliton_constant='-3/2',nilsoliton_derivation=list(map(str,der)),comparison='Theactualcompact3dimensionalnilmanifoldisnotanEinsteinnegativecurvaturereceiveroftheextendedPoincarepaper. Itsuniversalcoverhasanexplicitnilsolitonderivation; addingasolvalbedirectionchangesdimensionandnoncompactnessanddoesnotpreservecompactoriginaloperator/stateautomatically.'),resolution=dict(actual_integral_chain='The40->87->47splitcomplex iscontractibleasafreeabeliancomplex butisnotacompletefinitegroupalgebraresolution.',source_hypothesis='Source2609.24573 nonvanishingrequiresa finitegroupGandfieldKofcharacteristicp dividing|G|. A splitZ-chaincomplex isnotthatreceiver; forC2overF2 theperiodicresolutionhasd=g-1andHomtoF2haszero differential, soExtn(F2,F2)=F2everydegree.',hostile='Interpretingthedegree6newquotient0orcontractiblechangedCWrealizationasvanishingofallmodularExtwouldcontradictthisexplicitC2control.'),automatic_promotions=0)
(D/'supplement-receiver-guards-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')

from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;z=json.load(open(D/'as3-frobenius-residue-v1.json'));last=z['rows'][-1];assert last['working_power']==6 and last['nominal_conservative_precision']>=2
# Analytic bound is proved in derivations; these exact inequalities certify the threshold and induction.
assert 3**5>4+36*6
for k in range(6,1000):assert k-floor(log(4+36*k,3))>=2
assert 220-(4+36*5)>5
Z=Zmod(9);F=matrix(Z,last['F_mod9_candidate']);Q=matrix(QQ,json.load(open('campaign-code/theory417/integral/as3-polar-basis-v1.json'))['cup']).change_ring(Z);V=Q.inverse()*F.T*Q
assert F.T*Q*F==3*Q and F*V==V*F==3*identity_matrix(Z,6)
F3=F.change_ring(GF(3));V3=V.change_ring(GF(3));assert F3.right_kernel().intersection(V3.right_kernel()).dimension()==2
out=dict(schema='Theory418ActualAS3Mod9FVWithPrecision-v1',status='PASS-SOURCE-RECONSTRUCTED-MOD9',automatic_promotions=0,receiver='Actualsmoothproper v³-v=y⁴-y² overZ3, uniqueend, ordered417sixintegraldeRhamforms',Fmod9=[list(map(int,r))for r in F],Vmod9=[list(map(int,r))for r in V],cup=[list(map(int,r))for r in Q],working_modulus=3**6,correct_output_modulus=9,precision_proof={'lift':'Writephi(v)=v³+3u. u=E/3+3v^6u+9v³u²+9u³, E=v9-v3-y12+y6; ordpole(E/3)<=36. Inductivelycoeff3^kofuhaspole<=36(k+1).','pullback':'Forbasisy^a v^b omega, a<=2,b<=1, pullback=-3 y^(3a+2)phi(v)^b dy sum_j(3phi(v)²)^j. Coeff3^khaspole<=4+36k for k>=1.','cup':'Basisformcoefficientsare3integral. Integratingterm t^(m-1) costs atmostv3(m)<=floorlog3(4+36k) inresidue. Tailk>=6 isdivisible9 since3^(k-1)>4+36k; holdsatk6andinductively.','Laurent_window':'Retainoriginalendseriesabove220; retainedp-adicordersk<=5loseatmost184powers, hence220-184=36>5, largestrequiredpositivecoefficient. Basisprimitivesretainedthrough400.'},all_FV_cup_adjunction_checks=True,mod3_a_number=2,authority='SourceglobaldaggerFrobeniusandsecondkindcuprecipe reconstructed onactualcurve; exactmod9operatorwith explicitprecisionbound. NotfullZ3matrix, notoriginalquotientmap, notintegralorder3deckaction.',remaining='Higher3adicprecision or closedF/Vform, actualAS3quotientmarkings and Hermitiancoefficientmap, compatiblepositive-lengthWitt/filteredPD/Nygaard/solid maps; originaldeckorder3lift remainsseparate.')
(D/'as3-mod9-fv-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualAS3 mod9 F/V with sourcebound, cupadjunction and a2',flush=True)

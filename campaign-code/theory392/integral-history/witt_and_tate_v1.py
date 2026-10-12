from pathlib import Path
import json
from sage.all import *
D=Path(__file__).parent
def save(n,o):(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),sort_keys=True,indent=2,default=str)+'\n')
K=GF(3**12,'c');K729=GF(3**6,'b');emb=K729.embeddings(K)[0];old=json.load(open('campaign-code/theory391/integral-history/artin-schreier-actual-mod4-v1.json'));rows=[]
for j in range(3):
 E=EllipticCurve(K,[0,0,0,-1,K((j+1)**2)]);r=old['quotients'][j]
 def point(n):return E([emb(K729(sage_eval(x,locals={'b':K729.gen()})))for x in r[n]])
 P4,Q4=point('P4'),point('Q4');pp=P4.division_points(2);qq=Q4.division_points(2);assert len(pp)==len(qq)==4;P,Q=pp[0],qq[0];assert 2*P==P4 and 2*Q==Q4 and P.order()==Q.order()==8;wp=P.weil_pairing(Q,8);assert wp.multiplicative_order()==8 and wp**2==P4.weil_pairing(Q4,4)
 rows.append(dict(j=j,P8=list(map(str,P)),Q8=list(map(str,Q)),P4=list(map(str,P4)),Q4=list(map(str,Q4)),weil8=str(wp),weil8_order=int(wp.multiplicative_order()),weil4=str(P4.weil_pairing(Q4,4)),distinct64=len({a*P+b*Q for a in range(8)for b in range(8)})==64,norm_pullback_scalar=3,inverse_mod8=3,pairing_normalization='e8(pi*P,3pi*Q)=e8(P,Q)^9=e8(P,Q); reduction atlevel4 retains priornormalization3.'))
 print('mod8',j,flush=True)
save('artin-schreier-mod8-compatible-v1',dict(schema='Theory392ASMod8-v1',tests=[42],field_modulus=str(K.modulus()),retained_F729_modulus=str(K729.modulus()),embedding=str(emb(K729.gen())),quotients=rows,actual_geometric_divisors='Pull back each (P8)-(O) on the three retained ellipticquotients through the actual degree3maps fromC. Norm-pullback is3, crossnorms0; 3 isunitmod8. These are compatible lifts of precisely the old geometricmod4points.',guard='Compatible finite8->4->2marking; no canonically chosen infiniteTatemarking or unrelated84periodobserver.',source21_Milnor_residual='A literal originalMilnor/norm observer square must receive these actualsixdivisorclasses with its own coefficientandmarking map.'))
F4=GF(4,'a');a=F4.gen();P=PolynomialRing(F4,'e');R=P.quotient(P.gen()**10,'e');e=R.gen();v=e+a*e**2+e**4;one=R.one();zero=R.zero()
add=lambda x,y:(x[0]+y[0],x[1]+y[1]+x[0]*y[0]);mul=lambda x,y:(x[0]*y[0],x[0]**2*y[1]+y[0]**2*x[1]);Fr=lambda x:(x[0]**2,x[1]**2);Ve=lambda x:(zero,x[0]);Te=lambda x:(x,zero)
U=Te(1+v);Ui=Te((1+v)**-1);assert mul(U,Ui)==Te(one);pts=[Te(e),Te(a+e**2),U,(e+e**3,a*e+e**4)]
checks=0
for x in pts:
 assert Fr(Ve(x))==Ve(Fr(x))==add(x,x)
 for y in pts:
  assert Fr(add(x,y))==add(Fr(x),Fr(y)) and Fr(mul(x,y))==mul(Fr(x),Fr(y));checks+=1
coeff=[dict(x=list(map(str,x)),F=list(map(str,Fr(x))),V=list(map(str,Ve(x))),twice=list(map(str,add(x,x))))for x in pts]
save('critical-jet-witt2-v1',dict(schema='Theory392CriticalJetWitt2-v1',tests=[48],ring='W2(F4[e]/e10)',critical_jet=str(v),teich_unit=list(map(str,U)),unit_inverse=list(map(str,Ui)),coefficient_checks=checks,examples=coeff,addition='(x0+y0,x1+y1+x0y0)',multiplication='(x0y0,x0²y1+y0²x1)',F='(x0²,x1²)',V='(0,x0)',FV_equals_VF_equals_2=True,restriction='R:W2Omega->W1Omega sends dlog[1+v] to the exact retained nonzero dlog(1+v). The canonical Teichmuller unit and universal deRham-Witt derivation therefore supply a nonzero length2class whenever the length1deRhamclass is nonzero: an exact length2form would restrict to an exact length1form.',differential_F='The deRham-Witt Frobenius W2Omega1->W1Omega1 sends dlog[u] to dlog[u], by F(d[u])=[u]^(p-1)d[u] and F([u])=[u]^p. It is distinct from absolute Frobeniuspullback on algebraicOmega1, which iszero.',filtration='The chosen coefficient e-adicfiltration must be replaced by its multiplicative Wittideal lift; Teichmuller([e]) hasfirstcoordinateord1 and F doublesfirstcoordinateorder. V shiftsWittlength without pretending to preserve Teichmullercoordinates. A full computed presentation of W2Omega/relations remains a separately namedproducer.',authority='Exact W2coefficientchecker plus written universalWittcomplex/restriction proof; not an executable fullW2deRhamcomplex.',hostile='Calling absoluteFrobeniuspullback the WittF would kill the retained nonzero logarithmicclass and violates the displayed canonicalFformula.'))

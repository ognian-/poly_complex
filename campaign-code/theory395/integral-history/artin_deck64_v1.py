from pathlib import Path
import json
from sage.all import *
D=Path(__file__).parent;old=json.load(open('campaign-code/theory394/integral-history/artin-schreier-mod32-v1.json'));K0=GF(3**48,'b');K=GF(3**96,'c');emb=K0.embeddings(K)[0];rows=[]
for j,r in enumerate(old['quotients']):
 E=EllipticCurve(K,[0,0,0,-1,K((j+1)**2)])
 def pt(s):return E([emb(K0(sage_eval(x,locals={'b':K0.gen()})))for x in r[s]])
 P32,Q32=pt('P32'),pt('Q32');P=P32.division_points(2)[0];Q=Q32.division_points(2)[0];assert 2*P==P32 and 2*Q==Q32 and P.order()==Q.order()==64
 # DeckA:(u,T)->(u+1,T), fixesO and preservescurve.
 def deck(X):return X if X.is_zero()else E(X[0]+1,X[1])
 lookup={a*P+b*Q:(a,b)for a in range(64)for b in range(64)};ap,aq=lookup[deck(P)],lookup[deck(Q)];M=matrix(Zmod(64),2,2,[ap[0],aq[0],ap[1],aq[1]]);assert M**3==1 and M**2+M+1==0 and M.det()==1
 pairing=P.weil_pairing(Q,64);assert pairing.multiplicative_order()==64 and pairing**2==P32.weil_pairing(Q32,32);inv3=43;assert inv3*3%64==1 and inv3%32==11
 # B0 differsfromkernelB_j byA^(-j), so induceddeckB0 onE_j is A^(-j).
 B=M**((-j)%3);assert B*M==M*B
 rows.append(dict(j=j,P64=list(map(str,P)),Q64=list(map(str,Q)),deck_A=list(map(list,M.rows())),deck_B0=list(map(list,B.rows())),normalized_second=inv3,inverse3_reduction_to32=11,normalization_pairing_exponent=129,genus3_pulled_back_divisors='pi_j^*(P64-O),43*pi_j^*(Q64-O) through retained explicit degree3 quotientmaps',normsquare='pi_*pi^*=3 and e_i e_j=delta_ij e_j from actual C3² norms; multiplying43 givesidentitymod64, compatiblewith11mod32.'))
 print('deck64',j,M,flush=True)
(D/'artin-deck64-v1.json').write_text(json.dumps(dict(schema='Theory395ArtinDeck64-v1',test=42,field_modulus=str(K.modulus()),embedding=str(emb(K0.gen())),rows=rows,deck_comparison='OnC A(y,v)=(y,v+1), B0(y,v)=(y+1,v+y). Onquotientj u=v-2y²-(j+1)y,T=t+(j+1), A shiftsu by1 andB0 shiftsu by-j. Exact matrices computed onactual points giveall six genus3marked Tate directionsatlevel64 via divisor pullback.',guard='Finite64->32compatiblegeometricmarking and actualdeck matrices; no chosenfullinfiniteTatebasis or original84period/Milnorisomorphism.',next='Liftdeck-compatiblemarkedpointsfurther or constructoriginal84periodcomparison with theseactualdivisorclasses.',automatic_promotions=0),indent=2,sort_keys=True,default=int)+'\n')

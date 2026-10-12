from pathlib import Path
import json
from sage.all import *
D=Path(__file__).parent;old=json.load(open('campaign-code/theory392/integral-history/artin-schreier-mod8-compatible-v1.json'));K0=GF(3**12,'c');K=GF(3**24,'d');emb=K0.embeddings(K)[0];rows=[]
for j,r in enumerate(old['quotients']):
 E=EllipticCurve(K,[0,0,0,-1,K((j+1)**2)])
 def pt(s):return E([emb(K0(sage_eval(x,locals={'c':K0.gen()})))for x in r[s]])
 P8,Q8=pt('P8'),pt('Q8');ps=P8.division_points(2);qs=Q8.division_points(2);assert len(ps)==len(qs)==4;P,Q=ps[0],qs[0];w=P.weil_pairing(Q,16);assert 2*P==P8 and 2*Q==Q8 and P.order()==Q.order()==16 and w.multiplicative_order()==16 and w**2==P8.weil_pairing(Q8,8)
 assert len({a*P+b*Q for a in range(16)for b in range(16)})==256;assert 2*(11*Q)==3*Q8
 rows.append(dict(j=j,P16=list(map(str,P)),Q16=list(map(str,Q)),P8=list(map(str,P8)),Q8=list(map(str,Q8)),weil16=str(w),weil8=str(w**2),norm_inverse_mod16=11,pairing_exponent=33,normalization_compatible_mod8=True));print('lift16',j,flush=True)
(D/'artin-schreier-mod16-v1.json').write_text(json.dumps(dict(schema='Theory393GeometricMod16-v1',tests=[42],field_modulus=str(K.modulus()),old_field_modulus=str(K0.modulus()),retained_embedding=str(emb(K0.gen())),quotients=rows,geometric_maps='Same three degree3 quotient maps and actual divisor pullbacks as priorlevels. Normalize second pulled divisor by11 so3*11=1 mod16;11 reduces to3 mod8. All field, norm, pairing and doubling squares commute.',guard='Finite16->8->4->2 marking only. No canonical compatible infinite Tate basis or original MilnorK square inferred.',automatic_promotions=0),indent=2,sort_keys=True)+'\n')

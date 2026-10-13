from pathlib import Path
import json
from sage.all import *
D=Path(__file__).parent;old=json.load(open('campaign-code/theory393/integral-history/artin-schreier-mod16-v1.json'));K0=GF(3**24,'d');K=GF(3**48,'b');emb=K0.embeddings(K)[0];rows=[]
for j,r in enumerate(old['quotients']):
 E=EllipticCurve(K,[0,0,0,-1,K((j+1)**2)])
 def pt(s):return E([emb(K0(sage_eval(x,locals={'d':K0.gen()})))for x in r[s]])
 P16,Q16=pt('P16'),pt('Q16');ps=P16.division_points(2);qs=Q16.division_points(2);assert len(ps)==len(qs)==4;P,Q=ps[0],qs[0];w=P.weil_pairing(Q,32);assert 2*P==P16 and 2*Q==Q16 and P.order()==Q.order()==32 and w.multiplicative_order()==32 and w**2==P16.weil_pairing(Q16,16)
 assert len({a*P+b*Q for a in range(32)for b in range(32)})==1024;assert 2*(11*Q)==11*Q16 and 3*11%32==1
 rows.append(dict(j=j,P32=list(map(str,P)),Q32=list(map(str,Q)),P16=list(map(str,P16)),Q16=list(map(str,Q16)),weil32=str(w),weil16=str(w**2),inverse3mod32=11,pairing_exponent=33,normalization_compatible=True));print('actual32',j,flush=True)
(D/'artin-schreier-mod32-v1.json').write_text(json.dumps(dict(schema='Theory394ASMod32-v1',tests=[42],field_modulus=str(K.modulus()),old_field_modulus=str(K0.modulus()),retained_embedding=str(emb(K0.gen())),quotients=rows,squares='Same degree3 quotient pullbacks normalize second divisor by11mod32;3*11=1mod32 and11reduces to11mod16. Actual points, doubling and pairing commute.',guard='Controlled finite32to16to8to4to2tower; no infinitebasis or unspecified originalMilnorKcomparison.',automatic_promotions=0),indent=2)+'\n')

from pathlib import Path
import json,hashlib
from sage.all import QQ,PolynomialRing
R=Path(__file__).resolve().parents[3]
P=PolynomialRing(QQ,'x');x=P.gen();A=x*x-x;B=x*x*x-x
assert B-A==x*A
controls=[]
for q in [QQ(1)/2,QQ(2),QQ(3),QQ(7)/3,QQ(11)/7]:
 assert q!=1 and q!=0;out=((q**3-q)-(q**2-q))/(q**2-q);assert out==q
 controls.append({'exp_coordinate':str(q),'reconstructed_exp':str(out),'macro_denominator':str(q*q-q)})
assert A(0)==0 and A(1)==0
proof='campaign-code/theory360/root-eml-proof.md';p=R/'campaign-code/theory360/root/eml-receipt.json';p.write_text(json.dumps({'schema':'Theory360EMLRationalMacroProbe-v1','canonical_polynomial_identity':str(B-A-x*A),'exact_controls':controls,'hostiles':['exp(z)=1 makes denominatorzero','z=0 outsidelogdomain','literal log2/log3 constants required','noncompatiblelogbranches add2pii defects'],'proof':proof,'full_original_question_closed':False,'automatic_promotions':0},indent=2)+'\n')

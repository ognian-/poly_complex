from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
note='campaign-code/theory369/root/qualification-adjudication-v1.md'
text='''# Root qualification of the finite filtered receiver

The initial scoped record's abbreviated “vertical5” means the distinct specialization x=y=3, not the generic vertical prime. The continuity reviewer correctly exposed the ambiguity. I admit this appended qualifier and preserve all earlier bytes.

For A=Z_3[[x,y]] and D=[[x²,3],[0,y³]], the horizontal prime divisors (x),(y) have localized cokernel lengths2,3 respectively because the other variable becomes a unit. At generic (3), x,y and detD are units, so the cokernel vanishes. Under x=y=3 the entry gcd is3 and det is3^5: the Smith factors are3,3^4 and length5. In particular2 is a unit, not a prime divisor here. The nonzero extension class and nonstrict x-adic differential of the original example are retained. This is a finite algebraic result with no Nygaard/Frobenius/solid-limit realization or original-parent closure.
'''
f=R/note
if f.exists():assert f.read_text()==text
else:f.write_text(text)
r=json.load(open(R/'atlas-deltas/theory369/reviewed-records-v1.json'))['records']
old=next(x for x in r if x['id']=='t369-nonsplit-finite-filtered-minor-specialization')
rec=dict(old,id='t369-horizontal-divisor-versus-vertical-specialization-qualification',statement='For A=Z3[[x,y]], D=[[x²,3],[0,y³]] has horizontal (x),(y) cokernel lengths2,3, generic vertical (3) cokernel0; distinct x=y=3 specialization has Smith factors3,3^4 and length5.',root_qualification='Append-only disambiguation of t369-nonsplit-finite-filtered-minor-specialization: vertical5 refers only to the named specialization.',evidence=[pin(note),pin('campaign-code/theory369/review/continuity/mathematical-qualifications-v1.md'),pin('campaign-code/theory369/integral-history/advisory-proof-v2.md')],origin='Root mathematical qualification after independent literal continuity review; earlier record retained unchanged.')
rec['guards']=['Finite perfect A-complex; horizontal prime lengths differ from specialization length and generic vertical support.','No geometric Nygaard, Frobenius, infinite tower, pro-zero or solid tensor-limit map.']
write('campaign-code/theory369/root/qualification-records-input-v1.json',{'records':[rec]})
p=(R/'campaign-code/theory369/root/publish_supplement_v1.py').read_text()
replacements=[('supplement-records-input-v1.json','qualification-records-input-v1.json'),('supplement-adjudication-v1.md','qualification-adjudication-v1.md'),('reviewed-records-supplement-v1.json','reviewed-records-qualification-v1.json'),('supplement-admission-v1.json','qualification-admission-v1.json'),('reviewed-frontier-manifest-v2.json','reviewed-frontier-manifest-v3.json'),('reviewed-frontier-manifest-v1.json','reviewed-frontier-manifest-v2.json'),('atlas-deltas/theory369/supplement/','atlas-deltas/theory369/qualification/'),('atlas-deltas/theory369/atlas/manifest.json','atlas-deltas/theory369/supplement/atlas/manifest.json'),('atlas-deltas/theory369/grammar-manifest.json','atlas-deltas/theory369/supplement/grammar-manifest.json'),('theory369-search-current-v4.json','theory369-search-current-v5.json'),('t369-supp-','t369-qualification-'),('theory369-supplement','theory369-qualification'),('theory369-mechanism-contracts-supplement-v1.json','theory369-mechanism-contracts-qualification-v1.json'),('theory369-mechanism-contracts-v1.json','theory369-mechanism-contracts-supplement-v1.json'),('theory369-scoped-math-publication-v2.json','theory369-scoped-math-publication-v3.json'),('theory369-scoped-math-publication-v1.json','theory369-scoped-math-publication-v2.json')]
for a,b in replacements:p=p.replace(a,b)
# schema strings remain historical structural v2; filenames denote append versions.
f=R/'campaign-code/theory369/root/publish_qualification_v1.py'
if f.exists():assert f.read_text()==p
else:f.write_text(p)

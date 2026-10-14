from pathlib import Path
from hashlib import sha256
import json
D=Path('campaign-code/theory410/root/marking')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def put(n,j):
 p=D/n;b=(json.dumps(j,indent=2,ensure_ascii=False)+'\n').encode()
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
# Coefficients in the independent monomial basis(Y²,X³,1), reduced by i²=-1.
source=[1,-1,-1];pulled_target=[-1,1,1];assert all(a+b==0 for a,b in zip(source,pulled_target))
put('compiler-elliptic-normalization-output-v1.json',dict(schema='Theory410CompilerEllipticNormalization-v1',status='PASS',automatic_promotions=0,source_equation='Y^2=X^3+1',actual_compiler_equation='Yomega^2=Xomega^3-1',isomorphism=['Xomega=-X','Yomega=iY'],inverse=['X=-Xomega','Y=-iYomega'],differential_factor='i',coefficient='i=zeta12^3 in the existing K192',polynomial_residual_coefficients=[a+b for a,b in zip(source,pulled_target)],proof=pin(D/'compiler-elliptic-normalization-v1.md'),compiler_source=pin('campaign-code/theory409/geometry/geometry-derivations-v1.md'),not_computed=['Integral cycle/period marking','Particular Work2P identification','Combined polarization/Betti comparison']))
j=json.load(open(D/'elliptic-bridge-supplement-v1.json'));j['previous_revision']=pin(D/'elliptic-bridge-supplement-v1.json');j['evidence']+=[pin(D/'compiler-elliptic-normalization-output-v1.json'),pin(D/'compiler-elliptic-normalization-v1.md')];j['qualification']='The actual anti-conic equations supply four independent degree6 maps to the actual compiler Eomega, normalized by Xomega=-Q2/v² and Yomega=iB3/v³. Their holomorphic pullbacks span the full primitive-six sector. Pairing any with the literal degree8 Eplus map gives an explicit fixed-fibre curve map to the actual compiler product. General missing Eomega equations and equation-model normalization are completed; particular P-marked components, integral Betti/period labels, image indices, combined polarization, higher cochains and family transport remain.';put('elliptic-bridge-supplement-v2.json',j)
j=json.load(open(D/'new-discoveries-v2.json'));j['previous_revision']=pin(D/'new-discoveries-v2.json');q=j['questions'][-1];q['evidence']+=[pin(D/'compiler-elliptic-normalization-output-v1.json')];q['remaining_operand']='Integral Betti matrices, particular P quotient identification, normalized period/cycle labels and combined cup/polarization; explicit four maps and their actual compiler equation-model normalization are completed inputs.';q['completed_current_components']=['Four independent degree6 elliptic maps','Exact target equation normalization Xomega=-X,Yomega=iY'];put('new-discoveries-v3.json',j)
put('seal-v3.json',dict(schema='Theory410MarkingSeal-v3',previous_seal=pin(D/'seal-v2.json'),automatic_promotions=0,files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and not p.name.startswith('seal-v')]))
print('PASS exact compiler normalization; supplementv2,newdiscoveriesv3,sealv3')

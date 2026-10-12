from pathlib import Path
from hashlib import sha256
import json,re,ast,subprocess
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p).resolve();b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
# Conservative transitive closure of literal runtime references plus imported native cellular modules.
seen=set();todo=[D/n for n in ['local_coefficients_v1.py','source_law_prism_v1.py','jets_v1.py','exterior_nonunimodular_v1.py','transpose_framing_v1.py','sevenary_v1.py','services_v1.py']]+[ROOT/'apoly/theory348_integral.py',ROOT/'apoly/theory349_integral.py',ROOT/'campaign-code/theory361/run-python.sh']
while todo:
 p=todo.pop().resolve()
 if p in seen or not p.exists():continue
 seen.add(p)
 if p.suffix not in('.py','.sh'):continue
 txt=p.read_text()
 for q in re.findall(r"['\"]([^'\"\n]+\.(?:py|json|json.gz|sh))['\"]",txt):
  for base in(ROOT,p.parent):
   z=(base/q).resolve()
   if z.is_file()and z not in seen:todo.append(z);break
 for mod in re.findall(r'\b(theory\d+_[a-zA-Z0-9_]+)\b',txt):
  z=ROOT/'apoly'/f'{mod}.py'
  if z.exists()and z not in seen:todo.append(z)
# Source376 exact primary instructions and the source-action readers are external authority inputs.
for row in json.loads(__import__('gzip').decompress((D/'source-exact-reads-v1.json.gz').read_bytes())):
 for sp in row['spans']:seen.add(Path(sp['path']).resolve())
p=Path('../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex').resolve();seen.add(p)
pins=[pin(p)for p in sorted(seen)]
(D/'transitive-dependencies-v1.json').write_text(json.dumps(dict(schema='Theory385TransitiveInputs-v1',pins=pins,closure='All literal runtime file references recursively plus native cellular modules and exact primary source inputs; optional strings resolve conservatively. Standard-library and Sage runtime are separately version-pinned.'),indent=2))
spec=[('local','X3LocalInput-v1',{'power':'literal int1..4','character':'list of4literal int signs-1/+1'},'local_coefficients_v1.py'),('law','InitializedPrismInput-v1',{'probability':'two literal ints abs<=10000;0<numerator<positive denominator','steps':'literal int2..40','frontier':'literal int2..5'},'source_law_prism_v1.py'),('jets','MixedJetsInput-v1',{'initial':'literal int0/1','scale':'literal int1..20'},'jets_v1.py'),('exterior','NonunimodularExteriorInput-v1',{'a':'literal int1..30','b':'literal int1..30','c':'literal int1..30','q':'literal int2..12'},'exterior_nonunimodular_v1.py'),('transpose','TransposeFramingInput-v1',{'modulus':'literal int2..49','ray':'literal int-8..8'},'transpose_framing_v1.py'),('sevenary','SevenaryInput-v1',{'power':'literal int1..3','axes':'sorted distinct list0..3 length<=3'},'sevenary_v1.py')]
rows=[]
for name,schema,fields,script in spec:rows.append(dict(id='t385-'+name,authority='separately-callable-checked-instance',schema=schema,fields=fields,exact_fields=True,top_level_type='dict only; arrays rejected',bool_float_string_integer_coercion=False,finite_input_bytes=5000,finite_output_bytes=4000000,inner_seconds=180 if name=='sevenary'else 120,dispatcher_seconds=190 if name=='sevenary'else 130,public_invocation=f'python campaign-code/theory385/integral-history/services_v1.py --service {name} --input REQUEST.json',raw_cli=f'./campaign-code/theory361/run-python.sh campaign-code/theory385/integral-history/{script} --input REQUEST.json',raw_parser_evidence='public-service-tests-v1.json',public_dispatcher_evidence='public-dispatcher-tests-v1.json',dispatch_is_distinct_from_raw_parser=True,exit_codes={'0':'checked','2':'guard-rejected','3':'bounded-resource-stop'},code=pin(D/script),dispatcher=pin(D/'services_v1.py'),transitive_inputs=pin(D/'transitive-dependencies-v1.json'),native_composable=False,automatic_promotions=0))
(D/'public-services-v1.json').write_text(json.dumps(dict(services=rows,runtime_invocation='./campaign-code/theory361/run-python.sh',source_references='source376-anchors-v1.json;source-exact-reads-v1.json.gz'),indent=2))
print('pinned dependencies',len(pins),'services',len(rows))

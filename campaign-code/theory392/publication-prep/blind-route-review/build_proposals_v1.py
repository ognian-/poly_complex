from pathlib import Path
from hashlib import sha256
import ast,json
OUT=Path(__file__).resolve().parent;PUB=OUT.parent;ROOT=OUT.parents[3]
replacements={
 'publish_scoped_math_v7.py':('publish_scoped_math_v6.py',"blind='campaign-code/theory392/blind/advisory-v1.json'","blind=read('campaign-code/theory392/root/blind-adjudication-v1.json')['advisory']['path']"),
 'assemble_records_v7.py':('assemble_records_v6.py',"blind=pin(D+'blind/advisory-v1.json')","blind=read(D+'root/blind-adjudication-v1.json')['advisory']"),
}
for name,(old,before,after)in replacements.items():
 source=(PUB/old).read_text()
 if source.count(before)!=1:raise ValueError('Unexpected routing count '+old)
 text=source.replace(before,after);ast.parse(text);p=OUT/name
 if p.exists()and p.read_text()!=text:raise ValueError('Immutable proposal differs')
 p.write_text(text)
source=(PUB/'run_publication_v8.py').read_text();text=source.replace("'publish':'publish_scoped_math_v6.py','assemble':'assemble_records_v6.py'","'publish':'publish_scoped_math_v7.py','assemble':'assemble_records_v7.py'")
if source==text:raise ValueError('Runner targets missing')
ast.parse(text);p=OUT/'run_publication_v9.py'
if p.exists()and p.read_text()!=text:raise ValueError('Immutable runner differs')
p.write_text(text)
print('Three advisory proposal files prepared; no authority files changed.')

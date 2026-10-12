from pathlib import Path
import hashlib,json
P=Path(__file__).parent
old=json.loads(Path('campaign-code/theory386/geometry/literal-source-reads-v1.json').read_text());rows=[]
for x in old:
 p=Path(x['path']);raw=p.read_bytes();lines=raw.decode().splitlines();a=x['start_line'];b=x['end_line'];rows.append(dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),start_line=a,end_line=b,literal_action_ordinals=x['literal_action_ordinals'],purpose=x['purpose'],excerpt='\n'.join(lines[a-1:b]),read_only=True,reason_for_new_read='Needed to compare changed Theory387 actual receiver/constructor against this exact source hypothesis',authority='primary-source-scoped; independent receiver proof required'))
for path,a,b,purpose in [('../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/04-theta.tex',125,355,'CM15 actual positive Lagrangian, p/q sign and completed first tensor'),('../poly-assist/sources/arxiv/2610.06518/source/s2.tex',223,280,'actual endomorphism pullback and Rosati norm divisor comparison'),('campaign-code/theory385/root/prismatic/sources/milne-JVs-2021-extracted.txt',915,955,'actual curve/Jacobian map and divisor correspondence')]:
 p=Path(path);raw=p.read_bytes();rows.append(dict(path=path,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),start_line=a,end_line=b,literal_action_ordinals=[42],purpose=purpose,excerpt='\n'.join(raw.decode().splitlines()[a-1:b]),read_only=True,authority='primary-source-scoped'))
(P/'literal-source-reads-v1.json').write_text(json.dumps(rows,indent=2))
print('Read',len(rows),'primary ranges; lines',sum(x['end_line']-x['start_line']+1 for x in rows),'actions',sorted(set(a for x in rows for a in x['literal_action_ordinals'])))

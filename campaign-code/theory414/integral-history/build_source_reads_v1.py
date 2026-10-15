from pathlib import Path
import json,hashlib
D=Path(__file__).parent
specs=[
('8','../poly-assist/sources/arxiv/2609.37610/source/main.tex',[(96,106),(195,245)],'Signed exterior Schreyer/PBW recipes; source field hypothesis retained. New integral degrees14,15 use exact Smith arithmetic.','signed-higher-strands-v1.json.gz'),
('OAI376','../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',[(145,285)],'Literal seven-rule recorder mechanisms used on fixed variable-input multiplication table. Physical realization is separate.','multiply-response-positive-v1.json'),
('17','../poly-assist/sources/arxiv/2609.17802v1/source/content/content.tex',[(1035,1085)],'Conditional law/coupling mechanism; exact rational maximal-coupling sampler uses fair-bit disintegration. p<1 GEM cost is not source Wasserstein-p theorem.','sampler-law-validation-v1.json'),
('19','../poly-assist/sources/arxiv/2610.02987/source/chainext.tex',[(956,985)],'Cohomological correction applies after actual coboundary is supplied. Current Q8 calculation is localized and truncated; not original integralH6.','q8-coherent-truncation-v1.json.gz'),
('20','../poly-assist/sources/arxiv/2609.28677v1/source/H2-SL2.tex',[(172,225)],'Source SL2 localization/amalgam assumptions are not the original Q8 extension. Compare actual augmented strict action without transplanting theorem.','q8-coherent-truncation-v1.json.gz'),
('2609.18454v1','../poly-assist/sources/arxiv/2609.18454v1/source/arxiv-with-exercises.tex',[(534,552)],'Normal-cone/proper-transform mechanism used on actual nonflat Rees chart and multiplicity-sensitive A7 resolution; no global Gysin theorem without embedding guards.','octic-a7-resolution-v1.json')]
rows=[]
for sid,path,wins,guard,execution in specs:
 p=Path(path);b=p.read_bytes();lines=b.decode().splitlines();rows.append({'source_id':sid,'source_path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'windows':[{'first_line':a,'last_line':z,'text':'\n'.join(lines[a-1:z])}for a,z in wins],'mechanism_and_guard':guard,'execution':str(D/execution),'first_origin':'Mechanism inherited from prior campaigns; fresh414 questions and actual source reads preceded this changed receiver execution. Retrieval validates source identity but does not claim independent new discovery.','automatic_promotion':False})
(D/'exact-source-reads-v1.json').write_text(json.dumps({'schema':'Theory414IntegralHistorySourceReads-v1','rows':rows,'automatic_promotions':0,'mirror_read_only':True},indent=2)+'\n')
print('PASS',len(rows),'pinned primary-source windows')

from pathlib import Path
import hashlib,json
D=Path(__file__).parent
specs=[
('8','../poly-assist/sources/arxiv/2609.37610/source/main.tex',[(96,106),(449,482)],'Signed left-PBW lifting recipe; preserve field hypothesis and integral torsion. Actual degree16/17 constructor attempt is bounded, not a new vanishing theorem.','signed-execution-status-v1.json'),
('OAI376','../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',[(145,285)],'Actual seven-rule recorder and exact head-dependent cost applied to new fixed binary source table and actual adaptive multiplication leaves. No physical realization transferred.','adaptive-arithmetic-v1.json'),
('17','../poly-assist/sources/arxiv/2609.17802v1/source/content/content.tex',[(1035,1085)],'Nested coupling needs actual marginals and p>=1 moment hypotheses. The new common bit allocation preserves distinct actual marginals; finiteGEM fractional tails do not invoke this Wp theorem.','common-bit-source-v1.json'),
('19','../poly-assist/sources/arxiv/2610.02987/source/chainext.tex',[(956,985)],'Actual integral coboundary prerequisite distinguished from quantitative filling bound. Explicit Heisenberg primitive is supplied, but no source uniform L constant is claimed.','heisenberg-diagonal-v1.json'),
('2609.18454v1','../poly-assist/sources/arxiv/2609.18454v1/source/arxiv-with-exercises.tex',[(534,552)],'Normal cone and multiplicity preserved; actual localA7 divisor calculation is not the unrestricted refinedGysin construction. No paperexecution credit for mere guard comparison.','octic-exceptional-class-v1.json'),
('2609.18351v1','../poly-assist/sources/arxiv/2609.18351v1/source/main.tex',[(285,347)],'New actual finite connected positive graph bidomain implementation: exact81by81 matrix, PSD/rank proof and1296 positive off-diagonal counterguard.','actual-graph-bidomain-v1.json')]
rows=[]
for sid,p,ws,guard,execution in specs:
 b=Path(p).read_bytes();ls=b.decode().splitlines();rows.append({'source_id':sid,'source_path':p,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'windows':[{'first_line':a,'last_line':z,'text':'\n'.join(ls[a-1:z])}for a,z in ws],'mechanism_and_guard':guard,'execution':str(D/execution),'first_origin':'Fresh415 public queries preceded constructor selection. Graph18351 is a new executed paper identity; all other source mechanisms are inherited and not counted as new discovery. Exact windows are retained after construction for reproducibility, not represented as a prospective timestamp.','automatic_promotion':False})
(D/'exact-source-reads-v1.json').write_text(json.dumps({'schema':'Theory415IntegralHistorySourceReads-v1','rows':rows,'source_mirror_read_only':True,'automatic_promotions':0},indent=2)+'\n')
print('PASS six pinned source windows')

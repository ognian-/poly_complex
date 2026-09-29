"""Freeze Theory323 baseline and semantic questions before construction."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
Q=[
 ('Q1','What explicit regulator period or degeneration certificate detects the resolved K3 higher cycle?','Kummer higher Chow regulator normal function degeneration period integral'),
 ('Q2','Which actual higher-dimensional non-Tate correspondence transports a named primitive cycle?','primitive K3 projective bundle product correspondence non Tate Chow'),
 ('Q3','Can a named rational geometric pair realize the relative cone and its filtration without deleting flux?','relative rational filtered de Rham logarithmic cone boundary Gysin residue'),
 ('Q4','What geometric collision has a finite algebra/module comparison, and what extra structure survives equal length?','flat closure normal crossing finite slice regular representation nilpotent multiplicity'),
 ('Q5','Which quantitative spectral hypotheses preserve kernel mass and reduced logarithmic moments?','weak spectral convergence logarithmic uniform integrability gap determinant'),
 ('Q6','How do controlled coefficients or endpoints change the singular spectrum and heat trace?','singular Sturm Liouville perturbation scaling heat trace minmax'),
 ('Q7','Which older obstruction is reopened by nonconstant higher-cycle or relative-boundary data?','compact higher cycle opposite divisor relative support missing primitive'),
 ('Q8','Can corrected typed construction sketches expose useful missing comparisons without mixing coefficient carriers?','typed coefficient comparison missing producer conditional sketch feedback')]
if __name__=='__main__':
 cfg=json.loads((ROOT/'search-current.json').read_text())
 paths=['AGENTS.md','SETUP.md','theory323-plan.md','search-current.json','search-manual.md',
 'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
 'mechanism-discovery-protocol.md','theory322-successor-seed.md','theory322-main-integration.md',
 'theory322-conditioned-halo.json','theory322-operational-clarifications.md',
 'apoly/persistent_federated_atlas.py','apoly/theory296_source.py']+list(cfg['data'].values())
 paths+=['theory322-'+x+'.md' for x in ('rdic','fold','hodge','specialization')]
 commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 install('theory323-baseline.json',json_data({'schema':'Theory323Baseline-v1','commit':commit,'data':cfg['data'],
 'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
 'inherited_obligations':'15 broad benchmark gates and named322 successor debts','automatic_promotions':0}))
 install('theory323-search-questions.json',json_data({'schema':'Theory323FrozenQuestions-v1','baseline_commit':commit,
 'questions':[dict(id=i,question=q,query=s) for i,q,s in Q],
 'origin':'root inherited frontier before concrete construction ASTs','automatic_promotions':0}))
 print('frozen',commit,len(paths),'pins',len(Q),'questions')

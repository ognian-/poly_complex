from pathlib import Path
import json,hashlib,subprocess,datetime,time,gzip
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
questions=[
('conditional-floor','Can the actual54-state conditional entropy admit a certified nonzero constrained NPT stationary point, or a sharp reset comparison retaining its fixed algebra?','conditional NPT fixed algebra entropy floor stationary reset factor'),
('mellin-observer','Can a branch-safe selected Mellin law supply the original four Laplace observations with quantitative truncation and preconditioned noise?','selected Gamma Mellin Laplace observer branch noise'),
('cable-trace','What endpoint-jet information is minimally necessary for the actual dd* cable and can its action preserve the original L2 or energy topology?','cable trace augmentation endpoint ddstar potential PF state'),
('infinite-entropy','Can a uniform integrability criterion identify the normal UHF entropy-dissipation measure with formal production?','normal UHF entropy dissipation generator logarithm integrability'),
('physical-flow','Can genuinely time-dependent quadratic radial modes escape the stationary fractional branch obstruction while preserving actual force?','physical radial quadratic stream force time dependent'),
('af-action','Can a canonical reversible memory extension repair inverse-word loss while preserving AF phase and state?','AF full corner mixed length source action dilation memory'),
('geometric-metric','Can actual compact Prym Haar projections produce a positive geometric period metric while retaining gluing?','Prym Haar compact polarization positive period metric'),
('witt-positive','Which positive differential kernel prevents a naive de Rham-Witt quotient on the actual singular B1 tower?','singular B1 de Rham Witt positive forms F V R differential')]
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
ledger={'schema':'Theory420AnalyticProspectiveQuestions-v1','frozen_utc':now(),'baseline':'191b700b93f7664efd79846b702bb1d4b70f29a7','opening':str(O.parent/'root/opening/analytic-portfolio-v1.json'),'questions':[{'id':i,'question':q,'query':s,'candidate_status':'not yet selected','falsifier':'Exact receiver-local counterexample or absent named producer; no universal no-go from search.'}for i,q,s in questions],'automatic_promotions':0,'source_read_before_freeze':False}
(O/'prospective-questions-v1.json').write_text(json.dumps(ledger,indent=2)+'\n')
receipts=[]
for i,q,s in questions:
 cmd=['python','-B','apoly/policy_bound_search_417.py','run','--directory',str(R.parent/'poly_complex-theory420-blind-policy-view-v1'),'--','query',s,'--reviewed-only','--limit','4']
 t=time.monotonic();p=subprocess.run(cmd,cwd=R,text=True,capture_output=True,timeout=240)
 (O/f'query-{i}-v1.json').write_text(p.stdout);(O/f'query-{i}-stderr-v1.txt').write_text(p.stderr)
 receipts.append({'id':i,'command':cmd,'returncode':p.returncode,'elapsed_seconds':time.monotonic()-t,'finished_utc':now()});print(i,p.returncode,flush=True)
(O/'discovery-query-manifest-v1.json').write_text(json.dumps(receipts,indent=2)+'\n')

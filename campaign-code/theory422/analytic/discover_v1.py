from pathlib import Path
import json,subprocess,datetime,concurrent.futures,hashlib
D=Path(__file__).parent
qs=[
('stopping','Can the actual Gamma-GEM fractional tail bound support a finite-prefix interval decision with a summable global error and explicit recorder cost?','Gamma GEM fractional moment stopping interval recorder', 'Changed finite prefix with separated ACCEPT and REJECT, overlap refusal, adaptive budget sum and exact recorder complexity.'),
('entropy','Can noncommuting bounded normal densities with finite ancilla have entropy absolute continuity under the actual unbounded Gamma-Haar generator?','normal UHF entropy generator conditional expectation offdiagonal', 'Offdiagonal finite-head and tail test with explicit operator-order lower bound; preserve state and source factor one half.'),
('fractional','Can a different endpoint transform replace bounded quadrature failures and include imaginary-axis fractional selected Laplace values?','Gamma selection fractional Laplace Beta mixture quadrature', 'Original k1 r2 law at prior refused input and nonzero pure imaginary shift, with rigorous positive-mixture mass bounds.'),
('af','Does permitting a noninvariant state suffice on the actual finite-center simple AF phase algebra?','amenable AF action simple center state obstruction', 'Inspect source hypotheses on center, traces and nonunital choices; test exact finite orbit stationary-state obstruction.'),
('witt','Which positive Witt differential relations survive where ordinary de Rham monomial kernels fail to lift?','de Rham Witt F V d Verschiebung positive torsion', 'Positive Witt coefficient relation and explicit mod9/mod27 Frobenius-differential check; no ordinary-to-Witt cast.'),
('physical','Do the inherited fractional cubic-leading modes solve the remaining q2 q1 q0 Euler equations?','fractional radial Euler stream quadratic forcing coupled modes', 'Symbolically derive q2 q1 q0 on original density and force with full B modes; distinguish all-mode theorem from bounded subbranch.'),
('period','Can newly produced NS odd forms give actual marked cycle-to-form operators or only character rank increases?','marked NS Prym period Hodge star actual cycle', 'Demand original loop and integral marking matrix; compute annihilator dimensions without assigning arbitrary period matrices.'),
('surprise','Can a coherent Markov/Jones tower supply a compatible trace on the retained AF action and cable receiver?','Jones Markov coherent tower conditional expectation trace AF', 'Test coherent density recurrence and changed-state failure; distinguish finite stage traciality from infinite state action compatibility.')]
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
p={'schema':'Theory422AnalyticProspectiveQuestions-v1','frozen_utc':now(),'baseline':'16e320d3beaa4196c8bc307190e3b9a1938b4c57','questions':[{'id':i,'question':q,'query':s,'probe':p,'candidate_status':'unselected','budget':{'atlas_display':4,'corpus_display':3,'checker_families':1},'constructor_selected':False}for i,q,s,p in qs],'automatic_promotions':0,'root_adjudicated':False}
(D/'prospective-questions-v1.json').write_text(json.dumps(p,indent=2)+'\n')
def query(item):
 i,q,s,p=item;rows=[]
 for kind,cmd in [('atlas',['python','-B','apoly/current_atlas_search_417.py','--config','theory421-search-current-v1.json','query',s,'--reviewed-only','--limit','4']),('corpus',['python','-B','apoly/corpus_card_search.py',s,'--limit','3'])]:
  st=now();r=subprocess.run(cmd,text=True,capture_output=True,timeout=240);out=D/f'query-{i}-{kind}-v1.json';out.write_text(r.stdout);(D/f'query-{i}-{kind}-stderr-v1.txt').write_text(r.stderr);rows.append({'id':i,'kind':kind,'command':cmd,'started_utc':st,'finished_utc':now(),'returncode':r.returncode,'output':str(out),'sha256':hashlib.sha256(out.read_bytes()).hexdigest()})
 return rows
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex: rows=[r for rr in ex.map(query,qs)for r in rr]
(D/'discovery-query-manifest-v1.json').write_text(json.dumps(rows,indent=2)+'\n');print([(r['id'],r['kind'],r['returncode'])for r in rows])

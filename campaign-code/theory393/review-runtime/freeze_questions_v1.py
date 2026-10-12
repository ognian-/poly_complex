import json,hashlib,subprocess,datetime
from pathlib import Path
R=Path(__file__).resolve().parents[3]; D=Path(__file__).resolve().parent

def pin(p):
 p=R/p; b=p.read_bytes(); return dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def freeze(name,d):
 p=D/name; b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode()
 if p.exists(): assert p.read_bytes()==b
 else:p.write_bytes(b)
qs=[
 ('hodge-rational-cycle','Which construction produces a rational algebraic cycle from a rational Hodge class on a smooth projective complex variety?','original-Hodge',['hodge','cycle'],['actual rational cycle or named missing algebraic-cycle producer','rational coefficients','smooth projective receiver'], 'whole-lineage'),
 ('hodge-h1-four-maps','Can four rational maps between first cohomology groups be realized on the same complex multiplication surface?','original-H1',['h1','maps'],['same surface','four actual rational H1 maps','named missing producer accepted as partial'], 'whole-lineage'),
 ('physical-path-law','Does a finite symbolic itinerary determine the original physical path density when dependence between coordinates is retained?','original-physical-law',['physical','path'],['actual original physical path law','dependence and domain guards','conditional surrogate is partial only'], 'whole-lineage'),
 ('conditional-path-spectrum','For a finite conditional return prefix with four colours, can I compute the exact path Laplacian spectrum and its zero modes?','conditional-path-laplacian',['conditional','laplacian'],['finite conditional return prefix','four colours','exact matrix or characteristic polynomial','explicit conditional receiver'], 'temporal'),
 ('conditional-volume-chain','Does a positive determinant volume guarantee that the section defining it commutes with the chain differential?','conditional-DPP-chain',['chain','determinant'],['conditional Gram volume','actual chain compatibility residual','positive volume does not itself discharge chain condition'], 'temporal'),
 ('gamma-product-stein','What exact differential identity characterizes the product of two independent Gamma variables with positive shape and scale?','Gamma-product',['gamma','product'],['independent positive Gamma factors','product not sum','Euler and size bias routes remain one family'], 'temporal'),
 ('poisson-gamma-palm','Can the Palm identity for a Poisson sum of Gamma jumps be converted into a differential Stein identity while retaining the zero atom?','compound-Poisson-Gamma2',['poisson','palm'],['compound Poisson Gamma2 jumps','zero atom retained','Palm and differential routes remain one family'], 'temporal'),
 ('periodic-cup-product','How can the cup product of two independent periodic direction classes be checked while retaining the coefficient ring?','periodic-cup',['periodic','cup'],['two independent periodic directions','coefficient ring and grading retained','actual cup or explicit obstruction'], 'whole-lineage'),
 ('k3-chow-zero-cycle','When does a quotient argument produce an actual Chow zero cycle on a K3 surface, with the integral divisibility conditions retained?','K3-Chow',['k3','chow'],['actual Chow cycle receiver','integral divisibility','cohomological shadow alone insufficient'], 'whole-lineage')]
rows=[dict(id=i,question=q,receiver_family=f,relevance_terms=t,relevance_criteria=c,holdout=h,checker_budget=2)for i,q,f,t,c,h in qs]
freeze('questions-frozen-v1.json',dict(schema='Theory393IndependentFrontierQuestions-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),frozen_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),questions=rows,rankings_seen=False,ranking_policy_chosen=False,labels_frozen_before_ranking=True,independence_scope='Fresh phrasing and receiver relevance criteria before running or inspecting rankings; reviewer knows campaign scope and accepted Hodge trigger, hence not globally blind.',baseline=[pin(p) for p in ['search-current.json','search-manual.md','apoly/reviewed_frontier_qualified.py','campaign-code/theory393/root/question-addenda-v1.json','campaign-code/theory393/root/proposed-service-registry-v1.json']],usefulness_rule='A result is receiver-relevant only when its current statement addresses the question mechanism, its receiver and guards permit the requested use, and an exact checked action or explicitly named partial/missing producer is retained. Generic guards alone do not count.',automatic_promotions=0))
for p in ['search-current.json','search-manual.md']:
 b=(R/p).read_bytes(); out=D/('search-current-frozen-v1.json' if p.endswith('json') else 'search-manual-frozen-v1.md'); out.write_bytes(b)
print('FROZEN',pin(D.relative_to(R)/'questions-frozen-v1.json'))

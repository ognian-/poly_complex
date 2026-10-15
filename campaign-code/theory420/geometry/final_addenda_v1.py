from pathlib import Path
import json,hashlib,copy,datetime
D=Path(__file__).parent
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
root=Path('campaign-code/theory420/root'); f=read(D/'family-results-v1.json'); M=f['test_families']
rows=[]
def add(id,fs,ps,result,residual,guard):
 rows.append(dict(id=id,consumer_test_ordinals=[int(o)for o,ks in M.items()if set(fs)&set(ks)],actual_current_donors=[pin(p)for p in ps],receiver_local_result=result,remaining=residual,guard=guard,source_execution_credit=0,independent_execution_credit=0,full_original_predicate_closed=False,root_adoption_required=True,automatic_promotions=0))
add('corrected-octic-four-phase',['octic'],[root/'proposed-records-v2.json',root/'octic-gram-marking-output-v1.json',root/'octic-phase-reduction-output-v2.json',root/'octic-gram-marking-derivation-v2.md'],
 'The actual equation-cycle Gram is 12288I against the marked plane Gram96I. The geometric rho_q action and dyadic coefficients reduce M to four matrices 8[[epsilon,-eta],[eta,epsilon]], epsilon,eta in {+1,-1}. With columns C0,C1, the corrected inverse is v0=(epsilon C0-eta C1)/16, v1=(eta C0+epsilon C1)/16.',
 'Determine the two actual oriented intersections (C0,A)=256epsilon and (C0,B)=256eta. Preserve the original24 integral/Pham comparison, full moving-family scalar transitions, bad fibers, general precision and Chow composition.',
 'No chosen signs or oriented marking follows from the unsigned Gram. The original fixed K3, mixed P15, compact NS and octic receivers remain distinct.')
add('matched-NS-and-Cartier-kernels',['conic','chow','mixed','conductor'],[root/'ns-radical-tower-output-v1.json',root/'ns-radical-marking-output-v1.json',root/'ns-torsion-divisors-output-v1.json',root/'ns-torsion-divisors-derivation-v1.md',D/'NS-changed-descent-output-v1.json'],
 'The exact retained144 branch labels identify E -> E(t0) -> E(t0,t1)=E(y) -> E(y,r) -> E(y,r,h), of genera1,5,13,25,49. The genus13 Cartier divisor D_a satisfies div(a)=2D_a and pullback D_a=div(r); the genus25 divisor D_h satisfies div(r/y)=2D_h and pullback D_h=div(h). Thus the actual eta classes are explicit in Pic0, while their pullbacks to the covers are trivial. The geometry next-step involution r->-r keeps y and sends both c=s^2 r/y and g^2=(a-1)^2(r/y)^3 to their negatives, so these actual functions fail descent from25 to13. Their norms do not identify them with descended functions.',
 'Construct projective Prym/Jacobian torsion ideals, complete addition-kernel equations and periods, coherent family lifts of fixed marked functions, and the original4/18/84/134/24 cochain/cup/de Rham and Chow comparisons.',
 'A Cartier representative is an algebraic Pic0 class, not a projective torsion ideal or a new nontrivial pulled-back local system on49. Field equations and compact Haar/Prym decompositions do not identify the original K3/Work2 marking.')
add('completed-original-174-312-inputs',['conic','chow'],[Path('campaign-code/theory417/root/marking')/n for n in ['principal174-compilation-v1.json','product312-compilation-v1.json','current-product312-guard-qualification-v1.json']],
 'The original fixed a2 catalog already has all174 principal certificates (114 earlier plus60 exact cofactor DAGs) and all312 fixed product recipes from156 functions on two factors. Actual F1,F2 ideals and the selected-place recipes are completed inputs; the new NS fields do not reopen their fixed-receiver existence.',
 'Lift the selected-place cofactor functions coherently over the moving family, track all144 scalar transitions and original component marking, then prove the broader requested Chow descent/composition. Do not replace these residuals with a stale claim that fixed174/312 recipes are missing.',
 'Fixed selected algebraic places and their branch normalization are retained. A new field norm is not a family lift or rational-equivalence identity.')
add('independent-symbolic-cubic-proof',['cubic'],[D/'cubic-symbolic-output-v1.json',D/'verify_cubic_symbolic_v1.py',D/'cubic-closure-output-v1.json'],
 'Direct substitution of the retained18-dimensional slice into all56 original polynomial equations confirms the46 exact annihilator identities independently of the polarization closure implementation. J restricted to the slice has rank10; the ten retained equations have a smooth algebraic8-dimensional germ with the original8-dimensional tangent space.',
 'Review the written Hilbert-Burch/mapping-cone flatness and local Hilbert regularity argument on the actual receiver. These algebraic scroll motions preserve3h^2 and do not provide outside-span H4 cycles or general Hodge conjecture.',
 'The full81-parameter nonlinear system does not satisfy the slice annihilators; the saved outside-slice hostile prevents global extrapolation.')
save('post-donor-consumer-passes-v1.json',dict(schema='Theory420GeometryPostDonorConsumers-v1',rows=rows,precedence='These append-only rows supersede only their explicitly named stale missing subclauses in geometry v1. All original completion predicates and guards remain.',automatic_promotions=0))
v2=copy.deepcopy(read(D/'proposed-records-v1.json'));v2['schema']='Theory420GeometryProposedRecords-v2';v2['previous_version']=pin(D/'proposed-records-v1.json')
for r in v2['records']:
 applicable=[(i,x)for i,x in enumerate(rows)if r['ordinal']in x['consumer_test_ordinals']]
 r['current_addenda']=[dict(manifest=pin(D/'post-donor-consumer-passes-v1.json'),json_pointer='/rows/'+str(i),full_record_preserved=True)for i,_ in applicable]
 for i,x in applicable:
  r['statement']+=' Current donor refinement: '+x['receiver_local_result']
  r['guards'].append(x['guard']);r['evidence']+=x['actual_current_donors']
 r['evidence']=list({p['path']:p for p in r['evidence']}.values())
 if 'octic' in r['family_ids']:
  r['statement']=r['statement'].replace(f['families']['octic']['result'],'Completed419 octic cycle construction remains an input; the current marking refinement follows below.')
  r['remaining_operand']=r['remaining_operand'].replace(f['families']['octic']['remaining'],rows[0]['remaining'])
 r['construction']=r['statement'];r['next_exact_test']=r['remaining_operand']
save('proposed-records-v2.json',v2)
save('source-read-addendum-v1.json',dict(schema='Theory420GeometryExternalSourcePin-v1',source_id='math/0105031v2',primary_url='https://arxiv.org/html/math/0105031',local_existing_pdf=pin('campaign-code/theory419/geometry/sources/kedlaya-math0105031.pdf'),read_mechanism='Official arXiv HTML read before adaptive implementation in the existing turn; existing local PDF pin is provenance, not a new download or a claim of PDF rereading.',exact_anchor='Section3, Frobenius lift and pole reduction, Lemma2 denominator bound; HTML lines65-105 in the source-read tool result',receiver='Actual original A5/J7 integral Cech F,V at prime3',implementation=pin(D/'hyperelliptic_cech_service_v1.py'),probe=pin(D/'hyperelliptic-adaptive-output-v1.json'),new_source_body_credit=0,source_read_before_implementation=True,automatic_promotions=0))
save('query-repair-addendum-v1.json',dict(schema='Theory420GeometryQueryRepair-v1',original_manifest=pin(D/'discovery-query-manifest-v1.json'),rows=[dict(query=i,original=pin(D/f'query-{i:02d}-v1.json'),repaired=pin(D/f'query-{i:02d}-repaired-v1.json'),stderr=pin(D/f'query-{i:02d}-repaired-stderr-v1.txt'),repair='Canonical absolute address of already frozen sibling view; no new view preparation.',prospective_choice_credit=0)for i in [8,9]],automatic_promotions=0))
print('Current26 records and four late-donor passes appended')

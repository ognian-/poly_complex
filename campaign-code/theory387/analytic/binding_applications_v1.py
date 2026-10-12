from pathlib import Path
import json,gzip,hashlib,sys,collections,functools
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(P));from receiver_arguments_v1 import F,PARENTS
questions=json.load(open(P/'literal-binding-questions-v1.json'))['rows'];search=json.load(open(P/'literal-binding-search-results-v1.json'));oldqual=json.load(open(ROOT/'campaign-code/theory386/analytic/binding-source-qualifications-v1.json'))['qualifications'];oldq={(r['commitment_id'],r['facet_id']):r for r in oldqual}

@functools.lru_cache(maxsize=None)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def guards(row):
 raw=row['original_operative_row']['guards'];parsed={}
 if isinstance(raw,str):
  try:parsed=json.JSONDecoder().raw_decode(raw)[0]
  except Exception:pass
 else:parsed=raw
 out=[]
 def walk(v,path=''):
  if isinstance(v,dict):
   for k,z in v.items():
    if k in ['local_receiver_guards','reviewed_current_guards','current_remaining_operand','inherited_typed_remaining_operand','exact_primary_remaining_operand','source_guards','endpoint_constant_map_guards','active','new_receiver_residual']:
     if isinstance(z,str):out.append((path+'/'+k,z))
     elif isinstance(z,list):out.extend((path+'/'+k+'/'+str(i),a)for i,a in enumerate(z)if isinstance(a,str))
    walk(z,path+'/'+k)
  elif isinstance(v,list):
   for i,z in enumerate(v):walk(z,path+'/'+str(i))
 walk(parsed)
 c=row['original_context']
 for k in ['current_remaining_operand','explicit_prospective_request']: 
  if isinstance(c.get(k),str):out.append(('/original_context/'+k,c[k]))
  elif isinstance(c.get(k),list):out.extend(('/original_context/'+k+'/'+str(i),v)for i,v in enumerate(c[k])if isinstance(v,str))
 seen=set();return [(p,t)for p,t in out if not(t in seen or seen.add(t))]

# Every probe below is a mathematical test of the candidate against a literal
# receiver requirement. A missing port means only this proposed transfer fails.
DIAGNOSTICS=[
 (('force','viscos','divergence','momentum','seam'), 'history', 'For this requirement compute div(mu v), A_target J-JA_CIR and all boundary work. The changed rank1 source is not the deterministic recorder; actual prescribed force is still a free input. A chosen-force identity cannot satisfy this literal constraint.', 'prescribed-force/core port not supplied by the new Gamma or heat theorem'),
 (('clifford','dirac','lipschitz','pauli'), 'dirac','Test the literal source on sum gamma_j tensor sigma_j: norm3 must be retained. The new complete metric comparison has factor1+3(1-C^-1/2); sigma(T*T)-sigma(T)*sigma(T)=N/(N+1)^2 on the retained mode.', 'complete bounded comparison supplied; exact contractivity, state and heat selector remain separate'),
 (('gamma','normaliz','sampl','random','source law'), 'gamma-square','The changed law has shapes(1/m,1), with independent source coordinates. Its density constant is enclosed by the same current386-v2 DAG; endpoint/ambiguity/exhaustion coupling is independent of that constant. Native interval/source output sorts are absent in the427-rule audit.', 'positive-real numerical and declared-product-source result only; literal law/field/native map must be checked'),
 (('entropy','production','finite tracial','normal state'), 'entropy-critical','Test rho=Z^-1 f R, f=1/[r log(1/r)^p],2<p<=3, on the same faithful noncommuting reference. Entropy tails are integrable but initial original jump production diverges. The question about integrated UI is not decided by that time-zero divergence.', 'finite-entropy endpoint example and initial-energy obstruction; original integrated-production requirement retained'),
 (('period','homolog','chain','cochain','marked','integral','prism'), 'crossline','Compose the literal root012 cube and retain its compact period column. The new Gamma chart already fails the full13 generator symbol. Its one local period column supplies neither the full85/95 integral map nor a differential/multiplication-compatible chain section.', 'local geometric producer available; exact original chain/coefficient/period completion remains pending'),
 (('metric','tensor','jacobian','fisher','volume','isometr'), 'crossline','Use Yi=S Pi with Jdet=S² and the actual cube theta=phase/12+exp(-Y)/3. Density27 is with respect to dtheta; physical density has factor[(2pi)^3 sqrt(detH)]^-1. Source13 carré0 differs from9/(4pi²4099).', 'the specified direct metric/heat proposal fails; another marked tensor map is not ruled out'),
 (('thorin','fox','mellin','tail','laplace'), 'thorin','The positive alpha5/2 convolution retains the singular endpoint error. The changed finiteFox-H product matches one asymptotic after scale fitting but misses the other by a certified nonzero coefficient; a finite fit does not identify the requested original transform.', 'new positive evaluator and bounded finite-list rejection; full transform and original law ports remain'),
 (('galois','witt','frobenius','solid','prismatic','coefficient'), 'witt','Delete the last STANDARD Witt coordinate and retain phi(q)^r on the divided target. Pro specialization has nonzeroH1=Bhat and coneH^-1=W(k)^2,H0=Bhat. It cannot be identified with an unspecified completed tensor by interchangingRlim.', 'consecutive pro-system result; exact requested coefficient/base-change/analytic map remains'),
 (('gap','robin','boundary','contact','heat coefficient','systole'), 'contact','Check the unit: closedL1=0 while positiveRobin condition on1 equals beta. In the changed contact scaling t/sys² tends0 and the whole toral/central bound is uniform; this does not supply the literal boundary/domain transformation.', 'actual source-domain mismatch for the unit-preserving proposal; branchwise gap assumptions retained'),
 (('trace','multiplicit','mass loss','critical'), 'contact-critical','Use u=3+delta,h=delta^-1/2 and the complete zeta majorant including zero and Hermite multiplicities. The number of toral eigenvalues<=1 diverges, so every fixed finite spectral set loses normalized mass.', 'spectral-index control supplied; literal geometric state/tightness remains a separate operand'),
 (('jet','ruled','dual','filtration'), 'history','The actual chart overlap adds z³, so full third-jet transport contains6v_z³ and dual transport is inverse transpose. For diffusion use the full Ito Hessian; a top-symbol match omits required lower jets.', 'new literal overlap and pulled diffusion available; original371 law/field/filtered morphism not inferred'),
 (('ancilla','kms','bkm','pinching','psd','fixed algebra','reference'), 'triangle-positive','Use the centered Fourier triangle0,4,8 with same reference and positive weights1,2,1. Actual kernel/complement ranks27/54 and KMS-zero block projectors persist; connected offdiagonal source graphs fail onE00.', 'new coupled witness and source-graph obstruction; all ancillary/global-optimum requirements retained'),
 (('stein','hessian','fusion','objective','chart quotient','identif'), 'msde','At the changed supports1,3,5 the actual damped KSD Hessian uses s/(1+cs), while squared-Laplace uses log(1+cs). The scalar-multiple separator is nonzero; merge only identical full parameter vectors.', 'literal objective distinction supplied; determining-class and original-law approximation remain'),
 (('clock','semigroup','resolvent','domain','core','sector'), 'doeblin','Apply T32>=eta E_C[G] to the actual original crossed algebra. For a proposed mapJ into THIS receiver, the transfer requires A_target J-JA_original=0 on its displayed core plus state and domain bounds; names do not establish that equation.', 'numerical original-algebra bound supplied; the literal target core/map is separately required'),
]
rows=[];qual=[];counts=collections.Counter()
for r,s in zip(questions,search):
 assert (r['binding_index'],r['commitment_id'],r['facet_id'])==(s['binding_index'],s['commitment_id'],s['facet_id'])
 idx=r['binding_index'];family=r['current_family'];ev,arg,nexttest=F[family];target,eq=PARENTS[r['commitment_id']];atoms=guards(r);screen=[]
 for pointer,g in atoms:
  lower=g.lower();matched=[]
  for keys,e,calculation,outcome in DIAGNOSTICS:
   if any(k in lower for k in keys):matched.append(dict(changed_evidence=e,actual_receiver_test=calculation,limited_outcome=outcome))
  if not matched:matched=[dict(changed_evidence=ev,actual_receiver_test=arg,limited_outcome='the literal additional guard is retained; this family supplies no automatic proof of it')]
  screen.append(dict(original_guard_pointer=pointer,original_guard=g,prospective_candidate_tests=matched,guard_itself_discharged=False))
 namedmap='J['+r['commitment_id']+' <- '+r['facet_id']+']'
 row=dict(schema='Theory387AnalyticLiteralReceiverApplication-v1',binding_index=idx,commitment_id=r['commitment_id'],facet_id=r['facet_id'],original_question=r['original_question'],parent_question=r['parent_question'],original_context_and_guards_ref=dict(manifest=pin(P/'literal-binding-questions-v1.json'),json_pointer='/rows/'+str(idx)),current_receiver_ref=r['current_receiver_ref'],exact_target=target,required_equation=eq,marked_map_name=namedmap,changed_family=family,changed_receiver_derivation=arg,guard_by_guard_application=screen,prospective_probe=dict(search_ref={'manifest':pin(P/'literal-binding-search-results-v1.json'),'json_pointer':'/'+str(idx)},actual_query_sha256=s['query_sha256'],actual_candidates=s['matches'],retrieval_is_not_map=True),attempt_result='bounded receiver-local candidate application; exact unchecked guards retained',literal_next_test=namedmap+': '+nexttest,retained_current_residual=r['current_residual'],review_qualifications_retained=r['review_qualifications'],additive_qualification_history_retained=True,source_result_receipts=[pin(P/(e+'-output-v1.json'))for e in ev.split(',')if(P/(e+'-output-v1.json')).exists()],original_parent_status='pending',whole_binding_closed=False,automatic_promotions=0)
 rows.append(row);counts[family]+=1
 pair=(r['commitment_id'],r['facet_id'])
 if pair in oldq:
  old=oldq[pair];n=old['retained_source_action_ordinal'];e='doeblin'if n==6 else'entropy-critical';formula='A_target J-J A_original on the literal core; T32>=eta E_C[G] before transfer'if n==6 else'endpoint entropy convergence AND integral_0^T I_Psi(rho_s) ds; the critical-log initial defect alone is insufficient'
  qual.append(dict(commitment_id=pair[0],facet_id=pair[1],retained_source_action_ordinal=n,original_qualification=old,exact_receiver_application_ref={'json_pointer':'/rows/'+str(idx),'artifact':'literal-binding-applications-v1.json.gz'},original_question=r['original_question'],exact_parent_equation=eq,changed_additive_application=formula,original_receiver_specific_probe=screen,changed_source_receipt=pin(P/(e+'-output-v1.json')),native_receiver_map_supplied=False,mandatory_qualification=old['mandatory_qualification'],exact_current_remaining_source_operand=old['exact_current_remaining_source_operand'],unresolved_scope_retained='all literal/family residuals, actual map and original source hypotheses',whole_binding_closed=False,automatic_promotions=0))
assert len(rows)==950 and len(qual)==165 and collections.Counter(z['retained_source_action_ordinal']for z in qual)=={6:97,39:68}
with gzip.open(P/'literal-binding-applications-v1.json.gz','wt')as f:json.dump(dict(schema='Theory387AnalyticAll950ReceiverApplications-v1',rows=rows,proof_family_counts=dict(counts),correlated_receiver_argument_families=44,independent_experiments_claimed=0,independent_training_examples_claimed=0,query_count_is_not_mathematical_credit=True,automatic_promotions=0),f)
(P/'binding-source-qualifications-v1.json').write_text(json.dumps(dict(qualifications=qual,counts={'source6':97,'source39':68,'total':165},automatic_promotions=0),indent=2))
(P/'parent-applications-v1.json').write_text(json.dumps([dict(commitment_id=p,target=t,equation=e,binding_indices=[r['binding_index']for r in rows if r['commitment_id']==p],families=sorted(set(r['changed_family']for r in rows if r['commitment_id']==p)),status='pending; full original completion retained',automatic_promotions=0)for p,(t,e)in PARENTS.items()],indent=2))
print('950 literal applications,44 correlated proof families,165 additive qualifications,17 parents')

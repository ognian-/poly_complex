from pathlib import Path
import json,hashlib
D=Path(__file__).parent;P=D.parent/'integral-history'
def pin(p):
 b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
src=json.loads((P/'exact-source-reads-v1.json').read_text());audit=[]
for row in src['rows']:
 p=Path(row['source_path']);raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256'] and len(raw)==row['bytes']
 lines=raw.decode().splitlines(keepends=True)
 for w in row['windows']:
  actual=''.join(lines[w['first_line']-1:w['last_line']])
  assert actual.strip()==w['text'].strip()
 audit.append({'source_id':row['source_id'],'source':pin(p),'windows_verified':len(row['windows'])})
(D/'source-audit-v1.json').write_text(json.dumps({'schema':'Theory414IntegralIndependentSourceAudit-v1','status':'PASS','rows':audit,'producer_estimated_source_units':58,'conservative_admissible_source_adaptation_units':44,'substantive_units':110,'excluded_units':{'q8':4,'octic':10},'reason':'Those exact source windows do not supply outputs of the implemented localized action lift or saturated A7 chart. Their mathematics is independently valid; the source attribution is narrowed. Remaining units are estimates of guarded receiver adaptation, not elapsed time or direct theorem transfer.','automatic_promotions':0},indent=2)+'\n')
families={r['id']:r for r in json.loads((P/'mathematical-families-v1.json').read_text())['families']}
depth={
 'work2':'Independent exact reconstruction of original receiver, both endpoint KKT signs, all 81 sectors, all 80 concave gaps and four-corner rectangle certificates.',
 'compact':'Independent exact 324-edge integration/seam matrix, unimodular compact basis/PD cycles and metric transport; point-set map and induced cup comparison reviewed mathematically.',
 'caps':'Named predecessor boundary and point-set formulas checked; independent projection/degeneracy proof on the chosen cubical diagonal, all sign-character pullbacks.',
 'q8':'Independent reconstruction from predecessor matrices of 64 strict pairs, quotient actions and B cocycle; total-degree signs reviewed in full two-row derivation.',
 'signed':'Independent integral primitive-image Smith criterion and rational ranks on both stored matrix strands; producer construction and original signed PBW dependency reviewed.',
 'physical':'Independent symbolic reconstruction of the full stationary force curl; general indicial equation reviewed and narrower impossibility guard retained.',
 'building':'Independent written strong-versus-weak convergence argument, literal stabilizer counterexample and essential representation guards.',
 'multiply':'Ten independent source-table inputs including beyond public bound; actual recorder-cost/inverse checks and public malformed/budget tests; literal source rules read.',
 'bar':'Historical all-finite-arity proof and current changed-input code reviewed; historical result is an input rather than new theorem credit.',
 'sampler':'Exact independent reconstruction of all nonzero interval endpoints after forced rejection for all three laws; marginal/mismatch identities and random-source guard.',
 'gem':'Independent tail independence, clipping/subadditivity derivation and predecessor fractional-moment bound; continuous source rather than finite exact sampler.',
 'octic':'Independent eight-chart monomial identities, overlap transitions and saturation; scheme intersection length and toric proper-resolution argument reviewed.'}
records=[]
reviewpins=[pin(D/'review-derivations-v1.md'),pin(D/'independent-checks-v1.json'),pin(D/'exact-matrix-review-v1.json'),pin(D/'source-audit-v1.json')]
for r in json.loads((P/'proposed-records-v1.json').read_text())['records']:
 peer=[x for x in r['family_ids']if x.startswith('peer-')];own=[x for x in r['family_ids']if not x.startswith('peer-')]
 qual=[]
 if peer:qual.append('Peer family claims require their designated independent primary reviews before admission; this packet checks the consumer guard and preserves their residuals only.')
 if 'compact'in own:qual.append('The cup comparison is on induced compact exterior cohomology; no strict multiplicative geometric cochain map or open fundamental 4-cell is supplied.')
 if 'multiply'in own:qual.append('Public operand acceptance is not a guarantee of completion within the 20-million-step cap; bounded partial responses are legitimate. The finite-table proof has a separate unbounded finite-input scope.')
 if 'q8'in own or 'octic'in own:qual.append('Mathematics accepted; source-effort attribution reduced as specified in source-audit-v1.json.')
 accepted=' '.join(families[x]['statement']for x in own)
 if 'signed'in own:accepted+=' For each of internal degrees 14 and 15, integral H4, H5 and H6 all vanish; no later strand claim follows.'
 records.append({'ordinal':r['ordinal'],'record_id':r['id'],'decision':'QUALIFY'if peer or qual else'ACCEPT','accepted_statement':accepted or 'No independent peer theorem is admitted by this integral reviewer; the consumer preserves the explicit distinctions and residuals.','qualified_statement':r['statement'],'current_residual':r['remaining_operand'],'next_exact_test':r['next_exact_test'],'guards':r['guards'],'qualifications':qual,'evidence':r['evidence']+reviewpins,'independent_review_depth':{**{x:depth[x]for x in own},**{x:'Guarded consumer review only; await designated primary mathematical reviewer.'for x in peer}},'full_parent_closed':False,'native_ports':0,'automatic_promotions':0})
(D/'per-record-adjudication-v1.json').write_text(json.dumps({'schema':'Theory414IntegralIndependentPerRecordReview-v1','status':'PASS-WITH-QUALIFICATIONS','records':records,'record_count':len(records),'rejections':0,'automatic_promotions':0},indent=2)+'\n')
services=[]
for s in json.loads((P/'candidate-service-proposals-v1.json').read_text())['services']:
 services.append({'service_id':s['service_id'],'decision':'ACCEPT-SEMANTICS-SUBJECT-TO-ROOT-RUNTIME','entrypoint':s['entrypoint'],'independent_evidence':pin(D/'independent-checks-v1.json'),'qualifications':['Separately callable bounded checker; no native composition or physical clock.','Root dispatcher/dependency envelope tests are separate from these direct semantic checks.']+(['Maximum accepted operands may exceed maximum execution budget.']if 'multiplication'in s['service_id']else['Finite checked prefixes do not certify an independent random source.']),'automatic_promotions':0})
(D/'service-review-v1.json').write_text(json.dumps({'schema':'Theory414IntegralIndependentServiceReview-v1','status':'PASS','services':services,'automatic_promotions':0},indent=2)+'\n')
files=[p for p in sorted(D.iterdir())if p.is_file()and p.name not in ['seal-v1.json','advisory-packet-v1.json']]
seal={'schema':'Theory414IntegralIndependentReviewSeal-v1','status':'SEALED-ADVISORY','artifacts':[pin(p)for p in files],'automatic_promotions':0}
(D/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n')
packet={'schema':'Theory414IntegralIndependentReviewPacket-v1','status':'PASS-WITH-QUALIFICATIONS','reviewer_role':'fresh independent skeptical mathematical reviewer','producer_packet':pin(P/'advisory-packet-v1.json'),'producer_seal':pin(P/'seal-v1.json'),'per_record':pin(D/'per-record-adjudication-v1.json'),'proof_review':pin(D/'review-derivations-v1.md'),'service_review':pin(D/'service-review-v1.json'),'source_audit':pin(D/'source-audit-v1.json'),'seal':pin(D/'seal-v1.json'),'record_count':33,'mathematical_rejections':0,'conditional_peer_families':['peer-cable','peer-as3','peer-witt','peer-geometric'],'conservative_source_effort':{'units':44,'total':110,'ratio':'2/5'},'automatic_promotions':0,'root_adoption_required':True}
(D/'advisory-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
print('SEALED',len(files),'artifacts;',len(records),'records;',len(services),'services')

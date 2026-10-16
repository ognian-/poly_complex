from common_v1 import *
I,IN,S,B,T,ctx,V,ctxby,op=opening();old=read(IN['source_followups']);by={r['id']:(i,r)for i,r in enumerate(old['additional_source_followups'])};cur=read(D+'geometry/source-read-pins-v1.json')['rows'];proof=[]
for alias,canonical in [('2609.12854','conductor-extension-2609.12854-version-unresolved'),('2609.32065','zarhin-2609.32065-Smith-difference')]:
 i,r=by[canonical];a=next(x for x in cur if x['source_id']==alias)
 oldpin=r['source_pins'][0]if 'source_pins'in r else resolve(r['read'])['pin'];p=pin(oldpin);q=pin({k:a[k]for k in ['path','bytes','sha256']});assert p==q
 proof.append(dict(alias=alias,canonical=canonical,exact_primary_body=q,historical_active_source=ref(IN['source_followups'],'/additional_source_followups/'+str(i)),current_read=ref(D+'geometry/source-read-pins-v1.json','/rows/'+str(cur.index(a))),identical_bytes_and_digest=True,version_qualification_retained='Unresolved source version in the canonical12854ID is not silently upgraded.'if alias=='2609.12854'else'Exact identical source body; distinct new receiver application.'))
save('exact-source-body-alias-audit-v1',dict(schema='Theory423ExactSourceBodyAliasAudit-v1',status='PASS',rows=proof,operative_source_preparation=pin(P+'source-identity-applications-v5.json'),new_corpus_paper_credit=0,new_followup_identity_count=5,automatic_promotions=0))
print('PASS two exact-body identity merges')

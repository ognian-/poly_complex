"""Explicit closed-frontier gate, appended to the proposed installed helper."""

def select_frontier_qualified_coverage(n,pointer,successor_view,read,pin):
    need(n==402,'This reviewed count bridge is specific to401 ->402')
    def checked(ref):
        need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact frontier role pin required')
        need(pin(ref['path'])==ref,'Changed frontier role: '+ref['path'])
        return read(ref['path'])
    need(pointer.get('active_campaign')==401 and pointer.get('active_campaign_status')=='actual-clean-closed','Actual closed401 frontier required')
    qref=pointer['coverage_count_qualification']
    aref=pointer['coverage_count_qualification_admission']
    need(aref['path']=='campaign-code/theory401/root/closure-count-qualification-v1.json','Wrong explicit closure-count admission role')
    admission=checked(aref)
    need(admission.get('schema')=='Theory401ClosureCountQualificationAdmission-v1','Unknown closure-count admission schema')
    need(admission.get('root_adjudicated')is True and admission.get('adjudicated_by')=='root' and type(admission.get('automatic_promotions'))is int and admission['automatic_promotions']==0,'Root closure-count admission absent')
    need(admission['qualification']==qref,'Frontier and admission count qualification differ')
    q=checked(qref)
    need(admission['historical_coverage']==q['coverage'] and admission['qualified_coverage']==q['qualified_coverage'],'Closure admission coverage pair differs')
    need(pointer['current_receiver_coverage']==q['qualified_coverage'],'Current coverage is not the explicitly qualified v2')
    clean=checked(admission['actual_clean_closure'])
    validation=checked(admission['validation'])
    checked(admission['independent_review'])
    need(admission['actual_clean_closure']==pointer['actual_clean_closure'],'Current actual clean receipt differs')
    need(admission['validation']==pointer['current_validation']==clean['validation'],'Actual clean validation differs')
    need(clean.get('campaign')==401 and clean.get('clean_tree')is True and clean.get('next_campaign_unopened')is True,'Wrong/unclosed predecessor receipt')
    need(clean['complete_successor']==pointer['commitment_scope'],'Actual clean successor differs')
    need(validation['full_coverage']==q['coverage'],'Historic validation coverage is not the qualified predecessor')
    if 'campaign_closure'in admission:
        checked(admission['campaign_closure'])
        need(admission['campaign_closure']==pointer['campaign_closure']==clean['closure'],'Campaign closure bridge differs')
    coverage,receipt=select_qualified_coverage(qref,pointer['current_receiver_coverage'],successor_view,read,pin)
    receipt.update(closure_count_admission=aref,actual_clean_closure=admission['actual_clean_closure'],validation=admission['validation'],independent_review=admission['independent_review'])
    return coverage,receipt

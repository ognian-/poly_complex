from pathlib import Path
p=Path(__file__).resolve().parent
s=(p/'successor_adapter_proposal_v1.py').read_text()
s=s.replace("ADDITIONAL_ROLE='publication-prep/optional_search_admission_v1.py'", "ADDITIONAL_ROLES={'publication-prep/optional_search_admission_v1.py','review-publication/derive_context_counts_v1.py'}")
s=s.replace('These four sources already contain gzip/current-search adaptations.', 'These current sources already contain required storage/search adaptations.')
s=s.replace('set(REPLACEMENTS.values())|{ADDITIONAL_ROLE}','set(REPLACEMENTS.values())|ADDITIONAL_ROLES')
s=s.replace("    need(prefix+ADDITIONAL_ROLE not in result,'Repeated helper role')\n    result[prefix+ADDITIONAL_ROLE]=translate_current_engine(reviewed_sources[ADDITIONAL_ROLE]).encode()\n    need(len(result)==len(inherited_generated)+1,'Engine role conservation differs')", """    for role in ADDITIONAL_ROLES:
        need(prefix+role not in result,'Repeated helper role')
        source=translate_current_engine(reviewed_sources[role])
        if role=='review-publication/derive_context_counts_v1.py':
            source=adapt_zero_closure_counts(source)
        result[prefix+role]=source.encode()
    need(len(result)==len(inherited_generated)+len(ADDITIONAL_ROLES),'Engine role conservation differs')""")
pos=s.index('\ndef context_counts(')
s=s[:pos]+'''
def adapt_zero_closure_counts(source):
    """Only generated402 helper: None means no newly admitted local closures.

    Nonempty lifecycle changes without admission still fail the exact partition.
    Empty/malformed mappings are not silently interpreted as absent admission.
    Source401 is kept byte-identical and separately pinned in the manifest.
    """
    old="    closed={(r['commitment_id'],r['facet_id'])for r in admission['completed_bindings']}"
    new="    closed=set() if admission is None else {(r['commitment_id'],r['facet_id'])for r in admission['completed_bindings']}"
    need(source.count(old)==1,'Exact zero-admission helper adaptation anchor absent')
    result=source.replace(old,new)
    ast.parse(result)
    return result
''' +s[pos:]
(p/'successor_adapter_proposal_v1.py').write_text(s)
s=(p/'build_install_proposals_v1.py').read_text()
s=s.replace("'publication-engineering/finish_campaign_v8.py']],", "'publication-engineering/finish_campaign_v8.py','review-publication/derive_context_counts_v1.py']],")
s=s.replace('Replace generated v11/v16/v8 by exact401-current source roles v12/v18/v9 and add optional helper;', 'Replace generated publisher11/runner16/finalizer8/finish7 by exact401-current publisher12/runner18/finalizer9/finish8. Add optional search and exact context count helpers; generated402 count helper alone allows absent admission as zero closures, checked by exact lifecycle partition;')
(p/'build_install_proposals_v1.py').write_text(s)
s=(p/'check_proposals_v1.py').read_text().replace('ADDITIONAL_ROLE,','ADDITIONAL_ROLES,').replace('|{ADDITIONAL_ROLE}','|ADDITIONAL_ROLES').replace('len(generated)==16','len(generated)==17').replace('proposed_engine_roles=16','proposed_engine_roles=17').replace('proposed-engine-role-plan-v1.json','proposed-engine-role-plan-v2.json').replace('assessment-controls-v1.json','assessment-controls-v2.json').replace('ProposedEngineRolePlan-v1','ProposedEngineRolePlan-v2').replace('AssessmentControls-v1','AssessmentControls-v2')
(p/'check_proposals_v2.py').write_text(s)

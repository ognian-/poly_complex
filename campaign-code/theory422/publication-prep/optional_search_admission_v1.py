"""Explicit root-only optional retrieval admission; no default/native changes.

This helper is a proposal until root installs it beside the publication runner.
All I/O is supplied by that runner, including its immutable in-memory plan.
"""
import copy,re
from pathlib import PurePosixPath

KEY='reviewed_frontier_ranking_helper'
MODES=['full-overlap','current-weighted','bm25']
QUALIFICATION=('The ranking_fields numeric weights apply only to current-weighted. '
               'BM25 concatenates the listed fields without field weights and uses '
               'ordinary document BM25. The evaluation has incomplete relevance labels '
               'and mixed results; this optional view does not replace the public default.')

def need(ok,message):
    if not ok:raise ValueError(message)

def exact(ref,pin,pattern=None):
    need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact optional retrieval pin required')
    need(type(ref['path'])is str and type(ref['bytes'])is int and ref['bytes']>=0,'Malformed optional retrieval pin')
    path=PurePosixPath(ref['path'])
    need(not path.is_absolute() and '..' not in path.parts,'Contained optional retrieval input required')
    if pattern:need(re.fullmatch(pattern,ref['path'])is not None,'Wrong optional retrieval input role')
    need(pin(ref['path'])==ref,'Changed optional retrieval evidence: '+ref['path'])
    return ref

def validate_optional_search(contract,read,pin):
    """Resolve only the explicit pin in the already selected root decisions."""
    dref=exact(contract['root_publication_decisions'],pin,r'campaign-code/theory422/root/publication-decisions-v[1-9][0-9]*\.json')
    decisions=read(dref['path'])
    ref=decisions.get('optional_search_admission')
    if ref is None:return None
    exact(ref,pin,r'campaign-code/theory422/root/optional-search-admission-v[1-9][0-9]*\.json')
    admission=read(ref['path'])
    need(admission.get('schema')=='Theory422OptionalSearchAdmission-v1','Unknown optional retrieval admission')
    need(admission.get('root_adjudicated')is True and admission.get('adjudicated_by')=='root' and admission.get('status')=='ADMITTED-OPTIONAL-RETRIEVAL','Explicit root optional retrieval admission required')
    need(type(admission.get('automatic_promotions'))is int and admission['automatic_promotions']==0,'Optional retrieval promotion boundary')
    need(admission.get('configuration_key')==KEY and admission.get('default_backend_changed')is False and admission.get('native_execution')is False,'Optional retrieval cannot alter defaults/native execution')
    for role in ('proposal','evaluation','independent_review','question_freeze','operator_dependency'):
        exact(admission[role],pin)
    proposal=read(admission['proposal']['path'])
    need(proposal.get('schema')=='Theory422RankingHelperConfigurationProposal-v1' and proposal.get('proposed_key')==KEY,'Unexpected helper proposal')
    fragment=admission['approved_fragment']
    need(fragment==proposal['fragment'],'Root fragment differs from the reviewed exact proposal')
    need(set(fragment)=={'authority','automatic_promotions','default_helper_mode','entrypoint','modes','native_execution','public_default_backend_unchanged'},'Unexpected optional configuration fields')
    exact(fragment['entrypoint'],pin,r'campaign-code/theory422/search-relevance/current_field_ranker_v[1-9][0-9]*\.py')
    need(fragment['modes']==MODES and fragment['default_helper_mode']=='bm25','Unreviewed optional modes')
    need(type(fragment['automatic_promotions'])is int and fragment['automatic_promotions']==0 and fragment['native_execution']is False and fragment['public_default_backend_unchanged']is True,'Optional fragment changes authority')
    need(type(fragment['authority'])is str and fragment['authority'].strip(),'Missing helper authority')
    need(admission['operator_dependency']['path']=='apoly/reviewed_frontier_qualified.py','Wrong qualified-row dependency')
    evaluation=read(admission['evaluation']['path'])
    need(evaluation.get('status')=='PASS' and evaluation.get('automatic_promotions')==0 and evaluation.get('native_checker_calls')==0 and evaluation.get('atlas_mutations')==0,'Optional helper evaluation failed authority checks')
    need(evaluation.get('all_returned_qualified_records_unchanged')is True and evaluation.get('training_performed')is False and evaluation.get('learned_model_used')is False,'Unreviewed helper authority/model change')
    need(evaluation['question_freeze']==admission['question_freeze'],'Optional helper question freeze changed')
    review=read(admission['independent_review']['path'])
    need(review.get('status')=='PASS-WITH-METADATA-QUALIFICATION' and review.get('implementation')==fragment['entrypoint'] and review.get('upstream_evaluation')==admission['evaluation'],'Optional helper independent review differs')
    need(review.get('default_replacement_recommended')is False,'Optional helper review recommends another scope')
    need(admission.get('metadata_qualification')==QUALIFICATION,'BM25 metadata/limited-result qualification required')
    return dict(admission=copy.deepcopy(ref),fragment=copy.deepcopy(fragment),evaluation=copy.deepcopy(admission['evaluation']),independent_review=copy.deepcopy(admission['independent_review']),question_freeze=copy.deepcopy(admission['question_freeze']),operator_dependency=copy.deepcopy(admission['operator_dependency']),metadata_qualification=QUALIFICATION,tested_configuration=copy.deepcopy(proposal['tested_configuration']))

def install_optional_search(configuration,selection):
    """Return a copy adding exactly one optional metadata key."""
    result=copy.deepcopy(configuration)
    if selection is None:return result
    fragment=copy.deepcopy(selection['fragment'])
    fragment.update({k:copy.deepcopy(v)for k,v in selection.items()if k!='fragment'})
    fragment['current_configuration_validation']='Actual newly published configuration and manual recipes are tested in the campaign public validation receipt; the frozen relevance study used the separately pinned predecessor configuration.'
    result[KEY]=fragment
    need({k:v for k,v in result.items()if k!=KEY}=={k:v for k,v in configuration.items()if k!=KEY},'Optional helper changed another configuration field')
    return result

def validate_installed_optional_search(configuration,selection):
    if selection is not None:
        expected=install_optional_search({},selection)[KEY]
        need(configuration.get(KEY)==expected,'Frozen optional helper does not equal exact root admission')
    return True

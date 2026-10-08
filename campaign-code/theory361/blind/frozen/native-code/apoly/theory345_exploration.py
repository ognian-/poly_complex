"""Prospective pinned344 contacts; namespaces are declarations, not objects.

No345 receiver is imported. Full returned declarations are retained for root
adjudication; bindings and automatic promotions remain absent.
"""
import json
from dataclasses import asdict
from time import perf_counter
from theory257_adjudication import ROOT, file_sha, install, json_data

def main():
    from theory323_source import DirectQuestionSearch
    from theory111_closure import reconstruct_grammar
    baseline=json.loads((ROOT/'theory345-baseline.json').read_text())
    deck=json.loads((ROOT/'theory345-questions.json').read_text())
    for p in baseline['pins']:
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('frozen input changed')
    install('theory345-exploration-issuance.json',json_data(dict(
        baseline=baseline['commit'],questions_sha256=file_sha(ROOT/'theory345-questions.json'),
        code_sha256=file_sha(ROOT/'apoly/theory345_exploration.py'),
        before345_publication=True,limits=dict(per_question=2,reviewed_roles=2),
        automatic_promotions=0,native_checker_calls=0)))
    source=DirectQuestionSearch(baseline['data']);start=perf_counter();rows=[];ns=[]
    try:
        for q in deck['questions']:
            result=source.query(q.get('text',q.get('question')),limit=2)
            rows.append(dict(**q,result=result));print(q['id'],flush=True)
            for channel in ('metadata','reviewed_roles'):
                for row in result[channel]['portfolio']:
                    rid=row['id']
                    try:
                        h=source.global_index.handle(rid);payload=source.global_index.load(h)
                        pointer=asdict(h)
                    except KeyError:
                        payload=None;pointer=row['source']
                    exists=bool(source.global_index.atlas.connection.execute(
                        'select 1 from records where id=? and collection=?',(rid,'nodes')).fetchone())
                    ns.append(dict(question=q['id'],channel=channel,id=rid,
                        namespace='grammar' if rid.startswith('P') and rid[1:].isdigit() else 'coordinate' if rid.startswith('coord-') else 'atlas-or-registry',
                        atlas_node_exists=exists,exact_payload=payload,source_pointer=pointer,
                        native_binding=False,automatic_promotions=0))
        install('theory345-source-probes.json',json_data(dict(
            schema='Theory345ProspectiveQuestions-v1',questions=rows,
            baseline=dict(path='theory345-baseline.json',sha256=file_sha(ROOT/'theory345-baseline.json')),
            frozen_questions=dict(path='theory345-questions.json',sha256=file_sha(ROOT/'theory345-questions.json')),
            chronology='frozen before new345 publication; native authors run independently',
            initialization_seconds=source.initialization_seconds,query_seconds=perf_counter()-start,
            automatic_promotions=0)))
        install('theory345-namespace-contacts.json',json_data(dict(
            schema='Theory345NamespaceContacts-v1',contacts=ns,
            declaration_only_not_inhabited=True,automatic_promotions=0)))
    finally:source.close()

if __name__=='__main__':main()

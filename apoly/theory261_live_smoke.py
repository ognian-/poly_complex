"""Availability test of the actual current atlas, not a retrieval benchmark."""
from copy import deepcopy
from time import perf_counter
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory261_live_search import AtlasObjectBoundSearch
from theory261_search import digest


def main():
    start = perf_counter()
    e = AtlasObjectBoundSearch()
    out = []
    try:
        questions = [
            'Construct an algebraic cycle on CM-E2 representing CM-diagonal.',
            'Compute the diagonal cycle stabilizer on CM-E2.',
            'Construct the derived graph split of mixed-graph-tower.',
            'Construct the unit boundary of unit-t.',
        ]
        for question in questions:
            envelope = e.propose(question)
            assert envelope['translation']['status'] == 'bound'
            # Independent fresh translation of the requested question, not a
            # goal read from a mutable plan supplied for execution.
            goal = e.native.translate(question)['goal']
            result = e.run(envelope, goal=goal, reviewer='main Theory261 integration',
                           evidence='reviewed catalogue and exact native receiver', checker_budget=4)
            assert result['status'] == 'constructed'
            assert envelope['source_retrieval']['review_registry']['count'] == 139935
            out.append({'question': question, 'envelope': envelope, 'execution': result})
        if not out[0]['execution']['result']['reconstruction_exact']:
            raise AssertionError('cycle synthesis failed reconstruction')

        original = out[0]['envelope']
        modified = deepcopy(original)
        modified['source_retrieval']['question'] = 'untrusted substituted source question'
        modified['envelope_digest'] = digest({k:v for k,v in modified.items() if k!='envelope_digest'})
        rejected = False
        try:
            e.run(modified, goal=e.native.translate(questions[0])['goal'],
                  reviewer='hostile control', evidence='modified envelope')
        except ValueError:
            rejected = True
        assert rejected

        # A real retrieved record ID is still not a supplied native object.
        cards = original['source_retrieval']['metadata']['portfolio']
        assert cards
        unknown = e.propose('Compute rational homology of ' + cards[0]['id'] + '.')
        assert unknown['translation']['status'] == 'unresolved-input'
        assert unknown['construction_plan'] is None
        source_only = []
        for q in ('semiregularity off diagonal Atiyah trace',
                  'homotopy Roos corrected tower', 'higher Chow relative boundary unit'):
            source_only.append(e.propose(q))
        receipt = {
            'schema':'Theory261ActualLiveSmoke-v1', 'automatic_promotions':0,
            'scope':'actual global index and reviewed-registry availability; not discovery-yield evidence',
            'initialization_seconds': e.source.initialization_seconds,
            'elapsed_seconds':perf_counter()-start, 'constructed':out,
            'source_only':source_only, 'source_card_input_control':unknown,
            'rehashed_modified_envelope_rejected':rejected,
            'code':{'path':'apoly/theory261_live_smoke.py',
                    'sha256':file_sha(ROOT/'apoly/theory261_live_smoke.py')},
        }
        install('theory261-live-smoke.json', json_data(receipt))
        print({'constructed':len(out), 'registry_count':139935,
               'coverage':original['source_retrieval']['global_coverage'],
               'elapsed_seconds':receipt['elapsed_seconds']})
    finally:
        e.close()


if __name__ == '__main__': main()

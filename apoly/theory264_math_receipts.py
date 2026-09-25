"""Freeze the new exact pilot values; mathematical arguments remain separate."""
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory264_search import clean
from theory264_fisher import leaf_fold, fold_information, squared_plucker_pilot
from theory263_leaf_information import factor_information, fixture_weights
from theory264_plane_cover import boundary_transport


def run():
    w = fixture_weights(5)
    f = factor_information(5, [0, 1], w)
    pilot = leaf_fold(5, [0, 1], w, f['blocks'][0]['indices'] + f['blocks'][1]['indices'])
    for name, data, paths in (
        ('fisher', {'leaf': pilot, 'plucker': squared_plucker_pilot(),
            'rank_nonadditivity': fold_information([1,1,1], [[0],[1],[2]], [0,0,1])},
            ['theory264-fisher.md','apoly/theory264_fisher.py','tests/test_theory264_fisher.py']),
        ('plane-cover', {'positive': boundary_transport(1),
            'negative': boundary_transport(-5, central_t=-2)},
            ['theory264-plane-cover.md','apoly/theory264_plane_cover.py','tests/test_theory264_plane_cover.py'])
    ):
        install('theory264-'+name+'.json', json_data(clean({
            'schema':'Theory264ExactPilot-v1', 'pilot':data,
            'pins':{p:file_sha(ROOT/p) for p in paths}, 'automatic_promotions':0,
            'authority':'exact computation accompanying main receiver-local proof; not a substitute for that proof'})))

if __name__ == '__main__': run()

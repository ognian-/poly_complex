"""Append-only recurring lane records; no historical authority rewriting."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory272_live_search_current import CURRENT

def read(p): return json.loads((ROOT/p).read_text())
def pin(p): return {'path':p, 'sha256':file_sha(ROOT/p)}

def build():
    install('theory272-search-manual-snapshot.md', (ROOT/'search-manual.md').read_bytes())
    install('theory272-search-config.json', json_data({
        'schema':'AtlasSearchCurrent-v1', 'backend':'theory272_live_search_current',
        'data':CURRENT, 'manual':'search-manual.md',
        'status':'current after Theory272 publication and validation', 'automatic_promotions':0}))
    families=[
        ('actual-endpoint-boundary', ['separate plane equations','repair-center exclusion',
         'deck-fixed cancellation','source valuation and degree','signed endpoint divisor'],
         'theory272-hodge.md','genus or term count does not imply Chow independence'),
        ('native-completion', ['actual Koszul bonds','divisibility tower triangle','orthogonality',
         'E-local coreflection','all-index denominator obstruction'],
         'theory272-solid.md','ordinary lim and finite reductions miss pure lim1'),
        ('paid-signed-AC', ['signed edge transport','exact resource ledger','boundary alignment alternative',
         'fresh frozen native experiment'], 'theory272-ac.md','peak symmetry is not same atom/work-cap dominance'),
        ('angular-Abel-transfer', ['one-sided convergence','specified angular approach','uniform domination',
         'three-sheet transfer difference'], 'theory272-mellin.md','regularized boundary is not ordinary integral')]
    install('theory272-policy.json', json_data({
        'schema':'Theory272Policy-v1', 'source':pin('theory272-policy.md'),
        'trajectories':[{'family':f,'actions':a,'proof':pin(p),'hostile':h,
            'authority':'main-adjudicated argument, not machine-executable proof'} for f,a,p,h in families],
        'families':len(families), 'effective_independent_sample_size':'not estimated; within-family dependence retained',
        'symbolic_native_comparison':pin('theory272-ac.json'),
        'source_review':pin('theory272-retrieval-adjudication.json'),
        'temporal_holdout':False, 'whole_lineage_holdout':False,
        'leakage_audit':'questions independent before implementation but visible during curation; later alignment not tested in frozen AC experiment',
        'training_enabled':False,'RL_or_return_conditioned_enabled':False,'weights_written':False,'automatic_promotions':0}))
    install('theory272-corpus.json', json_data({
        'schema':'Theory272Corpus-v1','blind_first':pin('theory272-blind-halo.json'),
        'packets':[pin(p) for p in ('theory272-corpus-review.json','theory272-solid-independent-review.json',
            'theory272-solid-source-contacts.json','theory272-mellin-independent-review.json')],
        'main_source_reading':'elevator limThm statement/proof; Sanders proper-pseudo and perfect-twist statements/proofs; inherited full solid source; primary DLMF and Riemann-Hurwitz',
        'orthogonal_result':'P1 diagonal two-observer reconstruction; no native solid transfer',
        'downloads':0,'mirror_mutations':0,'automatic_promotions':0}))
    halo=deepcopy(read('theory271-conditioned-halo.json'))
    halo.update(schema='Theory272ConditionedHalo-v1', source=pin('theory272-conditioned-halo.md'),
        blind_packet_sha256=file_sha(ROOT/'theory272-blind-halo.json'),
        role='fresh blind four-client sentinel, independent attackers, rotated skeptical/source reviewers')
    changes={
        'classical-hodge':'Actual endpoint-only divisor:16 positive and16 negative integral genus9 ruled surface terms, coefficients±1/2; global relations and motivic total cocycle remain.',
        'condensed-perfectoid':'Fixed B/E native completion defect identified by coreflection; arbitrary polynomial-localization comparison classified. Perfectoid adapter/descent not supplied.',
        'categorical-kahler':'No-change sentinel; no native response/moment input.',
        'discrete-lie':'No-change sentinel; finite graph source contacts do not give ambient extension.'}
    for c in halo['clients']:
        c['delta']=changes[c['client_id']]
    install('theory272-conditioned-halo.json',json_data(halo))
    install('halo-deltas/theory272/manifest.json',json_data({
        'schema':'Theory272HaloManifest-v1','parent_manifest':'halo-deltas/theory271/manifest.json',
        'parent_manifest_sha256':file_sha(ROOT/'halo-deltas/theory271/manifest.json'),
        'packets':[pin(p) for p in ('theory272-blind-halo.json','theory272-conditioned-halo.json',
            'theory272-corpus.json','theory272-policy.json')],
        'original_hard_obligation_ids':15,'global_hard_obligations_discharged':0,
        'inherited_scoped_exchange_discharge':True,'automatic_promotions':0}))

if __name__=='__main__': build()

"""Main-owned outcome admission receipt; no mathematical promotion by search."""
from theory257_adjudication import ROOT, install, json_data, file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    install('theory275-search-adjudication.json',json_data({
      'schema':'Theory275SearchMainAdjudication-v1','authority':'main receiver-local manual review',
      'argument':pin('theory275-search-adjudication.md'),
      'inputs':[pin(p) for p in ['theory275-search.md','theory275-search.json',
        'theory275-search-portfolio.json','theory275-search-review.json',
        'theory275-search-matching-audit.json','theory262-completed-roos.md',
        'theory199-l2-betti.md','theory273-hodge.md','theory274-mellin.md']],
      'outcomes':[
        {'family':'endpoint','state':'native-support-partial','proof':pin('theory275-hodge.md'),
         'debt':'ambient Gysin descent and same-cycle comparison'},
        {'family':'solid-recurrence','state':'new-native-subclass-and-obstruction','proof':pin('theory275-solid.md'),
         'debt':'ordinary Q[[t]] Roos receiver is not a solid realization functor'},
        {'family':'group-Mellin','state':'new-third-receiver-not-Bass-Serre-transport','proof':pin('theory275-spectral.md'),
         'debt':'nonabelian/tube realization; independent manual origin'},
        {'family':'projective','state':'retained-retrieval-regression','debt':'no new general enhanced decoder'}],
      'actual_new_runs':48,'unchanged_inherited_arms_reused':16,
      'new_nonoverlay_ingredients_from_corrected_overlay':0,'native_checker_calls':0,
      'policy_default_promoted':False,'native_bindings_added':0,'search_first_theorems':0,
      'all_fifteen_hard_gates_open':True,'automatic_promotions':0}))
    print('Main search adjudication frozen')

if __name__=='__main__':build()

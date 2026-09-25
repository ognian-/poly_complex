"""Main explicit fixture bindings; no arbitrary atlas-record decoding."""
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory262_filtered import sample_linear,three_term_input
from theory262_completed_roos import fixture
from theory260_planner import prof_json
from theory260_equipment import discrete_category,discrete_profunctor

def build():
    objects=[]
    def add(i,t,v,path):objects.append({'id':i,'type':t,'value':v,
      'binding_evidence':{'path':path,'sha256':file_sha(ROOT/path)},
      'authority':'main supplied fixture; no generic atlas port binding'})
    add('t262-filtered-six','FilteredSPCInput',sample_linear(),'theory262-filtered.md')
    add('t262-three-term','FilteredHPLInput',three_term_input(3)[0],'theory262-filtered.md')
    add('t262-complete-roos','StationaryCompleteRoosInput',fixture(),'theory262-completed-roos.md')
    pt=discrete_category((0,))
    for n in (1,2,3):add('t262-set-'+str(n),'FiniteProfunctor',prof_json(discrete_profunctor(pt,pt,{(0,0):tuple(range(n))})),
                       'theory262-equipment.md')
    install('theory262-native-objects-v2.json',json_data({'schema':'Theory262NativeCatalogue-v2','objects':objects,
      'parent_catalogue':'theory261-native-objects.json','automatic_promotions':0,
      'supersedes':'theory262-native-objects.json','reason':'updated argument digest after append-only robustness note; inputs unchanged'}))

if __name__=='__main__':build()

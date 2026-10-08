"""Guarded supplied-object constructors; historical source cards are not inputs."""
from theory260_planner import out,clean
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory261_extensions import RULES as R261, INTERFACES as I261, RAW as T261
from theory262_search import RULES as R262, INTERFACES as I262, RAW as T262
from theory263_comparison import construct as compare
from theory263_metric import construct as metric
from theory263_leaf_trees import construct as leaf
from theory263_transport import transport,compact

RAW=('PrescribedComparisonInput','MetricFoldInput','LeafTreeInput','FilteredRoosTransportInput')

def comparison(v):
    r=compare(v[0]);return out(r,r['status'])
def metric_fold(v):return out(metric(v[0]))
def leaf_tree(v):return out(leaf(v[0]))
def filtered_roos(v):return out(compact(transport(v[0])))

RULES=(
 Rule('prescribed-comparison',('PrescribedComparisonInput',),'PrescribedNaturalComparison',comparison,'T263-prescribed-v1'),
 Rule('metric-fold',('MetricFoldInput',),'MetricFoldResidual',metric_fold,'T263-metric-v1'),
 Rule('leaf-tree',('LeafTreeInput',),'LeafTreeFactorization',leaf_tree,'T263-leaf-v1'),
 Rule('filtered-roos-transport',('FilteredRoosTransportInput',),'FilteredRoosInterchange',filtered_roos,'T263-transport-v1'),
)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),),(pat,)) for r,pat in zip(RULES,(
 r'Find the prescribed comparison for (.+?)[.?]?',
 r'Fold the metric packet (.+?)[.?]?',
 r'Factor the leaf tree packet (.+?)[.?]?',
 r'Compare the filtered Roos routes of (.+?)[.?]?')))

def engine(given):
    from theory257_adjudication import ROOT,file_sha
    paths=('apoly/theory263_search.py','apoly/theory263_comparison.py','apoly/theory263_metric.py',
      'apoly/theory263_leaf_trees.py','apoly/theory263_transport.py','apoly/theory262_search.py',
      'apoly/theory262_equipment.py','apoly/theory262_filtered.py','apoly/theory262_completed_roos.py')
    return SearchEngine(ObjectRegistry(given,extra_raw_types=T261+T262+RAW),extra_rules=R261+R262+RULES,
      extra_interfaces=I261+I262+INTERFACES,pins={p:file_sha(ROOT/p) for p in paths})

def freeze():
    from theory257_adjudication import ROOT,file_sha,install,json_data
    paths=('apoly/theory263_search.py','apoly/theory263_comparison.py','apoly/theory263_metric.py',
      'apoly/theory263_leaf_trees.py','apoly/theory263_transport.py','apoly/theory261_search.py')
    install('theory263-search-freeze.json',json_data({'schema':'Theory263SearchFreeze-v1',
      'pins':{p:file_sha(ROOT/p) for p in paths},'rules':[r.name for r in RULES],
      'interfaces':[s.name for s in INTERFACES],'post_freeze_instance_authorship':True,
      'whole_lineage_holdout':False,'automatic_promotions':0,
      'scope':'new supplied-object templates, not arbitrary prose-to-packet translation'}))

if __name__=='__main__':freeze()

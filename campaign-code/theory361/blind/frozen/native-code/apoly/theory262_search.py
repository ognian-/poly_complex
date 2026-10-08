"""Object-bound constructive extension: finite precision and residual comparisons.

Source retrieval does not invent operands. Finite internal-Hom search need not
be faster than forward enumeration; both costs remain explicit.
"""
from copy import deepcopy
from theory258_constructors import require
from theory260_planner import prof,clean,prof_json,out
from theory260_equipment import coend_compose
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory261_extensions import RULES as OLD_RULES,INTERFACES as OLD_INTERFACES,RAW as OLD_RAW
from theory262_filtered import construct as filtered
from theory262_completed_roos import construct as complete
from theory262_equipment import right_internal_hom,search_transformation,backward_residual,family_representability

RAW=('FilteredSPCInput','FilteredQuotientInput','FilteredHPLInput','StationaryCompleteRoosInput')
CAP=10000


def spc(v):return _filtered('filtered-spc',v)
def quotient(v):return _filtered('filtered-quotient',v)
def hpl(v):return _filtered('filtered-hpl',v)
def _filtered(kind,v):
    r=filtered(kind,v[0]);return out(r.get('value',{'reason':r.get('reason'),'witness':r.get('witness')}),r['status'])
def completed(v):return out(complete(v[0]))


def normalize(r):
    s=r['status']
    return out(clean(r), 'constructed' if s in ('found','constructed','represented','family_represented') else
               'budget-stop' if 'budget' in s else 'obstructed')


def hom(v):
    H,Z=map(prof,v);r=right_internal_hom(H,Z,CAP)
    if r['status']!='constructed':return normalize(r)
    # The full witness is retained, but it is not a raw user-assertable sort.
    return out({'H':deepcopy(v[0]),'Z':deepcopy(v[1]),'witness':clean(r['witness']),
                'residual':prof_json(r['witness'].profunctor),'candidates_tested':r['candidates_tested']})


def compare_back(v):
    H,Z,X=map(prof,v)
    return normalize(backward_residual(H,Z,X,CAP,CAP))


def compare_forward(v):
    H,Z,X=map(prof,v)
    require(X.A==Z.A and X.B==H.A and H.B==Z.B,'named comparison endpoints')
    r=search_transformation(coend_compose(X,H).profunctor,Z,CAP)
    return normalize(r)


def residual_families(v):
    p=v[0]
    require(type(p)is dict and set(p)=={'H','Z','witness','residual','candidates_tested'},'bound internal-Hom certificate')
    # Rechecking all defining data is charged as receiver-local work, not
    # hidden under a claim of cheap serialization or an executable hash.
    r=hom([p['H'],p['Z']]);require(r['value']==p,'internal-Hom witness binding changed')
    answer=family_representability(prof(p['residual']),max_family_size=3,budget=CAP)
    result=normalize(answer)
    result['value']['reconstruction_candidates']=p['candidates_tested']
    return result


RULES=(
 Rule('filtered-spc',('FilteredSPCInput',),'FinitePrecisionCertificate',spc,'T262-SPC-v1'),
 Rule('filtered-quotient',('FilteredQuotientInput',),'FilteredTransportCertificate',quotient,'T262-quotient-v1'),
 Rule('filtered-hpl',('FilteredHPLInput',),'FilteredContraction',hpl,'T262-HPL-v1'),
 Rule('completed-roos',('StationaryCompleteRoosInput',),'CompleteRoosContraction',completed,'T262-complete-v1'),
 Rule('right-internal-hom',('FiniteProfunctor','FiniteProfunctor'),'FiniteResidualCertificate',hom,'T262-hom-v1'),
 Rule('backward-comparison',('FiniteProfunctor','FiniteProfunctor','FiniteProfunctor'),'FiniteNaturalComparison',compare_back,'T262-backward-v1'),
 Rule('forward-comparison',('FiniteProfunctor','FiniteProfunctor','FiniteProfunctor'),'FiniteNaturalComparison',compare_forward,'T262-forward-v1'),
 Rule('residual-families',('FiniteResidualCertificate',),'FamilyRepresentationResult',residual_families,'T262-families-v1'),
)

INTERFACES=(
 InterfaceSpec('filtered-spc',('FilteredSPCInput',),'FinitePrecisionCertificate',(step('filtered-spc',slot(0)),),
  (r'Compile the filtered equation (.+?)[.?]?',)),
 InterfaceSpec('filtered-quotient',('FilteredQuotientInput',),'FilteredTransportCertificate',(step('filtered-quotient',slot(0)),),
  (r'Transport the filtered equation through (.+?)[.?]?',)),
 InterfaceSpec('filtered-hpl',('FilteredHPLInput',),'FilteredContraction',(step('filtered-hpl',slot(0)),),
  (r'Transfer the filtered complex (.+?)[.?]?',)),
 InterfaceSpec('completed-roos',('StationaryCompleteRoosInput',),'CompleteRoosContraction',(step('completed-roos',slot(0)),),
  (r'Construct the completed Roos contraction of (.+?)[.?]?',)),
 InterfaceSpec('right-internal-hom',('FiniteProfunctor','FiniteProfunctor'),'FiniteResidualCertificate',
  (step('right-internal-hom',slot(0),slot(1)),),(r'Construct the right residual of (.+?) into (.+?)[.?]?',)),
 InterfaceSpec('backward-comparison',('FiniteProfunctor','FiniteProfunctor','FiniteProfunctor'),'FiniteNaturalComparison',
  (step('backward-comparison',slot(0),slot(1),slot(2)),),(r'Find a backward comparison using (.+?) into (.+?) from (.+?)[.?]?',)),
 InterfaceSpec('forward-comparison',('FiniteProfunctor','FiniteProfunctor','FiniteProfunctor'),'FiniteNaturalComparison',
  (step('forward-comparison',slot(0),slot(1),slot(2)),),(r'Find a forward comparison using (.+?) into (.+?) from (.+?)[.?]?',)),
 InterfaceSpec('residual-families',('FiniteProfunctor','FiniteProfunctor'),'FamilyRepresentationResult',
  (step('residual-families',step('right-internal-hom',slot(0),slot(1))),),
  (r'Find representing families for the right residual of (.+?) into (.+?)[.?]?',)),
)


def engine(given):
    from theory257_adjudication import ROOT,file_sha
    paths=('apoly/theory262_equipment.py','apoly/theory262_filtered.py','apoly/theory262_completed_roos.py',
           'apoly/theory261_extensions.py','apoly/theory261_lattices.py','apoly/theory261_cm_cycles.py',
           'apoly/theory261_roos.py','apoly/theory261_hodge.py')
    return SearchEngine(ObjectRegistry(given,extra_raw_types=OLD_RAW+RAW),extra_rules=OLD_RULES+RULES,
      extra_interfaces=OLD_INTERFACES+INTERFACES,pins={p:file_sha(ROOT/p) for p in paths})

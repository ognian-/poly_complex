"""Five actual receiver-local operations, retaining all inherited interfaces."""
import importlib,json
import theory321_runtime as runtime
import theory330_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory331_services import geometry,work2,hodge,metric,completion,verify,DEPENDENCY_PATH

SPECS=(
 ('cubic-residual-Chow-producer','CubicResidualChowInput','NativeCubicResidualChow',geometry),
 ('derived-cover-geometric-cup','DerivedCoverCupInput','NativeDerivedCoverCup',work2),
 ('ambient-cut-overlap-totalizer','AmbientOverlapInput','NativeAmbientOverlapAnalysis',hodge),
 ('boundary-flux-Schur-gluing','BoundaryFluxInput','NativeBoundaryFluxAnalysis',metric),
 ('continuous-fracture-Roos-completion','ContinuousFractureInput','NativeContinuousFracture',completion))
RAW_TYPES=frozenset(r[1] for r in SPECS)
RULES=tuple(Rule(n,(s,),o,wrap(fn),'T331-'+n+'-v1') for n,s,o,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    verify();result=parent.pins()
    for r in json.loads((ROOT/DEPENDENCY_PATH).read_text())['pins']:
        if r['path'] in result and result[r['path']]!=r['sha256']:
            raise ValueError('conflicting inherited dependency '+r['path'])
        result[r['path']]=r['sha256']
    for p in (DEPENDENCY_PATH,'apoly/theory331_services.py','apoly/theory331_interfaces.py'):
        expected=file_sha(ROOT/p)
        if p in result and result[p]!=expected:raise ValueError('changed source '+p)
        result[p]=expected
    return result
def engine(given,*,include_new=True):
    modules=tuple(importlib.import_module(f'theory{n}_interfaces') for n in range(317,331))
    return runtime.engine(given,
       extra_rules=sum((m.RULES for m in modules),())+(RULES if include_new else ()),
       extra_interfaces=sum((m.INTERFACES for m in modules),())+(INTERFACES if include_new else ()),
       extra_raw_types=frozenset().union(*(m.RAW_TYPES for m in modules))|(RAW_TYPES if include_new else frozenset()),
       extra_pins=pins())


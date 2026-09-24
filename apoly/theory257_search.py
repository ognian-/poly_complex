"""Live reviewed-mechanism consumer over the pinned whole atlas.

Run with --state a typed InvestigationState JSON. This is an operational
entry point, not just a publication generator. All established proposal
services run on the same state. A reviewed record is never an executable
operator; explicitly admitted source data and manual ProbeOutcomes are separate.
"""
from copy import deepcopy
import argparse
import gzip
import json
from pathlib import Path
from time import perf_counter

from mechanism_discovery import digest, validate_library
from mechanism_runtime import run_round, feedback_round
from theory253_global_index import GlobalMechanismIndex
from theory253_search import global_adapters
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory257_interfaces import ReviewedInterfaces, json_pointer

ATLAS='atlas-deltas/theory257/atlas/manifest.json'
GRAMMAR='atlas-deltas/theory257/grammar-manifest.json'
COORDS='theory257-coordinate-delta.json'
PARENT_LIBRARY='theory251-techniques-v2.json'
LIBRARY='theory257-techniques-v2.json'
BINDINGS='theory257-seed-bindings-v1.json'
RECORDS='adjudication/theory257/operational-records-v1.jsonl.gz'


def new_contracts():
    # Each tuple was selected by main source review, not learned from labels.
    specs=[
      ('quotient-relational','relational-transfer','K1.',
       ('FiniteBinaryOperation','operation'),('FiniteSurjection','map'),'quotients_inputs_of',
       'construct relation by all representative lifts and retain witness fibres',
       ['surjective-on-declared-carrier'],['krr-e006'],
       'F7 sign quotient retains both 0 and 2','A chosen representative misses output 0',
       ['enumerate lifts','apply native operation','retain all quotient outputs','partition witnesses']),
      ('quotient-descent','functional-descent','K1.',
       ('FiniteBinaryOperation','operation'),('FiniteSurjection','map'),'quotients_inputs_of',
       'test fibre constancy before constructing a functional quotient operation',
       ['input-fibre-constancy'],['krr-e006'],
       'Z/6 addition descends to Z/2','F7 sign quotient is genuinely multivalued',
       ['compute representative outputs','test constancy on each fibre','retain obstruction or descend']),
      ('affine-lift','affine-obstruction','K2.',
       ('AbelianHomomorphism','map'),('TargetElement','element'),'seeks_lift_through',
       'test the affine cokernel class, then retain the kernel torsor of lifts',
       ['same-abelian-coefficient-context'],['P198','P2012'],
       '2w=2 modulo6 has lifts1,4','2w=1 modulo6 has no lift despite a nonzero kernel',
       ['form cokernel obstruction','request an actual lift','describe homogeneous kernel action']),
      ('occurrence-kernel','fold-kernel','K3.',
       ('FiniteFreeChainComplex','chain'),('SignedOccurrenceFold','map'),'fold_of',
       'verify chain-map squares before forming fibre-difference kernel chains',
       ['signed-chain-map','coefficient-ring-fixed'],['P1419','t211-coordinate-coord-t211-collision-kernel'],
       'same-fibre differences generate a finite kernel','rank equality alone does not imply a chain map',
       ['check each degree map','verify boundary square','choose fibre bases as gauge','retain kernel differential']),
      ('totalize','bicomplex-naturality','K4.',
       ('Bicomplex','chain'),('BidegreePreservingMap','map'),'refines_bicomplex',
       'construct the total-complex map only after both differential squares commute',
       ['commutes-with-horizontal','commutes-with-vertical','bidegree-preserved'],['P6238'],
       'a true bicomplex morphism totalizes','a relation string and scalar zero do not instantiate f',
       ['write actual map','check horizontal square','check vertical square','apply signed totalization']),
      ('coefficient-recovery','coefficiented-fold','K5.',
       ('IntegralCellChainComplex','chain'),('BareIncidenceProjection','map'),'forgets_degree_two_of',
       'retain the lost coefficient generator and test the integral retraction homotopy',
       ['integral-chain-map','coefficient-sidecar-provided'],['P1046'],
       'the displayed coefficiented P1 complex retracts to H0 plus H2','bare V graph has no H2 generator',
       ['compare chain kernels','attach supplied coefficient data','check pi=1','check id-ip=dh+hd']),
      ('positive-transport','cone-obstruction','K6.',
       ('RationalMarginals','measure'),('FiniteBipartiteSupport','carrier'),'marginals_on',
       'test Hall cut slacks before accepting a nonnegative transport receiver',
       ['nonnegative-equal-mass'],['dcc-Hall'],
       'finite rational max-flow with all Hall cuts passing','connected support with slack -1/3 fails positivity',
       ['verify equal total mass','enumerate Hall cuts','retain negative cut or construct transport']),
      ('ucp-leakage','observer-leakage','K7.',
       ('StarAlgebraElement','element'),('UnitalCompletelyPositiveMap','map'),'observes',
       'retain the two positive Schwarz defects with their signed commutator difference',
       ['actual-UCP-map','star-coefficients'],['t147-result-12'],
       'commutator identity with two leakage terms','erasing their signs changes observed curvature',
       ['compute left defect','compute right defect','compare source and observed commutators']),
    ]
    rows=[]
    for slug,family,anchor,left,right,relation,move,guards,ids,positive,hostile,expansion in specs:
        row={'id':'T257.'+slug+'.v1','family':family,'capability':'research-recipe',
         'roles':{'subject':{'sorts':[left[0]],'category':left[1]},
                  'context':{'sorts':[right[0]],'category':right[1]}},
         'relations':[[relation,'context','subject']],
         'move':{'kind':move},'required_guards':guards,
         'source':{'path':'theory257-portable-kernels.md','sha256':file_sha(ROOT/'theory257-portable-kernels.md'),
                   'anchor':anchor,'lineage':'adjudicated-'+family},
         'positive_instance':positive,'hostile_instance':hostile,
         'cheapest_test':expansion[0], 'preserves':['receiver','coefficients','address','original obligation'],
         'forgets':[],'authority':'main-proved or source-scoped recipe; target construction remains unprovided',
         'atlas_ids':ids,'expansion':expansion,'reviewed_by':'Theory257 main integrator',
         'output_holes':[{'name':'native-target-instance','sort':'ReceiverLocalWitness','category':'obligation'}]}
        if slug in ['affine-lift','occurrence-kernel','totalize','coefficient-recovery','ucp-leakage']:
            row['axis_equalities']=[['subject','context','coefficient']]
        rows.append(row)
    return rows


def seed_bindings():
    specs=[
      ('affine-source','P198','evidence/normalization-obstruction-v1.json','/panels/1',
       'CyclicAffineLiftData',{'/modulus':'integer','/c':'integer','/rhs':'integer','/solutions':'array'}),
      ('quotient-source','krr-e006','evidence/relational-residual-transfer-v1.json','/models/1',
       'FiniteQuotientWitnessData',{'/prime':'integer','/subgroup':'array','/packets':'array'}),
      ('hall-source','dcc-Hall','evidence/hall-farkas-receiver-v1.json','/hostile_control',
       'RationalTransportWitnessData',{'/support':'array','/left_marginal':'array','/right_marginal':'array'}),
    ]
    rows=[]
    for name,record,path,pointer,sort,fields in specs:
        payload=json_pointer(json.loads((ROOT/path).read_text()),pointer)
        rows.append({'id':'T257.binding.'+name,'record_id':record,
          'native_source':{'path':path,'sha256':file_sha(ROOT/path),'json_pointer':pointer},
          'native_payload_sha256':digest(payload),'refined_sort':sort,
          'category':'source-scoped-packet','axes':{'receiver':sort,'source_version':'pinned'},
          'required_fields':fields,'required_guards':[], 'dependency_bindings':{},
          'reviewed_by':'Theory257 main source/receiver review',
          'evidence':['theory257-main-calibration.md','theory257-portable-kernels.md'],
          'automatic_promotions':0})
    return rows


def prepare():
    old=json.loads((ROOT/PARENT_LIBRARY).read_text())['contracts']
    inherited=deepcopy(old)
    for row in inherited: row['source']['sha256']=file_sha(ROOT/row['source']['path'])
    contracts=inherited+new_contracts()
    packet={'schema':'Theory257TechniqueLibrary-v2','parent':PARENT_LIBRARY,
       'parent_sha256':file_sha(ROOT/PARENT_LIBRARY),'contracts':contracts,
       'audit':validate_library(contracts,ROOT),'automatic_promotions':0,
       'new_scope':'eight main-reviewed recipes, including a corrected lax/strict split; no automatic target proof',
       'pre-evaluation_correction':'v1 first contract incorrectly also associated affine record P198; v2 retains only the actual relational record krr-e006'}
    install(LIBRARY,json_data(packet));install(BINDINGS,json_data(seed_bindings()))
    return packet


def reviewed_records(*, calibration_only=False):
    if calibration_only:
        return [json.loads(x) for x in (ROOT/'theory257-main-calibration.jsonl').read_text().splitlines()]
    path=ROOT/RECORDS
    if not path.exists():
        raise ValueError('full adjudication registry not yet published; explicitly select calibration_only for pilot')
    return [json.loads(x) for x in gzip.decompress(path.read_bytes()).decode().splitlines()]


class CampaignSearch:
    def __init__(self, *, calibration_only=False, atlas=ATLAS, grammar=GRAMMAR, coordinates=COORDS):
        start=perf_counter()
        self.index=GlobalMechanismIndex(ROOT,atlas_manifest=atlas,grammar_manifest=grammar,
           coordinate_meta=coordinates,reviewed_library=PARENT_LIBRARY)
        contracts=json.loads((ROOT/LIBRARY).read_text())['contracts']
        self.interfaces=ReviewedInterfaces(ROOT,reviewed_records(calibration_only=calibration_only),contracts,
           json.loads((ROOT/BINDINGS).read_text()))
        record_path='theory257-main-calibration.jsonl' if calibration_only else RECORDS
        self._artifact_pins={path:file_sha(ROOT/path) for path in
                             [atlas,grammar,coordinates,PARENT_LIBRARY,LIBRARY,BINDINGS,record_path]}
        self._campaign_pins={**self.index.coverage()['pins'],
                             **self.interfaces.source_versions(),**self._artifact_pins}
        self.initialization_seconds=perf_counter()-start
        self.calibration_only=calibration_only

    def pins(self):
        return deepcopy(self._campaign_pins)

    def _check_campaign_pins(self,state):
        self.interfaces._check_pins(state)
        for path,expected in self._campaign_pins.items():
            if state.get('source_versions',{}).get(path)!=expected:
                raise ValueError('state does not pin campaign input: '+path)
        for path,expected in self._artifact_pins.items():
            if file_sha(ROOT/path)!=expected:
                raise ValueError('campaign artifact changed; construct a new registry: '+path)

    @staticmethod
    def _round_digest(result):
        return digest({'state':result['state'],'portfolio':result['portfolio'],
                       'registry':result['campaign_registry_digest'],
                       'parameters':result['campaign_parameters'],
                       'source_versions':result['campaign_source_versions']})

    def _freeze_round(self,result,reviewed):
        result['campaign_registry_digest']=self.interfaces.registry_digest
        result['campaign_parameters']={'reviewed':reviewed,'portfolio_limit':4,'protected_slots':0}
        result['campaign_source_versions']=self.pins()
        result['campaign_freeze_digest']=self._round_digest(result)
        return result

    def adapters(self, reviewed):
        base=global_adapters(self.index)
        if not reviewed: return base
        # Preserve the existing services, replacing only its old contract
        # library with the source-reviewed union and provenance interface.
        return [x for x in base if x.name!='contract-proposal']+self.interfaces._adapters(
           allow_missing=True,limit=4,index_limit=128)

    def run(self,state,*,reviewed=True,round_id='Theory257-live'):
        self._check_campaign_pins(state)
        result=run_round(state,self.adapters(reviewed),round_id=round_id,
                         portfolio_limit=4,protected_slots=0)
        return self._freeze_round(result,reviewed)

    def feedback(self,first,event,*,reviewed=True,round_id='Theory257-live-feedback'):
        if first.get('campaign_registry_digest')!=self.interfaces.registry_digest:
            raise ValueError('feedback registry changed from the frozen campaign round')
        parameters={'reviewed':reviewed,'portfolio_limit':4,'protected_slots':0}
        if first.get('campaign_parameters')!=parameters:
            raise ValueError('feedback cannot switch the frozen campaign arm or budget')
        if first.get('campaign_source_versions')!=self.pins():
            raise ValueError('feedback campaign source versions changed')
        if first.get('campaign_freeze_digest')!=self._round_digest(first):
            raise ValueError('frozen campaign question/proposal state changed before feedback')
        self._check_campaign_pins(first['state'])
        if any(path in self._campaign_pins and version!=self._campaign_pins[path]
               for path,version in event.get('source_version_updates',{}).items()):
            raise ValueError('feedback cannot silently change a campaign source pin')
        result=feedback_round(first,event,self.adapters(reviewed),round_id=round_id,
                              portfolio_limit=4,protected_slots=0)
        self._check_campaign_pins(result['state'])
        return self._freeze_round(result,reviewed)

    def close(self): self.index.atlas.connection.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare',action='store_true')
    parser.add_argument('--state',type=Path)
    parser.add_argument('--record-query',help='Explicit operative-text terms; provenance only, no inferred construction')
    parser.add_argument('--record-id',action='append',default=[],help='Exact reviewed record ID')
    parser.add_argument('--output',type=Path)
    parser.add_argument('--calibration-only',action='store_true')
    parser.add_argument('--baseline',action='store_true')
    args=parser.parse_args()
    if args.prepare: print(prepare()['audit']);return
    if not args.state and not args.record_query and not args.record_id:
        parser.error('--state, --record-query or --record-id required unless --prepare')
    engine=CampaignSearch(calibration_only=args.calibration_only)
    try:
        if args.state:
            state=json.loads(args.state.read_text())
            result=engine.run(state,reviewed=not args.baseline)
        else:
            result=engine.interfaces.search_records(text=args.record_query or '',record_ids=args.record_id)
        if args.output:
            path=args.output.resolve()
            if not path.is_relative_to(ROOT): raise ValueError('output must be in this repository')
            install(str(path.relative_to(ROOT)),json_data(result))
        else: print(json.dumps(result,indent=2))
    finally: engine.close()


if __name__=='__main__': main()

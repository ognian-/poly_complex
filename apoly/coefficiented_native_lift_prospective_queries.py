#!/usr/bin/env python3
"""Work 2177: freeze answer-free queries and public capabilities."""
from __future__ import annotations
import argparse,hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2177-coefficiented-native-lift-prospective-queries/v1"
ARCHIVE="evidence/Coefficiented-native-lift-prospective-queries-v1.json"
PINS={
 'evidence/Coefficiented-native-lift-frontier-charter-v1.json':'3555db995c23b07e4e96ccdce726934a4bb89e9c7028479c956b16bb8f19325b',
 'evidence/Coefficiented-native-lift-synthesis-v1.json':'6adffebe205d7c40ee07d32e424a170a8c9f14f591956e6534b65fdb96baabdd',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

CAPABILITIES=(
 (2151,'CoefficientedCommaFibre',('comma','coefficient','variance','attachment')),
 (2152,'CellularLocalSystem',('transport','curvature','isotropy')),
 (2153,'FiniteDerivedTotalization',('double-complex','filtration','spectral-page')),
 (2154,'ExceptionalP1Recovery',('exceptional','realization','contraction')),
 (2155,'CoefficientedBeckChevalley',('base-change','Fubini','cartesian')),
 (2156,'CoefficientedResidualPacket',('comparison','cone','observer')),
 (2157,'ToricQuotientGroupoid',('stacky-fan','action','inertia')),
 (2158,'InertiaIndexSeparator',('Smith','stabilizer','coarse-ring')),
 (2159,'CoxQuotientPacket',('grading','irrelevant-open','support')),
 (2160,'StackySubdivisionResidual',('root-stack','exceptional','representation')),
 (2161,'Work2ObstructionComplex',('Work2','address','native-obstruction')),
 (2162,'Work2ResolutionCensus',('schema','path-shape','provenance')),
 (2163,'Work2MinimalRepair',('repair','rank-bound','free-extension')),
 (2164,'BGPRecollementCone',('BGP','Kan','outside-incidence')),
 (2165,'CoefficientedBGPObstruction',('lift-torsor','dual','sign-representation')),
 (2166,'UnifiedNativeLiftComplex',('kernel','cokernel','integral-lift')),
 (2167,'HomogeneousTaylorMorse',('Taylor','matching','acyclic')),
 (2168,'C5MinimalResolution',('Hochster','Betti','associahedron')),
 (2169,'ContractionHigherCells',('homotopy','gradient-path','proof-memory')),
 (2170,'ResolutionIndependentETP',('ETP','transfer','Hilbert-numerator')),
 (2171,'RectangularExponentResponse',('rectangular','stratum','Smith')),
 (2172,'LogCotangentCarrier',('cotangent','transpose','transitivity')),
 (2173,'RamificationFittingStrata',('Jacobian','Fitting','characteristic')),
 (2174,'ComplexPadicResponse',('complex','p-adic','principal-chart')),
 (2175,'CoefficientedResidualTransfer',('octahedron','composition','Tor')),
 (2176,'CoefficientedNativeSynthesis',('typed-cone','native-authority','global-relation')),
)
PROMPTS=(
 ('CNF01',('CoefficientedCommaFibre','ExceptionalP1Recovery'),'characterize geometric realization by coefficiented comma fibres','equal homology without realization'),
 ('CNF02',('ExceptionalP1Recovery','CoefficientedResidualPacket'),'determine a conservative finite exceptional-fibre packet','constant coefficient on contractible nerve'),
 ('CNF03',('CoefficientedBeckChevalley','CellularLocalSystem'),'extend coefficiented base change to finite cell diagrams','commuting noncartesian square'),
 ('CNF04',('FiniteDerivedTotalization','CoefficientedResidualTransfer'),'test derived Fubini under coefficient change','nonflat tensor'),
 ('CNF05',('StackySubdivisionResidual','ExceptionalP1Recovery'),'compare exceptional orbit and inertia coefficients','same coarse divisor with different root order'),
 ('CNF06',('ToricQuotientGroupoid','InertiaIndexSeparator'),'classify constructive index-to-inertia realization','same index with different action'),
 ('CNF07',('StackySubdivisionResidual','CoefficientedResidualTransfer'),'compose root forgetting and blowdown residuals','direct sum without connecting map'),
 ('CNF08',('Work2ObstructionComplex','Work2MinimalRepair'),'seek nonlinear native Work2 unit-exchange realization','zero abelian holonomy without source cell'),
 ('CNF09',('Work2ResolutionCensus',),'test source symmetry of the 49-519-561 path-shape triple','same shadow with distinct provenance'),
 ('CNF10',('BGPRecollementCone','CoefficientedBGPObstruction'),'extend support cone to guarded ambient mutation','outside arrow destroys sink or source'),
 ('CNF11',('CoefficientedBGPObstruction','LogCotangentCarrier'),'compare BGP lift and cotangent obstruction cones','equal kernel rank with different variance'),
 ('CNF12',('UnifiedNativeLiftComplex','ComplexPadicResponse'),'classify integral and derived native lift complexes','rational lift without integral lift'),
 ('CNF13',('HomogeneousTaylorMorse','ContractionHigherCells'),'compare distinct homogeneous Morse reductions','equal Betti table without chain equivalence'),
 ('CNF14',('HomogeneousTaylorMorse','CoefficientedResidualTransfer'),'test base change of Taylor contraction','prime specialization destroys unit condition'),
 ('CNF15',('C5MinimalResolution','ResolutionIndependentETP'),'recover cyclic associahedral structure from minimal resolution','basis permutation without cyclic address'),
 ('CNF16',('ResolutionIndependentETP','ContractionHigherCells'),'transfer multioperation ETP across contraction','raw cell-count observer'),
 ('CNF17',('RectangularExponentResponse','ResolutionIndependentETP'),'join rectangular response to factorization fibres','same Smith factors with different supports'),
 ('CNF18',('RamificationFittingStrata','CoefficientedResidualPacket'),'test Fitting control of residual local constancy','bad-characteristic rank collapse'),
 ('CNF19',('ComplexPadicResponse','ToricQuotientGroupoid'),'compare complex p-adic and stack inertia responses','common order without common matrix'),
 ('CNF20',('CoefficientedResidualTransfer','CoefficientedNativeSynthesis'),'extend cone transfer to nested relative folds','non-cone metric residual'),
 ('CNF21',('CoefficientedResidualPacket','LogCotangentCarrier'),'test relative degree as object-per-dimension cone semantics','regrading without suspension witness'),
 ('CNF22',('CellularLocalSystem','ExceptionalP1Recovery'),'couple differential and Stokes cells to exceptional coefficients','unoriented attachment'),
 ('CNF23',('CoefficientedBeckChevalley','FiniteDerivedTotalization'),'test finite measure pushforward coefficients','conditional or divergent integral'),
 ('CNF24',('CoefficientedNativeSynthesis','ResolutionIndependentETP','RectangularExponentResponse'),'seek a same-carrier cross-lineage theorem','shared vocabulary without same-carrier map'),
)

def build(write=False):
    capabilities=tuple({'work':w,'sort':s,'public_tokens':t} for w,s,t in CAPABILITIES)
    queries=tuple({'id':qid,'input_sorts':sorts,'request':request,'required_hostile_control':control,
                   'admissible_evidence':('general proof','exact finite construction','explicit counterexample','guarded criterion'),
                   'authority':'prospective query only'} for qid,sorts,request,control in PROMPTS)
    keys=set()
    def walk(x):
      if isinstance(x,dict):
        keys.update(x)
        for v in x.values():walk(v)
      elif isinstance(x,(tuple,list)):
        for v in x:walk(v)
    walk(queries)
    banned={'answer','adjudication','disposition','truth','score','rank','evidence_receipt'}
    public={x['sort'] for x in capabilities}
    checks={
      'two_parent_files_content_pinned':all(sha(p)==d for p,d in PINS.items()),
      'twenty_four_queries_frozen':len(queries)==24,
      'query_ids_consecutive':tuple(q['id'] for q in queries)==tuple(f'CNF{i:02d}' for i in range(1,25)),
      'twenty_six_public_capabilities':len(capabilities)==26,
      'all_input_sorts_public':all(s in public for q in queries for s in q['input_sorts']),
      'all_queries_have_hostile_control':all(q['required_hostile_control'] for q in queries),
      'all_accept_proof_and_counterexample':all('general proof' in q['admissible_evidence'] and 'explicit counterexample' in q['admissible_evidence'] for q in queries),
      'no_banned_answer_fields':not(keys&banned),
      'no_receipt_paths_in_capabilities':not any('evidence/' in str(c) for c in capabilities),
      'capabilities_only_expose_public_ports':all(set(c)=={'work','sort','public_tokens'} for c in capabilities),
      'search_authority_none':all(q['authority']=='prospective query only' for q in queries),
      'all_six_synthesis_lineages_queried':all(any(token in str(q) for q in queries) for token in ('Exceptional','Work2','BGP','Taylor','Rectangular','ResidualTransfer')),
      'orthogonal_legacy_frontiers_queried':all(any(token in str(q) for q in queries) for token in ('associahedral','object-per-dimension','Stokes','measure')),
      'cross_lineage_final_query':queries[-1]['id']=='CNF24' and len(queries[-1]['input_sorts'])==3,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      'contract':'coefficiented-native-lift-prospective-queries.md','capabilities':capabilities,'queries':queries,
      'consumer_allowlist':('query fields','public capability tokens','parent grammar productions'),
      'consumer_denylist':('native receipts','private checks','campaign outcomes','promotion labels','search ranks'),
      'search_power':'candidate visibility only',
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)


#!/usr/bin/env python3
"""Work 2210: freeze answer-free public capabilities and queries."""
from __future__ import annotations
import argparse,hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2210-nonlinear-coefficiented-descent-prospective-queries/v1"
ARCHIVE="evidence/Nonlinear-coefficiented-descent-prospective-queries-v1.json"
PINS={
 'evidence/Nonlinear-coefficiented-descent-synthesis-v1.json':'2efee9fe6842befe96e8734345b27054a736ade514dc114d304393d4d001da4d',
 'evidence/Finite-nonlinear-coefficiented-descent-theorem-v1.json':'3a21573fab9236552ff8084f1b1c338220dbf00cc969b6e6c4530843f1565f24',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
CAPABILITIES=(
(2185,'ConstructibleCoefficientDiagram',('sheaf','cosheaf','incidence','naturality')),
(2186,'FiniteDerivedSections',('totalization','cohomology','nonconservative')),
(2187,'ExceptionalCostalkRealization',('exceptional','P1','costalk','attachment')),
(2188,'ExitPathCoefficientCriterion',('exit','poset','realization','orientation')),
(2189,'FiniteDeformationGroupoid',('gauge','orbit','isotropy','tangent')),
(2190,'MaurerCartanTower',('bracket','quadratic','obstruction','Artin')),
(2191,'Work2TangentCarrier',('Work2','address','tangent','observer')),
(2192,'Work2QuadraticEnvelope',('quadratic','partition','higher','underdetermined')),
(2193,'BGPComponentObstruction',('BGP','orientation','component','restriction')),
(2194,'NonlinearNativeLiftPacket',('component','gauge','tangent','obstruction','residual')),
(2195,'RootCotangentInertia',('root','inertia','cotangent','prime','Smith')),
(2196,'QuotientTangentComplex',('quotient','Lie','stabilizer','deformation')),
(2197,'StackyLogResponse',('stacky','logarithmic','character','exceptional')),
(2198,'C5TaylorDGA',('Taylor','DGA','product','Leibniz')),
(2199,'HomotopyMultiplicationTransfer',('homotopy','transfer','Ainfinity','correction')),
(2200,'TwoContractionComparison',('matching','proof','comparison','multiplication')),
(2201,'MultiplicativeETPTransfer',('ETP','fold','cocycle','product')),
(2202,'DerivedTorResidual',('derived','base-change','Tor','nonflat')),
(2203,'DerivedFubini',('Fubini','Koszul','filtration','spectral')),
(2204,'RectangularTorFitting',('factorization','Fitting','Smith','prime','kernel')),
(2205,'EMLBranchDescent',('EML','branch','deck','Cech','macro')),
(2206,'EMLJetDescent',('EML','jet','Jacobian','Hessian','monodromy')),
(2207,'EMLDiscreteCalculus',('differential','integral','Stokes','curvature','dimension')),
(2208,'NonlinearCoefficientedSynthesis',('typed','lineage','residual','global')),
(2209,'FiniteNonlinearDescentTheorem',('theorem','guard','coarsening','receiver')),
)
PROMPTS=(
('NCD01',('ConstructibleCoefficientDiagram','FiniteDerivedSections'),'seek a conservative constructible coefficient observer','equal derived sections with unequal diagrams'),
('NCD02',('ExceptionalCostalkRealization','ExitPathCoefficientCriterion'),'characterize exceptional exit-path realization','same graded costalks with zero attachment'),
('NCD03',('FiniteDerivedSections','C5TaylorDGA'),'couple derived sections to coefficient products','same cohomology with unequal multiplication'),
('NCD04',('FiniteDeformationGroupoid','MaurerCartanTower'),'quotient a Maurer-Cartan locus by gauge','action that does not preserve the MC equation'),
('NCD05',('Work2TangentCarrier','Work2QuadraticEnvelope'),'seek a native Work2 quadratic operation','identical tangent with incompatible quadratic completions'),
('NCD06',('Work2QuadraticEnvelope','ExitPathCoefficientCriterion'),'order the Work2 higher-operation resolutions','compression partitions that do not refine'),
('NCD07',('BGPComponentObstruction','NonlinearNativeLiftPacket'),'combine BGP components with infinitesimal deformation','zero arrow scalar in a mixed orientation'),
('NCD08',('BGPComponentObstruction','QuotientTangentComplex'),'compare BGP and quotient-stack tangent complexes','equal ranks with different component guards'),
('NCD09',('RootCotangentInertia','MaurerCartanTower'),'compare root index with obstruction order','same rational tangent with different integral order'),
('NCD10',('ExceptionalCostalkRealization','StackyLogResponse'),'tensor exceptional coefficients with root inertia','coarse exceptional class without characters'),
('NCD11',('QuotientTangentComplex','RectangularTorFitting'),'localize quotient tangents by Fitting primes','discrete inertia with zero Lie algebra'),
('NCD12',('C5TaylorDGA','RootCotangentInertia','DerivedTorResidual'),'base-change the Taylor DGA through root coefficients','nonflat coefficient specialization'),
('NCD13',('HomotopyMultiplicationTransfer','TwoContractionComparison'),'compare higher maps of two Taylor contractions','same reduced product with different homotopy'),
('NCD14',('MultiplicativeETPTransfer','HomotopyMultiplicationTransfer'),'test resolution-independent multiplicative ETP','chain observer not annihilating boundaries'),
('NCD15',('HomotopyMultiplicationTransfer','DerivedTorResidual'),'compute Taylor transfer after nonflat base change','cancellation by a nonunit pivot'),
('NCD16',('DerivedFubini','C5TaylorDGA'),'combine derived Fubini with multiplication','unbounded or conditionally convergent totalization'),
('NCD17',('MaurerCartanTower','RectangularTorFitting'),'compare nonlinear obstruction and Fitting support','same tangent ranks with different quadratic equations'),
('NCD18',('EMLBranchDescent','FiniteDeformationGroupoid'),'form the gauge groupoid of EML branches','principal-branch value with erased deck action'),
('NCD19',('EMLJetDescent','ConstructibleCoefficientDiagram'),'realize EML jets as coefficient sections','identical jets on distinct logarithm sheets'),
('NCD20',('EMLBranchDescent','EMLJetDescent'),'characterize when an EML macro kills monodromy','raw EML cell with nonzero deck weight'),
('NCD21',('EMLDiscreteCalculus','EMLBranchDescent'),'transgress branch periods into Stokes curvature','unoriented or unfilled incidence cycle'),
('NCD22',('EMLDiscreteCalculus','QuotientTangentComplex','RootCotangentInertia'),'join object-per-dimension with stack cotangents','discrete stabilizer invisible to the tangent complex'),
('NCD23',('EMLBranchDescent','MultiplicativeETPTransfer'),'compare EML and ETP multiplicative folds','shared words without a common carrier map'),
('NCD24',('EMLJetDescent','Work2QuadraticEnvelope'),'use EML higher jets to constrain Work2 envelopes','analytic Hessian without source-native incidence'),
('NCD25',('DerivedTorResidual','EMLBranchDescent'),'compare Tor and branch residuals','equal ranks with different coefficient types'),
('NCD26',('NonlinearNativeLiftPacket','DerivedFubini','HomotopyMultiplicationTransfer'),'seek a compositional nonlinear residual-transfer law','direct sum without connecting operations'),
('NCD27',('FiniteNonlinearDescentTheorem','NonlinearCoefficientedSynthesis'),'extend the finite theorem beyond its laboratories','omitted domain flatness or component guard'),
('NCD28',('NonlinearCoefficientedSynthesis','FiniteNonlinearDescentTheorem'),'seek a same-carrier theorem across all seven lineages','lexical connectivity without typed maps'),
)
def build(write=False):
 caps=tuple({'work':w,'sort':s,'public_tokens':t} for w,s,t in CAPABILITIES)
 queries=tuple({'id':q,'input_sorts':s,'request':r,'required_hostile_control':h,
                'admissible_evidence':('general proof','exact finite construction','explicit counterexample','guarded criterion'),
                'authority':'prospective query only'} for q,s,r,h in PROMPTS)
 keys=set()
 def walk(x):
  if isinstance(x,dict):
   keys.update(x)
   for v in x.values():walk(v)
  elif isinstance(x,(tuple,list)):
   for v in x:walk(v)
 walk(queries);public={c['sort'] for c in caps};banned={'answer','adjudication','disposition','truth','score','rank','evidence_receipt'}
 checks={
  'parents_content_pinned':all(sha(p)==d for p,d in PINS.items()),
  'twenty_five_public_capabilities':len(caps)==25,
  'twenty_eight_queries_frozen':len(queries)==28,
  'query_ids_consecutive':tuple(q['id'] for q in queries)==tuple(f'NCD{i:02d}' for i in range(1,29)),
  'all_input_sorts_public':all(s in public for q in queries for s in q['input_sorts']),
  'all_have_hostile_controls':all(q['required_hostile_control'] for q in queries),
  'all_accept_proof_and_counterexample':all({'general proof','explicit counterexample'}<=set(q['admissible_evidence']) for q in queries),
  'no_banned_answer_fields':not(keys&banned),
  'capabilities_expose_only_public_ports':all(set(c)=={'work','sort','public_tokens'} for c in caps),
  'no_receipt_paths_exposed':not any('evidence/' in str(c) for c in caps),
  'search_authority_none':all(q['authority']=='prospective query only' for q in queries),
  'seven_lineages_crossed':all(any(token in str(q) for q in queries) for token in ('Work2','BGP','Taylor','ETP','EML','Root','dimension')),
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'contract':'nonlinear-coefficiented-descent-prospective-queries.md','capabilities':caps,'queries':queries,
  'consumer_allowlist':('query fields','public capability tokens','parent grammar productions'),
  'consumer_denylist':('native receipts','private checks','campaign outcomes','promotion labels','search ranks'),
  'search_power':'candidate visibility only',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

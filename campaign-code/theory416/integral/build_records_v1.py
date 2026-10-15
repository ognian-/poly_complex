from pathlib import Path
import json,hashlib,sys,os
sys.path.insert(0,str(Path(__file__).parent));from family_specs_v1 import FAMILIES
D=Path(__file__).parent
cache={}
def pin(p):
 p=str(p)
 if p not in cache:
  b=Path(p).read_bytes();cache[p]={'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
 return cache[p]
def save(n,z):(D/n).write_text(json.dumps(z,indent=2,ensure_ascii=False)+'\n')
op=json.load(open('campaign-code/theory416/root/opening/integral-history-portfolio-v1.json'));ci=op['complete_inputs'];port=json.load(open(ci['successor_test_portfolio']['path']))['tests'];own=op['ordinal_list']
def peer(k,receiver,statement,guard,remaining,next_test,paths):
 FAMILIES[k]=dict(receiver=receiver,statement=statement,guards=guard,remaining=remaining,next_test=next_test,evidence=paths,sources=[],effort=0,source_effort=0,peer_input=True)
peer('cable','Actual324-edge full cable operator domain and originalL2 norm.',
 'The new actual-domain endpoint boundary layersf_n haveL2 norm tending tozero, while rho(E00)f_n tends to a fixed nonzero cubic of squared norm1453903301/1600967592. Hence the same graph-star representation has no bounded original-L2 extension.',
 'Graph-Hilbert star realization remains completed; this obstruction concerns the specifiedrho and originalL2, not every possible action.',
 'Prescribed PF state, energy/generator, source action and a different bounded original-L2 intertwiner remain.',
 'Test a genuinely different bounded original-L2 action, or construct the requested state/energy map on the completed graph-Hilbert realization.',
 ['campaign-code/theory416/analytic/cable-l2-obstruction-output-v1.json'])
peer('sample','Same original noncommuting81-vertex bidomainB.',
 'Outward matrix exponential certificates prove a negative heat entry att=1/20 and all positive entries att=1/10,1/5,1,3. The sampletau=1/10 and its integer iterates are uniform-state Markov kernels. Strict positivity proves uniform stationarity is unique, obstructing retained-label identity to unequal40/41 PFpi.',
 'No positivity claim for every realt>=1/10, no sharp threshold and no all-time Markov generator for originalB.',
 'A nontrivial actual PF state map, physicalclock and positive-cone/dilation comparison remain.',
 'Construct the named state map and clock, or tighten the actual original heat-entry transition interval.',
 ['campaign-code/theory416/analytic/bidomain-sample-output-v1.json'])
peer('recorder','Original seven-rule recorder with actual full-history checkpoints; continuous-source bit and finite observer consumers.',
 'A validated full-history checkpoint reconstructs source state, work tape, head and exact recorder cost, then continues literal seven-rule execution. Changed operands/resourcecuts match uninterrupted complete checkpoints; a tampered checkpoint is rejected. Under an actualiid fair source, predictable fresh-bit allocation after an adapted stoppingtime has the required conditional product law; a peeking allocator gives7/8.',
 'Checkpoint validation is separately charged. Finite deterministic bits do not certify a law, and a.s.finite halting outputs are countable-valued. No native adaptive controller or infinite real-name stream is supplied.',
 'Native grammar comparison/branch/loop lowering, initialized iid physical source, arbitrary admitted tails, interval+fractional-tail confidence contract, genuine period observer and one physical clock remain.',
 'Compile the actual adaptive loop and predictable stream allocator into the fixed source table, retaining checkpoint/history and a supplied physical law.',
 ['campaign-code/theory416/analytic/recorder-resume-output-v1.json','campaign-code/theory416/analytic/adaptive-bitlaw-output-v1.json'])
peer('geometric','Original geometric cochain/period clients, distinct actual curve, abelian quotient and conductor producers.',
 'Current actual graphK2 equations retain all three2-torsion labels and a degree4 quotient, while2Theta fails descent and4Theta descends. The actual same-W degree2 conductor map retains cup/residue scaling. CM15 now has its actual Kummer surface equations but no cycle toX15; CM19 has actual genus9 quotient families which fail the originalE-linearity predicate.',
 'Actual degree, polarization, branch, coefficient and variance data do not identify the unspecified original Work2E. New quotient equations and rational period similarities cannot replace integral markings.',
 'Original marked Work2 cochain/deRham/cup map,134/312, fullNS8/index16 gluing, original367 ruling/elliptic-loop comparison and algebraic cycle adapter remain.',
 'Compare a named current quotient/isogeny map to the retained original integral cycles and Hodge Gram, including its degree and polarization; attempt the actual CM15 cycle on its now-explicit source.',
 ['campaign-code/theory416/geometry/mixed-graph-equations-output-v1.json','campaign-code/theory416/geometry/CM15-Kummer-equation-output-v1.json','campaign-code/theory416/geometry/CM19-genus9-quotients-output-v1.json','campaign-code/theory416/analytic/conductor-period-transfer-output-v1.json'])
peer('integral-peer','OriginalAS3/Witt receivers compared to actualC11,A5 andCM11 current producers.',
 'The actualCM11 seven-primary kernel selects eigenlines1,4. ActualC11 exterior-square first Bockstein ranks are0,2,1 at the three retained(iterate,level) pairs. ActualA5 Cartier hasa=1; two integralF4=-9 lattices witha=1 and2 expose the missing one-step marking. The actualAS3 rank6,a2 result cannot fill that rank4,a1 slot; prime7 kernel selection cannot manufacture embedded3-primary maps.',
 'Coefficient prime, dimension, grading, actual basis and source map must match. A smoothC11 two-term complex is not the singular initial-Witt derived cone.',
 'Embedded3-primary correspondence, AS3 integralF,V, Witt operator-closed cone, derived syntomic/PD and solid comparison maps remain.',
 'Supply an actual integral chain map and compare its Bockstein and cup, rather than matching ranks or scalar returns.',
 ['campaign-code/theory416/geometry/CM11-seven-evaluation-output-v1.json','campaign-code/theory416/geometry/C11-Bockstein-output-v1.json','campaign-code/theory416/geometry/A5-one-step-lattice-separator-output-v1.json'])
MAP={1:['work2','inverse','bidomain','sample','geometric'],2:['heisenberg','bogomolov'],3:['inverse','heisenberg','bogomolov','bidomain','sample','geometric'],4:['q8','boundary'],5:['signed'],6:['physical'],7:['physical','cable'],16:['heisenberg','bogomolov'],25:['boundary'],28:['boundary','bidomain','sample'],36:['physical'],37:['bidomain','sample','cable'],38:['inverse','heisenberg','geometric'],39:['inverse','signed','geometric'],40:['recorder'],42:['as3','integral-peer'],44:['recorder'],46:['heisenberg','bogomolov'],48:['witt','integral-peer'],53:['inverse','geometric'],54:['work2','inverse','bidomain','sample'],55:['work2','bidomain','sample','cable'],56:['bidomain','sample','recorder','cable'],58:['boundary','bidomain','sample'],60:['heisenberg','bogomolov','bidomain','sample'],61:['inverse','bidomain','sample','cable'],63:['physical','recorder'],66:['boundary','bidomain','sample'],67:['boundary','bidomain','sample'],72:['bidomain','sample','recorder'],73:['heisenberg','q8','boundary'],75:['bidomain','sample','recorder','cable'],79:['octic']}
assert sorted(MAP)==own
records=[]
for n,ks in MAP.items():
 fs=[FAMILIES[k]for k in ks];t=port[n-1];ev=[]
 for f in fs:
  for p in f['evidence']:
   pp=p if p.startswith('campaign-code/')else str(D/p)
   if pp not in[p['path']for p in ev]:ev.append(pin(pp))
 records.append(dict(id=f't416-integral-history-{n:02d}',ordinal=n,lane='integral-history',record_kind='scoped-result',actual_receiver=t['actual_receiver'],statement=' '.join(f['statement']for f in fs),construction=' '.join(f['statement']for f in fs),family_ids=ks,guards=[f['guards']for f in fs],remaining_operand=' '.join(f['remaining']for f in fs),next_exact_test=' '.join(f['next_test']for f in fs),evidence=ev,proof=pin(D/'derivations-v1.md'),authority_class='written-receiver-local-derivation-with-exact-computational-certificates',authority='advisory; source-dependent Witt quotient proof is separate from finite cyclic checks; no formal or native authority',source_ids=sorted(set(s for f in fs for s in f['sources'])),parent_commitment_ids=t.get('parent_commitment_ids',[]),full_current_test={'manifest':ci['successor_test_portfolio'],'json_pointer':f'/tests/{n-1}','full_record_preserved':True},completed_inputs='All root-qualified415 and earlier exact completed clauses are inputs. Only changed outputs here earn credit; repeated cup reconstruction and peer consumption earn zero duplicate execution credit.',current_qualifications=ci['mandatory_current_receiver_qualifications'],predecessor_producer_precedence=ci['predecessor_extra_current_producer_precedence'],full_parent_closed=False,full_original_predicate_closed=False,native_ports=[],native_composable=False,semantic_executable=False,root_adjudicated=False,automatic_promotions=0,root_adoption_required=True))
save('proposed-records-v1.json',{'schema':'Theory416IntegralHistoryProposedRecords-v1','records':records,'automatic_promotions':0})
save('family-receiver-passes-v1.json',{'schema':'Theory416IntegralHistoryFamilyReceiverPasses-v1','families':FAMILIES,'test_family_map':MAP,'automatic_promotions':0})
print('PASS33 receiver-local proposed records')

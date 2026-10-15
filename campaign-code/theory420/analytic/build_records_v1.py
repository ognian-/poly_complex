"""Current receiver mathematics; no promotions or inherited conclusions copied."""
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent
cache={}
def read(p):
 p=str(p)
 if p not in cache:cache[p]=json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
 return cache[p]
def pin(p):
 p=str(p);b=Path(p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def ref(p,ptr):return {'manifest':pin(p),'json_pointer':ptr,'full_record_preserved':True}
def deref(r):
 d=read(r['manifest']['path'])
 for k in r['json_pointer'].strip('/').split('/'):d=d[int(k)]if isinstance(d,list)else d[k]
 return d
def save(n,d):
 b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode();p=D/n
 if n.endswith('.gz'):
  with gzip.GzipFile(filename='',mode='wb',fileobj=open(p,'wb'),mtime=0)as f:f.write(b)
 else:p.write_bytes(b)
M={}
def add(k,files,result,residual,source=None):
 M[k]={'id':k,'evidence':[pin(D/f)for f in files],'new_receiver_local_result':result,'precise_missing_original_producer':residual,'source_mechanism':source,'automatic_promotions':0,'root_adjudicated':False,'native_composable':False}
add('npt',['npt-certificate-1-v1.json','npt-certificate-2-v1.json'],
'For the actual M27 directsum M27 conditional fixed algebra E=DR, the exact chain-rule and data-processing decomposition proves P>=D_E on all faithful states, hence source15902 alpha>=1/2. Two changed NPT mixtures retain trace, positivity and NPT, with P/D about2.629103 and P/(2D) about1.314552. The uniform-reference floor is a different objective.',
'Sharp conditional MLSI and global NPT/PPT-boundary optimization, conditional stationary point, all spatial variations, offdiagonal M54 reset and original smooth/Floer metric remain. The lower bound1/2 is not claimed optimal.', '2609.15902 conditional chain rule and alpha=P/(2D_E)')
add('mellin',['selected-laplace-output-v1.json'],
'The actual original k1,r2 Gamma-selected law now has a certified complex Laplace constructor for integer selection shapes1..4. N_a(s)=L(s)-sum_{j<a}(-1)^j L^(j)(s+1)/j! is evaluated by certified Gamma integrals and Bell jets; nine changed real/complex requests and five hostiles pass. Corrected419 complex Mellin remains an input.',
'The selected k1 four-node output is not the original unselected k2 observer family. Its original parameter adapter, whole density/score, general-shape complex Laplace extension, arbitrary precision and strip-boundary costs remain. Native admission is separate.', '2609.22952 Gamma integral and justified Fubini')
add('cable',['cable-generator-output-v1.json'],
'On the actual324-edge endpoint augmentation the original-energy form has Wentzell generator(-f_second,W_inverse(normal_derivative+B_transpose_B trace)); the star metric gives its explicitly conjugated generator. On the ORIGINAL L2 domain, balanced cubic endpoint spikes tend to0 while actual rho(E00) tends to a nonzero vector of squared norm1453903301/1600967592: the action is not closable.',
'The changed completion does not realize the original L2 action or original energy generator. Minimal compatible augmentation, original state/energy identification, full source-group action, actual AF graph embedding and one physical clock remain.')
add('af',['af-central-action-output-v1.json'],
'All nine actual central PF masses are pairwise unequal, checked by36 exact algebraic comparisons. Every PF-state-preserving normal automorphism fixes all nine central projections; no such action can be center-ergodic or phase-transitive. This blocks that specific source01460 minimal/simple AF adapter.',
'Phasewise weaker F2 amenability is not obstructed. Actual graph/recorder mixed-length overlap embedding, free/minimal source hypotheses on an appropriate receiver, original cable/PF state and physical clock remain. Changing central masses changes the receiver.', '2610.01460 free H-minimal Cantor/simple AF hypotheses')
add('quantum',['infinite-initial-production-output-v1.json','npt-certificate-1-v1.json'],
'On the actual81 PF head tensor Gamma-Haar diagonal with bounded DX flips, h=product(1+r_k/(k+1)) is a faithful normal finite-entropy state. Its initial right entropy dissipation is infinite: finite marginals give P_N>=log4 sum k/(k+1)^2. Thus finite entropy alone cannot provide finite initial production. Finite conditional source MLSI has the new explicit lower bound.',
'Absolute continuity and locally integrable dissipation, positive-time regularization, uniform logarithm/generator bounds on the full normal quantum receiver and singular-state treatment remain. Infinite initial production does not disprove absolute continuity or positive-time smoothing.', '2609.15902 conditional chain rule and data processing on changed infinite receiver')
add('clock',['coupled-clock-defect-output-v1.json'],
'Even after changing tail clock by c=264/185 to remove the old uncoupled defect, the actual D² coupling leaves(RJ-cJR) tensor sum2^-n(I-X_n). All6561 entries are nonzero; four distinct ratios occur. Since c is outside{1,4,1/4}, RJ=cJR forces J=0. A scalar head-independent tail repair also fails.',
'Nonproduct/full-information comparison, different coupling with explicit original maps, geometric marking and actual physical clock remain. This rejects only the stated marked tensor and scalar-tail comparison.')
add('bits',['fair-recorder-gamma-output-v1.json'],
'The actual new fixed64-instruction fair machine supplies G6,selection5,V0(4),X0(3) bits from one disjoint source-index set. A monotone endpoint Gamma/GEM adapter certifies selection ACCEPT, stable under every positive tail continuation. The single-source stream law follows under one external iid tape premise and the proved countably fair schedule.',
'Physical iid source and clock, effective two-sided stopping for arbitrary infinite selected inputs, and native composition/admission remain. Countably fair finite machine compilation and single disjoint source allocation are now supplied; deterministic prefixes alone do not create iid randomness.')
add('witt',['witt-positive-differential-output-v1.json'],
'For actual A=F3[t,e]/e10 to B=F3[t,d]/d27,e maps d³, the positive differential kernel is(e9)A dt directsum A/(e9)de. For x=t e9, dx=e9dt is nonzero and F^k dV^k(x)=dx, proving nonzero positive Witt-kernel classes at every length. The de generator is not obtained from the coefficient kernel alone;133 exact checks pass.',
'Full positive-degree de Rham-Witt quotient presentation and relations, all F,V,R,d closure, PD/Nygaard/solid comparison and original smooth AS3 deck/cup marking maps remain. The singular kernel is not the smooth geometric crystal.', 'Hesselholt odd-prime Witt-complex axiom FdV=d')
add('observer',['observer-uniform-truth-output-v1.json'],
'Using only corrected419 preconditioned Gaussian guard v3, the original four-observer nonlinear inverse now holds uniformly for true parameters within delta=r/16 and raw bias<=1e-15: estimate error relative to the true parameter is <=2(rho+N*b), failure<=8e^-18. Both anisotropic covariance models pass; the full-radius hostile fails.',
'Original continuous density score/Fisher/RKHS, global81-chart image selection/injectivity and the selected-Gamma to original four-observer parameter map remain. Observation Fisher is not the original density or geometric metric.')
add('metric',['prym-hodge-metric-output-v1.json'],
'For actual compact NS holomorphic deck maps, conformal invariance of Hodge star on1-forms gives a genuine harmonic positive metric for which the actual Haar means and Prym details are orthogonal. The rational averaged matrix is positive but fails(J_inverse M)^2=-I, so it is not silently called the Hodge metric.',
'Explicit98-dimensional period/Hodge-star matrix and original Work2/K3/octic cochain/de Rham/cup transport remain. Existence of the actual geometric Hodge metric does not provide those explicit operators or identify the distinct marked lattices.')
add('period',['fermat-hodge-weights-v1.json','octic-gram-review-v1.json'],
'The actual Fermat differentials have exact norm ratio H(v1)/H(v3)=2 by a complex Gamma/Beta integral and duplication. With |d|²=sqrt2 the two components of the degree16 pullback have equal norm8 times the elliptic norm. Independent graded cup, four selected tensor and dyadic projector review gives constructed octic Gram12288I2 and M_transpose M=128I with dyadic entries, reducing marking to eight signed Hadamard matrices before the actual automorphism restriction.',
'The remaining oriented signs must select the original marked classes; full24 integral/Pham normalization, saturation, bad fibers and general height/precision reconstruction remain. Original Work2/NS18/84/134 and same-W global Cech/Ext maps remain separate.', '2609.22952 Gamma/Fubini mechanism adapted to actual complex Fermat norm')
# Current peer mechanisms are consumed as actual inputs, with no independent implementation credit.
def peeradd(k,path,result,residual):
 M[k]={'id':k,'evidence':[pin(path)],'new_receiver_local_result':result,'precise_missing_original_producer':residual,'source_mechanism':None,'peer_execution_credit':0,'automatic_promotions':0,'root_adjudicated':False,'native_composable':False}
peeradd('physical','campaign-code/theory420/integral-history/physical-full-quadratic-v1.json',
'The actual constant-cubic-leading D(t) branch excludes ALL quadratic modes a0+a2*r²+a3*r³: q3 yields the full B, q2 the Euler solution C with log degree<=1, and q1 has uncancelled144D² log²r. Thus the former a2/a3 subcase is no longer a missing operand on this branch.',
'Radially nonconstant cubic leading D(r,t), including fractional r^(3/2) with nonzero quadratic modes, higher or nonpolynomial y degree, all original12 endpoint data and physical clock remain. No unrestricted flow nonexistence follows.')
peeradd('boundary','campaign-code/theory420/integral-history/boundary-full-words-v1.json',
'Actual rational GL3(Q2) full word products and inverses now have a compatible cylinder Gram constructor with depth N>=1+v2(det B). Eight mixed g/shear words give56-by56 Gram rank16 on112cells and actual shear cross-defect rank3; the compatible full-word system supplies the cyclic unitary group orbit.',
'The original ordered rank3 building and its retained metric/labels, PF state and physical clock comparison remain. The old second-generator/common-unitary missing clause is supplied on the actual boundary receiver, not on those other original receivers.')
# Current donor changes are subsequent consumer passes.
def join(k,path,result,residual=''):
 M[k]['evidence'].append(pin(path));M[k]['new_receiver_local_result']+=' '+result
 if residual:M[k]['precise_missing_original_producer']+=' '+residual
join('bits','campaign-code/theory420/integral-history/fair-recorder-v1.json','Current peer machine has8 states and64 instructions, unbounded internally generated triangular scheduling, all seven recorder rules, and resume checks.')
join('metric','campaign-code/theory420/root/ns-radical-marking-output-v1.json','Current radical fields on E:p³-s³=2 match all144 retained initial blocks; the genus1/5/13/25/49 quotient tower is now explicit and marked, so holomorphic quotient functoriality applies to these actual maps.')
join('period','campaign-code/theory420/root/octic-phase-reduction-output-v2.json','The actual rho_q action reduces the eight matrices to four M=8[[epsilon,-eta],[eta,epsilon]]. Under column convention the inverse is v0=(epsilon*C0-eta*C1)/16,v1=(eta*C0+epsilon*C1)/16; two oriented pairing signs remain.')
join('period','campaign-code/theory420/geometry/same-W-algebraic-output-v1.json','Actual same-W finite branch summands are now untruncated algebraic etale factors with explicit reciprocal and connection.','Other charts, six nonfree stalks, global Cech/Ext and semiregularity are not completed by the finite branch algebra.')
join('witt','campaign-code/theory420/geometry/hyperelliptic-adaptive-output-v1.json','Current smooth A5/J7 adaptive precision mechanism is consumed as a separate geometric crystal receiver.')
per={8:['physical','observer','mellin','bits'],9:['npt','quantum','cable','clock'],10:['af','cable','quantum','boundary'],11:['physical','bits'],12:['cable','clock','physical'],13:['observer','mellin','bits'],14:['observer','physical','mellin','bits'],26:['witt'],27:['witt'],30:['physical','quantum','clock'],34:['af','quantum'],35:['quantum','clock','metric'],41:['observer','mellin','bits'],45:['npt','quantum'],49:['observer','physical','mellin','bits'],52:['period','quantum','physical'],59:['cable','boundary','clock'],62:['af','quantum','boundary'],64:['af','cable','observer','mellin','bits'],65:['physical','quantum','clock','metric','bits'],70:['quantum','clock','metric'],71:['af','physical'],74:['af','boundary'],84:['period','metric'],85:['period','metric']}
opening=read('campaign-code/theory420/root/opening/analytic-portfolio-v1.json');assert set(per)==set(opening['ordinal_list']);tests={deref(r)['ordinal']:deref(r)for r in opening['tests']}
save('mechanism-comparisons-v1.json',{'schema':'Theory420AnalyticMechanismComparisons-v1','mechanisms':M,'automatic_promotions':0})
records=[]
for n,ms in per.items():
 t=tests[n];result=' '.join(M[k]['new_receiver_local_result']for k in ms);residual=' '.join(M[k]['precise_missing_original_producer']for k in ms);ev=list({p['path']:p for k in ms for p in M[k]['evidence']}.values())
 records.append({'id':f't420-analytic-{n}','ordinal':n,'test_ordinals':[n],'title':M[ms[0]]['new_receiver_local_result'].split('.')[0],'actual_receiver':t['actual_receiver'],'statement':result,'construction':result,'changed_receiver_local_result':result,'remaining_operand':residual,'new_remaining_operand':residual,'remaining':residual,'missing_registered_producer':residual,'next_exact_test':residual,'frozen_next_exact_test':t['next_exact_test'],'semantic_family_ids':ms,'evidence':ev,'evidence_paths':[p['path']for p in ev],'source_action_ordinals':t['source_action_ordinals'],'full_test_ref':opening['tests'][opening['ordinal_list'].index(n)],'full_original_guards_ref':t.get('full_inherited_question_and_guards_ref',opening['tests'][opening['ordinal_list'].index(n)]),'completed_inputs_not_replayed':True,'changes':[{'lineage':k,'new_producers':M[k]['evidence']}for k in ms],'authority_class':'written-receiver-proof-and-exact-or-certified-interval-computation','authority':{'written_derivation':True,'exact_or_interval_computation':True,'native_composable':False,'Lean':False,'root_adjudicated':False},'root_adjudicated':False,'root_adjudication_required':True,'automatic_promotions':0,'native_composable':False,'semantic_executable':False,'native_ports':[],'full_parent_closed':False})
save('proposed-records-v1.json',{'schema':'Theory420AnalyticProposedRecords-v1','records':records,'root_adjudication_required':True,'automatic_promotions':0})
save('per-test-results-v1.json',{'schema':'Theory420AnalyticPerTest-v1','tests':[{'ordinal':r['ordinal'],'actual_receiver':r['actual_receiver'],'substantive_current_pass':ref(D/'proposed-records-v1.json','/records/'+str(i)),'completion_status':'partial; original compound predicate remains pending'}for i,r in enumerate(records)],'automatic_promotions':0})
print('WROTE',len(records),'actual current records')

from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent
R=Path('campaign-code/theory398')
def read(p): return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,o):
 o.setdefault('automatic_promotions',0);(D/n).write_text(json.dumps(o,indent=2,sort_keys=True)+'\n')
T={r['ordinal']:r for r in read(D/'proposed-records-v1.json')['records']}
A=read(R/'root/assignment-integral-history-v1.json')
# New discovery families and each separately guarded next consumer. These are advisory proposals.
G=[
 ('full-projective-cover-syzygy',4,[4,38,67,73,74],'sl2-full-projective-extension-v1.json','Use the actual projective cover and seven-dimensional cocycle; test full Fox lifts and preserve the failure of positive/state interpretation.'),
 ('integral-h2-gluing-and-coherent-reduction',4,[4,5,25,38,48,73],'h2-full-lattice-decomposition-v1.json','Compare the index-five integral gluing and actual Smith homotopy-coherent action; construct full group-ring conjugation data before strict action claims.'),
 ('noncyclic-q8-third-homology',4,[4,16,25,53],'q8-normalized-bar3-v1.json','Evaluate the actual ten-term bar cycle in the coefficient transgression; retain the global-image theorem separately from an explicit coefficient representative.'),
 ('relative168-166-higher-cell-completion',37,[2,3,7,16,37,38,39,42,46,55],'relative-lower-kernel-cell-completion-v1.json','Construct the actual common AW/singular diagonal and original historical attachment on the changed relative cell receiver; preserve loss of old Heisenberg H1.'),
 ('integral175-sphere-signed-powers',46,[2,3,16,46,51,66,73],'integral-extra-sphere-power-extension-v1.json','Construct all-character fibre transports and compare the retained integral sphere splitting with the original fine cup and metric.'),
 ('history-arithmetic-product-and-conduche-failure',53,[4,6,16,38,40,44,53],'history-action-arithmetic-product-v1.json','Use the retained arithmetic isotropy and full history arrows in an original recorder/clock interface; reject unique factorization because there are 35 intermediate histories.'),
 ('central-full-orbit-distribution',54,[1,7,54,55],'central-complete-orbits-v1.json','Use the completed full count and stabilizer strata to construct adjacent wall/facet transition maps and compare marked metric choices.'),
 ('native-stopped-ternary-product',6,[6,40,44,49,53,65,70],'native-stopped-ternary-v1.json','Use later disjoint digits and external diffuse tail conditional on the actual stopping rule; supply the original physical clock/force rather than treating instruction count as time.'),
 ('charged-scalar-pf-cover-transfer',58,[10,12,28,34,58,59,62,67,74],'heisenberg-scalar-pf-transfer-v1.json','Compare the full charged smooth algebra, anisotropic closed operators and positive transfer with an actual original state/core map; no inverse onto the noncommutative PF algebra.'),
 ('equivariant-period-energy-defect',55,[7,35,52,55,56,60,61,72],'original-period-symmetry-obstruction-v1.json','Construct an eligible graph, nonlocal or vector-valued marked energy; distinguish an equivariant period normalization from arbitrary representatives and from root scalar-flux hypotheses.'),
 ('full-witt-coefficient-operators',48,[27,48,66],'witt-full-coefficient-fvr-v1.json','Construct initial differential or derived Witt operators on the actual singular ring; compare the full insertion cone while retaining its H1 and failed same-row Frobenius.'),
 ('translated-prime5-coset-duality',42,[3,42,46,47,69],'prime5-translated-coset-marking-v1.json','Compare the explicit CM-compatible level basis and translated labels to chosen Betti/etale cup pairings; retain the index81 lattice distinction at ell3 and separate characteristic3 Tate.'),
 ('arithmetic-character-chow-frobenius-detail',4,[4,15,17,31,47,50,57,66,68,69],'arithmetic-chow-character-v1.json','Compute further eligible character-to-cycle consumers and norm/detail projectors. This torsion quotient dies rationally and does not supply full SL2-equivariance, physical rank10 state or characteristic-zero CM15 H1.'),
 ('prescribed-periodic-force-resolvent',36,[6,28,30,36,40,52,58,65],'prescribed_periodic_force_v1.json','Compare the same closed heat/Gamma resolvent and prescribed force to an eligible nontrivial period map; the present period map is identity and has no Bernoulli entropy.'),
 ('signed160-relations-faithful220-truncation',5,[5,16,38,43,73],'signed-next-relations-v1.json','Extend the integral syzygy action to the next degree and actual geometric primitive/torsion receiver; retain the truncation and noncommutative coefficient signs.'),
 ('changed-valued-stars-noncommuting-toric-gauge',25,[25,38,51],'toric-noncommuting-chart-transitions-v1.json','Construct a globally equivariant building domain or explicit coherent partial action and compare the actual toric frame; noncommuting gauges alone are a split bundle.')]
rows=[]
for id,n,cons,evidence,nxt in G:
 r=T[n];rows.append(dict(id='t398-'+id,origin_test=n,statement=r['statement'],guards=r['guards'],evidence=[pin(D/evidence)],source_provenance=dict(original_test=r['original_current_test'],fresh_source_windows=pin(D/'fresh-source-read-windows-v1.json')),next_consumers=[dict(test_ordinal=c,question=nxt,original_predicates_retained=True,whole_parent_closed=False)for c in cons],authority='Advisory discovery; root and fresh review decide admission',automatic_promotions=0))
write('new-discoveries-and-consumers-v1.json',dict(schema='Theory398IntegralNewDiscoveries-v1',count=len(rows),rows=rows,not_independent_experiments_per_consumer=True))
co=[]
for n,ls in A['cross_lane_source_consumers'].items():
 for x in ls:
  n=int(n);r=T[n]; fs=[]
  if x['ordinal']==31:
   fs=['geometry/k3-eligible-elliptic-donor-v1.json'];result='The changed geometric donor supplies actual algebraic Hodge correspondences on its own K3 product receiver. Our completed degree3 marked cells remove a topological capacity mismatch, but neither construction identifies the original affine/log H1 or filtered four-branch map.'
  elif x['ordinal']==9:
   fs=['root/integral-linking-retract-v1.json'];result='The root retained splitting is now integral on the actual marked chain receiver. Our signed-power extension consumes it on the split CW model. It does not replace the distinct original Cartier connecting map, metric or fine cup by chain homology.'
  elif x['ordinal']==14:
   fs=['analytic/native-force-output-v1.json'];result='The same stopped native product law supplies the analytic carry/numerator receiver. Our separately prescribed periodic force has an actual closed resolvent and identity period map. Neither is the original open-strip force/physical clock.'
  else:
   fs=['analytic/chart-heat-output-v1.json'];result='The changed analytic chart calculation uses the inverse Jacobian metric convention. Our actual invariant period energy has a rank71 equivariant normalization defect; the local chart does not supply the global 85-mark mass and closed core.'
  co.append(dict(consumer_test_ordinal=n,source_action_ordinal=x['ordinal'],primary_owner=x['primary_owner'],source_record=x,changed_result=result,remaining_operand=r['remaining_operand'],next_exact_test=r['next_exact_test'],evidence=[pin(R/f)for f in fs]+r['evidence'],new_execution_credit=0,original_predicate_closed=False))
write('cross-lane-source-consumers-v1.json',dict(schema='Theory398IntegralCrossLaneSources-v1',count=len(co),rows=co))
feedback=[]
for q,name in zip(read(D/'backend-followup-question-freeze-v1.json')['queries'],['projective','diagonal','history','witt']):
 p=D/('backend-query-'+name+'-v1.json');o=read(p);matches=[]
 if 'libraries' in o:
  for lib in o['libraries']:
   for m in lib['mechanisms']['matches']:
    matches.append(dict(id=m['mechanism_id'],paper_id=m['paper_id'],statement=m.get('source_claim',''),guards=m.get('guards',[]),anchors=m.get('anchors',[]),status='Source-scoped successor candidate; original proof and exact receiver hypotheses must be read before further construction. No execution credit from this retrieval.'))
 else:
  matches=[dict(id=m['id'],cheapest_falsifier=m['record'].get('cheapest_falsifier'),status='Reviewed written retrieval only; no callable service, receiver scope or missing operand inferred.')for m in o['result']['reviewed_frontier']['matches']]
 feedback.append(dict(question=q,proposal='Compare returned mechanisms to the new receiver and preserve every guard before a successor constructor.',probe=pin(p),matches=matches,feedback=('Broad lexical ranking returns old CM15 and mixed lineage records; this is low precision for the actual modular extension. Use the current exact extension matrices and source20 group presentation for the next full Fox test.'if name=='projective'else 'Old relative power and retained splitting records preserve coefficient-character and higher-diagonal guards. The new integral SDR changes the chosen splitting, not the source-specific fine cup.'if name=='diagonal'else 'The Conduche card confirms that unique factorization is an actual input; the 35-history projection fails it. Markovization/stopping candidates become separate guarded successor questions, including relative entropy and no hidden independent random input.'if name=='history'else 'The source Witt Euler identity needs smooth proper geometry, finite generation and semilinearity; our singular ring coefficient operators do not supply them. The graded contraction source supplies a useful weight/Cartier hostile control, not missing initial forms.'),chosen_next_constructor=None,automatic_promotions=0))
write('backend-followup-feedback-v1.json',dict(schema='Theory398IntegralBackendFollowup-v1',freeze=pin(D/'backend-followup-question-freeze-v1.json'),rows=feedback,initial_search_was_document_index=True,late_search_not_misrepresented_as_initial=True,all_returned_candidates_retained=True))
# Extend the assembled packet without changing the original complete receiver handoff.
p=D/'advisory-packet-v1.json';o=read(p)
for k,n in [('new_discoveries','new-discoveries-and-consumers-v1.json'),('cross_lane_source_consumers','cross-lane-source-consumers-v1.json'),('backend_followup','backend-followup-feedback-v1.json')]:o[k]=pin(D/n)
write(p.name,o)
p=D/'successor-proposals-v1.json';o=read(p);o['new_discoveries_and_all_consumers']=pin(D/'new-discoveries-and-consumers-v1.json');o['all_cross_lane_source_consumers']=pin(D/'cross-lane-source-consumers-v1.json');o['search_reopened_candidates']=pin(D/'backend-followup-feedback-v1.json');write(p.name,o)
p=D/'advisory-packet-v1.json';o=read(p);o['successor']=pin(D/'successor-proposals-v1.json');o['adjoint_simplicity']=pin(D/'adjoint-simplicity-v1.json');o['replay_instructions']=pin(D/'REPLAY.md');write(p.name,o)
print('finalized',len(rows),'new discovery families',len(co),'cross-lane source consumers',len(feedback),'actual backend follow-ups')

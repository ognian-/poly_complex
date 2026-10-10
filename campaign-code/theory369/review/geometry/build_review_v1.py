from pathlib import Path
import json,hashlib,datetime
P=Path(__file__).parent;G=Path('campaign-code/theory369/geometry')
def pin(p):
    b=Path(p).read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
ad=json.loads((G/'advisory-candidates-v1.json').read_text())
feedback=json.loads((G/'complete-adapter-feedback-v1.json').read_text())
assert len(ad['candidates'])==9 and len(ad['accepted_pending_followup_leads'])==10
controls=json.loads((P/'independent-controls-v2.json').read_text())
checked=[]
for c in ad['candidates']:
    for expected in c['proof_pins']:
        actual=pin(expected['path']);assert all(actual[k]==expected[k]for k in('bytes','sha256'))
        checked.append(actual)
# Verify literal selected source anchors against their actual mirrored files.
selection=json.loads((G/'selected-source-before-construction-v1.json').read_text())
cache={};anchors=0
for action in selection['source_actions']:
    for passage in action['passages']:
        a=passage['anchor'];path=a['path']
        if path not in cache:cache[path]=Path(path).read_bytes()
        b=cache[path];assert hashlib.sha256(b).hexdigest()==a['sha256']==passage['verified_sha256']
        assert b.decode().splitlines()[a['start_line']-1:a['end_line']]==passage['literal_lines']
        anchors+=1
follow=json.loads((G/'CM11-followup-exact-source-v1.json').read_text())
fs=follow['source'];fb=Path(fs['path']).read_bytes()
assert len(fb)==fs['bytes']and hashlib.sha256(fb).hexdigest()==fs['sha256']
for a in follow['anchors']:
    assert fb.decode().splitlines()[a['start_line']-1:a['end_line']]==a['literal_lines'];anchors+=1
corrections=[
 {'id':'369-geometry-cohomology-versus-homology','required':'Use H^0=Z,H^1=Z²,H^2=Z²⊕Z/2,H^3=Z for the Gysin calculation. Homology has H_1=Z²⊕Z/2,H_2=Z². Preserve the distinction in the PD inverse-action claim.','affected_candidates':[ad['candidates'][1]['candidate_id']]},
 {'id':'369-geometry-swapped-labels-same-chamber','required':'Vertex exchange changes the labelled polarization q but both q=(1/3,-1/3) and its swap lie in the same stability chamber. The stable multidegree stays(0,0), and exchange induces factor permutation on A×A. Preserve labels; do not claim a chamber change or obstruction to this self-action.','affected_candidates':[ad['candidates'][5]['candidate_id']]},
 {'id':'369-geometry-Schubert-cell-versus-open-chart','required':'The original modp² test holds the RREF Schubert cell fixed. Its failures are cell-bounded. A true Grassmann lift varies all9nonpivot entries. Full-chart reconstruction recovers2additional outside-directrix F3 mod9 lifts; all4outside-directrix F3 seeds lift. F2 outside count remains3; the F3 directrix seed fails in the full chart.','affected_candidates':[ad['candidates'][6]['candidate_id']],'new_exact_evidence':pin(P/'independent-controls-v2.json')}
]
math=[
 ('accept_scoped_written_construction','Lattice and divisor-sheaf directions, fullPic Chow relation and retained spin-torsor translation reconstruct. Keep arithmetic/native/metric obligations open.'),
 ('accept_with_cohomology_notation_correction','Gysin and inverse-PD torsion action reconstruct; complex centering kills an integral Z/2class only after coefficient extension. Smooth gauge is not the normalized algebraic map.'),
 ('accept_scoped_topology_and_source_application','Actual signed inversion/retraction and relative pi2/Maslov4 reconstruct. The b=0 theorem application remains source-scoped under its cited Floer foundations, without native response/count/continuation.'),
 ('accept_scoped_universal_obstruction','Negative-section intersection excludes any effective klt logFano boundary on this named ruled surface, and fails ample support. Other compactifications remain open.'),
 ('accept_scoped_algebraic_construction','Actual primitiveK11 carrier, graph-divisor Chow relation, four maps and CH²kernel pushforward reconstruct with190paired supports. No fullHodge/KS/cubic target or physical integral marking supplied.'),
 ('accept_product_gluing_with_chamber_correction','Actual proper fine Jacobian and universal rigidified gluing reconstruct. Correct the chamber assertion: the factor-swap acts on the same stable product while changing retained labels. Genus2 original tests remain open.'),
 ('accept_inventory_correct_and_extend_lifting','Literal finite inventory and old cell-bound tests independently agree. Admit full-open-chart correction:3outside F2 and4outside F3firstorder lifts, not2outside F3. Preserve all failures with their exact domains.'),
 ('accept_bounded_computation_and_arithmetic_identity','Rank5 and four algebraic reflection ratios reconstruct. FullHodge torus/divisor generation and arithmetic twist descent remain pending; no spectralGamma/RDIC transport.'),
 ('accept_scoped_full_local_jet','Independent truncated-time polynomial composition proves full genericF1/F2lower terms; actualWeierstrass derivatives and forwardlambda variance reconstruct. NativeEML/physicalperiod/globalresponse/Hodge-target adapters remain pending.')
]
records=[]
for c,(rec,why)in zip(ad['candidates'],math):
    records.append({'candidate_id':c['candidate_id'],'full_original_advisory_preserved':c,'recommendation':rec,
        'receiver_local_reason':why,'required_corrections':[x['id']for x in corrections if c['candidate_id']in x['affected_candidates']],
        'derivation':pin(P/'reconstruction-v1.md'),'all_original_guards_and_remaining_operands_retained':True,
        'original_parent_completion_recommended':False,'native_port_admission_recommended':False,
        'root_manual_adjudication_required':True,'automatic_promotions':0})
lead_records=[]
for lead in ad['accepted_pending_followup_leads']:
    r={'full_original_lead':lead,'status':'pending','retained_without_drop':True,'root_manual_adjudication_required':True}
    if lead['id']=='369-frontier-cubic329-Hensel-trees':
        r['current_corrected_test']='Continue all3outside-directrix F2mod4 seeds and all4outside-directrix F3mod9 seeds in FULL9direction Grassmann charts. Preserve the fixed-cell historical results, full-chart failures, infiniteHensel/ramification/algebraic-closure/characteristic0 and marked class-residual guards.'
    if lead['id']=='369-frontier-genus10-marked-gluing-and-native-cycle-pairing':
        r['current_corrected_test']='Retain labelledpolarization and rigidification, while testing the actual factorpermutation self-action on the same stability chamber. Compute marked cycles; execute originalgenus2same-stack pairing separately.'
    lead_records.append(r)
newseeds=[x for x in controls['full_open_Grassmann_chart_lifts']if x['good']and not x['fixed_cell_good']]
assert len(newseeds)==2 and all(x['p']==3 and x['pivots']==[0,1,3]for x in newseeds)
seed_packet={'schema':'Theory369CorrectedGrassmannSuccessorSeeds-v1','status':'FOR_ROOT_ADJUDICATION',
    'literal_receiver':pin('theory329-scroll-receiver.json'),'directrix_mark_source':pin('campaign-code/theory366/geometry/literal329-diagonal-plane-proof-v1.md'),
    'old_fixed_cell_evidence_preserved':pin(G/'finite329-firstorder-lifting-receipt-v1.json'),
    'full_open_chart_evidence':pin(P/'independent-controls-v2.json'),'two_new_mod9_seeds':newseeds,
    'all_full_chart_lifts':[x for x in controls['full_open_Grassmann_chart_lifts']if x['good']],
    'remaining':'Higher Hensel equations, ramified lifts, actual characteristic-zero planes, geometric plane inventory, and class residual outside V remain pending.',
    'native_ports':0,'automatic_promotions':0}
(P/'corrected-Grassmann-successor-seeds-v1.json').write_text(json.dumps(seed_packet,indent=2)+'\n')
review={'schema':'Theory369FreshSkepticalGeometryReview-v1','status':'COMPLETE_ADVISORY_WITH_REQUIRED_CORRECTIONS',
    'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'fresh skeptical receiver-local reviewer',
    'input_advisory':pin(G/'advisory-candidates-v1.json'),'input_feedback':pin(G/'complete-adapter-feedback-v1.json'),
    'coverage_counts':{k:feedback[k]for k in['parent_count','unique_operative_facet_count','parent_facet_count','historical_interpretation_occurrences_preserved','accepted_pending_source_actions_tested']},
    'candidate_count':9,'pending_leads_preserved':lead_records,'derivation':pin(P/'reconstruction-v1.md'),
    'independent_controls':pin(P/'independent-controls-v2.json'),'corrected_successor_seeds':pin(P/'corrected-Grassmann-successor-seeds-v1.json'),
    'original_candidate_proof_pins_checked':checked,'whole_source_files_checked':len(cache)+1,'literal_source_anchors_checked':anchors,
    'required_corrections':corrections,'candidate_reviews':records,'all_broader_parents_pending':True,
    'review_is_not_root_promotion':True,'automatic_promotions':0,'Source_owners_opened':0,'native_ports_created':0,'Git_or_mirror_mutations':0}
(P/'adjudication-recommendations-v1.json').write_text(json.dumps(review,indent=2)+'\n')

# Compact conditioned benchmark halo, preserving ALL exact original gates/ASTs.
blind_path=Path('campaign-code/theory369/blind/advisory-v1.json');blind=json.loads(blind_path.read_text())
halo=[]
for client_id in ['classical-hodge','categorical-kahler']:
    b=next(x for x in blind['clients']if x['client_id']==client_id)
    spec_path=Path('benchmark-clients')/(client_id+'-v31.json');spec=json.loads(spec_path.read_text())
    assert spec['hard_obligations']==b['hard_gates'] and spec['normalized_residuals']==b['normalized_residuals']
    actual=pin(spec_path);assert all(actual[k]==b['spec_pin'][k]for k in('bytes','sha256'))
    if client_id=='classical-hodge':
        trigger='Actual fullPic/theta Chow comparison, primitiveCM11four-kernel CH²cycle and newliteralcubic mod9seeds.'
        observations={
          'HODGE-CYCLE-CLASS-PASSAGE':'Scoped written Chow maps/cycles exist on ruled/CM11carriers. No executable coefficient-correct comparison on the named original target is supplied.',
          'HODGE-GLOBAL-CYCLE-SPAN':'CM11cycle has190paired supports on dimension20target. No complete originaltargetspan, prescribedKS tensor or cubic329class residual outsideV is supplied. Mod9planes alone do not supply characteristic0cycles.',
          'HODGE-FILTERED-PERIOD':'Normalized degree1ruled map preserves its own filteredperiods. It is not a physicalmarked full84/95/cubic/KS comparison.'}
    else:
        trigger='Newactualspin compactHamiltonian carrier, momentgraph/retraction and exactMaslov4 permit a boundeddeepgeometry attack.'
        observations={
          'KAHLER-OFF-DIAGONAL-RESPONSE':'Full localtheta jets preserve lowerterms, but no named originalresponsematrix or off-diagonal identity is supplied.',
          'KAHLER-NATIVE-GEOMETRIC-ARROW':'Momentgraph and normalizedruled isomorphisms are actual mathematicalmaps on their namedcarriers. No arrow into the originalconjecture response receiver is supplied.',
          'KAHLER-SAME-OBJECT-COMPARISON':'Retainedspin translates by nonzeroPicard2torsion; fixedHermitian data need declaredtransport. No identification of originalresponse and Floer objects is supplied.',
          'KAHLER-NONLINEAR-MOMENT':'The actual signedmomentcorrespondence and sourceb=0premises are supplied; nonlinear response functor/quiltcounts/continuation/naturality remain absent.'}
    halo.append({'client_id':client_id,'spec_version':31,'spec_pin':actual,'target_interface':spec['target_interface'],
        'hard_gates':spec['hard_obligations'],'normalized_residuals':spec['normalized_residuals'],
        'blind_client_packet_preserved':b,'conditioned_trigger':trigger,'original_gate_receiver_tests':observations,
        'bounded_conclusion':'All originalhardgates unchanged-open. New scopedgeometry/sourceinputs are legitimate reopeningproducers; no installed native discharge or universal impossibility.',
        'source_proof_boundary':'Source momentb=0 under its citedFloer foundations; independenttopology/jet/cycle/finitecontrols separately recorded.',
        'native_output_supplied':False,'new_native_discharges':0,'automatic_promotions':0})
hp={'schema':'Theory369FreshConditionedGeometryHalo-v1','status':'COMPLETE_ADVISORY','role':'fresh post-blind skeptical reviewer',
    'blind_freeze':pin(blind_path),'deep_trigger':'actual new spin/moment/Maslov carrier','review':pin(P/'adjudication-recommendations-v1.json'),
    'clients':halo,'total_original_gates_retained':7,'all_original_ASTs_retained':True,'new_native_discharges':0,
    'automatic_promotions':0,'Source_owners_opened':0,'new_native_ports':0,'all_broader_targets_pending':True}
(P/'conditioned-Hodge-Kahler-halo-v1.json').write_text(json.dumps(hp,indent=2)+'\n')
print(json.dumps({'candidate_reviews':len(records),'preserved_pending_leads':len(lead_records),'required_corrections':len(corrections),
    'new_full_chart_mod9seeds':len(newseeds),'source_anchors_checked':anchors,'conditioned_original_gates':7,
    'review':pin(P/'adjudication-recommendations-v1.json'),'halo':pin(P/'conditioned-Hodge-Kahler-halo-v1.json')},indent=2))

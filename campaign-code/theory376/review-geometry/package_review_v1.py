"""Append-only reviewer package; frozen author records are read-only."""
import pathlib,json,hashlib,datetime,gzip
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2];A=P.parent/'geometry'
def read(p):
 b=pathlib.Path(p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes()
 try: name=str(p.relative_to(ROOT))
 except ValueError:name=str(p)
 return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,o):
 p=P/n;assert not p.exists();p.write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n');return pin(p)
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
source_checks=[]
for name,key,span_key,start,end in [
 ('CM15-commutator-question-source-seal-v1.json','source','literal_lines',540,691),
 ('CM19-local-source-before-constructor-v1.json','primary_source','literal_surface_criterion',10,144)]:
 d=read(A/name);s=d[key];p=pathlib.Path(s['path']);now=pin(p)
 assert now['sha256']==s['sha256'] and now['bytes']==s['bytes']
 assert p.read_text().splitlines()[start-1:end]==d[span_key]
 source_checks.append(dict(seal=pin(A/name),primary=now,start_line=start,end_line=end,literal_span_matches=True))
source=write('source-import-audit-v1.json',dict(schema='Theory376GeometrySourceImportAudit-v1',utc=utc,
 primary_files_and_spans=source_checks,
 actual_primary_read_adjudications=[
  dict(source='03-surface.tex:10-144',decision='ACCEPT CONDITIONAL CRITERION',guards=['Same smooth connected projective complex surface','Four actual rational H1 Hodge maps','Ordered nonzero period with algebraic Betti coefficients','Proper surface functional converted to a codimension2 class by four divisor kernels; it is not itself a switch vector'],receiver_result='Neither a same-surface producer nor a nonzero mixed seed is supplied by this invocation.'),
  dict(source='04-theta.tex:540-691',decision='ACCEPT EXPLICIT CLASSICAL IMPORT',guards=['Actual local circle lifts, then adelic product','Same additive character and Heisenberg operator extension','Smooth finite action','Restriction to SU eliminates determinant twists'],receiver_result='Sufficient local deepening follows from the independently reconstructed commutator lemma; no phase values or good-prime normalization are imported.'),
 ],external_primary_check=dict(url='https://arxiv.org/html/2402.16808v2',version='v2, 2025-06-01',title='On tori periods of Weil representations of unitary groups',sections=['3.1','3.1.1','4.1.1'],read_via='web.run primary source on 2026-10-11',assessment='The primary definitions use an S1 extension, a smooth Heisenberg representation and local unitary splittings assembled adelically. Local fields have characteristic different from2, which includes Q2. This verifies the nature of the imported lift, without furnishing the actual receiver phase values or good-prime integral normalization.'),
 inherited_actual_inputs=[pin(ROOT/n)for n in ['campaign-code/theory374/geometry/primitive-CM19-polarization-Hodge-supports-v1.json','campaign-code/theory375/geometry/CM19-determinant-elliptic-reduction-v1.json','campaign-code/theory375/geometry/CM19-elliptic-cross-CH2-receiver-v1.json','campaign-code/theory374/geometry/CM15-common-arithmetic-Schwartz-v1.json.gz','campaign-code/theory375/geometry/CM15-numerical-matrix-level-and-phase-guard-v1.json']],
 inherited_Weil_chart_assessment='Actual two transports of phi_ref=1_Zhat24 are retained. Reference chart denominators2/9300 and switch denominators9300/155 give the old matrix bound. Smoothness alone was explicitly insufficient in Theory375; character annihilation is the new local ingredient.',
 full_source_correctness_certified=False,source_Hodge_conjecture_headline_promoted=False,mirror_mutations=0,automatic_promotions=0))

blind=read(ROOT/'campaign-code/theory376/blind/advisory-v1.json')
explanations={
 'classical-hodge':('scoped reduction and obstruction','One nonzero proper mixed rational cycle now suffices, but no such cycle or marked physical z is supplied; local Weil stabilization produces no same-surface H1 maps/period and no filtered Chow passage.',True),
 'categorical-kahler':('no change','The eta isogeny is an actual map on the CM abelian carrier with a nonscalar metric distortion, not the named categorical receiver arrow, brane/response data, or nonlinear comparison.',False),
 'discrete-lie':('no change','The local SU congruence-commutator inclusion is not an action-compatible chain map, boundary map, panel globalization or rigidity realization for the benchmark lattice.',False),
 'condensed-perfectoid':('no change','The exact lim1 auxiliary example and p-adic Lie convergence supply no named solid coefficient comparison, completed tensor exchange or perfectoid descent map.',False)}
clients=[]
for client in blind['clients']:
 name=client['client_id'];path=ROOT/f'benchmark-clients/{name}-v31.json';spec=read(path)
 assert pin(path)['sha256']==client['spec_byte_pin']['sha256']
 disposition,reason,trigger=explanations[name]
 hard=[]
 for o in spec['hard_obligations']:
  assert o['status']=='open'
  hard.append(dict(original_obligation=o,decision='OPEN',producer_supplied=False,reason=reason))
 clients.append(dict(client_id=name,spec=pin(path),content_digest=spec['digest'],literal_type_guards=spec['type_guards'],forbidden_relaxations=spec['forbidden_relaxations'],conditioned_disposition=disposition,typed_trigger_for_existing_geometry_review=trigger,hard_gates=hard))
assert sum(len(c['hard_gates']) for c in clients)==15
halo=write('conditioned-halo-v1.json',dict(schema='Theory376IndependentGeometryConditionedHalo-v1',utc=utc,blind=pin(ROOT/'campaign-code/theory376/blind/advisory-v1.json'),clients=clients,
 all15_open=True,hard_discharges=[],native_checker_replay_calls=0,reason_for_no_replay='Frozen v31 guard comparison suffices; no actual new typed benchmark producer exists. The already fresh blind native probes were not replayed as a trust ritual.',
 corpus_lane='Actual primary-source import check and all16 source-family sampled review in coverage-source/audit-v1.json.',trajectory_lane_evaluation='Six scoped candidate families and explicit hostile failures are suitable for canonical trajectory handoff; generated coverage companions are not independent examples. No learned proposals, model training or promotion was run by this reviewer.',automatic_promotions=0))

records=read(A/'typed-records-v1.json')['records']
decisions={
 't376-CM19-one-seed-cyclic-cross-cycle-reduction':('ACCEPT','Independently reconstructed conditional mathematical reduction with explicit classical realization inputs.','One nonzero rational proper mixed seed is assumed, not constructed. Exact z is required for the specified three maps; physical integral B marking and CH_Q denominators remain distinct.'),
 't376-CM19-divisor-calculus-and-surface-parity-obstruction':('QUALIFY','Accept all-powers divisor/homomorphism/Pontryagin/Fourier parity and product-dominated-surface obstruction.','For complete intersections and generically finite covers, restrict the period claim to maps inherited through the ambient C^r x B^s maps. Arbitrary new H1 maps on covers remain pending and are a possible escape route.'),
 't376-CM19-Fermat19-threebranch-type-exclusion':('ACCEPT','Exact exhaustive family calculation with independently reconstructed character test.','Only306 ordered nonzero triples in the degree19 Fermat/three-branch family with prescribed E-action are excluded; unrestricted curves and correspondences remain open.'),
 't376-CM15-integral-Lie-bracket-saturation':('ACCEPT','Exact computational certificate, independently reconstructed.','Actual saturated OE rank32 su(H), not rational rank alone or split SL3 substitution. Integral coordinate retraction J supplies valuation preservation.'),
 't376-CM15-explicit-bad-prime-local-Weil-stabilizers':('ACCEPT','Independently reconstructed local analytic proof with explicitly verified classical circle-splitting import.','Depths23,10,15,10 apply at2,3,5,31 to the two actual frozen Schwartz inputs. The product M is only a candidate full global level; omitted nonsplit good-prime compact normalization/perfectness remains pending. No phase values or minimal conductor are claimed.'),
 't376-CM19-isogeny-spin-metric-separation':('QUALIFY','Accept the exact kernel, mod2 linear-action and fixed-polarization metric computations.','Order63 is the mod2 linear action. An affine spin-torsor action needs its retained origin; no physical marking, brane/Floer comparison or scalar metric transport follows.'),
 't376-CM19-one-nontautological-proper-seed-question':('ACCEPT-PENDING','Accept as a persistent guarded producer question only.','Construct the actual proper CH2 seed with nonzero mixed projection and measure z. Covers with new H1 maps are not excluded by inherited-map parity.'),
 't376-CM15-unramified-compact-global-Weil-level-question':('ACCEPT-PENDING','Accept as a persistent guarded good-prime question only.','Verify the actual integral compact models and both lift normalizations before asserting full adelic stabilization; same-surface rational H1 maps, ordered period and twelve cycles remain separate.')}
adjudications=[]
for rec in records:
 decision,authority,qualifier=decisions[rec['id']]
 adjudications.append(dict(id=rec['id'],record_kind=rec['record_kind'],decision=decision,authority=authority,required_qualification=qualifier,original_guards=rec['guards'],remaining_operand=rec['remaining_operand'],root_admission_required=True,full_parent_closed=False))
assert len(adjudications)==8
coverage=read(P/'coverage-source/audit-v1.json')
advisory=write('final-advisory-v1.json',dict(schema='Theory376IndependentGeometryFinalAdvisory-v1',utc=utc,status='SEALED-ADVISORY-ROOT-WHITELIST-REQUIRED',
 baseline='0aaa59e885b83b812ab45ec901e9e44bdf51937e',input_advisory=pin(A/'advisory-v1.json'),input_stable_seal=pin(A/'seal-v2.json'),
 initial_seal_qualification=read(A/'seal-v2.json')['qualification'],
 exact_check=pin(P/'exact-checks-v1.json'),independent_reconstruction=pin(P/'independent-reconstruction-v1.md'),source_import_review=source,coverage_source_review=pin(P/'coverage-source/audit-v1.json'),conditioned_halo=halo,
 candidate_adjudications=adjudications,scoped_candidates=6,pending_questions=2,rejected_candidates=0,blocking_issues=[],
 required_author_qualification_appendices=[decisions['t376-CM19-divisor-calculus-and-surface-parity-obstruction'][2],decisions['t376-CM19-isogeny-spin-metric-separation'][2]]+coverage['findings'],
 independent_exact_checks=['All60 stable-seal files verified','Actual80x72 Lie constraint matrix rebuilt','Saturated rank32 integral Lie module and coordinate retraction JL=I verified','All496 brackets and BR=10I checked','Bracket mod2 and mod5 hostile ranks28/31','Actual CM19 integral eta matrix degree343 and kernel7^3','eta^3 degree6 and cyclic determinant−391363','All supplied seed reconstruction coefficients','All2x816 mixed H4 and2x18 divisor sign tests','All306 Fermat triples/60types with positive family control'],
 protocol_lanes=dict(benchmark='Conditioned four-client delta, all15 gates OPEN; blind packet reused as frozen input, not replayed.',corpus='Pinned CM surface/circle-lift primary spans and16 source-family semantic samples,626 source-span equality checks.',orthogonal='Bounded spin/metric source-guard review and derived-limit receiver separator.',trajectory='Authority/lineage handoff evaluation only; no model run or training by this reviewer.',Lean='Intentionally not run: no claim of formal verification; exact algebraic certificates do not formalize analytic/source imports.'),
 root_exposure_receipts=[pin(ROOT/'campaign-code/theory376/root/metadata/receipt.json'),pin(ROOT/'campaign-code/theory376/root/written-proposals/receipt-v1.json')],
 exposure_authority='617 root metadata requests and617 reviewed exposure requests (619 public query calls) are candidate exposures. The458-row reviewed library is not458 new mathematical proofs. Metadata receipt explicitly records mathematics_executed=false and Source_instances=0.',
 full_parent_closed=False,all15_hard_gates_open=True,actual_CH2_seed=False,actual_CH3_B=False,actual_global_Weil_level=False,physical_CM19_integral_marking=False,native_ports=0,automatic_promotions=0,formal_proof=False,mirror_mutations=0,Git_mutations=0))
files=[pin(p)for p in sorted(P.rglob('*')) if p.is_file() and p.name!='seal-v1.json']
write('seal-v1.json',dict(schema='Theory376IndependentGeometryReviewSeal-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),advisory=advisory,files=files,active_stdout_log_included=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED',advisory=advisory,files=len(files),blocking_issues=[])))

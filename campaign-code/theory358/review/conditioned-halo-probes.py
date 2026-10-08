"""Fresh bounded conditioned constructors and exact standing-gate inventories."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'apoly'))


def save(name, value): (OUT/name).write_text(json.dumps(value, sort_keys=True, indent=2)+'\n')
def canonical_digest(value): return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def main():
    import theory358_geometry as geometry
    import theory358_phase as phase
    import theory358_flow as flow
    import theory358_forcing as forcing
    import theory358_thorin as thorin
    import theory358_periods as actual_periods
    location = ROOT/'campaign-code/theory358/gamma-sparse/producer.py'
    spec = importlib.util.spec_from_file_location('t358_conditioned_sparse_gamma', location)
    gamma = importlib.util.module_from_spec(spec); sys.modules[spec.name]=gamma; spec.loader.exec_module(gamma)
    modules = [('geometry-'+mode, geometry, geometry.fixture(mode)) for mode in (
        'gale-fourfold', 'cubic-plane-local', 'semistable-quadric', 'nonconstant-multirees',
        'hermitian-cubic', 'five-thimble', 'seven-thimble')]
    modules[0][2]['parameters']['nodes']=['0', '2', '3', '5', '8', '13']
    p=phase.fixture(); p['time']='3/4'; modules.append(('affine-phase',phase,p))
    modules.append(('sharp-one-edge-flow',flow,flow.fixture()))
    for clock in ('steady-ramp', 'slow-clock'):
        p=forcing.fixture(clock); p['parameters']['time']='3'; modules.append(('finite-forcing-'+clock,forcing,p))
    for n in (11,65537): modules.append(('sparse-actual-Gamma-n'+str(n),gamma,gamma.fixture(n)))
    p=thorin.fixture();p.update(a='7/3',cells=16,near_zero='1/128',tail='9')
    modules.append(('actual-thorin',thorin,p))
    p=actual_periods.fixture();p.update(stratum=[1,2,4],sheet=2,radius='1/5',turns=['0','1/6','1/3'],receiver_form={'stratum':[1,2,4],'power':2})
    modules.append(('actual-snc-triple-torus',actual_periods,p))
    positives=[]; controls=[]
    for name,module,packet in modules:
        path=OUT/('conditioned-'+name+'-probe.json')
        if '--registry-only' in sys.argv and path.exists():
            previous=json.loads(path.read_text())
            assert previous['input']==packet
            result=previous['output']
        else:result=module.receive_packet(packet)
        assert result['accepted'] is True and result['automatic_promotions']==0
        sort_name=result.get('output_sort') or result['analysis']['result']['output_sort']
        save('conditioned-'+name+'-probe.json',{'input_sort':getattr(module,'INPUT_SORT',packet['schema'].removesuffix('-v1')),
            'output_sort':sort_name,'input':packet,'output':result,'automatic_promotions':0})
        positives.append({'producer':name,'output_sort':sort_name,'receipt':'conditioned-'+name+'-probe.json'})
        bad=deepcopy(packet);bad['automatic_promotions']=1
        try: module.receive_packet(bad)
        except ValueError as error: controls.append({'producer':name,'case':'promotion_attempt','status':'rejected','reason':str(error)})
        else: raise AssertionError('automatic promotion accepted')
        # Actual output cannot be recast into the same constructor's raw input.
        try: module.receive_packet(result)
        except ValueError as error: controls.append({'producer':name,'case':'output_as_raw_input','status':'rejected','reason':str(error)})
        else: raise AssertionError('output cast into raw input')
        if name.startswith('sparse-actual-Gamma'):
            clock=result['actual_Gamma_clock']
            assert result['scalar_refresh_is_actual_gamma_clock'] is False
            assert len(clock['matrix_coefficient_blocks'])==5 and len(clock['probability_orbit'])==81
            for s in range(5):
                assert sum(__import__('fractions').Fraction(r['probability_coefficients'][s]) for r in clock['probability_orbit'])==int(s==0)
            assert result['infinite_or_solid_extension'] is False and result['dense_identity_allocated'] is False
        if name.startswith('finite-forcing'):
            assert result['analysis']['Gamma_generator_identified_with_viscosity'] is False
            assert result['analysis']['unforced_equation_claim'] is False
        if name=='actual-snc-triple-torus':
            assert result['analysis']['actual_equation_exact_zero'] is True
            assert result['analysis']['original_C4_added']==0
            assert result['analysis']['all84_period_basis'] is False
            assert result['analysis']['full_integral_MHS_split'] is False
    save('conditioned-constructor-controls.json',{'fresh_positive_receipts':positives,
        'hostile_controls':controls,'automatic_promotions':0})
    # This is the exact preserved registry plus the newly constructed typed
    # objects. Only an explicitly present root-owned358 engine is selected.
    try:
        from theory358_interfaces import engine,SPECS as declared_ports
        engine_name='theory358_interfaces.engine'
    except ModuleNotFoundError:
        from theory357_interfaces import engine
        declared_ports=()
        engine_name='theory357_interfaces.engine; no358 engine file present at probe'
    from theory269_live_search import catalogue
    from theory269_search import discover
    raw_inputs=[('geometry-gale-fourfold','actual-geometric-cycle-producer'),
                ('affine-phase','affine-marked-phase-comparison'),
                ('sharp-one-edge-flow','native-sharp-period-flow'),
                ('finite-forcing-slow-clock','actual-finite-table-forcing'),
                ('sparse-actual-Gamma-n11','actual-all-finite-sparse-ancilla'),
                ('actual-thorin','actual-thorin-certified-quadrature'),
                ('actual-snc-triple-torus','actual-snc-triple-torus')]
    given=catalogue()+[{'id':'t358-conditioned-'+name,'type':json.loads((OUT/('conditioned-'+name+'-probe.json')).read_text())['input_sort'],
        'value':json.loads((OUT/('conditioned-'+name+'-probe.json')).read_text())['input']} for name,_ in raw_inputs]
    activation_guard=None
    try:native=engine(given)
    except ValueError as error:
        if str(error)!='unreviewed dependency boundary':raise
        activation_guard=str(error)
        # Inspect the preserved registry and unactivated declarations only.
        # No new service is called and no activation guard is relaxed.
        native=engine(catalogue(),include_new=False)
        engine_name+='; active358 boundary pending, preserved registry inspected'
    snapshot=native.registry.snapshot()
    registered_executions=[]
    for name,interface in ([] if activation_guard else raw_inputs):
        binding=native.translate({'interface':interface,'inputs':['t358-conditioned-'+name]})
        assert binding['status']=='bound'
        goal=binding['goal'];plan=native.plan(goal,max_steps=1,max_nodes=1,max_candidates=1)
        execution=native.execute(plan,goal=goal,reviewer='Theory358 independent conditioned sentinel',
            evidence='Actual frozen literal receiver input; advisory only',checker_budget=1)
        assert execution['certificate'] is not None and execution['checker_calls']==1
        assert execution['automatic_promotions']==0
        registered_executions.append({'producer':name,'interface':interface,'execution':execution})
    save('conditioned-registered-executions.json',registered_executions)
    blind=json.loads((ROOT/'campaign-code/theory358/blind/sentinel-packet.json').read_text())
    observations={
        'classical-hodge':('changed-scoped-cycle-producer; standing-gates-open',
            'Actual complex Q4 graph preimages span the full middle target, but no typed Chow-to-filtered-period standing comparison is supplied. Cubic329 has a new Q2-plane obstruction without a certified target outside Qh2+Q[S]. Actual affine SNC periods are degree3 rather than codimension-p degree2p; HermitianF4 does not cast toC.',
            ['geometry-gale-fourfold','geometry-cubic-plane-local','actual-snc-triple-torus']),
        'categorical-kahler':('no-change-standing-receiver',
            'Actual phase points, finite smooth forcing and sharp cellular flow do not supply off-diagonal response, the same categorical carrier, or nonlinear moment naturality.',
            ['affine-phase','sharp-one-edge-flow','finite-forcing-steady-ramp','finite-forcing-slow-clock']),
        'discrete-lie':('no-change-standing-lattice-building-receiver',
            'Actual finite deck/address/orientation transport is validated, but no lattice-equivariant measurable boundary or building/opposition/rigidity realization is supplied.',
            ['affine-phase','sharp-one-edge-flow']),
        'condensed-perfectoid':('changed-all-finite-ancilla-input; standing-completion-gates-open',
            'Sparse epsilonI+Gram now executes actual all-finite ancillary addresses and the original five-block Gamma clock, separately from refresh. No solid/condensed comparison, completed tensor, limit exchange or effective perfectoid descent is supplied.',
            ['sparse-actual-Gamma-n11','sparse-actual-Gamma-n65537'])}
    clients=[]; scans={}
    for old in blind['clients']:
        client=json.loads((ROOT/old['spec_path']).read_text());cid=old['client_id']
        guards=canonical_digest(client['type_guards']);residual=canonical_digest(client['normalized_residuals'])
        assert guards==old['guard_digest_after'] and residual==old['residual_digest_after']
        gates=[]
        for gate in client['hard_obligations']:
            target=gate['expected_type']
            if target not in scans:
                scan=discover(native,target,limit=4)
                scan['exact_registered_rule_producers']=[r.name for r in native._rules.values() if r.output==target]
                scans[target]=scan
            declared_matches=[name for name,_,out,_ in declared_ports if out==target]
            matched=[p['producer'] for p in positives if p['output_sort']==target]
            assert not matched and not declared_matches
            gates.append({'id':gate['id'],'expected_type':target,'status':'open',
                'exact_new_output_sort_matches':matched,'probe_ref':'conditioned-interface-scans.json#/'+target,
                'exact_new_declared_port_matches':declared_matches,
                'concrete_missing_input':next(g['concrete_missing_input'] for g in old['gates'] if g['id']==gate['id'])})
        target=client['target_interface']
        if target not in scans:
            scan=discover(native,target,limit=4)
            scan['exact_registered_rule_producers']=[r.name for r in native._rules.values() if r.output==target]
            scans[target]=scan
        status,conclusion,refs=observations[cid]
        clients.append({'client_id':cid,'spec_version':old['spec_version'],'status':status,
            'guard_digest_before':guards,'guard_digest_after':guards,
            'residual_digest_before':residual,'residual_digest_after':residual,
            'gates':gates,'candidate_references':refs,'conclusion':conclusion,
            'hard_discharges':[],'automatic_promotions':0,
            'reopening_conditions':old['reopening_conditions'],'falsifiers':old['falsifiers']})
    save('conditioned-interface-scans.json',scans)
    save('conditioned-halo-packet.json',{'schema':'Theory358FreshConditionedHaloAdvisory-v1',
        'baseline_commit':blind['repository_commit'],'all_four_clients_probed':True,
        'positive_native_constructor_calls':len(positives),'hostile_calls':len(controls),
        'engine':engine_name,'registry_digest':native.registry.digest,
        'registry_objects':len(snapshot['objects']),'registered_interfaces':len(native._interfaces),
        'registered_rules':len(native._rules),'fresh_positives':positives,'hostile_controls':controls,
        'actual_registered_constructor_executions':len(registered_executions),
        'registry_ingress':'seven literal raw input occurrences; no intermediate output inserted as raw',
        'root358_activation_guard':activation_guard,
        'registered_service_stage':'pending root reviewed activation' if activation_guard else 'executed under reviewed source pins',
        'new_declared_ports':[{'name':name,'input_sort':ins,'output_sort':out} for name,ins,out,_ in declared_ports],
        'clients':clients,'standing_hard_gates':sum(len(c['gates']) for c in clients),
        'standing_hard_discharges':0,'automatic_promotions':0,
        'all_guard_and_normalized_residual_digests_unchanged':True,
        'authority':'advisory conditioned receiver/sort inspection; root adjudicates',
        'nonclaims':['No missing-sort inventory is an impossibility theorem',
            'New scoped algebraic cycles are not global Hodge realization',
            'Symbolic all-finite identity is not an infinite object or completed tensor',
            'Actual local viscosity is not the Gamma generator'],
        'bounds':{'per_sort_scan_limit':4,'interface_scans':len(scans),'all_direct_new_output_sort_pairs_checked':len(positives)*15}})
    print(json.dumps({'all_four_clients':True,'native_calls':len(positives),'hostile_controls':len(controls),
        'gates':15,'hard_discharges':0,'automatic_promotions':0}))


if __name__=='__main__':main()

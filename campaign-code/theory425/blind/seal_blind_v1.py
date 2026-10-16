"""Bind the completed blind computations and queries; schema checks grant no authority."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def pin(p):
    p = Path(p)
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), sha256=sha256(b).hexdigest(), bytes=len(b))


def write(name, data):
    p = OUT / name
    if p.exists():
        raise ValueError('Append-only output exists: ' + name)
    p.write_text(json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + '\n')
    return p


def main():
    freeze_path = OUT / 'input-freeze-v1.json'
    freeze = json.loads(freeze_path.read_text())
    specpins = {r['client_id']: r['pin'] for r in freeze['specifications']}
    descriptions = {
        'classical-hodge': (
            'Coefficient-correct Chow-to-Hodge passage, a cycle family spanning the target rational Hodge classes, and same-object filtered-period comparison remain missing. The finite coefficient separator constructs none of them.',
            'A literal rational cycle-class producer on a named smooth projective receiver, with its comparison square and preserved filtration, can reopen the corresponding gate.'),
        'categorical-kahler': (
            'The named full off-diagonal response, native geometric arrow, same-object comparison and natural nonlinear moment relation remain absent. The exact pair only rejects an unrestricted finite-jet or diagonal-data shortcut.',
            'A native same-carrier response map plus a uniqueness or degree hypothesis excluding the fifth-order ambiguity can reopen the appropriate response obligation.'),
        'discrete-lie': (
            'The finite triangle map fails the required fixed-action commutator. No named lattice-action chain comparison, measurable boundary map, global building morphism or rigidity realization is supplied.',
            'A map on the actual registered action complex satisfying every action commutator and overlap condition can reopen equivariant comparison; measurable and rigidity guards remain separate.'),
        'condensed-perfectoid': (
            'The finite polynomial denominator calculation supplies neither a solid coefficient comparison nor a tensor/limit exchange or perfectoid descent construction. It only rejects degree<=4 uniform denominators for this five-coordinate input.',
            'A named completed-tensor/limit exchange with uniform bounds, continuity and effective descent in the actual solid or condensed receiver can reopen the corresponding obligation; a larger finite denominator alone does not.')}
    sentinels = []
    gates = []
    for q in freeze['queries']:
        client = q['client_id']
        pp = OUT / ('probe-' + client + '-v1.json')
        qp = OUT / ('query-' + client + '-v1.json')
        probe = json.loads(pp.read_text())
        query = json.loads(qp.read_text())
        spec = json.loads((ROOT / specpins[client]['path']).read_text())
        assert pin(ROOT / specpins[client]['path']) == specpins[client]
        assert probe['client_id'] == query['client_id'] == client
        assert probe['input_freeze'] == query['input_freeze'] == pin(freeze_path)
        assert isinstance(probe['exact_probe'], dict) and probe['exact_probe']['guard']
        assert probe['exact_probe']['passed'] is True
        assert query['query'] == q['query'] and isinstance(query['matches'], list)
        assert query['returncode'] == 0 and query['automatic_promotions'] == 0
        for m in query['matches']:
            assert m['record']['native_ports'] == 0
            assert m['record']['semantic_executable'] is False
            assert m['record']['automatic_promotions'] == 0
        gates.extend(g['id'] for g in spec['hard_obligations'])
        residual, reopening = descriptions[client]
        sentinels.append(dict(
            client_id=client, baseline_spec=specpins[client],
            exact_probe=dict(receipt=pin(pp), json_pointer='/exact_probe'),
            query=dict(receipt=pin(qp), query=q['query']),
            hard_gates_discharged=0,
            hard_gate_ids=[g['id'] for g in spec['hard_obligations']],
            hypotheses=probe['exact_probe']['guard'],
            falsifier=probe['exact_probe']['falsifier'],
            residual=residual, reopening_condition=reopening,
            status='bounded-fresh-control; unchanged-open-hard-gates',
            authority='advisory exact finite computation; root adjudication required',
            deep_attack_trigger=False,
            trigger_adjudication='No new typed hard-gate producer is supplied by this finite probe or bound to the client by the query. Literal token retrieval is not a structural trigger.',
            query_observation=dict(library_records=query['library_records'],
                                   eligible_records=query['eligible_records'],
                                   displayed_ids=[m['id'] for m in query['matches']],
                                   displayed_records_native_ports=0,
                                   receiver_binding=False,
                                   qualification='Top4 written retrieval only; no claim of global absence or source theorem failure.')))
    assert len(gates) == len(set(gates)) == 15
    summary = json.loads((OUT / 'execution-summary-v1.json').read_text())
    assert summary['all_four_ran'] and summary['exact_probes_passed'] == 4
    created = datetime.now(timezone.utc).isoformat()
    assert freeze['created_utc'] < created
    packet = dict(
        schema='Theory425BlindAdvisoryPacket-v1',
        repository_commit=freeze['repository_commit'], created_utc=created,
        input_freeze=pin(freeze_path), all_four_ran=True,
        hard_gates=15, hard_gate_ids=gates, hard_gates_discharged=0,
        automatic_promotions=0, sentinels=sentinels,
        blindness=freeze['blindness'], fresh_typed_deep_attack_triggers=[],
        bounded_cross_client_conclusion='Each literal control rejects a specific forbidden shortcut in its declared finite receiver. The four controls are not a shared mathematical adapter and do not reduce the fifteen original hard residuals.',
        search_limitations='Published immutable424 reviewed written backend,3910 records,4 frozen queries,top4 each. Backend validation of published repository evidence is not new corpus reading; no corpus search or source-paper intake occurred. No native checker was invoked by retrieval.',
        effort=dict(substantive_research_and_implementation_minutes_estimate=8,
                    source_to_execution_minutes=0, source_reads=0,
                    fresh_exact_finite_probes=4, actual_written_backend_queries=4,
                    repeated_old_proof_credit=0,
                    accounting='Estimate for new guarded finite examples, exact implementation and result analysis; input hashing, search waiting and schema sealing are not mathematical execution credit.'),
        authority_boundary='These are advisory computation receipts, not atlas or grammar admissions. Schema and digest validity do not infer mathematical authority. Main-agent receiver-local adjudication is required.')
    packet_path = write('advisory-packet-v1.json', packet)
    artifacts = [pin(p) for p in sorted(OUT.iterdir()) if p.is_file()]
    seal = dict(schema='Theory425BlindSeal-v1',
                repository_commit=freeze['repository_commit'],
                created_utc=datetime.now(timezone.utc).isoformat(),
                packet=pin(packet_path), input_freeze=pin(freeze_path),
                artifacts=artifacts, automatic_promotions=0,
                all_four_ran=True, hard_gates=15, hard_gates_discharged=0,
                policy='Freeze this packet before any new corpus or425 frontier exposure. Exact pins bind all query and probe receipts and owned implementations; no mathematical authority follows from schema validity.',
                source_phase_started=False, new425_frontier_exposure=False,
                validation='All15 inherited gate IDs retained; all4 probe pointers address nonempty guarded objects; all4 actual queries retain client_id,literal query and matches list; no root mathematical promotion performed.')
    path = write('seal-v1.json', seal)
    print(json.dumps(dict(packet=pin(packet_path), seal=pin(path),
                          all_four_ran=True, hard_gates=15, hard_gates_discharged=0,
                          fresh_typed_deep_attack_triggers=[]), indent=2))


if __name__ == '__main__':
    main()

"""Prepare nine advisory written views and two checked-service candidates."""
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def pin(path):
    raw = (ROOT/path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def write(name, value):
    (HERE/name).write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False)+'\n')


def main():
    records = []
    groups = [('k3', 'candidate-records-v1.json', 'paper-detour-k3-correspondence-projector'),
              ('octic', 'proposed-records-v1.json', 'paper-detour-octic-nonplane-nonvanishing')]
    for lane, filename, commitment in groups:
        path = f'campaign-code/theory435/{lane}/{filename}'
        document = json.loads((ROOT/path).read_bytes())
        for source in document['records']:
            refs = []
            for ref in source['evidence']:
                if isinstance(ref, str):
                    ref = pin(f'campaign-code/theory435/{lane}/{ref}')
                else:
                    if pin(ref['path']) != ref:
                        raise ValueError('Stale advisory evidence pin: '+ref['path'])
                refs.append(ref)
            if source['id'] == 't435-octic-global-self-intersection3072':
                refs += [pin('campaign-code/theory435/octic/geometric-gram-proof-v1.md'),
                         pin('campaign-code/theory435/octic/geometric-gram-output-v1.json')]
            residual = source.get('successor') or document.get('strongest_successor') or (
                'Retain original24 marking, integral orbit-lattice comparison and any individual local Segre terms; no novelty inferred.')
            services = []
            if source['id'] in ('t435-k3-uniform-saturated-graph-and-trace', 't435-k3-kumar-kuwata-comparison-executed'):
                services = ['t435-k3-family-identities-checked-v1']
            if source['id'] == 't435-octic-supplied-CI-residue-checker':
                services = ['t435-octic-CI-residue-checked-v1']
            records.append(dict(id=source['id'], title=source['title'], statement=source['statement'],
                actual_receiver=source.get('actual_receiver') or source.get('receiver') or 'Actual signed Fermat octic and the explicit residual complete intersections',
                parents=['compiler-definable-algebraization', 'hodge-kuga-satake-tensor'],
                active_paper_commitment=commitment, canonical_family='paper-'+lane,
                mathematical_family='paper-'+lane, record_kind='scoped-result',
                authority_class='candidate-pending-root-adjudication',
                proposed_authority_class=source.get('authority_class') or source.get('proposed_authority') or source.get('authority'),
                guards=source.get('guards', [])+['No claim: '+text for text in source.get('nonclaims', [])]+[
                    'The stated receiver-local result does not close either broad parent or supply an old marking comparison.',
                    'Written geometric proof, exact computation and separately callable service retain distinct authority; no native composition.'],
                remaining_operand=residual, next_exact_test=residual, evidence=refs,
                advisory_source=pin(path), callable_services=services,
                root_adjudicated=False, root_adoption_required=True, original_receiver_inferred=False,
                full_parent_closed=False, semantic_executable=False, native_composable=False,
                native_ports=0, automatic_promotions=0))
    records.append(dict(id='t435-curved-octic-primitive-cylinder-cycle',
        title='Actual moving degree896 surface gives an explicit primitive integral cycle',
        statement='For smooth equal-degree separated plane curves, the cylinder map on H1 tensor H1 is primitive and scales the pairing by -d. On the actual degree-six isogeny branch, Xi=[S_Z]-96[K_s]-16[K_t] has degree0 and square24576, hence is nonzero; the two cones have explicit degree8 ideals.',
        actual_receiver='The actual Theory418 smooth moving octic base, degree16 curve maps and degree6 elliptic isogeny',
        parents=['compiler-definable-algebraization','hodge-kuga-satake-tensor'],
        active_paper_commitment='paper-detour-curved-octic-effective-cycles',
        canonical_family='paper-curved-octic', mathematical_family='paper-curved-octic',
        record_kind='scoped-result', authority_class='candidate-pending-root-adjudication',
        proposed_authority_class='written-geometric-proof-with-exact-algebra-companion',
        guards=['Rational cohomological cylinder identity; no unproved Chow-endomorphism identity.',
                'Smooth curves of equal degree and the actual proper cylinder; generic map degree1, not the ambient degree64.',
                'Xi is primitive; individual cone classes are not assumed ambient.',
                'The old two marked rational classes and original24 columns remain unidentified; known relative existence is retained.',
                'Finite arithmetic alone does not establish geometric premises, exact map degrees or novelty.'],
        remaining_operand='Compute the actual finite-group projections and compare full marked columns to the two prescribed old classes, retaining resolution and field data.',
        next_exact_test='Compute finite-group projections of Xi and compare them with the original24 marking on the exact moving base.',
        evidence=[pin('campaign-code/theory435/root/curved/'+name) for name in
                  ['join-pairing-derivation-v1.md','join-pairing-output-v1.json','source-qualification-v1.md']],
        callable_services=[], root_adjudicated=False, root_adoption_required=True,
        original_receiver_inferred=False, full_parent_closed=False, semantic_executable=False,
        native_composable=False, native_ports=0, automatic_promotions=0))
    write('candidate-records-v1.json', dict(schema='Theory435PublicationCandidates-v1', records=records,
        root_adjudicated=False, automatic_promotions=0))
    spec = json.loads((HERE/'services/specifications-v1.json').read_bytes())
    services = []
    for sid, row in spec['services'].items():
        k3 = row['kind'] == 'k3-family'
        positive = 'campaign-code/theory435/k3/requests/a2.json' if k3 else 'campaign-code/theory435/octic/ci-original-request-v1.json'
        changed = 'campaign-code/theory435/k3/requests/a_four_thirds.json' if k3 else 'campaign-code/theory435/octic/ci-changed-request-v1.json'
        services.append(dict(id=sid, name='Theory435 '+('K3 finite family identities' if k3 else 'supplied octic complete-intersection residue'),
            capability='checked-instance', environment='python',
            implementation=pin('campaign-code/theory435/publication/services/checked_services_v1.py'),
            arguments=[sid,'{input}'], input_schema=row['input_schema'], output_schema='Theory435CheckedServiceResponse-v1',
            max_input_bytes=65536, timeout_seconds=260,
            dependencies=[pin('campaign-code/theory435/publication/services/specifications-v1.json'),row['child'],*row['dependencies']],
            evidence=[pin(positive),pin(changed)], positive=pin(positive), changed=pin(changed),
            guards=(['Characteristic0, rational a with |numerator|,denominator<=10^6 and a not0,+1,-1.',
                     'requested_claim selects the finite operand packet; its name does not certify the written Chow theorem.',
                     'The donor F^(6) comparison does not identify S_a birationally with a Kummer/Inose model.'] if k3 else
                    ['Exact fixed signed Fermat octic and specified degree8 coefficient field.',
                     'Supplied three homogeneous complementary factor pairs; half-dimensional saturated reduced CI checked exactly.',
                     'Bounded arithmetic polynomial syntax only, degree<=8; source residue normalization retained.'])+
                    ['Strict JSON and exact dependencies checked before/after. No geometric premise inference, native ports or automatic promotions.'],
            authority='Exact finite computational check; separate geometric/source theorem admission remains necessary.',
            root_adjudicated=False, native_composable=False, native_source_port=False, automatic_promotions=0))
    write('candidate-services-v1.json', dict(schema='Theory435ServiceCandidates-v1', services=services,
        root_adjudicated=False, automatic_promotions=0))
    print(json.dumps(dict(written_candidates=len(records), service_candidates=len(services), automatic_promotions=0)))


if __name__ == '__main__':
    main()

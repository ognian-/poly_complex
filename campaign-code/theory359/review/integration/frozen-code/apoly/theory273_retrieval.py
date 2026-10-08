"""Parent-T272 reviewed reading overlay; addresses are never native bindings."""
from copy import deepcopy
import hashlib
import json

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory267_retrieval import DeterministicTextIndex
from theory269_retrieval import digest, source_payload
import theory272_retrieval as parent

LIBRARY = 'theory273-reading-library-v1.json'
BASELINE = '9818c18f346d2bcf818899c29c0610f5afb654ae'
checked_path = parent.checked_path
shared_global_pool = parent.shared_global_pool

# Entire argument files and each alias payload were manually read first.
ADDITIONS = [
    ('endpoint', 'higher-chow-localization', 'supplied-witness', 'actual-endpoint-surface-divisor', 'theory272-hodge.md',
     'Actual odd octic boundary is half the sum of sixteen positive minus sixteen negative embedded integral ruled surfaces over genus-nine curves. Separate plane equations exclude toric repairs; source valuations give coefficient one before the odd projector. Abstract curve isomorphism does not equate embedded cycles. Full-fibre rational equivalence and evaluated compatible pairing remain; not32 independent Chow classes.'),
    ('solid', 'solid-module-comparison', 'supplied-witness', 'native-divisibility-coreflection', 'theory272-solid.md',
     'Fixed B/E native derived triangle T(M)->M->Lambda(M), T=Rlim repeated multiplication by t, using actual (t,1) Koszul bonds. D(M)=T(LM)[1]=L T(M)[1]; D[-1] coreflects only on E-local objects. Completeness is orthogonality to t-invertibles and detected by all compact-generator mapping spectra. Pure lim1 can survive when ordinary compatible sections and every finite truncation vanish. No perfectoid adapter.'),
    ('denominator', 'solid-module-comparison', 'condition', 'polynomial-denominator-completion-classification', 'theory272-solid.md',
     'For any multiplicative set S of nonzero integral polynomials, the native comparison on iota(S^-1 B) is an equivalence exactly when every s(0)=+/-1. Constant-zero and nonunit-constant branches fail. One finite allowed denominator must clear every coefficient via an all-index convolution; linear denominator growth is insufficient. This is not a finite membership algorithm or Gamma conservativity.'),
    ('unit-observer', 'solid-module-comparison', 'separator', 'native-unit-observer-incomplete-kernel', 'theory272-solid-independent-review.md',
     'A=B/(t-1)=Z[1/2], H=cofiber(iota(A^N ordinary)->product solid iota(A)) is nonzero with Gamma(H)=0 and T(H)=H. The actual map retains all projections. H is NOT E-local and LH=0; it disproves unit-only general completion detection, not conservativity on the E-local defect kernel. The latter remains open as of Theory272.'),
    ('AC', 'ordinary-AC-ordered-relators', 'condition', 'paid-signed-native-path-transport', 'theory272-ac.md',
     'All eight target-fixed signed actions preserve peak-capped native reachability, not adjacency or atom/work caps. Edgewise expansion charges three atoms on affected edges and all intermediate lengths. Alternate endpoint alignment costs exactly2q atoms and q*(Lsource+Ltarget) work, peak unchanged. Literal ordered target and inverse action retained. Macro-first frozen panel gained no fresh solve; endpoint-alignment portfolio was untested as of Theory272. No free signed dominance.'),
    ('mellin', 'mellin-residue-contour', 'supplied-witness', 'angular-abel-three-sheet-transfer', 'theory272-mellin.md',
     'Gamma(s)^3 Gamma(a-s),1<Re a<2, upward contours c=+/-1/2: the actual inward angular Abel value of divergent right boundary equals the absolutely convergent left boundary plus residue polynomial. All finite a derivatives hold; arbitrary L derivatives need new domination. Three labelled logarithmic transfer sheets have central second difference -4pi^2 Gamma(a), not monodromy of either individual integral. Other continuation or regularization receivers remain unsupplied.'),
    ('corpus', 'derived-quasicoherent-P1', 'supplied-witness', 'P1-two-probe-native-reconstruction', 'theory272-corpus-review.md',
     'In D_qc(P1_k), the actual diagonal resolution gives RΓ(A(-1)) tensor O(-1) -> RΓ(A) tensor O -> A. The two probes jointly detect zero; RΓ alone kills O(-1). Source perfect-twist pseudo-coherence theorem is a separate noetherian scheme statement. No solid, perfectoid, categorical Kahler or building adapter is supplied by this reconstruction pattern.'),
    ('formal', 'quadratic-response-algebra', 'condition', 'formal-quadratic-finite-difference-kernel', 'theory272-formal.md',
     'Five general commutative-ring Lean kernels prove quadratic first and central second differences and a nonzero-response separation under explicit premises. They do not construct Gamma contours, branches, Abel limits, source valuations, Chow groups or a nonlinear categorical response.'),
    ('reading', 'source-proposal-search', 'condition', 'reviewed-family-issuance-authority', 'theory272-search.md',
     'Reviewed source families, full extra-passage and alias pins and current scoped statuses are advisory reading proposals. Theory272 comparison was not blind and not equal human curation; P44471 was a residual grammar alias of the already surfaced Mellin family. A corrected alias is address recovery, not a new theorem or native binding.'),
    ('probe', 'source-proposal-search', 'separator', 'explicit-reading-to-native-probe-boundary', 'theory272-search.md',
     'A retrieved Mellin contact was followed by independently supplied real-branch objects and a checked native certificate. Relabelling them as complex angular Abel produced no certificate. Source cards and declaration sorts do not instantiate parameters, branch witnesses or a new executable receiver.'),
    ('policy', 'trajectory-policy', 'missing-witness', 'parent-T272-whole-lineage-readiness', 'theory272-policy.md',
     'Four canonical mathematical families retain alternate proofs and exact hostile guards. Repeated signed actions, profiles, receipts and aliases are not independent training samples. Temporal and whole-lineage holdouts remain missing; no learning or reinforcement readiness, no automatic promotion.'),
    ('halo', 'solid-module-comparison', 'missing-witness', 'parent-T272-native-realization-debt', 'theory272-conditioned-halo.md',
     'As of Theory272 fixed-B/E all-object outer exchange is proved and the native completion defect has an exact coreflection and generator-family criterion. A specified perfectoid receiver, effective descent and ComparisonNerve remain unsupplied. Native categorical Kahler full-response and global equivariant building inputs are unchanged; adjacent finite observers do not provide them.'),
]

WORKS = {
    'endpoint': [(38890, 'separate plane equations exclude toric repairs'), (38891, 'deck-fixed endpoint cancellation'),
                 (38892, 'both endpoint dense surface equations'), (38893, 'connected genus-nine covers'),
                 (38894, 'generic source valuation and coefficient one')],
    'solid': [(38897, 'actual Koszul tower'), (38898, 'native orthogonality'),
              (38899, 'restricted E-local coreflection'), (38900, 'pure lim1 hostile')],
    'denominator': [(38901, 'arbitrary polynomial localization classification')],
    'unit-observer': [(38902, 'general Gamma-invisible incomplete object, not E-local')],
    'AC': [(38903, 'paid edge transport'), (38904, 'peak-filtered reachability and path coherence')],
    'mellin': [(38907, 'actual angular Abel receiver')],
    'formal': [(38909, 'quadratic algebra only')],
    'corpus': [(38910, 'source-scoped detector and perfect-twist scheme mechanism')],
    'policy': [(38917, 'readiness and canonical families')],
    'halo': [(38918, 'scoped benchmark receipt, no global discharge')],
}
GRAMMAR = [
    ('P44471', 't271-mellin', 'theory271', 'guarded open sector and distinct ordinary boundary contours'),
    ('P44473', 't272-endpoint', 'theory272', 'actual signed endpoint boundary under supplied graph and valuation hypotheses'),
    ('P44474', 't272-solid', 'theory272', 'native divisibility coreflector with actual Koszul bonds'),
    ('P44475', 't272-denominator', 'theory272', 'guarded polynomial localization classification'),
    ('P44476', 't272-AC', 'theory272', 'paid native signed path transport, not same-cap dominance'),
    ('P44477', 't272-mellin', 'theory272', 'actual angular Abel transfer, not arbitrary regularization'),
    ('P44478', 't272-corpus', 'theory272', 'P1 two-probe triangle, no change of receiver'),
    ('P44479', 't272-reading', 'theory272', 'advisory family/status portfolio, no native binding'),
]


def pin(path):
    return {'path': path, 'sha256': file_sha(checked_path(path))}


def status(scope, closed, open_debt, paths, receiver):
    return {'reading_scope': scope, 'as_of_theory': 272, 'as_of_commit': BASELINE,
        'fixed_receiver': receiver, 'closed': closed, 'open': open_debt,
        'historical_alternate_proofs_preserved': True, 'native_adapter_supplied': False,
        'evidence': [parent.passage(path) for path in paths]}


def build_library():
    cards, aliases = [], []
    for slug, scope, polarity, family, path, note in ADDITIONS:
        cid = 't272-' + slug
        source, payload = parent.reference('atlas-deltas/theory272/atlas/nodes.jsonl', cid)
        evidence = pin(path)
        cards.append({'id': cid, 'receiver_scopes': [scope], 'polarities': [polarity],
            'family': family, 'text': note, 'source': source, 'source_payload_sha256': payload,
            'additional_source': evidence, 'extra_passages': [parent.passage(path)],
            'retained_debt': 'actual native objects, maps, resource and realization guards remain required',
            'executable': False, 'automatic_promotions': 0})
        source, payload = parent.reference('atlas-deltas/theory272/atlas/proof_routes.jsonl', 'T272-ROUTE-'+slug)
        aliases.append({'id': 'T272-ROUTE-'+slug, 'canonical_id': cid, 'source': source,
            'source_payload_sha256': payload, 'claim_evidence': evidence,
            'claim_subset': 'same reviewed argument with retained alternate routes and guards',
            'kind': 'proof-route', 'manually_reviewed_claim': True})
        for number, claim in WORKS.get(slug, []):
            source, payload = parent.reference(f'evidence/Theory272-work-{number}-v1.json')
            aliases.append({'id': f'work-{number}', 'canonical_id': cid, 'source': source,
                'source_payload_sha256': payload, 'claim_evidence': evidence,
                'claim_subset': claim, 'kind': 'work-recovery-address', 'manually_reviewed_claim': True,
                'additional_source': pin(f'work-{number}.md')})
    old = parent.ReceiverPortfolio()
    all_cards = {**old.cards, **{card['id']: card for card in cards}}
    for aid, cid, theory, claim in GRAMMAR:
        source, payload_sha = parent.reference(f'atlas-deltas/{theory}/grammar.jsonl', aid)
        payload = source_payload(source, {})
        aliases.append({'id': aid, 'canonical_id': cid, 'source': source,
            'source_payload_sha256': payload_sha, 'claim_evidence': all_cards[cid]['additional_source'],
            'claim_receipt': deepcopy(payload['receipt']), 'claim_subset': claim,
            'kind': 'grammar-declaration-subclaim', 'manually_reviewed_claim': True,
            'binding_rule': 'literal evidence string plus separately pinned receipt; no sort transport'})
    coords = json.loads((ROOT/'theory272-coordinate-delta.json').read_text())['records']
    for i, coordinate in enumerate(coords):
        slug = coordinate['id'].removeprefix('coord-t272-')
        evidence = coordinate['provenance']['argument']
        aliases.append({'id': coordinate['id'], 'canonical_id': 't272-'+slug,
            'source': {**pin('theory272-coordinate-delta.jsonl'), 'line': i+1, 'record_id': coordinate['id']},
            'source_payload_sha256': digest(coordinate), 'claim_evidence': evidence,
            'claim_subset': {'endpoint': '8 endpoints,16 positive and16 negative terms,genus9; not Chow independence',
                'AC': '8 signed actions,4 global extra atoms; old macro panel2/12, not boundary portfolio performance',
                'mellin': 'three labelled transfer sheets and second response; not individual monodromy',
                'corpus': 'two jointly detecting P1 probes; not a solid adapter'}[slug],
            'kind': 'typed-coordinate-subclaim', 'manually_reviewed_claim': True})
    obligations = [
        status('solid-module-comparison',
            'Fixed B/E all small solid product and actual countable outer exchange; O=0. Native T-coreflection, D=T L[1], all-compact-generator criterion and arbitrary-polynomial-localization classification are proved.',
            'General completion criteria beyond supplied classes; Gamma conservativity inside the E-local t-invertible defect kernel remains open as of T272 (the known Gamma-invisible H has LH=0). Specified perfectoid receiver, effective descent and ComparisonNerve remain unsupplied.',
            ['theory272-solid.md', 'theory272-solid-independent-review.md', 'theory272-main-integration.md'],
            'B=Z[t,(1+t)^-1], E=Rlim iota(B/t^n), derived native solid tensors, limits and actual bonds'),
        status('higher-chow-localization',
            'Same octic odd boundary has an endpoint-only32-term rational cycle representative with coefficients +/-1/2 and genus-nine ruling curves; inherited same-cycle detector gives a nonzero total Chow class.',
            'Full-fibre rational-equivalence relations, evaluated compatible pairing, motivic stratum cocycle, and global Hodge comparisons are not supplied. Endpoint-only relations or abstract curve isomorphism do not settle them.',
            ['theory272-hodge.md', 'theory272-main-integration.md'], 'the named resolved split-octic central fibre and actual graph-unit boundary over C with Q coefficients'),
        status('ordinary-AC-ordered-relators',
            'Paid edgewise and endpoint-alignment transport prove signed peak-filtered reachability invariance; only unsigned C2 preserves native adjacency.',
            'Same atom/work-cap signed pruning is unsupported. Macro-first experiment has no fresh gain; endpoint-alignment performance is untested AS OF T272. General AC reachability remains open.',
            ['theory272-ac.md'], 'ordinary rank-two fourteen native moves, literal ordered target (x,y), exact atoms/peak/work'),
        status('mellin-residue-contour',
            'Actual inward angular Abel right boundary and three-sheet transfer differences exist in the stated strip, with finite a derivatives; ordinary right boundary diverges.',
            'L-derivative receivers, continuation beyond the closed strip, other regularization prescriptions, and individual-integral monodromy require separate proofs.',
            ['theory272-mellin.md', 'theory272-main-integration.md'], 'Gamma(s)^3 Gamma(a-s),1<Re a<2, upward c=+/-1/2 contours and labelled logarithms'),
    ]
    for scope in ('counterfactual-response-observer', 'native-kahler-response'):
        obligations.append(status(scope, 'No new native categorical Kahler benchmark input is closed by T272.',
            'Same-carrier off-diagonal full-response morphism and nonlinear moment comparison remain unsupplied; finite observer contacts are adjacent only.',
            ['theory272-conditioned-halo.md', 'theory272-search.md'], 'named categorical Kahler carrier; reading scopes are not native types'))
    for scope in ('finite-equivariant-graph-chains', 'equivariant-building-overlap'):
        obligations.append(status(scope, 'No new native global equivariant building or measurable-boundary input is closed by T272.',
            'Actual apartment/panel/triple-overlap maps, stabilizers, measurable-boundary and lattice-field hypotheses remain required; finite graph contacts supply no building adapter.',
            ['theory272-conditioned-halo.md', 'theory272-search.md'], 'named lattice/building receiver; finite graph reading scope is adjacent only'))
    return {'schema': 'Theory273ReadingLibraryOverlay-v1', 'automatic_promotions': 0,
        'parent': {'path': parent.LIBRARY, 'sha256': file_sha(ROOT/parent.LIBRARY), 'cards': 75, 'aliases': 30},
        'cards': cards, 'aliases': aliases, 'merged_card_count': 87, 'merged_alias_count': 72,
        'empty_reading_scopes': sorted(parent.EMPTY_READING_SCOPES),
        'scope_labels_are_types': False, 'aliases_are_transports': False,
        'alias_policy': 'manually reviewed result/subclaim address dedup; pins certify binding, not semantic equivalence by themselves',
        'as_of_theory': 272, 'as_of_commit': BASELINE,
        'current_scoped_obligations': obligations,
        'historical_scoped_obligations': deepcopy(old.packet['current_scoped_obligations']),
        'exposure': 'independent six questions visible during curation; no new retrieval outcomes; not a blind holdout',
        'excluded_future_math': 'all Theory273 mathematical results and experiments, including the author AC experiment'}


def validate_request(question, scope, limit, polarity, scopes):
    if type(scope) is not str or (polarity is not None and type(polarity) is not str):
        raise ValueError('literal reading scope/polarity required')
    parent.validate_request(question, scope, limit, polarity, scopes)


def validate_selected_sources(result):
    pins = {}
    for card in result['portfolio']:
        if type(card.get('source')) is not dict:
            raise ValueError('selected card requires a literal source reference')
        refs = [card['source'], card.get('additional_source')] + card.get('extra_passages', [])
        for alias in card.get('matched_aliases', []):
            refs += [alias['source'], alias.get('additional_source'), alias['claim_evidence'], alias.get('claim_receipt')]
        for ref in refs:
            if ref is None:
                continue
            if (type(ref) is not dict or type(ref.get('path')) is not str
                    or type(ref.get('sha256')) is not str or len(ref['sha256']) != 64):
                raise ValueError('selected reference requires literal path and SHA256')
            if 'line' in ref and (type(ref['line']) is not int or ref['line'] <= 0):
                raise ValueError('literal positive source line required')
            path, expected = ref['path'], ref['sha256']
            if file_sha(checked_path(path)) != expected or (path in pins and pins[path] != expected):
                raise ValueError('changed or conflicting selected source/receipt')
            pins[path] = expected
    return pins


class ReceiverPortfolio(parent.ReceiverPortfolio):
    def __init__(self, library=LIBRARY):
        packet = json.loads(checked_path(library).read_text())
        if (packet.get('automatic_promotions') != 0 or packet.get('aliases_are_transports') is not False
                or packet.get('as_of_theory') != 272 or packet.get('as_of_commit') != BASELINE):
            raise ValueError('unsafe library or unreviewed status frontier')
        inherited = parent.ReceiverPortfolio()
        expected_parent = {'path': parent.LIBRARY, 'sha256': file_sha(ROOT/parent.LIBRARY),
                           'cards': len(inherited.cards), 'aliases': len(inherited.aliases)}
        if packet['parent'] != expected_parent:
            raise ValueError('parent source library boundary changed')
        self.packet = packet
        self.cards, self.aliases = deepcopy(inherited.cards), deepcopy(inherited.aliases)
        self.pins = {**inherited.pins, library: file_sha(checked_path(library))}
        cache = {}
        for card in packet['cards']:
            if card['executable'] is not False or card['automatic_promotions'] != 0 or card['id'] in self.cards:
                raise ValueError('unsafe or duplicate new card')
            self._check_record(card, cache)
            self.cards[card['id']] = deepcopy(card)
        for alias in packet['aliases']:
            if (alias['id'] in self.cards or alias['id'] in self.aliases
                    or alias['canonical_id'] not in self.cards or not alias.get('claim_subset')
                    or alias.get('manually_reviewed_claim') is not True):
                raise ValueError('invalid or unreviewed alias')
            self._check_record(alias, cache)
            self._check_alias_claim(alias, source_payload(alias['source'], cache))
            self.aliases[alias['id']] = deepcopy(alias)
        if len(self.cards) != packet['merged_card_count'] or len(self.aliases) != packet['merged_alias_count']:
            raise ValueError('merged library cardinality changed')
        for obligation in packet['current_scoped_obligations']:
            if obligation['as_of_theory'] != 272 or obligation['as_of_commit'] != BASELINE:
                raise ValueError('future or unreviewed obligation frontier')
            for passage in obligation['evidence']:
                self._check_passage(passage)
        if packet['historical_scoped_obligations'] != inherited.packet['current_scoped_obligations']:
            raise ValueError('historical obligations rewritten')
        self.scopes = {s for card in self.cards.values() for s in card['receiver_scopes']} | set(packet['empty_reading_scopes'])
        self.index = DeterministicTextIndex(list(self.cards.values()), concepts=True)

    def _check_ref(self, ref):
        if (type(ref) is not dict or type(ref.get('path')) is not str
                or type(ref.get('sha256')) is not str or len(ref['sha256']) != 64):
            raise ValueError('literal pinned source reference required')
        if 'line' in ref and (type(ref['line']) is not int or ref['line'] <= 0):
            raise ValueError('literal positive source line required')
        super()._check_ref(ref)

    def _check_record(self, record, cache):
        super()._check_record(record, cache)
        addressed = record['source'].get('record_id')
        if addressed is not None and source_payload(record['source'], cache).get('id') != addressed:
            raise ValueError('source address resolves to a different record')

    def _check_alias_claim(self, alias, payload):
        evidence = alias['claim_evidence']
        self._check_ref(evidence)
        if evidence != self.cards[alias['canonical_id']]['additional_source']:
            raise ValueError('alias claim does not bind the canonical reviewed argument')
        attached = payload.get('evidence') or payload.get('source') or payload.get('provenance', {}).get('argument')
        if alias['kind'] == 'grammar-declaration-subclaim':
            receipt = alias.get('claim_receipt')
            self._check_ref(receipt)
            if (type(attached) is not str or attached != evidence['path']
                    or payload.get('receipt') != receipt or receipt != evidence
                    or payload.get('semantic_executable') is not False
                    or payload.get('executor') is not None or payload.get('automatic_promotions') != 0):
                raise ValueError('grammar evidence string and pinned receipt do not jointly bind the reviewed claim')
        elif attached != evidence:
            raise ValueError('alias payload does not point to the reviewed claim')

    def select(self, question, scope, pool, limit=8, polarity=None):
        validate_request(question, scope, limit, polarity, self.scopes)
        if type(pool) not in (list, tuple) or len(pool) > 128:
            raise ValueError('bounded literal source pool required')
        ids = []
        for row in pool:
            if type(row) is not dict or type(row.get('id')) is not str or not row['id'] or type(row.get('source')) is not dict:
                raise ValueError('source pool rows require literal IDs and source references')
            ids.append(row['id'])
            known = self.aliases.get(row['id']) or self.cards.get(row['id'])
            if known is not None:
                supplied = row['source']
                if not supplied or any(known['source'].get(key) != value for key, value in supplied.items()):
                    raise ValueError('global reviewed record source address changed')
        if len(ids) != len(set(ids)):
            raise ValueError('distinct source pool IDs required')
        result = super().select(question, scope, pool, limit, polarity)
        result['schema'] = 'Theory273ReceiverPortfolio-v1'
        result['status_as_of_theory'] = 272
        result['historical_statuses_retained'] = True
        result['selected_source_pins'] = validate_selected_sources(result)
        statuses = {}
        for obligation in result['current_scoped_obligations']:
            for passage in obligation['evidence']:
                self._check_passage(passage)
                statuses[passage['path']] = passage['sha256']
        result['scoped_status_source_pins'] = statuses
        result['issuance_reference_pins'] = {**result['selected_source_pins'], **statuses}
        result['aliases_are_native_bindings'] = False
        return result


if __name__ == '__main__':
    packet = build_library()
    path = install(LIBRARY, json_data(packet))
    print(json.dumps({'artifact': path.name, 'sha256': file_sha(path),
        'cards': packet['merged_card_count'], 'aliases': packet['merged_alias_count']}))

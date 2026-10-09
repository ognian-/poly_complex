"""Serialize selected primary-source recipes; this does not adjudicate them."""
import json
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'campaign-code/theory362/search-prep/external-sourcecards-draft-v1.json'
PASSAGES = 'campaign-code/theory362/conic-source/selected-passages-v1.json'
SOURCE = 'campaign-code/theory362/conic-source/source.tex'


def pin(path):
    return {'path': path, 'sha256': sha256((ROOT / path).read_bytes()).hexdigest()}


def main():
    selected = json.loads((ROOT / PASSAGES).read_text())
    by_id = {r['id']: r for r in selected['passages']}
    common = [
        'Perfect ground field of characteristic different from 2; source Chow correspondences have rational coefficients.',
        'Smooth projective threefold and projective surface with a proper conic bundle; discriminant nodes and double-line fibers must be checked on the receiver.',
        'Normalize the discriminant and line cover componentwise; retain involutions, choices, variance, orientation and Tate twist.',
        'Selected-source recipe does not supply a marked integral Betti basis, native GL10 coordinate columns or an affine filling.',
        'Rational Chow identities do not automatically imply a Z_(3) Chow-motive decomposition or a standing Hodge benchmark construction.',
    ]
    definitions = [
        ('relative-projector',
         'Nagel Saito normalized Prym relative Chow Kunneth middle projector',
         'Conic bundle Prym incidence rational projector complementary decomposition relative correspondence normalized line cover involution.',
         ['source_hypotheses', 'source_theorems', 'normalized_bundle', 'middle_incidence', 'middle_completeness'],
         'Candidate adapter: construct the actual normalized ruled incidence maps and check source hypotheses before importing the relative projector recipe.',
         ['source-relative Chow correspondence', 'actual normalized conic-incidence research receiver']),
        ('transpose-intersection',
         'Nagel Saito incidence transpose intersection involution sign and coefficient',
         'Prym incidence transpose composition intersection sign conic line correspondence sigma identity rational coefficient minus one half projector.',
         ['variance', 'middle_incidence', 'intersection_sign'],
         'Candidate adapter: distinguish the integral incidence maps from rational projector coefficients; derive any integral or odd-local Betti claim separately on the free physical receiver.',
         ['source Chow composition', 'physical integral Betti incidence research receiver']),
        ('absolute-middle-motive',
         'Nagel Saito absolute middle cohomology and rational Prym Chow motive',
         'Absolute h3 middle Chow motive conic bundle projective base surface h1 vanishing Prym rational Hodge structure Tate twist.',
         ['source_hypotheses', 'source_theorems', 'absolute_middle'],
         'Candidate adapter: verify base H1 vanishing and all field-dependent component data, then build the actual rational Chow correspondences; Hodge ranks alone are insufficient.',
         ['source rational Chow motive', 'actual compact Fermat middle-motive research receiver']),
        ('nodal-normalization',
         'Nagel Saito nodal discriminant and normalized admissible line cover',
         'Conic bundle discriminant nodal rank one double line Fano cover normalization ramification graph monodromy Prym boundary.',
         ['source_hypotheses', 'normalized_bundle', 'node_monodromy'],
         'Candidate adapter: check the singular relative Fano scheme and its proper normalization; do not replace its node fiber by a flat degree-two cover or turn graph history into an executable recorder.',
         ['source normalized line cover', 'actual conic-bundle boundary research receiver']),
    ]
    cards = []
    for slug, name, text, spans, adapter, anchors in definitions:
        cards.append({
            'id': 't362-external-0806.1507v2-' + slug,
            'collection': 'reviewed-external-source-card', 'paper_id': '0806.1507v2',
            'title': 'Relative Chow-Kunneth decompositions for conic bundles and Prym varieties',
            'authors': ['Jan Nagel', 'Morihiko Saito'], 'name': name,
            'text': name + '. ' + text,
            'input_sort': 'SourceCard', 'executable': False, 'semantic_executable': False,
            'authority': 'selected primary-source proposition or guarded research recipe; not a receiver theorem',
            'status': 'source-scoped candidate adapter; root admission required for receiver claims',
            'source_ref': pin(SOURCE),
            'selected_passages': [by_id[s] for s in spans],
            'source_identity': {'arxiv': '0806.1507', 'version': 2, 'mirrored': False},
            'native_receiver_anchors': anchors,
            'receiver_adapter_obligation': adapter,
            'coefficient_guard': 'CHow source over Q; integral Betti comparison is a separate receiver-local argument',
            'domain_guard': 'proper smooth projective conic-bundle geometry with normalized discriminant',
            'variance_guard': 'incidence and transpose distinguished; Tate twist retained',
            'guards': common,
            'automatic_promotions': 0,
        })
    result = {
        'schema': 'ReviewedExternalSourceCards-v1',
        'branch': 'selected external primary sources; separate from read-only mirrors',
        'card_count': len(cards), 'cards': cards,
        'selected_source_manifest': pin(PASSAGES),
        'source_reader_packet': pin('campaign-code/theory362/conic-source/advisory-packet-v1.json'),
        'card_authority': 'source-scoped advisory only; root reviews activation and receiver mathematics separately',
        'activation_review_pending': True,
        'mirrored_corpus_counts_changed': False,
        'new_native_rules': 0, 'automatic_promotions': 0,
    }
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(str(OUT.relative_to(ROOT)))


if __name__ == '__main__':
    main()

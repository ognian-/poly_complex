"""Freeze the verified Theory265 state after its publication commit."""
import json
import subprocess

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory265_validate import snapshot


def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT / path)}


def close():
    validation = json.loads((ROOT / 'theory265-validation.json').read_text())
    assert validation['passed'] and validation['tested_snapshot'] == snapshot()
    assert validation['unit_tests'] == 51 and validation['lean_theorems'] == 5
    assert validation['live_native_status'] == 'constructed'
    publication = json.loads((ROOT / 'theory265-publication.json').read_text())
    coverage = json.loads((ROOT / 'adjudication/theory265/coverage-v1.json').read_text())
    assert publication['work_addresses'] == 45
    assert coverage['combined_reviewed'] == 223920
    status = subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT, text=True)
    allowed = {'theory265-closure.json', 'evidence/Theory265-campaign-manifest-v1.json'}
    assert all(line[3:] in allowed for line in status.splitlines()), status
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    requirements = {
        'scope_and_baseline': ['theory265-plan.md'],
        'semistable_product_and_detected_regulator': ['theory265-hodge.md', 'theory265-hodge.json'],
        'integral_solid_and_completion_guards': ['theory265-solid.md', 'theory265-solid.json'],
        'witnessed_AC_and_bounded_geometric_producer': ['theory265-ac.md', 'theory265-ac-v3.json'],
        'native_coinput_production_and_feedback': ['theory265-inputs.md', 'theory265-search.json'],
        'disjoint_role_review_at_exact_authority': ['theory265-bulk-adjudication.md', 'adjudication/theory265/coverage-v1.json'],
        'actual_registry_search_contrast': ['theory265-source-search-review.md', 'theory265-source-search-runs.json'],
        'fresh_blind_four_client_halo': ['theory265-blind-halo.json', 'theory265-conditioned-halo.json'],
        'read_only_mirrored_corpus': ['theory265-corpus-review.md', 'theory265-corpus-review.json'],
        'independent_and_main_adjudication': ['theory265-independent-review.json', 'theory265-native-review.json', 'theory265-main-mathematics.md'],
        'trajectory_policy_readiness': ['theory265-policy.md', 'theory265-policy.json'],
        'selective_formal_kernel': ['env-lean/EnvLean/Theory265AC.lean'],
        'append_only_publication_and_live_execution': ['theory265-publication.json', 'theory265-validation.json'],
        'synthesis_successor_and_roadmap': ['theory265.md', 'global-relation-complex-roadmap.md'],
    }
    manifest = {
        'schema': 'Theory265CampaignManifest-v1',
        'baseline': '1bbe7a5a9f235593af666d335a37d8cd8a33eabe',
        'head_before_closure_commit': head,
        'validation': pin('theory265-validation.json'),
        'requirement_evidence': {k: [pin(p) for p in paths] for k, paths in requirements.items()},
        'tested_artifacts': validation['tested_snapshot'],
        'work_range': [38635, 38679],
        'automatic_promotions': 0,
        'authority': 'completion of this scoped campaign, not completion of its remaining mathematical frontiers',
    }
    manifest_path = 'evidence/Theory265-campaign-manifest-v1.json'
    install(manifest_path, json_data(manifest))
    closure = {
        'schema': 'Theory265Closure-v1', 'completed': True,
        'head_before_closure_commit': head, 'manifest': pin(manifest_path),
        'validation': pin('theory265-validation.json'),
        'work_count': 45, 'source_role_reviewed': 223920, 'historical_population': 279845,
        'remaining_source_roles': 55925, 'grammar_added': 8, 'coordinates_added': 8,
        'automatic_promotions': 0, 'all_fifteen_hard_gates_open': True,
        'lanes': {
            'blind': 'fresh four-client sentinel frozen before conditioning',
            'corpus': 'pinned mirrored Sasaki and solid sources; read-only receiver-hypothesis review',
            'independent': 'rotated AC, solid, Hodge/input, native and publication reviews',
            'bulk': 'eighth disjoint role-contract tranche, exceptional main judgments and two rejected source bindings',
            'search': 'new typed coinput routes and explicit feedback; registry-only contrast unchanged at fixed cap',
            'policy': 'fourteen correlated trajectories in eleven instance families; training gate closed',
            'formal': 'five group identities, not the entire geometric or analytic theory',
        },
        'no_ops': ['new-contact triage: no changed top-four source portfolios',
                   'learned training: inadequate leakage-clean independent-family evaluation'],
        'unchanged_clients': ['categorical-Kahler hard gates', 'discrete-Lie hard gates'],
        'outside_scope': ['competition submission', 'sibling repository modification', 'automatic claim promotion'],
        'successor': 'resolved octic join with image detection; nonstationary solid comparison; AC witness/geometry acquisition; constructive coinput routing and a prospectively tested retrieval intervention',
    }
    install('theory265-closure.json', json_data(closure))
    print('Theory265 verified closure frozen')


if __name__ == '__main__':
    close()

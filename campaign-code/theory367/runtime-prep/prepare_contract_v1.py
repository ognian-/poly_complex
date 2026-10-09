"""Prepare advisory dependency contract; root review/activation is separate."""
import ast
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent


def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())


def closure(paths):
    pending=list(paths);seen=set()
    # All statically imported repository helpers, including imports in functions.
    # Imported stdlib is part of the declared trusted Python implementation.
    while pending:
        path=pending.pop()
        if path in seen: continue
        seen.add(path)
        tree=ast.parse((ROOT/path).read_text())
        for node in ast.walk(tree):
            names=[alias.name for alias in node.names] if isinstance(node,ast.Import) else [node.module] if isinstance(node,ast.ImportFrom) else []
            for name in names:
                if not name: continue
                for directory in ('apoly','campaign-code/theory366/higher-history','campaign-code/theory363/work2-fold'):
                    candidate=directory+'/'+name.replace('.','/')+'.py'
                    if (ROOT/candidate).is_file(): pending.append(candidate);break
    return [pin(path) for path in sorted(seen)]


def main():
    authors={
        'moment_poly':dict(path='campaign-code/theory367/orthogonal/moment_poly_constructor_v1.py',callables=['guard','construct']),
        'nygaard':dict(path='campaign-code/theory367/orthogonal/projective_Nygaard_v1.py',callables=['guard','construct']),
        'clock':dict(path='campaign-code/theory367/clock-object/exact_ports_v1.py',callables=['graph_bounds','normal_order_bound','invariant_ceiling','cosine_nonlumpability']),
        'reachability':dict(path='campaign-code/theory367/higher-history/initialized_reachability_v1.py',callables=['bounded_point_guard','certify']),
    }
    for ref in authors.values(): ref.update(pin(ref['path']))
    assert authors['clock']['sha256']=='444d7556da6f70fb8c3d655bac28975a61061e76f1facca9223d668da89cdf3f'
    pins=closure([ref['path'] for ref in authors.values()])
    pins.append(pin('campaign-code/theory367/higher-history/finite-native-port-contract-v1.json'))
    contract=dict(schema='Theory367ReviewedFiniteAuthorPortContract-v1',root_review_accepted=False,
        automatic_promotions=0,author_order=list(authors),authors=authors,pins=pins,
        authority='advisory finite native binding proposal; root alone adjudicates/activates',
        trusted_runtime='Python standard library and trusted local process/kernel; all imported repository helpers SHA-pinned',
        wire=dict(literal_limits=dict(bytes=1000000,nodes=100000,depth=24,string_characters=4096,integer_bits=512),
                  type_sensitive_expected_equality='canonical JSON, complete authored result; True never aliases1',
                  exact_envelope_fields=['input_sort','packet','expected_goal'],source_card_cast=False),
        guards=dict(moment_poly='literal permutation0..3; orientation+/-1; root0..80; all91 complement integers <=256bits; actual Z ordinary cellular maps only',
            nygaard='author prime2..97,d0..12,r1..24,s1..12,torsion1..24(optional omitted). Before any pow: s*r*bit_length(p)<=512. This native subset does not limit the separate written geometry.',
            clock='operation enum. All three require0<r<1/3. invariant_ceiling alone additionally C_squared^2/4<1. normal_order_bound requires separately declared matching branch producer and positive GLOBAL weight bounds; Gamma event mass is not a floor.',
            reachability='Mandatory independently supplied initialized point and full expected result. Canonical raw rational strings<=4096chars and<=2467decimaldigits/component BEFORE Fraction; exact <=8192bits after parse. All four budgets positive exact ints with caps8192bits/1024prefix/256work/140000micro.'),
        budget_stop='bounded unknown, never mathematical obstruction; code exceptions remain implementation failures',
        nonclaims=['No source recipe cast, atlas mutation, automatic promotion, PDE observer, arbitrary machine compiler, Floer/quantum or analytic proof execution.',
                   'Complete equality checks only the exact bounded supplied-input authored computation; written topology, geometry and analytic antecedents remain separate.'])
    (HERE/'author-port-contract-v1.json').write_text(json.dumps(contract,sort_keys=True,indent=2)+'\n')
    operational=dict(schema='Theory367FiniteNativeOperationalContract-v1',root_review_accepted=False,
        status='advisory prepared; sole digest activation only after root review',automatic_promotions=0,
        new_native_rules=4,new_native_interfaces=4,native_rules=427,native_interfaces=439,
        author_contract='campaign-code/theory367/runtime-prep/author-port-contract-v1.json',
        planning_default=True,independent_live_goal_required=True,independent_complete_expected_result_required=True,
        independent_expected_initial_required=True,native_input_inferred_from_question=False,SourceCard_cast=False,
        accepted_computation_authority='exact bounded supplied-input computation only',
        analytic_geometric_or_universal_proofs_executed=False,
        declaration_boundary='Parent362 unsealed constructor; complete inherited365/366 pin union and new engine BEFORE first367seal; never mutate sealedParent366',
        exception_boundary='Only declared ValueError guards are rejected; FiniteBudgetStop is budget-stop; TypeError/KeyError/AssertionError remain code failures.',
        source_policy='new reviewed_metadata_families arm: full original scored eligible metadata before cap; first highest-ranked exact reviewed family; retain full raw_source_result, siblings and contexts')
    (HERE/'operational-contract-v1.json').write_text(json.dumps(operational,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(author_dependencies=len(pins),root_review_accepted=False,automatic_promotions=0)))


if __name__=='__main__': main()

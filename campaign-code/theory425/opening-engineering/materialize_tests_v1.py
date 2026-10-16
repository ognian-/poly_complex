"""Explicit materializer for compact425 execution and role views. Read-only."""
import importlib.util
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]


def helper():
    spec=importlib.util.spec_from_file_location('theory425_opening_materializer_adapter',HERE/'opening_adapter_v1.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def materialize_tests(view,store=None):
    adapter=helper();store=store or adapter.Inputs()
    tests=adapter.C.materialize_tests(view,store)
    if hasattr(store,'finish'):store.finish()
    return tests


def materialize_role(role_view,store=None):
    adapter=helper();store=store or adapter.Inputs()
    view=store.checked(role_view['execution_view'])
    tests=adapter.C.materialize_tests(view,store)
    ordinals=role_view['ordinal_list']
    adapter.need(role_view['exact_test_occurrences']==[view['test_occurrences'][n-1]for n in ordinals],'Role test references differ')
    selected=[tests[n-1]for n in ordinals]
    adapter.need([t['ordinal']for t in selected]==ordinals,'Role materialized ordering differs')
    if hasattr(store,'finish'):store.finish()
    return selected


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('view');p.add_argument('--role',action='store_true')
    args=p.parse_args();view=json.loads((ROOT/args.view).read_bytes())
    tests=materialize_role(view)if args.role else materialize_tests(view)
    print(json.dumps(dict(tests=len(tests),ordinals=[t['ordinal']for t in tests],original_fields_preserved=True,automatic_promotions=0)))

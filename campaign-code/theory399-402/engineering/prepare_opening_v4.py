"""Stage complete assignments and a request, advisory unless root adjudicates.

Every source/test/binding ownership predicate is reused from pinned v5. Only
campaign routing, new-goal identity and explicit advisory authority change.
Neither mode writes the proposed authority destinations.
"""
from pathlib import Path
import argparse,importlib.util,inspect,json,sys
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('new_transition',HERE/'transition_v4.py')
adapter=importlib.util.module_from_spec(spec);spec.loader.exec_module(adapter)

def load_renderer():
    ref=adapter.read(str((HERE/'opening-sources-v1.json').relative_to(adapter.ROOT)))['reviewed_opening_renderer']
    adapter.need(adapter.pin(ref['path'])==ref,'Reviewed opening renderer changed')
    spec=importlib.util.spec_from_file_location('pinned_opening',adapter.ROOT/ref['path'])
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    module.__file__=str(Path(__file__).resolve())
    module.EVIDENCE_KEYS=module.EVIDENCE_KEYS+('prospective_effort_budget',)
    one=adapter.replace_once
    source=inspect.getsource(module.assignments)
    source=one(source,"need(n in (392, 393, 394), 'Only Theory392–394')","need(n in (399, 400, 401, 402), 'Only Theory399–402')")
    source=one(source,"need(routing['root_adjudicated'] is True and routing['automatic_promotions'] == 0,\n         'Explicit root-reviewed routing required')","need(type(routing['root_adjudicated']) is bool and routing['automatic_promotions'] == 0,\n         'Explicit advisory or root-reviewed routing required')")
    source=one(source,'root_adopted=True, root_adoption_required=False','root_adopted=routing[\'root_adjudicated\'], root_adoption_required=not routing[\'root_adjudicated\']')
    exec(compile(source,str(Path(__file__).resolve())+':reviewed-assignments','exec'),module.__dict__)
    source=inspect.getsource(module.preview)
    source=one(source,"'campaign-code/theory390-394/engineering/transition_v10.py'","'campaign-code/theory399-402/engineering/transition_v4.py'")
    source=one(source,'spec.loader.exec_module(engine)','spec.loader.exec_module(engine)\n    engine = engine.base')
    source=one(source,"need(n in (392, 393, 394), 'Only Theory392–394')","need(n in (399, 400, 401, 402), 'Only Theory399–402')")
    source=one(source,"f'campaign-code/theory390-394/engineering/captures-v10/theory{n}/capture-manifest-v1.json'","f'campaign-code/theory399-402/engineering/captures-v4/theory{n}/capture-manifest-v1.json'")
    source=one(source,'routing = engine.read(routing_pin)',"routing = engine.read(routing_pin)\n    need(not args.root_adjudicated or routing.get('root_adjudicated') is True, 'Root mode requires an already root-adjudicated routing')\n    routing = dict(routing, root_adjudicated=args.root_adjudicated)")
    source=one(source,"need(goal['status'] == 'active' and all(goal[k] == old_goal[k] for k in ('threadId', 'objective')),\n         'Same active enclosing goal required')","engine.goal_gate(n, goal, old_goal, dict(evidence, requested_campaign_count=4, authorized_campaigns=[399,400,401,402]), old)\n    engine.current_budget(n,evidence)")
    source=one(source,"reason=routing['reason'], root_adjudicated=True, automatic_promotions=0)","reason=routing['reason'], root_adjudicated=args.root_adjudicated, automatic_promotions=0)")
    source=one(source,'request = dict(evidence, assignments=assigned, routing=route, root_adjudicated=True,\n                   requested_campaign_count=5, authorized_campaigns=[390, 391, 392, 393, 394], automatic_promotions=0)',"request = dict(evidence, assignments=assigned, routing=route, root_adjudicated=args.root_adjudicated,\n                   requested_campaign_count=4, authorized_campaigns=[399,400,401,402], automatic_promotions=0)")
    source=source.replace("f'opening-support/previews-v5/theory{n}/'","f'opening-support/{mode}/theory{n}/'")
    source=one(source,"f'opening-support/previews-v5/theory{n}/preview-manifest-v1.json'","f'opening-support/{mode}/theory{n}/preview-manifest-v1.json'")
    source=one(source,'outputs = {}',"mode = 'root-reviewed-v4' if args.root_adjudicated else 'advisory-v4'\n    outputs = {}")
    source=one(source,"need(len(raw) < 1_000_000, 'Compact artifact cap exceeded')","need(len(raw) < engine.opening_artifact_cap(destination), 'Explicit opening artifact cap exceeded')")
    source=one(source,"outputs=staged, counts=counts, authority_writes_performed=False, root_review_and_install_required=True,","outputs=staged, counts=counts, root_adjudicated=args.root_adjudicated, authority_writes_performed=False, root_review_and_install_required=True,")
    exec(compile(source,str(Path(__file__).resolve())+':reviewed-preview','exec'),module.__dict__)
    return module

renderer=load_renderer()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repository',default='.')
    p.add_argument('--campaign',type=int,required=True)
    p.add_argument('--routing',required=True)
    for key in renderer.EVIDENCE_KEYS:p.add_argument('--'+key.replace('_','-'),required=True)
    p.add_argument('--root-adjudicated',action='store_true',help='Root only, after review; requires root-reviewed routing and still stages only')
    args=p.parse_args();print(json.dumps(renderer.preview(args),indent=2,sort_keys=True))

if __name__=='__main__':main()

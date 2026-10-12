#!/usr/bin/env python3
"""Engineering fixtures only; do not inspect or prepare a live future campaign."""
from hashlib import sha256
from pathlib import Path
import ast
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import migrate_campaign_v2 as migration

HERE = Path(__file__).resolve().parent


def run():
    checks = []

    def ok(name, condition):
        assert condition, name
        checks.append(dict(name=name, status="PASS"))

    def rejected(name, function):
        try:
            function()
        except (ValueError, subprocess.CalledProcessError):
            checks.append(dict(name=name, status="PASS"))
        else:
            raise AssertionError(name + " was accepted")

    original = migration.sources()
    ok("pinned corrected helper directory publisher and runner selected",
       "publication-prep/publish_scoped_math_v1.py" in original and
       "publication-prep/run_publication_v1.py" in original and
       "publication-prep/publish_scoped_math_v2.py" not in original)
    ok("simultaneous substitutions preserve immediate predecessor and older history",
       migration.migrate("x='theory382 Theory383 Theory384 theory381-385 1383 3830'", 385, "fixture.py")
       == b"x='theory384 Theory385 Theory386 theory381-385 1383 3830'")
    rejected("campaign outside the requested chain rejected",
             lambda:migration.plan_files(386))
    with tempfile.TemporaryDirectory(prefix="theory384385-engineering-") as temp:
        root = Path(temp)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        for campaign in (384, 385):
            files = migration.plan_files(campaign)
            directory = root / f"campaign-code/theory{campaign}"
            for relative, raw in files.items():
                file = directory / relative
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(raw)
                if file.suffix == ".py":
                    ast.parse(raw, filename=str(file))
            ok(f"all Theory{campaign} generated sources parse", True)
            migration.destination_checks(directory, files)
            ok(f"identical Theory{campaign} interrupted installation accepted", True)
            conflict = next(path for path in files if path.endswith(".py"))
            saved = (directory/conflict).read_bytes()
            (directory/conflict).write_bytes(b"different")
            rejected(f"Theory{campaign} destination conflicts reject before writing",
                     lambda:migration.destination_checks(directory, files))
            (directory/conflict).write_bytes(saved)
            publisher = files["publication-prep/publish_scoped_math_v1.py"].decode()
            ok(f"Theory{campaign} mathematical and publication admissions distinct",
               f"ADMISSION='campaign-code/theory{campaign}/root/scoped-math-publication-admission-v1.json'" in publisher
               and f"root_decision=pin('campaign-code/theory{campaign}/root/scoped-math-admission-v1.json')" in publisher)
            ok(f"Theory{campaign} complete historical service prefix retained",
               "services[:len(previous_services)]==previous_services" in publisher)
            closure = files["closure-prep/finish_campaign_v1.py"].decode()
            ok(f"Theory{campaign} remaining-campaign narration correct",
               "Two requested campaigns remain" not in closure and
               ("One requested campaign remains" in closure if campaign == 384 else
                "No Theory386 campaign is opened" in closure))
            combined = "\n".join(raw.decode() for path,raw in files.items() if path.endswith(".py"))
            ok(f"Theory{campaign} current coverage starts at v1 without old helper namespace",
               "complete-receiver-coverage-v2.json" not in combined and
               "complete-receiver-coverage-v1.json" in combined and
               f"campaign-code/theory{campaign}/publication-prep-v2" not in combined)
            ok(f"Theory{campaign} closure fixture derives parent-dependent ledger count",
               "changed['ledger_events']==154" not in files["closure-prep/selfcheck_v1.py"].decode())
            proc = subprocess.run([sys.executable, str(directory/"publication-prep/selfcheck_v1.py")],
                                  capture_output=True, text=True, env=env)
            if proc.returncode:
                raise AssertionError(proc.stderr[-6000:])
            result = json.loads(proc.stdout)
            ok(f"Theory{campaign} inherited file/ledger and alias hostile checks pass",
               result["status"] == "PASS" and result["authoritative_writes"] == 0)
            script = r'''
from pathlib import Path
from hashlib import sha256
import json,runpy,sys
root=Path(sys.argv[1]);campaign=int(sys.argv[2]);previous=campaign-1
sys.path.insert(0,str(root/f'campaign-code/theory{campaign}/publication-prep'))
import input_versions_v1 as versions
import campaign_context_v1 as context
def put(path,value):
 p=root/path;p.parent.mkdir(parents=True,exist_ok=True)
 raw=json.dumps(value,sort_keys=True).encode();p.write_bytes(raw)
 return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
# Every previous role has a later version; v1 does not even exist.
data=dict(schema=f'Theory{previous}RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs={})
for role,stem in versions.ROLE_STEMS.items():
 version=6 if role=='record_assembly' else 4
 data['inputs'][role]=put(f'campaign-code/theory{previous}/root/{stem}-v{version}.json',
    dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
map_ref=put(f'campaign-code/theory{previous}/root/input-versions-v1.json',data)
pub_ref=put(f'theory{previous}-scoped-math-publication-v1.json',dict(root_input_versions=map_ref))
capture_ref=put(f'campaign-code/theory{campaign}/continuity-prep/predecessor-capture-v1.json',dict(previous_publication=pub_ref))
put(context.DESCRIPTOR,dict(capture=capture_ref))
for role,ref in data['inputs'].items():
 assert context.predecessor_input_path(role,root)==ref['path']
bad=dict(data,root_adjudicated=False)
try:versions.validate_role_map(bad,root,campaign=previous,minimum_versions={k:1 for k in versions.ROLE_STEMS})
except ValueError:pass
else:raise AssertionError('Missing root authority accepted')
module=runpy.run_path(str(root/f'campaign-code/theory{campaign}/closure-prep/finish_campaign_v1.py'))
for c in range(381,386):
 g=module['goal_fields'](c)
 assert g['goal_complete'] is False and g['goal_scope_achieved'] is False and g['enclosing_goal_still_active'] is True
# Verify current-context counts are genuinely dynamic using a tiny fake capture.
count=dict(parents=3,facets=5,bindings=8,source_actions=2,contexts=13)
capture=dict(campaign=campaign,previous_campaign=previous,automatic_promotions=0,goal_complete=False,
 five_campaign_ordinal=campaign-380,enclosing_goal={'path':'theory381-385-goal-v1.json'},
 repository_commit='a'*40,previous_checked_service_count=2,first_work_number=904,
 previous_frontier_manifest={'path':'discovery-frontier/manifest-v77.json'},next_manifest_version=78,
 ledger_events=123,ledger_prefix={'same':'pin'},complete_predecessor_scope={'same':'scope'},counts=count)
frontier=dict(event_count=123,event_prefix=capture['ledger_prefix'],successor=capture['complete_predecessor_scope'])
actual=context.validate_capture(capture,{'services':[{'id':'a'},{'id':'b'}]},
 {'works':[{'path':'work-901.md'},{'path':'work-903.md'}]},frontier,
 {'runtime_revision':{'native_rules':17,'native_interfaces':19}}, {'hard_gates_closed':0,'hard_gates':4})
assert actual['first_work_number']==904 and actual['native_rules']==17 and actual['counts']['bindings']==8
for key,value in [('five_campaign_ordinal',0),('previous_checked_service_count',3),('first_work_number',41968),('goal_complete',True)]:
 bad=dict(capture,**{key:value})
 try:context.validate_capture(bad,{'services':[{},{}]},{'works':[{'path':'work-903.md'}]},frontier,
  {'runtime_revision':{'native_rules':17,'native_interfaces':19}},{'hard_gates_closed':0,'hard_gates':4})
 except ValueError:pass
 else:raise AssertionError('Changed capture accepted: '+key)
print(json.dumps(dict(status='PASS',roles=len(data['inputs']),goal_cases=5,changed_count_cases=5)))
'''
            proc = subprocess.run([sys.executable,"-c",script,str(root),str(campaign)],
                                  capture_output=True,text=True,env=env)
            if proc.returncode:
                raise AssertionError(proc.stderr[-6000:])
            result = json.loads(proc.stdout)
            ok(f"Theory{campaign} later predecessor role versions and changed counts preserved",
               result["roles"] == 7 and result["changed_count_cases"] == 5)
            ok(f"Theory{campaign} all five goal boundaries remain active", result["goal_cases"] == 5)
        # Exercise the complete continuation capture/Adapter in tiny Git fixtures.
        # The prior v2 coverage has a deliberately conflicting v1 decoy, so a
        # silent version downgrade would produce the wrong residual and fail.
        helper_dir=migration.ROOT/"campaign-code/theory381-385/continuation-prep"
        sys.path.insert(0,str(helper_dir))
        import continuation_v1 as engine
        from read_inventory_v1 import Adapter
        source=(helper_dir/"selfcheck_v1.py").read_text()
        fixture_node=next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=="fixture")
        fixture_source=ast.get_source_segment(source,fixture_node)
        for campaign in (384,385):
            prior=campaign-1
            coverage_path=f"campaign-code/theory{prior}/root/complete-receiver-coverage-v2.json"
            transformed=fixture_source.replace("theory381-385", "PINNED_CHAIN_GOAL")
            transformed=re.sub(r"(?<![0-9])(381|382)(?![0-9])",
                lambda m:str(prior if m.group()=="381" else campaign),transformed)
            transformed=transformed.replace("PINNED_CHAIN_GOAL","theory381-385")
            transformed=transformed.replace('"coverage.json"',repr(coverage_path))
            namespace={"engine":engine,"sha256":sha256}
            exec(compile(transformed,"<tiny-versioned-coverage-fixture>","exec"),namespace)
            fixture_root=root/f"coverage-routing-{campaign}";fixture_root.mkdir()
            put,commit,pointer=namespace["fixture"](fixture_root)
            prior_coverage=json.loads((fixture_root/coverage_path).read_bytes())
            stale=json.loads(json.dumps(prior_coverage))
            stale["rows"][0]["current_residual"]="STALE V1 MUST NOT BE SELECTED"
            put(coverage_path.replace("-v2.json","-v1.json"),stale)
            commit("fixture historical coverage v1 decoy")
            out=fixture_root/f"campaign-code/theory{campaign}/continuity-prep"
            engine.prepare(fixture_root,campaign,out)
            adapter=Adapter(out/"adapter-input-v1.json",fixture_root)
            payload=adapter.binding_payload("p","f")
            capture=json.loads((out/"predecessor-capture-v1.json").read_bytes())
            ok(f"Theory{campaign} capture follows exact historical v2 frontier coverage",
               capture["inventory_spec"]["current_adjudication_documents"]["latest_complete_coverage"]["path"]==coverage_path)
            ok(f"Theory{campaign} complete Adapter rejects the historical v1 decoy by routing",
               adapter.documents["latest_complete_coverage"]["path"]==coverage_path and
               payload["latest_receiver"]["latest_root_current_residual"]=="latest exact missing map")
            ok(f"Theory{campaign} complete versioned coverage fixture pins verify",adapter.verify()>10)
        gitroot = root/"tiny-git";gitroot.mkdir()
        def git(*args):
            return subprocess.run(["git","-C",str(gitroot),*args],check=True,
                                  stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        git("init","-q");git("config","user.email","engineering-fixture@example.invalid")
        git("config","user.name","Engineering fixture")
        (gitroot/"sample.txt").write_text("fixture\n")
        git("add","sample.txt");git("commit","-qm","fixture")
        rejected("missing upstream rejected before preparation",
                 lambda:migration.ensure_pushed_clean(gitroot))
        branch=git("branch","--show-current").stdout.strip()
        head=git("rev-parse","HEAD").stdout.strip()
        git("config",f"branch.{branch}.remote",".")
        git("config",f"branch.{branch}.merge","refs/heads/pushed-fixture")
        git("update-ref","refs/heads/pushed-fixture",head)
        pushed=migration.ensure_pushed_clean(gitroot)
        ok("clean matching local upstream accepted without network",
           pushed["head"]==pushed["local_upstream_commit"] and not pushed["remote_contact_performed"])
        (gitroot/"sample.txt").write_text("changed\n")
        rejected("dirty predecessor rejected", lambda:migration.ensure_pushed_clean(gitroot))
        git("add","sample.txt");git("commit","-qm","unpublished fixture")
        rejected("unpublished clean predecessor rejected", lambda:migration.ensure_pushed_clean(gitroot))
    receipt = dict(schema="Theory384385MigrationEngineeringSelfcheck-v2",status="PASS",
        checks=checks,source_manifest=migration.pin(migration.MANIFEST),
        driver=migration.pin(HERE/"migrate_campaign_v2.py"),selfcheck=migration.pin(Path(__file__)),
        mathematical_replays=0,live_campaign_captures=0,live_campaign_opens=0,
        live_publication_executions=0,live_closure_executions=0,
        future_baselines_or_counts_invented=0,automatic_promotions=0,root_adjudicated=False)
    path=HERE/"selfcheck-receipt-v2.json"
    raw=migration.canonical(receipt)
    if path.exists():
        assert path.read_bytes()==raw,"Immutable selfcheck receipt already differs"
    else:
        path.write_bytes(raw)
    print(json.dumps(dict(status="PASS",checks=len(checks),receipt=migration.pin(path))))


if __name__=="__main__":
    run()

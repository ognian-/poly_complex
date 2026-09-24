"""Append-only fail-closed audit of the frozen native-memory v1 packet."""
import ast, gzip, json, time
from theory258_bulk_native_memory import NativeRouteEmitter, FACTORIES, expression, bind_projection
from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_role_kernels import SnapshotSources, require


def invalidate_targets(node, env):
    # Unknown assignment/control effects never leave an older scalar binding.
    for child in ast.walk(node):
        if isinstance(child, ast.Name) and isinstance(child.ctx, ast.Store): env.pop(child.id, None)
        if isinstance(child, (ast.Assign, ast.AugAssign)):
            for target in child.targets if isinstance(child, ast.Assign) else [child.target]:
                while isinstance(target, (ast.Subscript, ast.Attribute)): target = target.value
                if isinstance(target, ast.Name): env.pop(target.id, None)


class StrictNativeRouteEmitter(NativeRouteEmitter):
    def __init__(self, sources, prefix):
        self._strict_started = False
        super().__init__(sources, prefix)

    def prepare(self, env):
        build=next(n for n in self.tree.body if isinstance(n, ast.FunctionDef) and n.name=="build")
        begin=next(i for i,n in enumerate(build.body) if isinstance(n,ast.Assign)
                   and any(isinstance(t,ast.Name) and t.id==("routes" if self.prefix in ("RW3","RWT") else "proof_routes") for t in n.targets))
        # Remove values from the v1 permissive prelude and reconstruct its
        # literal/read-only data assignments in native order. No stale fallback.
        for node in build.body[:begin]: invalidate_targets(node,env)
        for node in build.body[:begin]:
            if isinstance(node,ast.Assign):
                try:
                    value=expression(node.value,env)
                    for target in node.targets: bind_projection(target,value,env)
                except (ValueError,KeyError,TypeError,IndexError,AttributeError): invalidate_targets(node,env)
            elif not isinstance(node,ast.FunctionDef): invalidate_targets(node,env)

    def walk(self, statements, env, context):
        if not self._strict_started:
            self._strict_started=True
            self.prepare(env)
        before=len(self.errors)
        for node in statements:
            super().walk([node],env,context)
            if len(self.errors)!=before:
                self.rows.clear()
                raise ValueError("unsupported route dependency/control rejects the entire emitter")


def run():
    start=time.monotonic(); sources=SnapshotSources(); result={}
    prior="adjudication/theory258/bulk-native-memory-v1.jsonl.gz"
    rows=[json.loads(x) for x in gzip.open(ROOT/prior,"rt")]
    for prefix in FACTORIES:
        emitter=StrictNativeRouteEmitter(sources,prefix)
        selected=[x for x in rows if x["record_id"].split("-")[0]==prefix]
        for old in selected:
            hit=emitter.rows[old["record_id"]]
            require(digest(hit["payload"])==old["payload_sha256"],"strict full payload differs")
            require(digest(hit["native_loop_operands"])==digest(old["retained_claim"]["native_loop_operands"]),"strict native loop operands differ")
        result[prefix]={"selected":len(selected),"emitted":len(emitter.rows),"errors":len(emitter.errors)}
    require(all(sources.verify_unchanged().values()),"strict native sources changed")
    summary={"schema":"Theory258-native-strict-audit-v1","supersedes_policy_not_frozen_evidence":prior,
             "prior_sha256":file_sha(ROOT/prior),"selected":len(rows),"all_payloads_and_loop_operands_identical":True,
             "factories":result,"source_pins":sources.pins,"automatic_promotions":0,"fresh_mathematical_results":0,
             "mathematical_claims_verified":0,"script_elapsed_seconds":time.monotonic()-start,
             "code_sha256":file_sha(ROOT/"apoly/theory258_bulk_native_strict.py")}
    install("adjudication/theory258/bulk-native-strict-audit-v1.json",json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k!="source_pins"},indent=2))

if __name__=="__main__":run()

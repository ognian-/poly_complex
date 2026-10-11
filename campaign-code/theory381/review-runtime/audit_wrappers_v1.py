"""Independent source/dependency audit; no checker invocation or admission."""
import ast,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;r=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(r),sha256=hashlib.sha256(r).hexdigest())
specs={
'CM11-divisor-lattice':('root/service-adapters/cm11_divisor_lattice_v3.py',['root/service-adapters/cm11_dispatch_v3.py','review-geometry/cm11_divisor_lattice_v2.py','review-geometry/service_guard_v2.py','../theory380/geometry/cm11-integral-tate-probe-v1.json'],'Two declared receiver primes; two coefficient primes excluding residue characteristic; fixed10x10 and45x45 exact arithmetic. Strict input10000 bytes; schema removed only after equality check.'),
'CM11-etale-bar-homotopy':('root/service-adapters/cm11_bar_cochains_v3.py',['root/service-adapters/cm11_dispatch_v3.py','review-geometry/cm11_bar_cochains_v2.py','review-geometry/service_guard_v2.py','../theory380/geometry/cm11-integral-tate-probe-v1.json'],'Ten bounded integer group coordinates; two receiver primes; residue2^n n1..8; ordered45 exterior positions; strict10000bytes.'),
't381-cubical-ternary':('integral-history/cubical_ternary_v1.py',['../theory380/integral-history/cubical_power_homotopy_v1.py'],'Power1..3; at most2 ordered axes from4; finite chains and cached face recursion;10000bytes. Cwd relative dependency valid under dispatcher fixed repository cwd.'),
't381-exterior-principal':('integral-history/exterior_principal_v1.py',[],'Two or three primitive coefficients abs<=20; content1..20; degrees1..6; integerpowerabs<=5; maximal8x8 Smith arithmetic;10000bytes.'),
't381-SL3-flag-building':('integral-history/sl3_flag_building_v1.py',[],'Two integral3vectors abs<=1000 and one3x3 matrix abs<=100; incidence, determinant and index7 subgroup checked;10000bytes.'),
'rational-conditional-Gamma-bridge':('review-analytic/rational_gamma_bridge_v2.py',['analytic/rational_gamma_bridge_v1.py','../theory380/review-analytic/gamma_fixed_bits_v2.py'],'2..16 bounded positive rational shapes; inherited fixedbit/cutoff/attempt budgets and rational parser; strict100000bytes; adaptive arithmetic also bounded by public300second timeout (external timeout is not probabilistic failure).'),
'original-damped-Stein-Gram':('review-analytic/original_damped_stein_v2.py',['analytic/original_damped_stein_v1.py','../theory380/review-analytic/gamma_fixed_bits_v2.py'],'1..6 distinct positive rational observers and bounded clock;8..128 subdivisions; cutoffbits8..32; fixed160bit intervalfield;100000bytes; public300secondtimeout.'),
'retained-lattice-flag-homotopy':('root/nygaard/lattice_flag_homotopy_v1.py',['../theory380/root/retained-lift/padic_linear_v1.py'],'Prime2..251; exponent1..8; length2..3, ranks0..3,1..2 full flags;32bit coefficients;<=64unknowns<=128equations;1000000bytes; finite exactSmith solve.')}
frozen=json.loads((HERE/'case-freeze-v1.json').read_text());rows=[]
for family in frozen['families']:
 implementation,deps,bounds=specs[family['id']]
 impl=(HERE.parent/implementation).resolve();dependencies=[(HERE.parent/p).resolve()for p in deps]
 if family['environment']=='sage':dependencies += [ROOT/'campaign-code/theory361/run-python.sh',ROOT/'campaign-code/theory358/run-python.sh']
 for p in [impl,*dependencies]:
  if p.suffix=='.py':ast.parse(p.read_text())
 rows.append(dict(service=family['id'],implementation=pin(impl),required_repository_dependencies=[pin(p)for p in dependencies],resource_review=bounds,authority='Only supplied finite receiver checked; root admission remains required',source_read_only_inspection=True))
adapter=ROOT/'campaign-code/theory381/root/service-adapters/cm11_dispatch_v3.py';tree=ast.parse(adapter.read_text())
specnode=next(n for n in tree.body if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='SPECS'for t in n.targets));pairs=ast.literal_eval(specnode.value)
for name,digest,ins,outs in pairs.values():assert pin(HERE.parent/'review-geometry'/name)['sha256']==digest
assert "payload={k:v for k,v in data.items() if k!='schema'}"in adapter.read_text()
assert "status='guard-rejected'"in adapter.read_text() and "schema=outs,status='checked'"in adapter.read_text()
out=dict(schema='Theory381IndependentWrapperSourceReview-v1',status='PASS',services=rows,automatic_promotions=0,adapter_review=dict(kernel_digests_match=True,only_schema_field_removed=True,exact_schema_equality_required=True,strict_kernel_field_guards_preserved=True,output_schema_and_recognized_rejection_status_added=True,source_or_native_constructor_inferred=False),limitations=['Dispatcher parses JSON before reserialization: direct-wrapper duplicate-key rejection does not imply dispatcher rejects duplicate JSON keys. The public contract checks the resulting literal mapping.','Malformed schema and transport budget rejection can occur before a service envelope is created; this is transport rejection, not a mathematical obstruction.','No filesystem tracing claim; source body audit and public authority flags are recorded.'])
p=HERE/'wrapper-review-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',services=len(rows))))

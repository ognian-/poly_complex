"""Root current-state metadata follows actual configured v1 verification."""
from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,v,raw=False):
 b=v if raw else (json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 assert not f.exists() or f.read_bytes()==b,p
 f.write_bytes(b);return pin(p)
review=read(P+'review-runtime/public-review-v1.json');assert review['status'].startswith('PASS')
b=read('theory438-search-current-v1.json')
add=save(P+'root/current-addendum-v2.json',dict(schema='Theory438CurrentAddendum-v2',adjudicated_by='root',root_adjudicated=True,baseline_configuration=pin('theory438-search-current-v1.json'),full_runtime_review=pin(P+'review-runtime/public-review-v1.json'),mathematical_admission=pin(P+'root/mathematical-admission-v2.json'),qualification_retention=pin(P+'root/receiver-overlay-v3.json'),decision='Clear only the diagnosed and now resolved native-policy limitation and publication-time pending flag. Preserve every mathematical record/service/atlas/native contract. Update names, runtime evidence and literal manual recipes; final metadata-only configuration smoke remains separate.',target_configuration='theory438-search-current-v2.json',target_manual='theory438-search-manual-v2.md',automatic_promotions=0))
c=copy.deepcopy(b)
c.update(schema='Theory438CurrentSearch-v2',documentation_revision='theory438-v2',immutable_configuration='theory438-search-current-v2.json',immutable_manual='theory438-search-manual-v2.md',manual='theory438-search-manual-v2.md',previous_documentation_configuration=pin('theory438-search-current-v1.json'),current_qualification_addendum=add,current_runtime_validation=pin(P+'review-runtime/public-review-v1.json'),status='Theory438 reviewed mathematics and actual configured runtime verified; campaign closure remains separate.')
resolved=[r for r in c.get('known_runtime_limitations',[]) if r.get('obligation')=='search-native-policy-migration-437']
assert len(resolved)==1
c['known_runtime_limitations']=[r for r in c['known_runtime_limitations'] if r not in resolved]
c['resolved_runtime_limitations']=c.get('resolved_runtime_limitations',[])+[dict(historical_limitation=resolved[0],resolved_by=add,runtime_evidence=pin(P+'review-runtime/public-review-v1.json'))]
c['theory438_policy_migration']['final_mathematical_configuration_verification_pending']=False
c['theory438_policy_migration']['final_mathematical_runtime_review']=pin(P+'review-runtime/public-review-v1.json')
c['policy_bound_native_search']['prepare']=c['policy_bound_native_search']['prepare'].replace('theory438-search-current-v1.json','theory438-search-current-v2.json')
save('theory438-search-current-v2.json',c)
man=(R/'theory438-search-manual-v1.md').read_text().replace('theory438-search-current-v1.json','theory438-search-current-v2.json')
man=man.replace('Explicit abelian equations, donor\nidentification and field descent remain separate operands.','The explicit elliptic donors and their degree-three isogeny are identified in the\nwritten proof. Identification of their proposed abelian gluing with the actual\nKummer carrier, its integral donor marking and field descent remain open.')
man=man.replace('Campaign closure\nand independent final configured-route review are separate requirements.','The full configured integration passed29 checks; the additive v2 metadata smoke\nis recorded separately before alias activation. Campaign closure is a separate\nrequirement.')
man+='\nPreparation requires the existing September/October read-only SQLite caches at\n`literature/september-2026/search.sqlite` and\n`literature/october-2026-high-value/search.sqlite`, with hashes bound by the\nreviewed helper. These generated caches are git-ignored and are not mathematical\nsource artifacts or newly ingested corpus files. The helper neither rebuilds\nthem nor modifies the read-only corpus mirror. Its optional `--reuse` argument\naccepts only an already verified438 view and verifies its immediate source\nconfiguration hash; a fresh target directory is required in either mode.\n\nThe old native-policy rejection is preserved as historical evidence and marked\nresolved in v2. The actual configured runtime and metadata review receipts are\n`campaign-code/theory438/review-runtime/public-review-v1.json` and\n`campaign-code/theory438/review-runtime/public-review-v2.json`.\n'
save('theory438-search-manual-v2.md',man.encode(),True)
changed=[k for k in set(b)|set(c) if b.get(k)!=c.get(k)]
save(P+'root/current-addendum-artifacts-v2.json',dict(schema='Theory438CurrentAddendumArtifacts-v2',configuration=pin('theory438-search-current-v2.json'),manual=pin('theory438-search-manual-v2.md'),root_addendum=add,changed_top_level_keys=sorted(changed),atlas_grammar_services_and_native_engines_unchanged=True,automatic_promotions=0))
print(json.dumps(pin('theory438-search-current-v2.json')))

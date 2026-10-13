"""Bounded adaptation of the actual398 public audit, no execution or admission."""
from pathlib import Path
from hashlib import sha256
import re,json,ast,difflib
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent
src=R/'campaign-code/theory398/public-validation/check_public_v1.py';old=src.read_text();s=re.sub(r'theory(397|398)',lambda m:'theory'+{'397':'398','398':'399'}[m[1]],old,flags=re.I)
s=s.replace('Theory398','Theory399').replace('actual398','actual399').replace('Expected398','Expected399').replace("'398 aliases not activated'","'399 aliases not activated'")
s=s.replace('parents[3]','parents[4]').replace('selected-records-input-v2.json','selected-records-input-v4.json')
s=re.sub(r'\b(198|200|1654|1409)\b',lambda m:{'198':'200','200':'205','1654':'1729','1409':'1484'}[m[0]],s)
s=s.replace('inherited_198_rows_exactly_preserved','inherited_200_rows_exactly_preserved')
s=s.replace("len(contracts['services']) == 2, 'Two prospective services required'","len(contracts['services']) == 5, 'Five root-selected services required'")
s=s.replace('ANCHORS = [1, 13, 15, 18, 23, 50, 56, 60, 61, 63, 66, 68, 71, 73, 74, 75]','ANCHORS = [1, 5, 13, 15, 21, 22, 23, 24, 31, 47, 50, 56, 57, 69, 70, 72, 74, 75]')
a=s.index('    malformed = [');b=s.index("    write('prepared-plan-v1.json'",a);s=s[:a]+"    # Public positive/changed/hostile dispatch is the changed boundary; the\n    # already passed malformed-parser mathematics/transport suite is not replayed.\n    malformed = []\n"+s[b:]
s=s.replace("print('Prepared two services, eight malformed controls, four native controls and sixteen exact retrieval anchors.', flush=True)","print('Prepared five services, four native routing cases and eighteen exact retrieval anchors; no public execution.', flush=True)")
s=s.replace("need(set(current) == set(candidate) and", "need(set(current) == set(candidate) | {'authority'} and")
a=s.index("                if service['id'] == 't398-integral-linking-cycle':")if"                if service['id'] == 't398-integral-linking-cycle':"in s else s.index("                if service['id'] == 't399-integral-linking-cycle':")
b=s.index("                row['receiver_output_semantics_checked'] = True",a)
s=s[:a]+"""                # Exact prior prospective checker output is the comparison target.
                # This is a fresh public routing check, not a new arithmetic claim.
                refpath = 'campaign-code/theory399/publication-support/runtime/outputs/' + service['id'] + '-' + kind + '.json'
                expected_witness = read(refpath)['result']['output']
                need(witness == expected_witness, 'Public receiver output differs from its exact reviewed implementation')
                need(witness['schema'] == service['output_schema'] and witness['automatic_promotions'] == 0,
                     'Current checked output authority boundary differs')
                row['prospective_reference'] = pin(refpath)
"""+s[b:]
s=s.replace("'full_parent_closed', 'native_composable']","'full_parent_closed', 'native_composable', 'next_exact_test']")
s=s.replace('sixteen exact CLI anchors were sampled.','eighteen exact CLI anchors were sampled.')
s=s.replace("'Malformed input controls exercise public preflight rejection, separately from service mathematical guard rejection.',","'Prior malformed parser and altered-dependency controls remain pinned inputs; this changed-public-state pass executes only the root-requested service and native routing cases.',")
s=s.replace("' manual recipes, 14 service calls, 4 native controls, 16 exact queries.'","' manual recipes, 15 service calls, 4 native routing cases, 18 exact queries.'")
s=s.replace("publication=pin(pubpath), implementation=pin(__file__), aliases_mutated=False,", "publication=pin(pubpath), implementation=pin(__file__), adapted_from=pin('campaign-code/theory398/public-validation/check_public_v1.py'), aliases_mutated=False,")
# Exact final planning selection; subsequent role selection must match bytes.
s=s.replace("selected = read(selected_path)['records']", "need(pin(selected_path)['sha256'] == 'e84e28a9284644445c662cfcd7cf5635eb6cf49cf7871b1134cd7d6a2fb5b0ef', 'Final selectedv4 planning pin differs')\n    selected = read(selected_path)['records']")
s=s.replace("selected = pinned(selected_role)['records']", "need(selected_role == plan['planning_selected'], 'Public roles do not select the exact planned final selection')\n    selected = pinned(selected_role)['records']")
# Ownership guard applies even if this script is moved accidentally.
s=s.replace("    p = OUT / name\n", "    p = OUT / name\n    need(p.resolve().is_relative_to(OUT) and not p.is_symlink(), 'Owned public-check output required')\n")
ast.parse(s);target=D/'check_public_v1.py';assert not target.exists();target.write_text(s)
changes=''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile=str(src.relative_to(R)),tofile=str(target.relative_to(R))))
(D/'adaptation-v1.diff').write_text(changes)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
(D/'adaptation-provenance-v1.json').write_text(json.dumps(dict(schema='Theory399PublicAuditAdaptation-v1',status='PREPARED-NOT-EXECUTED',automatic_promotions=0,source=pin(src),adapted=pin(target),diff=pin(D/'adaptation-v1.diff'),changes=['Actual399/398 succession and exact selectedv4','Five checked services,205 total,1729 written1484 scoped245 pending','Same existing public/manual/native routing machinery; no native arithmetic implementation changed','Eighteen current exact-address anchors and all75 field comparisons','Public outputs compared with exact previously reviewed checker witnesses','No replay of prior malformed controls','Owned output confinement'],root_activation_go_required=True,public_execution_performed=False),sort_keys=True,indent=2)+'\n')
print('Prepared current399 public runner; no public execution')

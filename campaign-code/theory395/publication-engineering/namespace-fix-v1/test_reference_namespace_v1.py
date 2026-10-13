"""Actual395 packet plus hostile explicit-namespace controls; no publication."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import copy,importlib.util,json,sys,tempfile,unittest
HERE=Path(__file__).resolve().parent;R=HERE.parents[3];P=R/'campaign-code/theory395/publication-prep'
sys.path.insert(0,str(P));spec=importlib.util.spec_from_file_location('namespace_preflight',HERE/'staged/preflight_v4.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
actual=json.loads((HERE/'staged/blind-reference-namespace-v1.json').read_bytes())
class NamespaceControls(unittest.TestCase):
 def reject(self,edit):
  j=copy.deepcopy(actual);edit(j)
  with self.assertRaises((ValueError,FileNotFoundError)):m.check_declared_packet_refs(m.D+'blind/advisory-v1.json',declaration=j)
 def test_actual_nine_repository_relative_pins(self):self.assertEqual(len(m.check_declared_packet_refs(m.D+'blind/advisory-v1.json',declaration=actual)),9)
 def test_old_explicit_local_resolution_still_rejects_ambiguity(self):
  with self.assertRaisesRegex(ValueError,'Ambiguous basename'):m.reference_path('theory394-search-manual-v1.md',m.D+'blind')
 def test_wrong_packet_pin(self):self.reject(lambda j:j['packet'].update(sha256='0'*64))
 def test_missing_occurrence(self):self.reject(lambda j:j['pin_occurrences'].pop())
 def test_wrong_occurrence_digest(self):self.reject(lambda j:j['pin_occurrences'][0]['reference'].update(sha256='f'*64))
 def test_wrong_occurrence_count(self):self.reject(lambda j:j.update(pin_occurrence_count=8))
 def test_unknown_namespace(self):self.reject(lambda j:j.update(namespace='try-root-then-local'))
 def test_wrong_base(self):self.reject(lambda j:j.update(reference_base=m.D+'blind'))
 def test_local_declaration_does_not_rescue_root_basename(self):self.reject(lambda j:j.update(namespace='basename-local',reference_base=m.D+'blind'))
 def test_guessed_namespace(self):self.reject(lambda j:j.update(namespace_inferred_at_runtime=True))
 def test_promotion(self):self.reject(lambda j:j.update(automatic_promotions=True))
 def test_wrong_schema(self):self.reject(lambda j:j.update(schema='Unknown'))
 def test_wrong_packet_role(self):
  with self.assertRaises(ValueError):m.check_declared_packet_refs(m.D+'blind/question-frozen-v1.json',declaration=actual)
 def synthetic(self,namespace,*,root_file=False,local_file=True,ref_path='proof.json'):
  with tempfile.TemporaryDirectory()as tmp:
   root=Path(tmp);base=root/m.D/'blind';base.mkdir(parents=True);content=b'{"finite":true}\n'
   if root_file:(root/'proof.json').write_bytes(content)
   if local_file:(base/'proof.json').write_bytes(content)
   ref=dict(path=ref_path,bytes=len(content),sha256=sha256(content).hexdigest());packet={'proof':ref};name=m.D+'blind/advisory-v1.json';(root/name).write_text(json.dumps(packet))
   def read(p):return json.loads((root/p).read_bytes())
   def pin(p,prefix_bytes=None):
    b=(root/p).read_bytes();b=b if prefix_bytes is None else b[:prefix_bytes];return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
   decl=dict(schema='ReferenceNamespaceDeclaration-v1',namespace=namespace,reference_base=None if namespace=='repository-relative'else m.D+'blind',packet=pin(name),pin_occurrences=m.reference_inventory(packet),pin_occurrence_count=1,namespace_inferred_at_runtime=False,automatic_promotions=0)
   with patch.object(m,'ROOT',root),patch.object(m,'read',read),patch.object(m,'pin',pin):return m.check_declared_packet_refs(name,declaration=decl)
 def test_declared_local_packet_succeeds_without_root_collision(self):self.assertEqual(len(self.synthetic('basename-local')),1)
 def test_declared_root_packet_succeeds_with_root_file(self):self.assertEqual(len(self.synthetic('repository-relative',root_file=True)),1)
 def test_root_namespace_never_falls_back_to_local_file(self):
  with self.assertRaises(FileNotFoundError):self.synthetic('repository-relative')
 def test_local_collision_rejected(self):
  with self.assertRaisesRegex(ValueError,'Ambiguous basename'):self.synthetic('basename-local',root_file=True)
 def test_repository_parent_escape_rejected(self):
  with self.assertRaises(ValueError):self.synthetic('repository-relative',ref_path='../outside')
 def test_repository_absolute_escape_rejected(self):
  with self.assertRaises(ValueError):self.synthetic('repository-relative',ref_path='/tmp/outside')
if __name__=='__main__':unittest.main(verbosity=2)

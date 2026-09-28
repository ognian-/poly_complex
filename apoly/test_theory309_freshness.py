import unittest,json
from unittest.mock import patch
from pathlib import Path
import theory309_selection_v2 as fresh
import theory309_selection as legacy

class ReceiverFreshness(unittest.TestCase):
 def test_unchanged_receiver_matches_frozen_v1(self):
  for tail in ([0]*48,[1,1]+[0]*46,[1]*48):
   self.assertEqual(fresh.select_native_sharp(tail),legacy.select_native_sharp(tail))
 def test_source_drift_rejected_after_warm_call(self):
  fresh.select_native_sharp([0]*48)
  real=fresh.file_sha
  producer=fresh.ROOT/'apoly/theory309_integral.py'
  with patch.object(fresh,'file_sha',side_effect=lambda p:'0'*64 if p==producer else real(p)):
   with self.assertRaisesRegex(ValueError,'source digest mismatch'):
    fresh.select_native_sharp([0]*48)
 def test_forged_packet_rejected_after_warm_call(self):
  fresh.select_native_sharp([0]*48)
  real=Path.read_bytes;target=fresh.ROOT/'theory309-integral.json'
  raw=real(target);packet=json.loads(raw);packet['automatic_promotions']=0
  packet['forged']='unreviewed alteration'
  with patch.object(Path,'read_bytes',lambda p:json.dumps(packet).encode() if p==target else real(p)):
   with self.assertRaisesRegex(ValueError,'receiver digest mismatch'):
    fresh.select_native_sharp([0]*48)
 def test_legacy_cache_cannot_contaminate_v2(self):
  with patch.object(legacy,'load_native_receiver',return_value={'untrusted':'stale'}):
   self.assertEqual(fresh.select_native_sharp([1,1]+[0]*46)['exact_minimum'],8)
if __name__=='__main__':unittest.main()

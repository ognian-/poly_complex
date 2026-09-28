import unittest
from theory309_interfaces import selection,retraction,reduction
from theory309_probe import fixtures
class Interfaces(unittest.TestCase):
 def test_literal_receivers(self):
  methods=[selection,reduction,retraction]
  for row,fn in zip(fixtures(),methods):
   result=fn(row[4]);self.assertEqual(result['automatic_promotions'],0)
 def test_closed_receiver_guards(self):
  for row,fn in zip(fixtures(),[selection,reduction,retraction]):
   for key,value in [('receiver','historical-record'),('coefficient','R'),('extra',0)]:
    with self.assertRaises(ValueError):fn({**row[4],key:value})
if __name__=='__main__':unittest.main()

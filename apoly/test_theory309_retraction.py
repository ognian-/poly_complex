import unittest
import sympy as s
from theory309_retraction import certificate,retract
class Retraction(unittest.TestCase):
 def test_rectangular(self):
  u=s.Matrix([[1,0,0],[0,0,0]]);v=s.Matrix([[1,0],[0,1],[0,0]])
  e,q,a,b=retract(u,v)
  self.assertEqual(a*b,e);self.assertEqual(b*a,q);self.assertEqual(q.rank(),1)
 def test_nilpotent_raw_source(self):
  # uv=0 but vu is a nonzero square-zero map. Raw vu is not the projector.
  u=s.Matrix([[1,0]]);v=s.Matrix([[0],[1]])
  e,q,a,b=retract(u,v)
  self.assertNotEqual(v*u,s.zeros(2));self.assertNotEqual((v*u)**2,v*u)
  self.assertEqual(q,s.zeros(2));self.assertEqual(a*b,e)
 def test_nonzero_and_nilpotent_source(self):
  u=s.Matrix([[1,0,0],[0,1,0]]);v=s.Matrix([[1,0],[0,0],[0,1]])
  e,q,a,b=retract(u,v)
  self.assertEqual(e,s.diag(1,0));self.assertEqual(q,s.diag(1,0,0))
  self.assertNotEqual((v*u)**2,v*u)
 def test_actual_idempotence_gate(self):
  with self.assertRaises(ValueError):retract(s.Matrix([[2]]),s.Matrix([[1]]))
 def test_literals_and_receiver(self):
  payload={'u':[[1,0]],'v':[[1],[0]],'coefficient':'Q','receiver':'rational-rectangular-factor-retraction'}
  self.assertEqual(certificate(payload)['source_rank'],1)
  for bad in [{**payload,'coefficient':'Z'},{**payload,'receiver':'paper-id'},{**payload,'u':[[True,0]]},{**payload,'v':[[1.0],[0]]},{**payload,'u':[['1e1000000',0]]},{**payload,'u':[[1],[0]]}]:
   with self.assertRaises(ValueError):certificate(bad)
if __name__=='__main__':unittest.main()

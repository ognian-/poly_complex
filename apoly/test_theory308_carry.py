import unittest,itertools
from theory308_carry import *
class TestCarry(unittest.TestCase):
    def test_group_exhaustive(self):
        H=[[1,1,1]]
        vs=[{'tail':list(p),'carry':[a]} for p in itertools.product((0,1),repeat=3) if not any(syndrome(H,p)) for a in (0,1)]
        zero={'tail':[0,0,0],'carry':[0]}
        for x in vs:
            self.assertEqual(plus(H,x,x),zero);self.assertEqual(plus(H,x,zero),x)
            for y in vs:
                self.assertEqual(plus(H,x,y),plus(H,y,x))
                for z in vs:self.assertEqual(plus(H,plus(H,x,y),z),plus(H,x,plus(H,y,z)))
    def test_hidden_carry(self):
        H=[[1,1,1]];x={'tail':[1,1,0],'carry':[0]};y={'tail':[1,0,1],'carry':[0]}
        self.assertEqual(plus(H,x,y),{'tail':[0,1,1],'carry':[1]})
    def packet(self):return {'H':[[1,1,1]],'left':{'tail':[1,1,0],'carry':[1]},'right':{'tail':[1,0,1],'carry':[0]},'coefficient':'F2','receiver':'finite-binary-code-carry-group'}
    def test_certificate(self):
        d=certificate(self.packet());self.assertEqual(d['extension_dimension'],3);self.assertTrue(d['left_carry_in_support_span']);self.assertFalse(d['lattice_minimum_claimed'])
    def test_zero_tail_obstruction(self):
        p=self.packet();p['left']['tail']=[0,0,0];self.assertFalse(certificate(p)['left_carry_in_support_span'])
    def test_hard_guards(self):
        for key,value in [('coefficient','Q'),('receiver','octic-source-ID'),('H',[[True,1,1]]),('H',[[1,1],[1,1]])]:
            p=self.packet();p[key]=value
            with self.assertRaises(ValueError):certificate(p)
        p=self.packet();p['left']['tail']=[1,0,0]
        with self.assertRaises(ValueError):certificate(p)
if __name__=='__main__':unittest.main()

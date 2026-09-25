import unittest
from theory260_reflection import construct,complex_input,arrow_input,reflect,unreflect,roundtrip,other_roundtrip

def C(ranks,ds=None):return {'coefficient':'Q','ranks':{str(k):v for k,v in ranks.items()},'differentials':ds or {}}
class ReflectionTests(unittest.TestCase):
    def test_scalar_family(self):
        for n in range(-3,4):
            p={'source':C({0:1}),'target':C({0:1}),'map':{'0':[[n]]}}
            self.assertEqual(construct(p)['status'],'constructed')
    def test_nonzero_differentials(self):
        x=C({0:2,1:1},{'0':[[1,2]]});y=C({0:1,1:1},{'0':[[3]]})
        p={'source':x,'target':y,'map':{'0':[[2,4]],'1':[[6]]}}
        self.assertEqual(construct(p)['status'],'constructed')
    def test_zero_and_shifts(self):
        for k in (-3,0,3):
            for x,y in [(C({}),C({k:2})),(C({k:2}),C({})),(C({}),C({}))]:
                self.assertEqual(construct({'source':x,'target':y,'map':{}})['status'],'constructed')
    def test_wrong_map(self):
        x=C({0:1,1:1},{'0':[[1]]})
        self.assertEqual(construct({'source':x,'target':x,'map':{'0':[[1]],'1':[[2]]}})['status'],'rejected')
    def test_noncomplex(self):
        p={'source':C({0:1,1:1,2:1},{'0':[[1]],'1':[[1]]}),'target':C({}),'map':{}}
        self.assertEqual(construct(p)['status'],'rejected')
    def test_no_float(self):
        p={'source':C({0:1}),'target':C({0:1}),'map':{'0':[[0.5]]}}
        self.assertEqual(construct(p)['status'],'rejected')

if __name__=='__main__':unittest.main()

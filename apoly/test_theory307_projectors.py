import unittest
import sympy as s
from theory307_projectors import repair, certificate
from theory307_characters import encode


class ProjectorRepair(unittest.TestCase):
    def test_noncommuting_hostile(self):
        P1=s.Matrix([[1,0],[0,0]])
        for b in (-5, s.Rational(1,3), 2):
            P2=s.Matrix([[1,b],[0,0]])
            Ds=repair(P1,P2,s.eye(2))
            raw=P2-P1
            self.assertEqual(raw*raw,s.zeros(2))
            self.assertNotEqual(raw,s.zeros(2))
            self.assertEqual(Ds,[P1,s.zeros(2),s.eye(2)-P1])

    def test_genuine_three_pieces(self):
        P1=s.Matrix([[1,2,3],[0,0,0],[0,0,0]])
        P2=s.Matrix([[1,0,4],[0,1,5],[0,0,0]])
        Ds=repair(P1,P2,s.eye(3))
        self.assertEqual([D.rank() for D in Ds],[1,1,1])
        self.assertNotEqual(Ds[0]+Ds[1],P2)

    def test_corner_not_whole_identity(self):
        E=s.diag(1,1,1,0)
        Ds=repair(s.diag(1,0,0,0),s.diag(1,1,0,0),E)
        self.assertEqual(sum(Ds,s.zeros(4)),E)
        self.assertEqual([D.rank() for D in Ds],[1,1,1])

    def test_conjugation_naturality(self):
        P1=s.diag(1,0,0)
        P2=s.diag(1,1,0)
        T=s.Matrix([[1,2,0],[0,1,3],[0,0,1]])
        base=repair(P1,P2,s.eye(3))
        moved=repair(T*P1*T.inv(),T*P2*T.inv(),s.eye(3))
        self.assertEqual(moved,[T*D*T.inv() for D in base])

    def test_rejections(self):
        I=s.eye(2);P=s.diag(1,0)
        for triple in ((P,s.diag(0,1),I),(P,I,P),(P,2*I,I)):
            with self.assertRaises(ValueError):repair(*triple)
        packet={"coefficient":"Q","receiver":"rational-one-sided-projector-flag",
                "P1":encode(P),"P2":encode(I),"E":encode(I)}
        self.assertEqual(certificate(packet)["ranks"],[1,1,0])
        for key,value in (("coefficient","Z"),("receiver","paper-projector"),("E",[[True]])):
            with self.assertRaises(ValueError):certificate({**packet,key:value})


if __name__ == "__main__":unittest.main()

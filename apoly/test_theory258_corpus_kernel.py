"""Independent finite checks of the post-freeze incidence restriction proof."""
from itertools import product
import unittest
from theory258_constructors import matrix,columns,inverse,zero

def partitions(n):
    def grow(word):
        if len(word)==n:
            yield word;return
        for v in range(max(word,default=-1)+2):yield from grow(word+[v])
    return list(grow([]))

class IncidenceRestrictionTests(unittest.TestCase):
    def test_all_naturally_labelled_four_element_posets_and_partitions(self):
        n=4;pairs=[(i,j) for i in range(n) for j in range(i+1,n)];posets=0;compatible=0
        for bits in product((0,1),repeat=len(pairs)):
            le={(i,i) for i in range(n)}|{ij for ij,b in zip(pairs,bits) if b}
            if any((i,j) in le and (j,k) in le and (i,k) not in le for i in range(n) for j in range(n) for k in range(n)):continue
            posets+=1;z=matrix([[int((x,y) in le) for x in range(n)] for y in range(n)],n,n,True)
            for q in partitions(n):
                m=max(q)+1;inc=matrix([[int(q[x]==b) for b in range(m)] for x in range(n)],n,m,True)
                zi=z*inc
                constant=all(zi.data[x]==zi.data[y] for x in range(n) for y in range(n) if q[x]==q[y])
                if not constant:continue
                compatible+=1;b=matrix([[str(c) for c in zi.data[q.index(j)]] for j in range(m)],m,m)
                self.assertEqual(zi,inc*b)
                bi=inverse(b)
                self.assertTrue(all(c.denominator==1 for row in bi.data for c in row))
                self.assertEqual(inverse(z)*inc,inc*bi)
        self.assertEqual(posets,40);self.assertEqual(len(partitions(4)),15)
        self.assertGreater(compatible,40)

    def test_equal_subset_labels_do_not_imply_blockwise_counts(self):
        p=[set(),{1},{3},{1,2},{1,3},{1,2,3}]
        counts=[sum(p[x]<=p[y] for x in (1,2)) for y in (3,4)]
        self.assertEqual(counts,[1,2])

if __name__=='__main__':unittest.main()

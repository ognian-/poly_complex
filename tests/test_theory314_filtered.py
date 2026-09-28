import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
from theory314_filtered import certificate

class Filtered(unittest.TestCase):
    def test_checked_brackets_and_cocycles(self):
        c=certificate()
        self.assertEqual(c['heisenberg']['ordinary_dimension'],3)
        self.assertEqual(c['heisenberg']['dilation_volume_exponent'],4)
        self.assertEqual(c['heisenberg']['ordinary_rescaled_limit_bracket'],'0')
        self.assertEqual(c['heisenberg']['weighted_limit_bracket'],'Z')

    def test_singular_memory_is_not_cell_dimension(self):
        c=certificate()['grushin']
        self.assertEqual(c['pointwise_growth_at_zero'],[1,2])
        self.assertEqual(c['germ_graded_dimensions_at_zero'],[2,1])
        self.assertEqual(c['germ_graded_dimensions_off_zero'],[2,0])
        self.assertEqual(c['kernel_limit_fibre'],'RP1 of lines in span(Y,Z)')

if __name__=='__main__':unittest.main()

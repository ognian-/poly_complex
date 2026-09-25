import unittest
from unittest.mock import patch,Mock
import theory260_live_search_v2 as live

class CurrentPublicationTests(unittest.TestCase):
    def engine(self):
        parent=Mock();parent.pins={}
        with patch.object(live,'ConfiguredQuestionSearch',return_value=parent) as make:
            e=live.AtlasConstructiveCurrentSearch()
            self.assertEqual(make.call_args.args[0],live.CURRENT_V2)
        e.query=lambda q:{'question':q}
        return e
    def test_new_publication_selection_is_detached(self):
        e=self.engine();e.config['atlas']='changed'
        self.assertEqual(live.CURRENT_V2['atlas'],'atlas-deltas/theory260/atlas/manifest-v2.json')
    def test_actual_same_constructor_and_detached_pins(self):
        e=self.engine();packet=e.propose('rational cohomology',given=[{'id':'C','type':'RationalChain','value':{'ranks':[1],'boundaries':[],'coefficient':'Q'}}],goal='RationalHomology')
        self.assertIsNot(packet['source_pins'],e.pins)
        result=e.run(packet,packet['construction_plans']['portfolio'][0]['id'],reviewer='main test',evidence='explicit fixture')
        self.assertEqual(result['status'],'constructed');self.assertEqual(result['checker_calls'],1)
        self.assertIn('P44393',packet['live_boundary']['superseded_declared_binding'])
    def test_mutated_pins_still_rejected(self):
        e=self.engine();packet=e.propose('null');packet['source_pins'].clear()
        with self.assertRaises(ValueError):e.run(packet,'none',reviewer='test',evidence='fixture')

if __name__=='__main__':unittest.main()

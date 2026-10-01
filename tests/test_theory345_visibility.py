from dataclasses import dataclass
from types import SimpleNamespace
import unittest
import theory345_visibility as visibility

@dataclass
class Handle:
    record_id:str
    source:str='pinned-source'

class FakeConnection:
    def execute(self,query,args):
        assert args[1]=='nodes' and 'collection' in query
        return SimpleNamespace(fetchone=lambda:(1,) if args[0]=='actual-node' else None)

class Index:
    atlas=SimpleNamespace(connection=FakeConnection())
    def handle(self,rid):return Handle(rid)
    def load(self,handle):return dict(id=handle.record_id,executor='declared-only')

class ExactNamespaces(unittest.TestCase):
    def test_only_an_actual_node_becomes_a_channel_seed(self):
        rows=[visibility.resolve(Index(),rid) for rid in ('P45536','coord-t345-fold-H2','actual-node','higher-cell')]
        self.assertEqual([r['namespace'] for r in rows],['grammar','coordinate','atlas-or-registry','atlas-or-registry'])
        self.assertEqual(visibility.node_channels(rows),[['actual-node']])
        self.assertEqual([r['chart_node_seed'] for r in rows],[None,None,'actual-node',None])
        self.assertTrue(all(not r['input_objects_supplied'] and not r['record_to_port_binding'] for r in rows))
        self.assertEqual(rows[0]['declared_native_executor'],'declared-only')
        self.assertIsNone(rows[1]['declared_native_executor'])

    def test_exact_address_and_channel_cap(self):
        for rid in (None,'',1,False):
            with self.assertRaises(ValueError):visibility.resolve(Index(),rid)
        rows=[dict(id=str(i),atlas_node_exists=True) for i in range(4)]
        self.assertEqual(visibility.node_channels(rows),[['0'],['1']])
        self.assertEqual(visibility.node_channels([]),[])

if __name__=='__main__':unittest.main()

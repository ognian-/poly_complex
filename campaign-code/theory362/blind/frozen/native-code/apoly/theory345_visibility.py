"""Read-only exact namespace resolution; declarations never supply operands."""
from dataclasses import asdict

def resolve(index,rid):
    if type(rid) is not str or not rid:raise ValueError('exact address required')
    handle=index.handle(rid);payload=index.load(handle)
    node=bool(index.atlas.connection.execute('select 1 from records where id=? and collection=?',(rid,'nodes')).fetchone())
    namespace='grammar' if rid.startswith('P') and rid[1:].isdigit() else 'coordinate' if rid.startswith('coord-') else 'atlas-or-registry'
    return dict(id=rid,namespace=namespace,source_pointer=asdict(handle),exact_declaration=payload,
        atlas_node_exists=node,
        chart_node_seed=rid if node else None,
        declared_native_executor=payload.get('executor') if namespace=='grammar' else None,
        input_objects_supplied=False,record_to_port_binding=False,automatic_promotions=0)

def node_channels(contacts):
    # Source-derived branch: no alias fabricated for a non-node declaration.
    nodes=list(dict.fromkeys(r['id'] for r in contacts if r['atlas_node_exists']))
    return [[n] for n in nodes[:2]]

"""Append-only current boundary for the concrete3426D/4D mismatch.

Old executables/evidence stay byte-identical. The current engine rejects the
unbound rotation, retaining valid two-force/cutoff algebra on the fixed receiver.
"""
from copy import deepcopy
from theory316_services import literal
from theory342_services import pole as inherited


def forcing(packet):
    literal(packet)
    if type(packet) is not dict:raise ValueError('literal inherited forcing packet')
    if packet.get('mode')=='chart-isometry':
        raise ValueError('Theory344 correction: inherited6D rotation has no actual4D Abel chart binding')
    out=deepcopy(inherited(packet));r=out['analysis']['result']
    r['historical_unbound_chart_claims']={k:r.pop(k) for k in ('domain_transport','exterior_transport','isometry_det','translation') if k in r}
    r['domain_transport']='same fixed actual4D receiver;no inherited6D rotation is admitted'
    r['exterior_transport']='constant force-basis det(C) on fixed4D Hilbert pair;no unbound coordinate U'
    r['inherited_chart_binding']=False
    r['current_correction']='theory344-pole.md §1;historical evidence retained,not rewritten'
    r['authority']='retained constant force/cutoff algebra on fixed4D receiver;inherited6D chart binding withheld'
    return out

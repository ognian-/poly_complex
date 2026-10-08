"""Fresh-read byte-pinned runtime loader for the Theory310 gluing packet.

Kept separate from the producer to avoid a producer/packet hash cycle. This
module is pinned by campaign publication, not recursively by its packet.
"""
import json
from hashlib import sha256

from theory257_adjudication import ROOT, file_sha


PACKET_SHA256 = 'fd8e1b5007eac589bbf43a4df002eaab81a71a90a63a2e7daf3420a4ef3eb593'


def load_checked_receiver():
    path = ROOT / 'theory310-metric.json'
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != PACKET_SHA256:
        raise ValueError('Theory310 metric packet byte digest mismatch')
    packet = json.loads(raw)
    if (packet['schema'] != 'Theory310NativeSpectralLatticeGluing-v1'
            or packet['automatic_promotions'] != 0):
        raise ValueError('pinned Theory310 gluing receiver required')
    for source in packet['sources'] + [packet['producer']]:
        if file_sha(ROOT / source['path']) != source['sha256']:
            raise ValueError('pinned native source changed: ' + source['path'])
    return packet

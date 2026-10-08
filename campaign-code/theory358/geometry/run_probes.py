"""Reproduce this lane's changed receiver receipts without source or atlas writes."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory358_geometry as g

OUT = Path(__file__).resolve().parent


def save(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


def main():
    census = {str(p): g.cubic_plane_census(p) for p in (2, 3)}
    save('cubic-finite-plane-census.json', census)
    save('cubic-prime-power-lifts.json', {p: g.cubic_plane_lifts(c, 5) for p, c in census.items()})
    save('gale-fourfold.json', g.gale_fourfold())
    save('changed-receiver-probes.json', {'semistable': g.semistable_quadric(),
        'multirees': g.nonconstant_multirees(), 'Hermitian': g.hermitian_cubic_saturation(),
        'five': g.higher_thimble(5), 'seven': g.higher_thimble(7)})
    save('additional-controls.json', {'connecting': g.bounded_connecting_controls(),
        'primitive_CM': g.primitive_seventh_root_fourfactor(),
        'four_prism': g.affine_prism(4), 'six_prism': g.affine_prism(6)})
    modes = ['gale-fourfold', 'cubic-plane-local', 'semistable-quadric',
             'nonconstant-multirees', 'hermitian-cubic', 'five-thimble', 'seven-thimble']
    examples = OUT / 'native' / 'examples'
    examples.mkdir(parents=True, exist_ok=True)
    constructions = {}
    for mode in modes:
        packet = g.fixture(mode)
        output = g.receive_packet(packet)
        (examples / (mode + '-input.json')).write_text(json.dumps(packet, indent=2, sort_keys=True) + '\n')
        (examples / (mode + '-output.json')).write_text(json.dumps(output, indent=2, sort_keys=True) + '\n')
        constructions[mode] = output
    save('native-constructors.json', {'input_sort': g.INPUT_SORT, 'output_sort': g.OUTPUT_SORT,
        'executed': constructions, 'automatic_promotions': 0,
        'authority': 'advisory exact construction/computation; written geometry adjudicated separately'})
    print(json.dumps({'complete': True, 'native_modes': modes, 'automatic_promotions': 0}))


if __name__ == '__main__': main()

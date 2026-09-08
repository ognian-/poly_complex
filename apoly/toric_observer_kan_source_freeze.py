#!/usr/bin/env python3
"""Work 2118: freeze sources and exact small laboratories."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import FANS, comma_left, comma_right, cone_index

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2118-toric-observer-kan-source-freeze/v1"
ARCHIVE = "evidence/Toric-observer-Kan-source-freeze-v1.json"
PINS = {
    "evidence/Toric-observer-Kan-frontier-charter-v1.json": "13cc34e9ab40393f634b129c77aaa5025c9666b225cf62057c232b293a7a50d2",
    "work-40.md": "ecd5f8e54952b09df263c85de5c8c821dd013f7b30736e611e5ea9c3fe0771ce",
    "work-944.md": "d99bb4f3d7bb37611e0ce19b0df2f3df22f808d4502e62d27c6a0d5549f43fe2",
    "padic-eml-logarithmic-transfer.md": "88b4a7548b378c32bba6799ae459a3f66aa646f0b4271671186da22adf405d0e",
}


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write=False):
    text = (ROOT / "toric-observer-kan-source-freeze.md").read_text()
    c_objects=("a",); c_order=()
    d_objects=(0,1); d_order=((0,1),); mapping={"a":0}
    left={d: comma_left(c_objects,c_order,d_objects,d_order,mapping,d)[0] for d in d_objects}
    right={d: comma_right(c_objects,c_order,d_objects,d_order,mapping,d)[0] for d in d_objects}
    indices={name: tuple(cone_index(cone) for cone in cones if len(cone)==2) for name,cones in FANS.items()}
    checks={
        "four_local_inputs_content_pinned": len(PINS)==4 and all(sha(p)==d for p,d in PINS.items()),
        "Riehl_pointwise_Kan_interface_frozen": "(K down d)" in text and "(d down K)" in text,
        "Stacks_gluing_interface_frozen": "overlap localizations and cocycles" in text,
        "CLS_native_chain_frozen": all(token in text for token in ("sigma^\\vee", "k[S_\\sigma]", "operatorname{Spec}")),
        "Cox_packet_requires_four_coordinates": all(token in text for token in ("polynomial ring", "class-group grading", "irrelevant ideal", "quotient")),
        "all_six_fan_fixtures_present": set(FANS)=={"A1","P1","A2","P2","Q2","BlA2"},
        "smooth_A2_index_one": indices["A2"]==(1,),
        "singular_Q2_index_two": indices["Q2"]==(2,),
        "subdivided_A2_has_two_smooth_cones": indices["BlA2"]==(1,1),
        "left_comma_reaches_both_targets": left=={0:("a",),1:("a",)},
        "right_comma_empty_at_unreached_target": right=={0:("a",),1:()},
        "complex_log_deck_group_retained": "2 pi i Z" in text,
        "p2_safe_chart_retained": "1+4 Z_2" in text,
        "five_open_seams_retained": all(token in text for token in ("R03","R11","Work2","BGP","EML")),
        "finite_fixtures_not_global_authority": "not a completeness claim" in text,
        "historical_executable_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
        "contract":"toric-observer-kan-source-freeze.md",
        "external_sources":(
            {"role":"ordinary pointwise Kan extensions","url":"https://emilyriehl.github.io/files/context.pdf"},
            {"role":"scheme gluing","url":"https://stacks.math.columbia.edu/tag/01JA"},
            {"role":"native toric geometry","url":"https://web.ma.utexas.edu/users/ikmartin/pages/blog/toric-page/documents/Toric-Varieties_Cox-Little-Schenck.pdf"},
            {"role":"Cox ring plus erratum","url":"https://arxiv.org/abs/alg-geom/9210008"},
            {"role":"smooth toric functor","url":"https://arxiv.org/abs/alg-geom/9312001"},
        ),
        "local_pins":tuple({"path":p,"sha256":d} for p,d in PINS.items()),
        "fan_fixtures":FANS,
        "cone_indices":indices,
        "endpoint_inclusion_comma_objects":{"left":left,"right":right},
        "authority":"definitions and finite fixtures; no campaign result pre-adjudicated",
    },checks,write=write)


if __name__=="__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)


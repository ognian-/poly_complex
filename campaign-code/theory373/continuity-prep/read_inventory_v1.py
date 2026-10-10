"""Root adapter around reviewed, explicitly pinned recursive inventory reader."""
from pathlib import Path
import runpy
P=Path(__file__).resolve().parent
M=runpy.run_path(str(P/'read_successor_inventory_draft_v1.py'))
BUNDLE={'path':'campaign-code/theory373/continuity-prep/generated/bundle-v1.json','bytes':4167,'sha256':'8677b4af1ee96f40fe2c1d71083a1bd5857c213beda2a62cde2492869b2fa9d6'}
def lane_payload(lane):return M['lane_payload'](lane,BUNDLE)

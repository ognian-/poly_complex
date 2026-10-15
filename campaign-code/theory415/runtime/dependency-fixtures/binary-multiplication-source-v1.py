import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from strict_adapter_v1 import main
raise SystemExit(main('campaign-code/theory415/runtime/dependency-fixtures/binary-multiplication-source-v1.json','e905a6c351b4dbc90f27d33e200fa8448d92d8585cc35a8cb56d486814d6bedb'))

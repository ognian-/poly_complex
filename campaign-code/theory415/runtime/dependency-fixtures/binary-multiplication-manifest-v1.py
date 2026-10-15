import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from strict_adapter_v1 import main
raise SystemExit(main('campaign-code/theory415/runtime/dependency-fixtures/binary-multiplication-manifest-v1.json','0000000000000000000000000000000000000000000000000000000000000000'))

import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from strict_adapter_v1 import main
raise SystemExit(main('campaign-code/theory415/runtime/dependency-fixtures/principal-source-v1.json','f78ce301d2c656e2c4f15f63ff40de086cd7b4bf70c5df76cd34b5b5058ca4c2'))

import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from strict_adapter_v1 import main
raise SystemExit(main('campaign-code/theory415/runtime/dependency-fixtures/branch-poles-source-v1.json','369a643b1dd7cdb79e55347d7d735a43899d13a2c7493d46f0878a26f0386c3f'))

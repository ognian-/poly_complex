import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from strict_adapter_v1 import main
raise SystemExit(main('campaign-code/theory415/runtime/dependency-fixtures/selected-entropy-source-v1.json','7cb61a42c4becff81e229a4e90d9d0692005462b571da6ffad80fd649354da48'))

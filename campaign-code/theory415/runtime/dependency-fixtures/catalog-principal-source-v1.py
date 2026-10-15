import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from strict_adapter_v1 import main
raise SystemExit(main('campaign-code/theory415/runtime/dependency-fixtures/catalog-principal-source-v1.json','75d6752b09684d47a8a2fef6c6ac8074b6d3551ffd53ffc4e5af71be5891994c'))

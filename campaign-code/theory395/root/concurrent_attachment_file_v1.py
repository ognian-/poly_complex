"""File adapter; the public service remains separately callable, not native."""
import sys
from pathlib import Path
from concurrent_attachment_service_v1 import main
if len(sys.argv)!=2:raise SystemExit('one input JSON file required')
with Path(sys.argv[1]).open()as source:
 sys.stdin=source
 raise SystemExit(main())

#!/bin/sh
set -eu
cd /home/ogi-agent/github/poly_complex
for name in work2 algebra as3 remaining; do
  /home/ogi-agent/.local/bin/glibc-local-run /bin/bash -c "cd /home/ogi-agent/github/poly_complex && /home/ogi-agent/.local/sage-10.9/bin/python campaign-code/theory416/review-integral/check_${name}_v1.py" > "campaign-code/theory416/review-integral/${name}-checks-v1.log" 2>&1
done

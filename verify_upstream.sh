#!/usr/bin/env bash
set -euo pipefail
PIN=0085a1ff885d6a446369cf73a4430f75af22be55
api_sha=$(curl -fsSL "https://api.github.com/repos/postfiatorg/postfiatd/commits/$PIN" | python3 -c 'import json,sys; print(json.load(sys.stdin)["sha"])')
echo "api_sha=$api_sha"
echo "pinned_sha=$PIN"
if [ "$api_sha" = "$PIN" ]; then echo "PIN OK"; else echo "PIN MISMATCH"; exit 1; fi

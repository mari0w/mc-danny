#!/bin/zsh
# Run from the checkout without touching the user's regular Nina instance.
set -eu
cd "${0:A:h}"
exec /usr/bin/python3 -B play.py "$@"

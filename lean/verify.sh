#!/bin/sh
set -eu
cd "$(dirname "$0")"
if grep -En '(^|[^[:alnum:]_])(sorry|admit|axiom|native_decide)([^[:alnum:]_]|$)' Key.lean; then exit 1; fi
lean --version
lean -j1 Key.lean

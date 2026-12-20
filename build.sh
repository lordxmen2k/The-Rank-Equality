#!/bin/sh
# Build The Rank Equality to PDF.  Usage: ./build.sh
# The full pipeline lives in build/build.sh; the covers are built by
# build/make_covers.sh.
set -e
cd "$(dirname "$0")"
exec sh build/build.sh

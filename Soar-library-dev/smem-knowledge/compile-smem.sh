#!/bin/bash
# Compiles src/ and templates/ into Soar/soar-library/thor-soar/smem-knowledge (see README.md). Run it from anywhere.
set -e
here="$(cd "$(dirname "$0")" && pwd)"
target="$here/../../Soar/soar-library/thor-soar/smem-knowledge"
tmp="$(mktemp -d)"
cd "$here"
python3 -m smem_knowledge_compiler src/smem-knowledge_source.soar "$tmp/" templates/
rm "$tmp/smem-knowledge_source.soar"   # the library's own load file also loads the start-up memory
cp "$tmp"/*.soar "$target/"
rm -r "$tmp"

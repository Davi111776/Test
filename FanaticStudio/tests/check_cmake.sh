#!/usr/bin/env bash
# Configura e compila os módulos nativos da Fanatic (core + renderer) com CMake,
# fora do UPBGE. Prova que os CMakeLists.txt estão corretos. Requer cmake e (ninja ou make).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
cat > "$TMP/CMakeLists.txt" <<EOT
cmake_minimum_required(VERSION 3.10)
project(fanatic_check CXX)
add_subdirectory("$ROOT/source/fanatic" fanatic)
EOT
GEN=(); command -v ninja >/dev/null && GEN=(-G Ninja)
cmake "${GEN[@]}" -S "$TMP" -B "$TMP/b" >/dev/null
cmake --build "$TMP/b" >/dev/null
test -f "$TMP"/b/fanatic/core/libbf_fanatic_core.a -o -f "$TMP"/b/fanatic/core/bf_fanatic_core.lib
echo "OK: CMake dos módulos nativos Fanatic configura e compila"

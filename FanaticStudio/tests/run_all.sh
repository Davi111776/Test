#!/usr/bin/env bash
# Roda todos os testes. Requer g++ e python3. O protótipo Vulkan só roda se houver
# glslangValidator, headers do Vulkan e um driver (ou lavapipe).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tests/test_python.py
g++ -std=c++17 -Wall -Wextra -Isource/fanatic/core source/fanatic/core/FN_version.cc tests/test_version.cc -o /tmp/fn_tv && /tmp/fn_tv
g++ -std=c++17 -g -fsanitize=address,undefined -Isource/fanatic/renderer source/fanatic/renderer/FR_*.cc tests/test_renderer.cc -o /tmp/fn_tr && /tmp/fn_tr
if command -v cmake >/dev/null; then
  bash tests/check_cmake.sh
else
  echo "(teste de CMake pulado: cmake não encontrado)"
fi
if command -v glslangValidator >/dev/null && [ -f /usr/include/vulkan/vulkan.h ]; then
  ICD=/usr/share/vulkan/icd.d/lvp_icd.json
  [ -f "$ICD" ] && export VK_ICD_FILENAMES="${VK_ICD_FILENAMES:-$ICD}"
  (cd source/fanatic/renderer/prototype_vulkan && ./run_prototype.sh /tmp/fn_proto.ppm && rm -f tri.*.spv fr_vk_proto)
else
  echo "(protótipo Vulkan pulado: faltam glslangValidator/headers)"
fi

# Registro de progresso
Legenda: ✅ concluído e testado · 🟡 parcial · ⬜ pendente · ⛔ bloqueado

## Módulo 1 — Fundação (refeito sobre UPBGE 0.36.1)
| Item | Estado | Observação |
|---|---|---|
| Inspeção do UPBGE 0.36.1 e arquitetura | ✅ | `ARCHITECTURE.md` |
| Arquivo de projeto + versão | ✅ | JSON atômico, esquema versionado, testes |
| Painéis/menu/atalho/Game Camera/validação (addon) | 🟡 | `bpy` falso + **bpy 4.2.23 real (16 verificações ok, sem janela/UI)**; **ainda não** no UPBGE 0.36.1 / Blender 3.6 |
| Núcleo C++ `bf_fanatic_core` | 🟡 | `g++` ok; CMake dos módulos Fanatic **executado e compila** (`tests/check_cmake.sh`); dentro do build do UPBGE ainda não |
| `apply_to_upbge.py` | ✅ | Testado em cópia dos CMakeLists reais do 0.36.1 |
| Compilar o UPBGE | 🟡 | Impossível no meu ambiente; **workflow de build em nuvem escrito, nunca executado** (`BUILD_CLOUD.md`) |
| ZIP do UPBGE enviado = tag `v0.36.1` | ✅ | Comparado arquivo a arquivo: idêntico (exceto as alterações da Fanatic) |

## Módulo 2 — Fanatic Renderer
Ver tabela em `MODULE2_RENDERER.md`. Resumo: lógica independente de GPU ✅ testada (201 verificações em C++ com sanitizers); protótipo Vulkan ✅ em Vulkan por software; **nada desenha em GPU real, janela ou Android** ⬜; testes em hardware seu ⬜.

Módulos 3 a 10: ⬜ não iniciados.

# Fanatic Studio — Módulos 1 e 2 (código-fonte, base UPBGE 0.36.1)

Fundação da Fanatic Studio sobre o UPBGE, conforme o Plano Mestre (18/12/2026).
Autor: Davi O. · Versão: 0.2.0

## O que foi implementado
- `docs/ARCHITECTURE.md`: inspeção real do UPBGE enviado, camadas propostas,
  comparação de estratégias (A/B/C), riscos.
- `addons/fanatic_studio`: addon do editor (Python). Aba **Fanatic** na barra
  lateral do 3D View, painel na aba Scene, menu **Fanatic** no cabeçalho do 3D View,
  atalho Ctrl+Shift+Alt+F (validar). Funções: criar `fanatic_project.json`, definir a
  Game Camera da cena, validação básica.
- `source/fanatic/core`: biblioteca C++ mínima (`bf_fanatic_core`) com a versão.
  `editor/ runtime/ renderer/ physics/` só têm README com o contrato planejado.
- `tools/apply_to_upbge.py`: copia o addon e o código nativo para uma árvore do UPBGE
  e adiciona `WITH_FANATIC` ao CMake (idempotente, tem `--dry-run`).
- `tests/`: 12 testes Python + 1 teste C++.
- `example_project/make_example.py`: gera um projeto de exemplo dentro do Blender.

## Como usar
1. **Só o addon (sem compilar nada):** copie `addons/fanatic_studio` para a pasta de
   addons do seu Blender/UPBGE e ative "Fanatic Studio". Salve o `.blend` e use
   Fanatic > Create Project File.
2. **Sobre o código do UPBGE:** `python tools/apply_to_upbge.py CAMINHO/upbge-master`
   e depois siga o build normal do UPBGE (exige as bibliotecas `lib/*` e um
   compilador C++, que **não** vêm no ZIP).
3. **Testes:** `python tests/test_python.py` e
   `g++ -std=c++17 -Isource/fanatic/core source/fanatic/core/FN_version.cc tests/test_version.cc -o t && ./t`

## Dependências
Blender/UPBGE (GPL). Para o código nativo: CMake e compilador C++17. Nenhuma
biblioteca de terceiros foi adicionada neste módulo.

## Limitações conhecidas (leia)
- **Não foi executado dentro do Blender/UPBGE real.** A interface foi testada só com
  um `bpy` falso (registro/desregistro e lógica); ela pode ter erros que só aparecem
  no Blender de verdade.
- O CMake do núcleo não foi executado (sem `cmake` no ambiente); o C++ foi compilado
  direto com `g++`.
- O UPBGE enviado não pôde ser compilado aqui (`lib/*` vazio).
- O projeto de exemplo `.blend` não foi gerado; só o script que o gera.
- Atalho, painéis e Game Camera ainda **não afetam** Play/exportação: isso é o
  Módulo 4. Hoje a Game Camera é só um dado do projeto.

## Próximos passos
Decidir D1/D2 (`docs/DECISIONS.md`), testar o addon no seu Blender e, com sua
autorização, iniciar o Módulo 2 com o protótipo comparativo de API gráfica.

Licenças e avisos: `docs/LICENSES_AND_THIRD_PARTY.md`. Progresso: `docs/PROGRESS.md`.


## Módulo 2 (Fanatic Renderer)
`source/fanatic/renderer` (lógica independente de GPU) e `prototype_vulkan/`. Leia `docs/MODULE2_RENDERER.md` primeiro: ele diz o que existe e o que NÃO existe (nada desenha em GPU real ainda). Testes: `bash tests/run_all.sh`.


## Build em nuvem do UPBGE (novo)
`docs/BUILD_CLOUD.md` + `.github/workflows/build-windows.yml` compilam o UPBGE 0.36.1 com a
Fanatic no GitHub e entregam um ZIP portátil. **Escrito mas nunca executado.** Modificações no
código do UPBGE vão em `patches/`. Teste do addon em Blender real: `tests/smoke_in_blender.py`
(`python tests/smoke_in_blender.py` com o módulo `bpy`, ou `blender -b --python ...`).

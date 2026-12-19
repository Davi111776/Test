# Build em nuvem do UPBGE + Fanatic (Windows)

**Estado: escrito, NÃO executado.** Não tenho acesso ao GitHub Actions, então o
workflow `.github/workflows/build-windows.yml` nunca rodou. Espere ajustes na primeira
(e talvez na segunda) execução; cada tentativa leva horas.

## O que ele faz
1. Clona a tag oficial `v0.36.1` do UPBGE (idêntica ao ZIP que você enviou: comparei).
2. Aplica `patches/*.patch` (suas modificações no código do UPBGE, quando existirem).
3. Roda `tools/apply_to_upbge.py` (addon + núcleo Fanatic + CMake).
4. Baixa as bibliotecas pré-compiladas do Blender 3.6 (svn.blender.org, tag `blender-3.6-release`).
5. Compila com Visual Studio 2022 + Ninja (Release, **Cycles desligado por padrão**).
6. Testa: `blender.exe --version` e o teste do addon dentro do UPBGE recém-compilado.
7. Entrega um ZIP portátil (a pasta `bin/Release`, com `blender.exe` e `blenderplayer.exe`).

## Passo a passo
1. Crie uma conta no GitHub e um repositório **público** (grátis; builds longos em repositório
   privado gastam minutos limitados e podem estourar o limite de 6 h por job).
2. Em "Add file → Upload files", arraste **o conteúdo** desta pasta (74 arquivos, incluindo a
   pasta `.github`). Confirme ("Commit changes").
3. Aba **Actions** → "Fanatic Studio" → **Run workflow** (deixe os padrões).
4. Espere (estimativa: de 2 a 6 horas; não medido). Ao terminar, baixe o artefato
   `FanaticStudio-win64-runN`, descompacte e abra `blender.exe`.
5. Para usar a Fanatic: Edit → Preferences → Add-ons → ative **Fanatic Studio**
   (ela vem instalada, mas **desativada por padrão**).
6. Se falhar: abra o passo vermelho, copie o erro (ou baixe `logs-falha-runN`) e me envie.

## O que esta primeira build é
Uma **linha de base**: UPBGE 0.36.1 sem nenhuma modificação no C++ + addon Fanatic dentro.
Só depois que ela passar faz sentido modificar o núcleo (via `patches/`), porque assim,
se algo quebrar, sabemos que foi a modificação e não o ambiente.

## Riscos conhecidos (por ordem de probabilidade)
1. **Compilador novo demais**: o Blender 3.6 é de 2023; o VS 2022 do runner pode ser mais novo
   e acusar erros em código antigo. Correção típica: patch pequeno ou fixar a versão do toolset.
2. **Bibliotecas**: depende de `svn.blender.org` ainda servir a tag `blender-3.6-release`.
   Não consegui testar o acesso (meu ambiente não alcança esse servidor).
3. **Tempo**: o limite é 6 h por job; um runner de 2 núcleos (repo privado) provavelmente não basta.
4. **Código C++ da Fanatic nunca foi compilado com MSVC** (só GCC/MinGW). Pode haver ajustes.
5. **Versões das ações** (`checkout@v6`, `cache@v5`, `upload-artifact@v6`, `msvc-dev-cmd@v1`):
   confirmei que as tags existem, não que os parâmetros usados estejam todos corretos.

## O que foi testado de verdade (fora do GitHub)
- YAML válido; testes Python/C++ e o `CMakeLists.txt` dos módulos Fanatic (`bash tests/run_all.sh`).
- O addon dentro de um Blender real: **bpy 4.2.23 LTS** (não o 3.6 nem o UPBGE; o PyPI não tem
  bpy 3.6). 16 verificações passaram (`tests/smoke_in_blender.py`).

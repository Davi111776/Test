# Patches do UPBGE (modificações no código do UPBGE)

Cada arquivo `*.patch` aqui é aplicado, em ordem alfabética, sobre a tag do UPBGE
clonada pelo workflow (`git apply`), **antes** de `tools/apply_to_upbge.py`.
É assim que as modificações no código do UPBGE ficam registradas, revisáveis e
reversíveis sem guardar 250 MB do UPBGE no repositório.

## Como criar um patch
1. Clone o UPBGE na tag usada: `git clone --depth 1 --branch v0.36.1 https://github.com/UPBGE/upbge.git`
2. Edite os arquivos que quiser.
3. `git diff > 0001-descricao-curta.patch` e coloque aqui.

Regras: um assunto por patch; nome `NNNN-descricao.patch`; explique o motivo no
topo do arquivo (linhas antes do primeiro `diff --git` são ignoradas pelo git).

Estado atual: **nenhum patch** (a primeira compilação serve de linha de base,
sem mudanças no núcleo do UPBGE).

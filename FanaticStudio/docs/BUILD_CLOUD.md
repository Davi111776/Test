# Build portátil na nuvem: UPBGE + Fanatic Studio (Windows)

Este repositório tem o workflow `.github/workflows/build-windows.yml`. Ele cria um
build portátil de 64 bits do UPBGE 0.36.1 com o addon Fanatic Studio instalado. O
resultado é um ZIP baixável no Actions; não é um aplicativo independente FanaticStudio.exe.

## Como compilar e baixar
1. Abra a aba [Actions](https://github.com/Davi111776/Test/actions) do repositório.
2. Escolha **Fanatic Studio Windows build** e clique em **Run workflow**.
3. Aguarde a execução ficar verde (**Success**). A compilação completa pode levar horas.
4. Abra a execução concluída e baixe o artefato **FanaticStudio-portable-win64**.
5. Extraia o ZIP e execute `blender.exe`. Para ativar a Fanatic Studio, vá a **Edit > Preferences > Add-ons** e habilite o addon.

A execução testa o binário e roda `tests/smoke_in_blender.py` no UPBGE compilado antes
de publicar o ZIP. Se falhar, abra o passo vermelho e compartilhe o log para corrigir o
build.

## O que entra no build
- Código oficial do UPBGE na tag `v0.36.1`.
- Qualquer patch versionado em `patches/*.patch`.
- Addon e módulos nativos da Fanatic Studio.
- Bibliotecas e assets obtidos pelo script oficial de atualização do UPBGE; a etapa
  repete o download com espera progressiva se o servidor SVN responder HTTP 429.
- Build Windows Release com Visual Studio 2022 e Ninja; Cycles fica desativado para
  reduzir o tempo de compilação. O aviso antigo do MSVC C5287 é suprimido no build
  porque o projeto trata avisos como erros e o compilador do runner é mais recente.
- A etapa de WebP seleciona os nomes de biblioteca presentes no pacote baixado; se as
  bibliotecas WebP não estiverem disponíveis, desativa somente o suporte opcional a
  imagens WebP e registra um aviso no log.

A primeira compilação pode revelar incompatibilidades no código antigo do UPBGE,
no toolchain atual ou nos servidores de dependências. O ZIP só fica disponível se
compilar, passar os testes e o passo de upload terminar com sucesso.

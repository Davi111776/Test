# Licenças e avisos de terceiros (Módulo 1)

Isto é um levantamento técnico, **não** é parecer jurídico.

## Código próprio deste ZIP
- `addons/fanatic_studio` e `source/fanatic`: marcados `GPL-2.0-or-later` por
  integrarem/serem carregados pelo UPBGE (GPL). Autor: Davi O.

## Base (UPBGE/Blender) — lido em `COPYING` e `doc/license/`
- Blender/UPBGE: **GPL**. Distribuir um build que contenha código do UPBGE obriga a
  oferecer o código-fonte correspondente sob GPL.
- Audaspace (`extern/audaspace`): Apache 2.0.
- Bullet (`extern/bullet2`, upstream 3.07): zlib.
- Há outras bibliotecas em `extern/` com licenças próprias (ver `extern/README`
  e `doc/license/SPDX-license-identifiers.txt`).

## Pontos que dependem de análise futura
1. Um runtime Fanatic **novo** (sem código do UPBGE) pode, em tese, ter outra
   licença; um runtime que reutilize código do UPBGE herda a GPL.
2. Jolt Physics (MIT) e Vulkan/VMA são permissivos, mas cada versão deve ser
   registrada e auditada no módulo que a usar.
3. (Corrigido) No UPBGE **0.36.1** não há `.gitmodules` nem referências a `bge_netlogic`,
   `bge_bricknodes` etc. (verifiquei na tag oficial); esses submódulos existem na linha
   master, não nesta base. Se um dia migrar de base, refaça esta auditoria.
4. O build em nuvem baixa as **bibliotecas pré-compiladas do Blender** (svn). Cada uma tem
   licença própria (ex.: Python, FFmpeg, OpenEXR, etc.). Antes de **distribuir** um build,
   gere a lista de licenças dessas bibliotecas e inclua os avisos; não auditei isso ainda.

## Módulo 2
- Código próprio (`renderer/`, `prototype_vulkan/`): GPL-2.0-or-later.
- Protótipo Vulkan usa os cabeçalhos do Vulkan (Khronos, Apache-2.0/MIT) e o loader do sistema; os shaders foram compilados com glslang (BSD) e testados no lavapipe (Mesa, MIT). Nada disso é redistribuído no ZIP.
- Se Vulkan for adotado: VMA (MIT) já está em `extern/`.

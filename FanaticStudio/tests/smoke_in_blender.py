# SPDX-License-Identifier: GPL-2.0-or-later
"""Teste de fumaça do addon Fanatic Studio DENTRO do Blender/UPBGE de verdade.

Dois modos de uso:
  1) Blender/UPBGE:  blender -b --factory-startup --python tests/smoke_in_blender.py
     (o addon precisa estar em scripts/addons, como o build do CI deixa)
  2) Módulo bpy do PyPI:  python tests/smoke_in_blender.py
     (usa addons/ ao lado deste repositório)

Imprime FANATIC_SMOKE_OK e sai com 0 se tudo passou; senão imprime a falha e
sai com 1. Não testa a interface gráfica (não há janela em modo -b).
"""
import json
import os
import sys
import tempfile
import traceback

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ADDONS = os.path.join(os.path.dirname(HERE), "addons")

failures = []


def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        failures.append(msg)


via_addon_utils = False


def load_addon():
    """Tenta como addon instalado (scripts/addons); senão usa addons/ do repositório."""
    global via_addon_utils
    import addon_utils
    mod = None
    try:
        mod = addon_utils.enable("fanatic_studio", default_set=False, persistent=False)
        via_addon_utils = mod is not None
    except Exception:
        traceback.print_exc()
    if mod is None and os.path.isdir(REPO_ADDONS):
        sys.path.insert(0, REPO_ADDONS)
        import fanatic_studio as mod  # noqa: F811
        mod.register()
    return mod


def main():
    print("Blender", bpy.app.version_string)
    mod = load_addon()
    check(mod is not None, "addon importado e registrado")
    if mod is None:
        return

    scene = bpy.context.scene
    check(hasattr(scene, "fanatic"), "scene.fanatic existe")
    check(scene.fanatic.quality_profile == 'MEDIUM', "perfil de qualidade padrão = MEDIUM")
    check(scene.fanatic.game_camera is None, "Game Camera começa vazia")

    for idname in ("create_project_file", "set_game_camera", "validate_project"):
        check(hasattr(bpy.ops.fanatic, idname), f"operador fanatic.{idname} registrado")

    # Câmera + operador set_game_camera
    cam_data = bpy.data.cameras.new("FCam")
    cam = bpy.data.objects.new("FCam", cam_data)
    scene.collection.objects.link(cam)
    bpy.context.view_layer.objects.active = cam
    res = bpy.ops.fanatic.set_game_camera()
    check(res == {'FINISHED'} and scene.fanatic.game_camera == cam,
          "set_game_camera define a Game Camera")

    # Validação antes de salvar: deve acusar erro (.blend não salvo)
    # Quando um operador relata ERROR, o bpy.ops chamado por script levanta
    # RuntimeError (comportamento normal do Blender); na interface vira mensagem.
    try:
        bpy.ops.fanatic.validate_project()
        check(False, "validate_project deveria acusar erro com .blend não salvo")
    except RuntimeError as exc:
        check(".blend" in str(exc), "validate_project acusa erro com .blend não salvo")

    with tempfile.TemporaryDirectory() as tmp:
        blend = os.path.join(tmp, "teste.blend")
        bpy.ops.wm.save_as_mainfile(filepath=blend)
        res = bpy.ops.fanatic.create_project_file('EXEC_DEFAULT', project_name="Projeto Teste")
        check(res == {'FINISHED'}, "create_project_file executa")
        cfg = os.path.join(tmp, "fanatic_project.json")
        check(os.path.isfile(cfg), "fanatic_project.json foi criado ao lado do .blend")
        if os.path.isfile(cfg):
            with open(cfg, encoding="utf-8") as fh:
                data = json.load(fh)
            check("schema_version" in data, "arquivo de projeto tem schema_version")
            check(scene.fanatic.project_name == "Projeto Teste", "nome do projeto espelhado na cena")
        res = bpy.ops.fanatic.validate_project()
        check(res == {'FINISHED'}, "validate_project passa com projeto completo")

    # Desregistra e registra de novo (reload limpo)
    try:
        import addon_utils
        if via_addon_utils:
            addon_utils.disable("fanatic_studio", default_set=False)
        else:
            mod.unregister()
        check(not hasattr(bpy.types.Scene, "fanatic"), "desregistro remove scene.fanatic")
        if via_addon_utils:
            addon_utils.enable("fanatic_studio", default_set=False, persistent=False)
        else:
            mod.register()
        check(hasattr(bpy.types.Scene, "fanatic"), "registro de novo funciona")
    except Exception:
        traceback.print_exc()
        check(False, "ciclo desregistrar/registrar sem exceção")


try:
    main()
except Exception:
    traceback.print_exc()
    failures.append("exceção não tratada")

if failures:
    print(f"FANATIC_SMOKE_FAIL ({len(failures)} falhas)")
    sys.exit(1)
print("FANATIC_SMOKE_OK")
sys.exit(0)

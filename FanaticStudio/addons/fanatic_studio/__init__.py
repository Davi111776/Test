# SPDX-License-Identifier: GPL-2.0-or-later
# Fanatic Studio - fundação do editor (Módulo 1)
# Autor: Davi O.

bl_info = {
    "name": "Fanatic Studio",
    "author": "Davi O.",
    "version": (0, 2, 0),
    "blender": (3, 6, 0),
    "location": "3D Viewport > Sidebar > Fanatic / Properties > Scene",
    "description": "Fundação do editor Fanatic Studio: projeto, Game Camera, validação",
    "category": "Game Engine",
}

if "bpy" in locals():
    import importlib
    for _m in (version, project_config, validation, properties, operators, ui):
        importlib.reload(_m)
else:
    from . import version, project_config, validation, properties, operators, ui  # noqa: F401
    import bpy  # noqa: F401


def register():
    properties.register()
    operators.register()
    ui.register()


def unregister():
    ui.unregister()
    operators.unregister()
    properties.unregister()

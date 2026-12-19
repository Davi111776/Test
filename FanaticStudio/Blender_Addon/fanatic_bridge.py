bl_info = {
    "name": "Fanatic Studio Bridge",
    "author": "Davi",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "View3D > Barra lateral (N) > Fanatic",
    "description": "Envia os objetos selecionados em um clique para o Fanatic Studio aberto",
    "category": "Import-Export",
}
import bpy, os

class FS_Prefs(bpy.types.AddonPreferences):
    bl_idname = __name__
    pasta: bpy.props.StringProperty(
        name="Pasta Ponte_Blender do Fanatic Studio",
        subtype='DIR_PATH', default="")
    def draw(self, context):
        self.layout.prop(self, "pasta")

class FS_OT_enviar(bpy.types.Operator):
    bl_idname = "fanatic.enviar"
    bl_label = "Enviar pro Fanatic Studio"
    def execute(self, context):
        pasta = bpy.path.abspath(context.preferences.addons[__name__].preferences.pasta)
        if not pasta or not os.path.isdir(pasta):
            self.report({'ERROR'}, "Configure a pasta Ponte_Blender nas preferencias do addon")
            return {'CANCELLED'}
        if not context.selected_objects:
            self.report({'WARNING'}, "Selecione um objeto")
            return {'CANCELLED'}
        nome = context.active_object.name if context.active_object else "modelo"
        tmp = os.path.join(pasta, nome + ".tmp")
        final = os.path.join(pasta, nome + ".obj")
        bpy.ops.wm.obj_export(filepath=tmp, export_selected_objects=True,
                              forward_axis='Y', up_axis='Z', export_materials=False)
        if os.path.exists(final):
            os.remove(final)
        os.replace(tmp, final)
        self.report({'INFO'}, "Enviado: " + nome)
        return {'FINISHED'}

class FS_PT_painel(bpy.types.Panel):
    bl_label = "Fanatic Studio"
    bl_idname = "FS_PT_painel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Fanatic"
    def draw(self, context):
        self.layout.operator("fanatic.enviar", icon='EXPORT')

classes = (FS_Prefs, FS_OT_enviar, FS_PT_painel)
def register():
    for c in classes: bpy.utils.register_class(c)
def unregister():
    for c in reversed(classes): bpy.utils.unregister_class(c)

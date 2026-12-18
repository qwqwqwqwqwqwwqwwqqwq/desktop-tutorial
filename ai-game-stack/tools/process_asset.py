import bpy
import sys

args = sys.argv[sys.argv.index("--") + 1:]
source, target = args
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=source)
meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
if not meshes:
    raise RuntimeError("No imported mesh")
meshes[0].name = "ProcessedScultaPart"
meshes[0].data.name = "ProcessedScultaPartMesh"
for obj in meshes:
    if obj.data.materials:
        obj.data.materials[0].name = "ProcessedSteel"
bpy.ops.export_scene.gltf(filepath=target, export_format="GLB")
print(f"PROCESSED_MESH_COUNT={len(meshes)}")
print(f"PROCESSED_OBJECT_NAME={meshes[0].name}")

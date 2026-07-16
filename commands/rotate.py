import bpy
import math

def execute(cmd):

    obj = bpy.data.objects.get(cmd["object"])

    if obj is None:
        return

    obj.rotation_euler = (
        math.radians(cmd["rotation"][0]),
        math.radians(cmd["rotation"][1]),
        math.radians(cmd["rotation"][2]),
    )

    obj.keyframe_insert(
        data_path="rotation_euler",
        frame=cmd["frame"]
    )
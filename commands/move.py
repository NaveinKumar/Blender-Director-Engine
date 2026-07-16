import bpy

def execute(cmd):

    obj = bpy.data.objects.get(cmd["object"])

    if obj is None:
        print("Object not found")
        return

    obj.location = cmd["location"]

    obj.keyframe_insert(
        data_path="location",
        frame=cmd["frame"]
    )
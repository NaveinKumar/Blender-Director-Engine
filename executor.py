import bpy
import json
import os

# ------------------------------------------------------------------
# CONFIG
# ------------------------------------------------------------------

JSON_FILE = os.path.join(
    os.path.expanduser("~"),
    "blender-director",
    "director.json"
)

# ------------------------------------------------------------------
# LOAD JSON
# ------------------------------------------------------------------

with open(JSON_FILE, "r") as f:
    data = json.load(f)

# ------------------------------------------------------------------
# PROCESS COMMANDS
# ------------------------------------------------------------------

for cmd in data["timeline"]:

    if cmd["command"] != "move":
        continue

    obj = bpy.data.objects.get(cmd["object"])

    if obj is None:
        print(f"Object {cmd['object']} not found.")
        continue

    obj.location = cmd["location"]

    obj.keyframe_insert(
        data_path="location",
        frame=cmd["frame"]
    )

print("Director finished.")
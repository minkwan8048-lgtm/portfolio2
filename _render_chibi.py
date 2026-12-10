# 워토체스 캐릭터 모델(AutoChess/Pipeline/out/<id>.glb)을 머리 큰 비율로 바꿔 상반신만 렌더한다.
# 사용: blender -b --factory-startup -P _render_chibi.py -- <out_dir> <id[:yaw[:action[:frame]]]> ...
#   → <out_dir>/<id>_raw.png (투명 배경). 테두리·자르기는 _make_chibi.py 가 한다.
import bpy, sys, os, math
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
OUT = args[0]
SRC = os.path.join(os.path.expanduser("~"), "Documents", "AutoChess", "Pipeline", "out")
HEAD = 2.1      # 머리 배율
PROBE = os.environ.get("CHIBI_PROBE") == "1"

sc = bpy.context.scene
try:
    sc.render.engine = "BLENDER_EEVEE_NEXT"
except TypeError:
    sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x = sc.render.resolution_y = 1024
sc.render.film_transparent = True
sc.view_settings.view_transform = "Standard"

for spec in args[1:]:
    parts = spec.split(":")
    uid = parts[0]
    yaw = float(parts[1]) if len(parts) > 1 and parts[1] else -20.0
    want = parts[2] if len(parts) > 2 else ""
    frame = int(parts[3]) if len(parts) > 3 else 10
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for a in list(bpy.data.actions):
        bpy.data.actions.remove(a)
    bpy.ops.import_scene.gltf(filepath=os.path.join(SRC, uid + ".glb"))
    for o in list(bpy.data.objects):
        if o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o, do_unlink=True)
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    if PROBE:
        print("[probe]", uid, "meshes", [o.name for o in bpy.data.objects if o.type == "MESH"])
        print("[probe] bones", [b.name for b in arm.pose.bones if any(k in b.name.lower() for k in ("head", "neck", "spine", "hips", "chest"))])
        print("[probe] actions", [a.name for a in bpy.data.actions])
        continue
    act = next((a for a in bpy.data.actions if want and want in a.name), None) or \
        next((a for a in bpy.data.actions if "MxRifleIdle" in a.name), None) or \
        next((a for a in bpy.data.actions if "Idle" in a.name), None)
    if act:
        arm.animation_data_create()
        arm.animation_data.action = act
        sc.frame_set(frame)
    head = next(b for b in arm.pose.bones if b.name.lower().endswith("head"))
    # 애니메이션이 머리 배율을 덮어쓰지 않게, 머리 뼈의 배율 곡선은 끄고 직접 넣는다
    if act:
        for fc in list(act.fcurves):
            if fc.data_path == 'pose.bones["%s"].scale' % head.name:
                act.fcurves.remove(fc)
    head.scale = (HEAD, HEAD, HEAD)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    hw = (arm.matrix_world @ head.matrix).translation          # 목 위치
    pts = []
    for o in bpy.data.objects:
        if o.type == "MESH":
            me = o.evaluated_get(dg).data
            pts += [o.matrix_world @ v.co for v in me.vertices]
    top = max(p.z for p in pts)
    hh = top - hw.z                                             # 커진 머리 높이
    bot = hw.z - hh * 0.38                                      # 가슴 아래에서 자른다
    tgt = Vector((hw.x, hw.y, (top + bot) / 2))
    span = (top - bot) * 1.12
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = span
    d = Vector((math.sin(math.radians(yaw)), -math.cos(math.radians(yaw)), 0.05)).normalized()
    cam.location = tgt + d * 10
    cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
    for nm, rot, e in (("Key", (55, 0, -30), 2.6), ("Fill", (60, 0, 140), 1.4)):
        L = bpy.data.objects.new(nm, bpy.data.lights.new(nm, "SUN"))
        L.data.energy = e
        L.rotation_euler = tuple(math.radians(x) for x in rot)
        sc.collection.objects.link(L)
    w = bpy.data.worlds.get("World") or bpy.data.worlds.new("World")
    sc.world = w
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value = (0.7, 0.7, 0.72, 1)
    bg.inputs[1].default_value = 1.0
    sc.render.filepath = os.path.join(OUT, uid + "_raw.png")
    bpy.ops.render.render(write_still=True)
    print("[chibi]", uid)

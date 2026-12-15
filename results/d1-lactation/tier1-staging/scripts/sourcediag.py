import bpy, sys, json
from mathutils import Vector
argv=sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.open_mainfile(filepath=argv[0])
rec=json.load(open(argv[1]))
orgs=[Vector(rec["emitters"][s]["centre"]) for s in ("L","R")]
dom=bpy.data.objects["NSLAC_Domain"]
for f in (20,24,25,26,28,32):
    bpy.context.scene.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    ev=dom.evaluated_get(dg)
    pts=[Vector(p.location) for ps in ev.particle_systems for p in ps.particles if p.is_exist]
    near=sum(1 for p in pts if min((p-o).length for o in orgs)<0.06)
    print("SRC frame", f, "total", len(pts), "near_emitter_lt60mm", near)

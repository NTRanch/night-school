import bpy, sys, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
argv = sys.argv[sys.argv.index("--")+1:]
blend, body_name = argv[0], argv[1]
frames = [int(x) for x in argv[2].split(",")]
bpy.ops.wm.open_mainfile(filepath=blend)
scene = bpy.context.scene
dom = bpy.data.objects["NSLAC_Domain"]; body = bpy.data.objects[body_name]
def crossings(tree, origin, direction, max_hits=10):
    n=0; o=Vector(origin)
    for _ in range(max_hits):
        loc,nrm,idx,dist = tree.ray_cast(o,direction)
        if loc is None: break
        n+=1; o=loc+direction*1e-5
    return n
def inside(tree,p):
    return (crossings(tree,p,Vector((1,0,0)))%2==1 and crossings(tree,p,Vector((0,0,-1)))%2==1)
for f in frames:
    scene.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    ev = dom.evaluated_get(dg)
    pts=[Vector(p.location) for ps in ev.particle_systems for p in ps.particles if p.is_exist]
    bev = body.evaluated_get(dg); bme = bev.to_mesh()
    bverts=[bev.matrix_world @ v.co for v in bme.vertices]
    bpolys=[tuple(p.vertices) for p in bme.polygons]
    tree = BVHTree.FromPolygons([tuple(v) for v in bverts], bpolys)
    ins=[p for p in pts if inside(tree,p)]
    if ins:
        bb=[[round(min(p[i] for p in ins),3), round(max(p[i] for p in ins),3)] for i in range(3)]
        cen=[round(sum(p[i] for p in ins)/len(ins),3) for i in range(3)]
        print("INTDIAG", f, "n_in", len(ins), "bbox", bb, "cen", cen)
    else:
        print("INTDIAG", f, "n_in 0")
    bev.to_mesh_clear()

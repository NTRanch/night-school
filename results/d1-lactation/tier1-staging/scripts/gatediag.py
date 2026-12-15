import bpy, sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[sys.argv.index("--")+1])
for name in ("NSLAC_Flow_L","NSLAC_Flow_R"):
    ob=bpy.data.objects[name]
    fs=ob.modifiers[0].flow_settings
    print(name, "use_inflow now:", fs.use_inflow)
    ad=ob.animation_data
    # flow settings animation lives on the object's modifier? check id animation
    for holder in (fs, ob):
        pass
    # fcurves may be on the object or its modifier settings via action on fs id
    import bpy as b
    act=None
    # search all actions for use_inflow
    for a in b.data.actions:
        for fc in a.fcurves:
            if "use_inflow" in fc.data_path:
                print(" action", a.name, fc.data_path, [(round(k.co[0]), k.co[1]) for k in fc.keyframe_points][:12])
for f in (23,24,25,26,27,28):
    bpy.context.scene.frame_set(f)
    vals={n: bpy.data.objects[n].modifiers[0].flow_settings.use_inflow for n in ("NSLAC_Flow_L","NSLAC_Flow_R")}
    print("frame", f, vals)

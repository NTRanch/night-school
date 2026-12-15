import bpy, sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[sys.argv.index("--")+1])
for f in (5,6,20,24,25,26,28,30):
    bpy.context.scene.frame_set(f)
    vals={n: bpy.data.objects[n].modifiers[0].flow_settings.use_inflow for n in ("NSLAC_Flow_L","NSLAC_Flow_R")}
    print("GATE frame", f, vals)

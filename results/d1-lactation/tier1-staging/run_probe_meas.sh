#!/bin/bash
cd ~/.local/share/pax/nslac
for mode in drip stream spray; do
  out=out/probe_${mode}
  ej=$(python3 -c "
import json
r=json.load(open(\"$out/run_record.json\"))
e=r[\"emitters\"]
print(json.dumps({\"L\":e[\"L\"][\"centre\"],\"R\":e[\"R\"][\"centre\"],\"vel\":r[\"velocity_coord\"]}))
")
  body=$(python3 -c "import json;print(json.load(open(\"$out/run_record.json\"))[\"body_name\"])")
  nice -n 10 blender -b -Y -noaudio --python scripts/nslac_measure.py -- $out/probe_${mode}_baked.blend $body $out/measurements.json "4,6,8,10,12,14,16,18,20,22,24" "$ej" > $out.measure.log 2>&1
  echo "meas $mode rc=$?"
done

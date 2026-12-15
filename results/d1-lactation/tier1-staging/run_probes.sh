#!/bin/bash
set -x
cd ~/.local/share/pax/nslac
S=scripts/nslac_sim.py
for mode in drip stream spray; do
  nice -n 10 blender -b -Y -noaudio --python $S -- alma 1.0 $mode probe_${mode} out/probe_${mode} 24 > out/probe_${mode}.log 2>&1
  echo "probe_${mode} rc=$?"
done

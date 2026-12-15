#!/bin/bash
cd ~/.local/share/pax/nslac
C="nice -n 10 blender -b -Y -noaudio --python scripts/nslac_closeup2.py --"
$C out/clips/alma_m100_drip_A/alma_m100_drip_A_baked.blend out/clips/alma_m100_drip_A/closeups2 12,24,36 1.33791 >> out/status.log 2>&1
$C out/clips/alma_m100_stream_A/alma_m100_stream_A_baked.blend out/clips/alma_m100_stream_A/closeups2 14,20 1.33791 >> out/status.log 2>&1
$C out/clips/alma_m100_spray_A/alma_m100_spray_A_baked.blend out/clips/alma_m100_spray_A/closeups2 14,20 1.33791 >> out/status.log 2>&1
$C out/clips/alma_m150_stream_A/alma_m150_stream_A_baked.blend out/clips/alma_m150_stream_A/closeups2 14 1.33791 >> out/status.log 2>&1
$C out/clips/prima_m100_drip_A/prima_m100_drip_A_baked.blend out/clips/prima_m100_drip_A/closeups2 24 1.21294 >> out/status.log 2>&1
echo "CLOSE2 DONE $(date +%H:%M:%S)" >> out/status.log

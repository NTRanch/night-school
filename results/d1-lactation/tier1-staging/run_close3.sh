#!/bin/bash
cd ~/.local/share/pax/nslac
C="nice -n 10 blender -b -Y -noaudio --python scripts/nslac_closeup3.py --"
$C out/clips/alma_m100_drip_A/alma_m100_drip_A_baked.blend out/clips/alma_m100_drip_A/closeups3 12,24 1.33791 > /dev/null 2>&1
$C out/clips/alma_m100_stream_A/alma_m100_stream_A_baked.blend out/clips/alma_m100_stream_A/closeups3 14 1.33791 > /dev/null 2>&1
$C out/clips/alma_m100_spray_A/alma_m100_spray_A_baked.blend out/clips/alma_m100_spray_A/closeups3 14 1.33791 > /dev/null 2>&1
$C out/clips/alma_m150_stream_A/alma_m150_stream_A_baked.blend out/clips/alma_m150_stream_A/closeups3 14 1.33791 > /dev/null 2>&1
$C out/clips/prima_m100_drip_A/prima_m100_drip_A_baked.blend out/clips/prima_m100_drip_A/closeups3 24 1.21294 > /dev/null 2>&1
echo "CLOSE3 DONE $(date +%H:%M:%S)" >> out/status.log

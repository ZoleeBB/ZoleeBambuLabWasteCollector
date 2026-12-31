#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p models
parts=(link sprocket pin_cap shaft_collar gear_motor gear_axle bearing_carrier motor_mount inlet shell_front shell_rear splice_key deck_front deck_rear skirt_left_front skirt_left_rear skirt_right_front skirt_right_rear bridge wiper_clamp cover_drive cover_idler cover_electronics pcb_tray xiao_holder rear_guard lid_front lid_rear pin_service_cover front_diverter)
if [ "$#" -gt 0 ]; then parts=("$@"); fi
for part in "${parts[@]}"; do
  echo "Rendering $part"
  openscad --hardwarnings --export-format binstl -D "part=\"$part\"" -o "models/$part.stl" cad/collector.scad
done

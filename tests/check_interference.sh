#!/usr/bin/env bash
# OpenSCAD Boolean intersection tests; an empty object is expected.
set -euo pipefail
cd "$(dirname "$0")/.."
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
run() {
  local name="$1" angle="$2" log="$3"
  openscad --hardwarnings -D "part=\"$name\"" -D "angle=$angle" -o "$log.stl" cad/collector.scad > "$log.txt" 2>&1 || true
  if grep -Fq 'Current top level object is empty' "$log.txt" && ! grep -Eq 'ERROR:|WARNING:' "$log.txt" && [[ ! -s "$log.stl" ]]; then
    echo "PASS $name angle=$angle"
  else
    cat "$log.txt" >&2
    echo "FAIL $name angle=$angle" >&2
    return 1
  fi
}
export -f run
export tmp
{
  for name in test_gear_case test_envelope test_motor test_pin test_wrap test_clamp_bridge test_lids_shell test_lid_pair test_elec_panel test_wiper_skirt; do echo "$name 0"; done
  for a in -5 0 15 30 45 60; do echo "test_hinge $a"; done
  for a in 0 2 4 6 8 10 12 14 16; do echo "test_gears $a"; done
} | xargs -P "${JOBS:-2}" -n2 bash -c 'run "$0" "$1" "$tmp/$0-$1"'

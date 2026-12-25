#!/bin/bash
# build.sh <character> <source model folder or file> [first step] : original model -> finished zip -> final check of that zip.
# steps: prep pictures body skeleton pieces face finish textures pack check
set -e
export CHAR=$1; SRC=$2; FROM=${3:-prep}; K=$(cd "$(dirname "$0")" && pwd)
M=$(python3 -c "import json;print(json.load(open('$K/machine.json'))['machine'])"); export BLENDER_USER_RESOURCES=$M/addons_home PYTHONPATH=$K PYTHONUNBUFFERED=1; P=$M/v/bin/python; L=$M/work/$CHAR/log; mkdir -p "$L"; on=0
for s in prep pictures body skeleton pieces face finish textures pack; do
  [ $s = "$FROM" ] && on=1; [ $on = 1 ] || continue
  t=$(date +%s); "$P" "$K/steps/$s.py" "$SRC" > "$L/$s.log" 2>&1 || { echo "FAILED at $s, see $L/$s.log"; grep -E "Error|STEPERR|assert" "$L/$s.log" | tail -5; exit 1; }
  # "id properties not supported" = the exporter failing to draw a limit cone in the scene (display only, bpy 5.3), nothing in the files
  if grep -E "^STEPERR|^[A-Za-z]*Error:" "$L/$s.log" | grep -qv "id properties not supported"; then echo "FAILED at $s, see $L/$s.log"; exit 1; fi
  echo "$s ok $(( $(date +%s) - t )) s"
done
tail -1 "$L/pack.log"; Z=$("$P" -c "import cfg;print(cfg.ZIP)"); bash "$K/final_check.sh" "$Z" "$M/work/$CHAR/check"

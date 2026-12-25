#!/bin/bash
# final_check.sh <finished zip> <out folder> : unpacks THIS zip into an empty folder and checks only what is in it.
# Exit 0 = PASS, 1 = FAIL, 3 = INCOMPLETE (game files for a check are missing).
Z=$1; O=$(realpath -m "$2"); K=$(cd "$(dirname "$0")" && pwd); M=$(python3 -c "import json;print(json.load(open('$K/machine.json'))['machine'])"); P=$M/v/bin/python
export BLENDER_USER_RESOURCES=$M/addons_home PYTHONPATH=$K/check PYTHONUNBUFFERED=1; t0=$(date +%s)
case "$O" in ""|/|"$HOME"|/tmp) echo "give an own out folder"; exit 2;; esac
if [ -e "$O" ] && [ ! -e "$O/.final_check" ] && [ -n "$(ls -A "$O")" ]; then echo "$O is not empty and is not a check folder"; exit 2; fi
rm -rf "$O"; mkdir -p "$O/mod" "$O/log"; touch "$O/.final_check"; MD5=$(md5sum "$Z" | cut -d' ' -f1); unzip -qo "$Z" -d "$O/mod" || exit 2
run() { local n=$1 t=$(date +%s); shift; "$@" > "$O/log/$n.log" 2>&1; echo $? > "$O/log/$n.exit"; echo "$n $(( $(date +%s) - t ))" >> "$O/log/seconds.txt"; }; pic() { run "$1" "$P" "$K/check/pictures.py" "$O/mod" "$O" "$1"; }
run rules python3 -I "$K/../mod_verify.py" --strict-evhl "$Z" & run root "$P" "$K/check/rootcheck.py" "$Z" & run eyes "$P" "$K/check/eyes.py" "$O/mod" "$O" & pic motion &
( pic faces; pic gaze ) &
( if [ -e "$M/game/pl_face.lmt" ] && [ -e "$M/game/face_edit_female.fcp" ] && [ -e "$M/game/face_edit_mot_trans_ctrl.fmtc" ]; then run blink "$P" "$K/check/blink_preview.py" "$O/mod" "$O/_blink" --game "$M/game" --codec "$M/exporter/addons/MHW_Model_Editor/modules/mod3/shape_codec.py" --percent 100 270 450 --sheet-only; else echo "SKIPPED: no pl_face.lmt / face_edit tables, see setup.sh" > "$O/log/blink.log"; echo 3 > "$O/log/blink.exit"; fi; pic views ) &
wait
"$P" "$K/check/report.py" "$Z" "$O" "$MD5" $(( $(date +%s) - t0 ))

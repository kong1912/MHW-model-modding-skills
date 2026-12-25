#!/bin/bash
# setup.sh <tools folder> [<UNPACKED_CHUNKS>] : installs the tools at fixed versions and writes machine.json beside this script.
# With <UNPACKED_CHUNKS> it also links the game files the build and the checks read. No game file ever goes into the repository.
set -e
[ -n "$1" ] || { echo "usage: setup.sh <tools folder> [<UNPACKED_CHUNKS>]"; exit 2; }
D=$(realpath -m "$1"); C=$2; K=$(cd "$(dirname "$0")" && pwd); mkdir -p "$D"/{addons_home/scripts/addons,work,game}; cd "$D"
[ -x v/bin/python ] || python3 -m venv v
v/bin/pip install -q bpy==5.3.1 numpy pillow etcpak texture2ddecoder imageio-ffmpeg
get() { [ -d "$1" ] || git clone -q "https://github.com/$2" "$1"; git -C "$1" checkout -q "$3"; }
get toolkit Dimcirui/Modding-Toolkit e2e9d8a                          # 2.15.3
get exporter moon135246/MHW-Model-Editor-ShapeKeys d032af9            # MHW Model Editor fork that writes shape keys
get gacha kong1912/gacha-setup-mhw 0ba0c1e                            # reads the downloaded game model
get physics kong1912/mhw-physics-preview e0d8538                      # physics preview solver
[ -d uef ] || { mkdir uef; unzip -qo gacha/setup_wizard/dependencies/ueformat-blender-*.zip -d uef; }
A=addons_home/scripts/addons; ln -sfn "$D/toolkit" $A/Modding-Toolkit-main; ln -sfn "$D/exporter" $A/MHW_Model_Editor-main; ln -sfn "$D/gacha/setup_wizard" $A/setup_wizard; ln -sfn "$D/uef/io_scene_ueformat" $A/io_scene_ueformat
if [ -n "$C" ]; then
  C=$(cd "$OLDPWD" && realpath "$C"); ln -sfn "$C/pl/f_equip" vanilla
  for f in pl/common/face_mot/pl_face.lmt common/face_edit/face_edit_female.fcp common/face_edit/face_edit_mot_trans_ctrl.fmtc; do [ -e "$C/$f" ] && ln -sfn "$C/$f" "game/$(basename "$f")" || echo "not found in the chunks: $f"; done
fi
python3 -c "import json,sys; json.dump({'machine': sys.argv[1]}, open(sys.argv[2], 'w'))" "$D" "$K/machine.json"
[ -e game/motions.json ] || echo "optional: put motions.json (real hunter motions, see mhw-physics-preview) in $D/game"
echo "ready: $K/machine.json"

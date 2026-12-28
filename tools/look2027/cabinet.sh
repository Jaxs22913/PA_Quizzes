# the Arcade cabinet, 16 frames, light and dark, large; then: python3 pack_cabinet.py
B="${BLENDER:-$HOME/Library/Application Support/Steam/steamapps/common/Blender/Blender.app/Contents/MacOS/Blender}"; cd "$(dirname "$0")"; mkdir -p out
for t in light dark; do "$B" -b --factory-startup --python-exit-code 3 --python scenes.py -- cabinet $t 1040 1280 ${1:-32} " $(python3 -c "print(','.join(map(str,range(16))))")" 2>&1 | grep -E 'Error|line [0-9]' | cut -c1-200; echo "cabinet $t"; done

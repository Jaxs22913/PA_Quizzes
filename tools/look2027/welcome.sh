# renders the first-week lettering: welcome1 (one line), welcome2 (two lines, phones) and the hanging chestpiece, light and dark
B="${BLENDER:-$HOME/Library/Application Support/Steam/steamapps/common/Blender/Blender.app/Contents/MacOS/Blender}"; cd "$(dirname "$0")"; mkdir -p out
r(){ "$B" -b --factory-startup --python-exit-code 3 --python scenes.py -- "$@" 2>&1 | grep -E 'Error|line [0-9]' | cut -c1-200; }
for t in light dark; do r welcome1 $t 1892 356 ${1:-48} " 0"; r welcome2 $t 1000 607 ${1:-48} " 0"; r piece $t 299 390 ${1:-48} " 0"; done; echo done

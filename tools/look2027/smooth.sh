B="$HOME/Library/Application Support/Steam/steamapps/common/Blender/Blender.app/Contents/MacOS/Blender"; cd "$(dirname "$0")"
r(){ "$B" -b --factory-startup --python-exit-code 3 --python scenes.py -- "$@" 2>&1 | grep -E 'Error|line [0-9]' | cut -c1-200; }
P=$(python3 -c "print(','.join('%.3f'%(i/24-1) for i in range(49)))"); N=$(python3 -c "print(','.join('%.3f'%(i/24-1) for i in range(49) if i%3))")
for t in light dark; do r stethbody $t 760 950 48 " 0"; r stethpeg $t 760 950 48 " 0"; done; echo steth
for t in light dark; do r books $t 700 540 32 " $N"; echo books $t; done
for t in light dark; do r logo $t 880 660 28 " $P"; echo logo $t; done

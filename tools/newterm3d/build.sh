#!/bin/sh
# Builds ../../theme-newterm.js (the first-week-of-term 3D scene) from src.js with three.js (MIT licence, r-version in
# package.json of $THREE_DIR). Usage: tools/newterm3d/build.sh
cd "$(dirname "$0")" || exit 1
NM="${NODE_PATH_3D:-$HOME/Developer/pip-art/node_modules}"
ES="${ESBUILD:-$HOME/Developer/pa-quizzes-next/superbrain/node_modules/.bin/esbuild}"
NODE_PATH="$NM" "$ES" src.js --bundle --minify --format=iife --target=es2020 --legal-comments=inline \
  --banner:js="/* theme-newterm.js: built from tools/newterm3d/src.js, do not edit. Includes three.js (MIT, threejs.org). */" --outfile=../../theme-newterm.js

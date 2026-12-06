#!/bin/bash
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
export DEVELOPER_DIR=${DEVELOPER_DIR:-/Applications/Xcode_16.4.app/Contents/Developer}
python3 "$H/../tools/test-lemon-gpu-check.py"
python3 "$H/../tools/test-eagl-current.py"
bash "$H/build-ci-fallback.sh"
bash "$H/pixel3/mesa-ios/build-mesa-ios.sh"
bash "$H/pixel3/eagl-ios/build.sh"
O=$H/out
mkdir -p "$O/rootfs/usr/lib" "$O/rootfs/usr/local/bin" "$O/rootfs/System/Library/LaunchDaemons" "$O/LICENSES"
for binary in bluegl.dylib; do cp "$H/pixel3/mesa-ios/out/$binary" "$O/rootfs/usr/lib/"; done
for binary in blueeagl.dylib blueeagl-gl.dylib; do cp "$H/pixel3/eagl-ios/out/$binary" "$O/rootfs/usr/lib/"; done
cp "$H/pixel3/mesa-ios/out/gles-triangle" "$H/pixel3/eagl-ios/out/eagl-test" "$O/rootfs/usr/local/bin/"
for binary in lemon-gpu-smoke lemon-gpu-check; do
    frameworks=()
    if [ "$binary" = lemon-gpu-smoke ]; then
        frameworks=(-framework IOKit -framework IOSurface -framework CoreFoundation)
    fi
    xcrun --sdk iphoneos clang -arch arm64 -mcpu=cortex-a53 -march=armv8-a+crypto -mno-outline-atomics \
        -miphoneos-version-min=16.0 -O2 -Wall -Wextra -Werror -I"$H" -I"$H/pixel3/mesa-ios/build/sdk-headers" "$H/$binary.c" \
        ${frameworks[@]+"${frameworks[@]}"} -o "$O/rootfs/usr/local/bin/$binary"
    codesign -f -s - --pagesize 4096 "$O/rootfs/usr/local/bin/$binary"
done
cp "$H/com.lemon.gpu-check.plist" "$O/rootfs/System/Library/LaunchDaemons/"
cp "$H/pixel3/LICENSE-pixel3-ios" "$O/LICENSES/"
cp "$H/pixel3/mesa-ios/LICENSES/HakiOS-MIT.txt" "$O/LICENSES/"
cp "$H/pixel3/mesa-ios/build/mesa-26.3.1/docs/license.rst" "$O/LICENSES/Mesa-license.rst"
python3 "$H/check-ios-binaries.py" "$O/rootfs/usr/lib/"*.dylib "$O/rootfs/usr/local/bin/"*
(cd "$O" && find rootfs -type f | LC_ALL=C sort | while read -r file; do shasum -a 256 "$file"; done > SHA256SUMS)
cp "$H/pixel3/mesa-ios/out/sizes.txt" "$H/pixel3/eagl-ios/out/report.txt" "$O/"
echo 'Prepared rootfs overlay only; no phone installation or activation performed.'

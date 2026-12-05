#!/bin/bash
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
O=$H/out
B=$H/pixel3/eagl-ios/build/ci-host
mkdir -p "$B" "$O/rootfs/usr/lib" "$O/rootfs/usr/local/bin"
WARN=(-O2 -Wall -Wextra -Werror -Wno-deprecated-declarations -fno-objc-arc)
FRAMEWORKS=(-framework Foundation -framework CoreGraphics)

# macOS has no UIKit: use a UIImage stand-in and verify source pixels/dispatch.
xcrun --sdk macosx clang "${WARN[@]}" -dynamiclib "$H/lemon-ci-fallback.m" \
    "${FRAMEWORKS[@]}" -o "$B/lemon-ci-fallback.dylib"
xcrun --sdk macosx clang "${WARN[@]}" -DLEMON_UI_HOST_TEST "$H/lemon-ci-test.m" \
    "${FRAMEWORKS[@]}" -o "$B/lemon-ci-test"
python3 - "$B/lemon-ci-test" "$B/lemon-ci-fallback.dylib" <<'PY'
import subprocess,sys
subprocess.run(sys.argv[1:],check=True,timeout=60)
PY

TARGET=(-arch arm64 -mcpu=cortex-a53 -march=armv8-a+crypto -mno-outline-atomics -miphoneos-version-min=16.0)
xcrun --sdk iphoneos clang "${TARGET[@]}" "${WARN[@]}" -dynamiclib "$H/lemon-ci-fallback.m" \
    -install_name /usr/lib/lemon-ci-fallback.dylib "${FRAMEWORKS[@]}" -o "$O/rootfs/usr/lib/lemon-ci-fallback.dylib"
xcrun --sdk iphoneos clang "${TARGET[@]}" "${WARN[@]}" "$H/lemon-ci-test.m" \
    "${FRAMEWORKS[@]}" -framework UIKit -o "$O/rootfs/usr/local/bin/lemon-ci-test"
for file in "$O/rootfs/usr/lib/lemon-ci-fallback.dylib" "$O/rootfs/usr/local/bin/lemon-ci-test"; do
    codesign -f -s - --pagesize 4096 "$file"
done

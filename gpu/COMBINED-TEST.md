# Combined Mesa / IOSurface test

One Actions run builds the XNU kernel and the `lemon-gpu-userspace` artifact
in parallel. The latter is a rootfs overlay, not an installed phone image.
It includes Mesa26.3.1/Freedreno, the EAGL shim, three test programs, a test
runner and a launchd plist. Original Pixel3/HakiOS and Mesa notices accompany it.

All delivered Mach-O files target plain arm64/iOS16, Cortex-A53/ARMv8.0.
The build checks file/segment bounds and every4KiB SHA256 code-signing slot.
No Apple firmware, SDK or system binaries are included.

Install the verified overlay before booting the matching kernel. Set owner
root/wheel; binaries and dylibs mode0755, plist0644. The overlay's only system
configuration file is the new
`/System/Library/LaunchDaemons/com.lemon.gpu-check.plist`. When booting with
`launchd_unsecure_cache=1`, also merge this job into the `LaunchDaemons`
dictionary in `/System/Library/xpc/launchd.plist`, keyed by the standalone
plist's absolute path. Preserve the existing jobs. The standalone file alone
did not launch the runner on the Redmi 9T test. Installation and boot flashing
require the user's approval; none is done by the build scripts.

With `lemonmesa=1`, the runner:

1. Tests actual IOConnect calls, mappings,80 GPU writes/fences and a shared
   IOSurface write visible through its normal CPU mapping.
2. Runs `gles-triangle`, requiring correct GPU-rendered pixels.
3. Runs both `eagl-test` paths, checking EAGL/IOSurface pixels.
4. On success writes the current boot-session UUID to
   `/private/var/run/lemon-gpu-ready`, then restarts backboardd once.

The shim accepts that marker only for the current boot. Missing/stale marker,
failed tests, `/var/mobile/blueeagl.off`, `blueeagl=0` or its crash counter keep
the software renderer. Pixel-skip/fake-test environment overrides are cleared
by the runner. Its log is `/private/var/mobile/lemon-gpu-check.log`; allow up to
eight minutes for the bounded sequence on a first boot (it normally ends sooner).
Without `lemonmesa=1` the runner exits and no renderer environment is injected.

Kernel imports accept only wired RAM BGRA surfaces with valid geometry,
four bytes per pixel and64-byte row pitch alignment. Physical panel/device
surfaces are rejected. Cached imports are synchronized around submissions
and at CPU_PREP; user maps retain their original cache setting.

The shared GPU window is128MiB. Limits remain256 retained BOs and16MiB per BO;
closed BOs are retained until reboot. USERPTR, memory recycling, GPU process
isolation and direct DPU scanout are not implemented. This is a combined
development test, not a proven smooth interface. Mesa shader execution,
userspace cache coherence and actual CA acceleration require phone results.

The opt-in dyld policy applies only to backboardd and the three GPU test
programs. Its syscall90 argument shape was checked against the local20H392
libamfi implementation. Other requests retain the missing-policy result.
Dyld output flags follow [Apple's dyld source](https://github.com/apple-oss-distributions/dyld/blob/main/dyld/DyldProcessConfig.cpp).

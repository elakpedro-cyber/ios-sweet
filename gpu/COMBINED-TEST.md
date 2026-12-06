# Combined Mesa / IOSurface test

One Actions run builds the XNU kernel and the `lemon-gpu-userspace` artifact
in parallel. The latter is a rootfs overlay, not an installed phone image.
It includes Mesa26.3.1/Freedreno, the EAGL shim, the GPU tests, a test runner,
a launchd plist and an optional image-styling bypass with its own pixel test.
Original Pixel3/HakiOS and Mesa notices accompany it.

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

With `lemonci=1`, the kernel inserts `/usr/lib/lemon-ci-fallback.dylib` only
into SpringBoard. The filename is retained for compatibility with the v46
kernel. The initial CPU CoreImage override did not work on this iOS build:
both SpringBoard and its test still crashed in `CI::GLContext::init`.
The current temporary workaround instead bypasses
`UIImage _imageWithStylePresets:tintColor:traitCollection:` and returns the
original image. It checks the Objective-C method ABI before installing.
Images are preserved; their styling effects are temporarily omitted. No
persistent preferences or GPU test results are changed. The log remains
`/private/var/mobile/lemon-ci-springboard.log` and is flushed to disk.

The macOS build uses a UIImage stand-in because macOS has no UIKit. It tests
that the original styling method is not called, and that CoreGraphics pixels
are preserved. The iOS test uses the real UIKit class. A host pass does not
prove the private UIKit hook works on the phone.

The supervisor holds its own busy state while tests run. On the Redmi, the
v50 lifecycle trace proved that jetsam killed the supervisor with
`JETSAM_REASON_MEMORY_IDLE_EXIT` while its smoke-test child later exited0.
At startup the runner checks `proc_get_dirty`, sets its own dirty state only
when idle exit is enabled and it was clean, and verifies the state readback.
It releases only the state it acquired, at normal exit. Libproc errors stop
the test sequence. This does not disable jetsam or protect unrelated processes.

With `lemonmesa=1`, the runner:

1. Tests actual IOConnect calls, mappings,80 GPU writes/fences and a shared
   IOSurface write visible through its normal CPU mapping.
2. Runs `gles-triangle`, requiring correct GPU-rendered pixels.
3. Runs both `eagl-test` paths, checking EAGL/IOSurface pixels.
4. On success writes the current boot-session UUID to
   `/private/var/run/lemon-gpu-ready`, then restarts backboardd once.

If `lemonci=1` is also present, it runs an independent image-styling/pixel
check after the GPU sequence, including if a GPU check failed. A styling
result never substitutes for any of the three GPU checks.

The shim accepts that marker only for the current boot. Missing/stale marker,
failed tests, `/var/mobile/blueeagl.off`, `blueeagl=0` or its crash counter keep
the software renderer. Pixel-skip/fake-test environment overrides are cleared
by the runner. Its log is `/private/var/mobile/lemon-gpu-check.log`, opened before boot-argument/session queries.
Disk flushes occur at stage boundaries and normal controller exit, including
errors, rather than after every line. The supervisor emits one spawn record
and the final status, without periodic/event records. This reduces synchronous
HFS I/O between spawn and wait while retaining durable stage results. An abrupt
reboot during a stage can lose recent lines; the saved stage-start record alone
does not prove a permanent hang. Stage budgets are120/180/180 seconds, plus30 seconds for the
optional styling check; these are failure limits, not expected execution times.
Darwin uses ordinary spawn, a process-exit `kqueue` event, monotonic deadlines
and actual exit-status checks. The diagnostic START_SUSPENDED/SIGCONT path
prevented the test from reaching exec on the phone and is no longer used.
The supervisor checks waitpid before waiting for an event and tolerates ESRCH
when an already-exited child cannot be registered, so fast exits are not lost. It does not call `sleep` in the supervisor.
A blocked kernel syscall can still prevent progress: use logs rather than
interpreting a black screen as a running test. Without `lemonmesa=1`, the
runner logs that it is disabled and no GPU renderer environment is injected.

The process sampler filters requested names before collecting process IDs,
avoids unrelated transition waits, and retains each selected task while
sampling it. With an explicit `sweetsample` list it takes six samples starting
at45 seconds,30 seconds apart. Each scan logs its start, selected tasks and
completion. Keep it limited to the test processes during bring-up.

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

The Redmi v51 run confirmed the idle-exit guard (`held=1`, flags`0x7`) and
successful smoke-test exit. Mesa identified FD610 and compiled shaders, but its
first submit was rejected with EINVAL; all65536 test pixels were wrong.
The pinned Mesa softpin backend left the unused relocation pointer uninitialized
when `nr_relocs=0`, which conflicts with the kernel's strict request validator.
Patch0006 zero-initializes the command table and adds error-field diagnostics.
This addresses a source-level incompatibility; the exact rejected field in the
v51 phone packet was not logged. The next phone result is still required.
The separate `gpu-mesa.yml` workflow builds the userspace package without XNU.

The test supervisor must link only libSystem, unlike the GPU smoke test.
Linking IOKit/IOSurface/CoreFoundation into the supervisor caused the full v52
package to die from idle exit during dyld/Objective-C initialization, before
its main function could acquire the busy state. The binary checker now rejects
these extra dependencies. The previously verified minimal v51 supervisor can
be used with the updated Mesa libraries without rebuilding them.

The v53 phone run used the minimal supervisor and reached Mesa again. The
command relocation fields were zero, but submit still returned EINVAL. Mesa
allocates command buffers with `FD_BO_GPUREADONLY` while its generic relocation
flags include WRITE; the kernel rejects that combination. Patch0007 omits the
submit WRITE bit for GPU-read-only allocations, preserving the kernel check.
A host test against the actual kernel request code reproduces rejection with
WRITE and acceptance with READ/DUMP. Actual pixels still need phone validation.

The v54 phone run verified actual FD610 triangle pixels and both public/CA
EAGL IOSurface and readback images with zero wrong pixels. Activation stayed
off because the public setCurrentContext call returned NO. The native Apple
setter also updates a driver-owned auxiliary TLS key; its primary TLS30 store
succeeded, so the getter and rendering worked despite the failure result.
The iOS shim now owns switching for its contexts: it binds real Mesa, commits
TLS30 and its own retained-thread-context key, and rolls back on errors.
A destructor releases the current context on thread exit. The getter and all
pixel/API verdicts are unchanged. Real-pthread host tests use GL/ObjC doubles;
phone confirmation and interface performance remain required.

The v55 phone run passed every GPU/API/pixel gate and wrote the matching boot
UUID marker. Interface activation did not happen because spawning
`/bin/launchctl` returned ENOENT. The runner now locates the unique process
named backboardd with executable `/usr/libexec/backboardd` and sends SIGTERM.
Its existing launchd KeepAlive job starts the replacement; no external CLI is
needed. Success of the signal alone does not prove that the restarted service
uses the GPU: check the new backboardd PID, renderer log and actual interface.

The v57 phone run proves why UI acceleration was absent: backboardd280 reached
CA's GL renderer, created its target and compiled shaders, then issued IOSurface
selector6 and crashed in IOSurfaceClientGetBulkAttachments (state+0x30 was NULL).
The unimplemented selector returned success with a zeroed lock result. This is
IOSurfaceWrapClientImage, a 32-byte caller-memory request, not a new blank buffer.
The 20H392 library assembly confirms both the request layout and subsequent
state-pointer read. Pixel3 patch0154 implements this same path; the adaptation
retains our quota, bounds and mapping checks. IOSurfaceAddress creates also wrap
the caller's real pixels instead of allocating zeros. Prepared user pages are
completed on free; read-only sources keep read-only, cached mappings. Selector7
is refused explicitly until implemented, so it cannot produce another fake client.
The native EAGL gate now checks unaligned/tail-short wrapped buffers, live pixel
aliasing, bulk attachments and a third GPU pixel scene using a wrapped picture.
Existing public/CA pixel tests remain. First3 completed EAGL frames log PID,
draws/shared targets/copies/timing, so eagl-test output cannot be mistaken for
backboardd frame completion. Host bounds/pin/quota models pass; the actual kernel,
new native gates and real backboardd frames still require CI/device verification.

The v58 phone run passed the new wrap gates and produced real backboardd GPU
frames (roughly15–16fps) before OOM and a NULL-BO crash. The development kernel
kept every closed BO's global slot, backing pages and IOVA until reboot; a new
client inherited the exhausted pool. The reclaim update clears idle PTEs,
cleans tables and waits for SMMU TLB synchronization before completing/releasing
the descriptor and surface. GPU/TLB/busy failures stop the backend and retain
backing allocations. Holes, per-client handles and global slots are reusable;
CPU mappings retain their own descriptor, so backing memory is never aliased
into a different live CPU mapping by a buffer cache. Client close/free drains
remaining BOs. No resource caps are raised.
Host tests exercise2048 map/unmap cycles, L3 crossings, unmapped-IB rejection,
TLB/busy failure quarantine, >1000 allocations and >256MiB cumulatively plus
client restart/free. They use actual allocator/request code with backend doubles.
The phone smoke gate additionally performs552 lifetimes (>160MiB) and four
client close/reopens. Existing80 actual GPU writes and all EAGL pixel gates stay.
Mesa's pipe-control constructor now checks allocation and mapping failures,
cleans up its pipe and returnsNULL instead of calling fd_bo_map(NULL). This is
not a claim that every Mesa OOM path is now covered. Native build, device lifetime
stress and sustained real-interface rendering remain required before success.

The first v59 phone run did not reach these tests: the supervisor was killed
for idle exit during dyld/libSystem initialization, before main could acquire
its dirty-state guard. Its unchanged logfile and ready marker were from v58;
the current backboardd correctly stayed software. The one-shot launch job now
explicitly disables transactions/pressured exit and uses Interactive spawn type
(as the existing cached backboardd job does). Both the standalone plist and its
actual launchd cache entry must match; all other cache entries remain unchanged.
This launch-policy change still needs phone validation; it does not bypass tests
or turn a previous-boot marker into readiness for the current boot.

The v60 launch-policy fix worked: a fresh controller ran and the phone passed
552 lifetime cycles plus all real pixel gates. Real backboardd then hit a
separate limit:256 simultaneously open BOs at94–99MiB, below the128MiB byte cap.
Its NULL allocation caused the unlock resprings. The bounded metadata capacity
is now1024; the byte/VA and per-submit limits are unchanged. The native smoke
also holds512 BOs concurrently before closing them and running its lifetime test.
On a backend allocation failure Mesa purges its existing idle BO and ring caches
and retries once; permanent failure remains NULL. Actual allocator/purge host
models verify both caches, bounded retry and table-lock ordering. Capacity and
cache fixes still need native/device validation; PosterBoard failures and colour
or wallpaper issues are separate outstanding observations.

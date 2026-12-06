# iOS 16 on sweet (Redmi Note 10 Pro, SM7150) - working notes

## Local Redmi 9T NFC port handoff (2026-11-07)

### RESUMED: V42 PROTECTED DRAW PREPARED (2026-12-05)

V60 LIVE HANDLE CAP CONFIRMED / V61 CAPACITY+CACHE FIX PREPARED (2026-12-06):
user reportsrespringsonunlock; returnedTWRP. Readonlykernel278373bytes flush38
research/lemon-v60-log.* +v60-phone-logs. NEWUUID
BA6FC402-4BA2-4A98-8FDB-8674A4D32C4C. Controller80 mainnowrunsdirtyflags0,
so explicitv60 launchpolicyWORKED. Actualsmoke91PASS552/>160MiB/fourclient
closes/reopensexit0. Triangle95PASS/EAGL171public+CA+ca-wrapzero wrong/pixels
PASSexit0; styling184PASS; runnerexit0/newmarker/restartedbackboardd186.
Reclaimfix nowhas REALdeviceverification, not justhost. NoGPUquarantinelogs.

Newexplicitlimitdiagnostics immediatelybeforeeachcrash:
handles256 resident256 bytes104194048 req16384 ->backboardd186SIGSEGV18;
resident256 bytes102326272 req16384 ->281SIGSEGV1c; resident256bytes98131968
req16384 ->335fd_bo_map(NULL). This is countcapacity at~94-99MiB, not128MiB
bytecap andnotproof oldclosedBOleak persists. RestartsresumeGPUanddraw again,
consistentclientcleanupworks. Actual backboardd281/335frames/runs16.2-19.8FPS.
Afterthirdcrash normalcrashguarddisablesGPUatstart4; PosterBoard359alsoSIGTRAP
later. Do notclaimcapacityfix solvesindependentPosterBoard/colour/wallpaper.

New kernelpatch0053 staged0134 makes oneboundedBOmetadata constant1024 vs256
forglobalresidentandperclienthandles/freescan.128MiBVA/bytes,16MiBperBO,
128BOspersubmit,readonly/fence/TLB/quarantineguards allUNCHANGED. This increase
is justifiedbyACTUALphonecapacitydiagnostics, not maskingunreclaimedmemory.
HostactualIOKitrequesttest:1024globalobjects/~4MiB hitscountlimit, extraBO
refused; drainreturnsbaseline. Existing>1000lifetime/>256MiBcumulative and
clientrestart/quarantine PASS. Nativephonegate adds512concurrent4KiBBOs then
closesall beforeexisting552cycles. Bothcounts mustPASSbeforeactivation.

Mesa patch0009 onbackendBOallocationfailure uses EXISTINGfd_device_purge API
(bothnormalBO+ring caches), retriesallocationONCE outside table_lock, retains
NULLonpersistentfailure. Purgeonlyidlecachedobjects; activeresourcesnotpassed
bythiscode. ExistingMesa locks/finalization/cachepurge pathused, no APIhacks.
Actualbo_new +fd_device_purge extractedhosttest: cachehit/success/bothpurges/
retryrecovery/persistentfailure/boundedattempts+outsidehashlockPASSASanUBSan.
Publicprototypeinactualpinnedfreedreno_drmif.h verified. OtherMesaNULL/OOM
pathsnotclaimeduniversallysafe; livebytecapstill128MiB and actualUIvalidation
required. Newtools/test-bo-pressure.py runsafterMesaextractinbuildscript.
ReversekernelpatchdryrunPASS. No devicewrites/rebootthisturn. NextONEfullCI
thenstop. PhoneTWRPv59kernel+v60launchpolicy/fullbootce66835f retained.
INSTALLNEXT: compareartifactbaselinev59manifest MERGEDwithv60updatedjobmanifest,
so keepcurrentEnableTransactionsfalse/EnablePressuredExitfalse/Interactivespawn.
Offlineoverlaycachedjobassert mustexpectgpu/com.lemon.gpu-check.plist(newv60),
NOT originalv46job! No needrewritecachedlaunchd again; preserveallotherjobs.
Verifynewkernel+Mesa/smoke artifacts, installmatchingchanges, thenactual512+552
strictgates/currentUUID/completedUIframes/no256countOOM/unlockbehavior.

V59 RENDERER NEVER ACTIVATED / V60 LAUNCH CONFIG INSTALLED (2026-12-06):
user nofreezes but no perceivedspeedup/redclock/blackwallpaper, returnedTWRP.
Readonlyring185460bytes flush37 research/lemon-v59-log.* +v59-phone-logs.
Kernel nativebootstrap/selftest80 passes, servicepublished. But controller80
is JETSAM_REASON_MEMORY_IDLE_EXIT(reason1:9,signal9) beforemain. Samplers show
libSystem_initializer/libdispatch timeinit then dyldinitializers; no main/log
open/nocontrollerSPAWN/nosmokePASS552/newpixels/newbackboardd inthisboot.
Currentcache slide46dc4000 vs priorv58slide3a36c000. Downloadedcontrollerlog
19198bytes BINARYIDENTICALv58 log; readinessUUID7DAFAA37... alsoSTALEv58.
Correctinterpretation: v59 stayedSOFTWARE; lackoffreezes doesNOTprove reclaim
fix. No actualv59native552stress proof yet. v58 actual15–16FPS remains only
realGPUUImeasurement. Redclock/wallpaper not validGPUenable indicators.
Existingimage-styling shim ignores presets/tint; PosterBoard previouslycrashed;
colour/wallpaper specificcauses not established bycurrentlogs, avoidclaims.

V60 is CONFIGONLY, noCI/newkernel. Jobcom.lemon.gpu-check nowexplicit
EnableTransactions=false, EnablePressuredExit=false, POSIXSpawnType=Interactive
(the actualcachedbackboardd jobusesInteractive). ExistingRunAtLoadtrue,
KeepAlivefalse, root,args unchanged. Intended to preventearlyidleexit BEFORE
main canacquire existingdirtyguard. Explicitfalse +spawnrole is targetjob-only;
defaults alone were not protective. Actualnewspawnflags/resultstillpending.
OfficialApplelaunchd.plist man explainsEnableTransactions permittingSIGKILL;
modernmanEnablePressuredExit impliestransactions; reviewedasbackground,
not proof thatiOS honorsnewsettings. No globalmemorystatus changes/noforcedready.
AppliedstandaloneplistANDonlythatjob inactualcached531joblaunchdplist;
roundtripdeepcomparison provedallothercachedkeys/jobs unchanged.
Freshreadonlyjournal17transactions/1832home sectors allapplied; localCOW
checkpoint/fsckprepost/hash/modes verified. Bundle9ranges827392bytes afterSHA
c6fb4646cc625b90e15587bc20698121ce975c988504e1e8194c48a8458f6266. Guardedwrite/readback9/9 thenwholebundleverified, journalempty6dea00.
No bootwrites; fullbootce66835f2695626fbd91f691f257ce8bd7737cb4fc6fdf7c931e73379173f372,
recovery/dtbo hashes unchanged. v59allbinariesretained. adbrebootreturned0.
Files research/v60-changed, v60-install.log, gpu-v60-phone-update retained.
NEXT afteruserobserves returnTWRP, clonev59readers tov60/readNEWkernel/controller.
Require freshcontrollerbootUUID (notv58), dirtyflags/actual552stress/pixels,
backboarddGPUframes beforeanyFPSclaim. Ifearlyidleexitrecurs, inspectactual
launchdspawnpolicy ratherthan repeatGPUkernelchanges. NoActionslaunched.

V59 KERNEL + MESA/SMOKE INSTALLED / REBOOT COMMANDED (2026-12-06): user ready.
CI47635803888 SUCCESS exact8ceb43f00f87e13bfccbda5a013d584955e35cd9, bothjobs.
KernelSDK/lifetime&TLBtests + MesaSDK/actualpipeOOMconstructor allPASS.
ArtifactZIPdigestsverified: kernel15982007194 67058216bytes SHA
62626862e2d96cc5306e2110b543d66e8832c08108c3db0f8d176ef3101ad550;
GPU15982207805 5343531bytes SHA
5d02e76e18cf2c1cbc87e19342ff57dd106b2c08102213f6ac49e145296b88da.
All manifests/all9MachO arm64iOS16/4KiBcode slots verified; runnerlibSystem-only.
ONLY5changedfiles installed:
blueeagl-gl.dylib b5eb5952897d05f997e00ba25ed20ed42bf8e1cb1c272cb30fb2a97acbdcdef1,
blueeagl.dylib 64be29832bcae23a7adecc1205697e77914c880cda4d95940b4fd4e80a7f7fcb,
bluegl.dylib c1e558597bd714f22d954150e745f319e3229b88a432ee8b748d84ccc8c7a593,
eagl-test 33cff377424400d15094b8c391ce47456afc71d7958be5aeb4816a90a086e523,
lemon-gpu-smoke b1f81361ad1b39b1d0dd5f6edf8bb33f534e4342073b8860767cdfef8dafc31c.
v56controller/styling/gles-triangle/cachedlaunchd unchanged. ActualsmokePASS552
marker+kernelquarantine/keys/wrapmarkers verified inbinary beforeinstall.
Freshreadonlyjournal17transactions/2344latesthome sectors allapplied; localCOW
checkpoint/fsckprepost/filehashes/modes/cachedlaunchd unchangedchecked.
Bundle143ranges19005440bytes afterSHA61ded4868b1d48867697693d8ac4a6e8898bc60c4384f184e656300b876d6a2e.
Guardedwrite/readback143/143 pluswholebundleverified; journalempty281400.
Matchingkernel3cabe89f895df981442398d3d22bdd92969ec5d591fe2eccd32dad3112178dae.
Bootimage17108992bytes, prefix
e80257fa4c026eba0bb670d99331fd9afa67a0683001e14f8a9c5cd78a648683.
IDENTICALv58ADT/all552bytebootargs retained. Oldfullboot0518c2d9 backedup
research/v59-previous-full-boot.img. Written4177blocks/readbackprefixverified.
NEW FULL BOOT SHA ce66835f2695626fbd91f691f257ce8bd7737cb4fc6fdf7c931e73379173f372.
Recovery/dtbo hashesunchanged. adb reboot returned0. No newActionsrunthisturn.
NEXT aftertests/manualUI: TWRP + NEWUUID kernel/controller logs. Require actual
PASS552lifetimes/fourclientrestarts, smokeexit0/allMesa/publicCA/ca-wrapzero wrong
pixels/ready/backboarddcompletedframes, noBOquarantine orlimit/OOM/nullmapcrash.
RealpoolreclaimandlongGUIstabilitynotyetverified onphone. Buttonsretained.
Futureuserdata installersguard NEWce66835f fullboot, not previous0518c2d9.

V59 FULL CI STARTED: run47635803888 queued exact
8ceb43f00f87e13bfccbda5a013d584955e35cd9 fork/lemon-bringup.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47635803888
Stopped after ONE launch as requested in standing workflow. No device writes.
Host core/request lifetime+quarantine/Mesa pipeOOM/execgate/sampler tests PASS.
NativeSDK and actualphone552stress remainpending. PhoneTWRPv58fullboot0518c2d9.
Nextuserready verifykernel+Mesa/userspace together; includeNEWlemon-gpu-smoke,
Mesa andmatchingkernel, retainv56runner/v58wrap/v57buttons; comparemanifestall.
Do not promise smooth/stableUI untilactualnewstrictgates+backboarddtestresult.

V59 GPU RECLAIM FIX PREPARED (2026-12-06): user explicitly requested fix.
New lemonpatch0052 stagedCI0133: first-fit holes in existing128MiB PTEwindow,
lemon_gpu_user_unmap validatesrange/livePTEs, requireshealthy+idle, clearsPTEs,
cleansphysicaltables64bit, dsb, lc_tlb invalidation+sync andidle recheck BEFORE
backingmemoryrelease. Anybusy/context/TLBfailure permanentlystopsbackend and
keepsbackingmemoryquarantined. Submit rejects IBpagesinsideunmappedholes.
LemonGPU reusableglobalresident slots andperclienthandleholes; closedBOretire
unmapsfirst, completes/releasesdescriptorandIOSurface onlyonsuccess, decrements
liveglobalcount/bytes. Failedmap beforeanyPTE freesunexposedallocation; failed
postPTEsync keepsit. clientClose + free drainbuffers underexistingglobaluserLock;
closingflag prevents newrequests betweenclose andterminate. No capsraised.
IOUserClient::mapClientMemory64 confirmedmaps by actualMD, mappingretainsit:
oldCPUmapping cannotaliasreplacementphysicalbacking. Standardbluedrm unmaps
beforeGEMclose; its unmap API querieslivehandle, as existingABIrequires.
NativeGPUcompletion is existing synchronoussubmit flush/event/fourfencewords;
unknownfutureasyncsubmissions would require lifecycle redesign, not covered.

Actualcore hostC11ASanUBSan:2048map/unmapreusecycles, crossL3/unmappedIBholes,
bounds/doubleunmap, busyPTEpreservation, failedTLBquarantineallPASS. ActualIOKit
requestcode C++17ASanUBSan:>1000allocations/>256MiBcumulative, handle/IOVAreuse,
differentCPUbacking, clientclose/free/restart, unmapfailurekeepallmemoryPASS.
Models do not prove actualhardwareTLB behavior. Old80writes andallguards kept.
AddedphoneGPU-smoke552allocationlifetimes (>160MiB) across4close/reopens, with
unclosedbuffer eachround toexerciseclientcleanup. MustPASSbeforeactualready.
Mesa patch0008 checksNULLpipe-control BO andmapfailure, destroyspipe(cleanBOif
allocated) andreturnsNULL; actualconstructor hostfaultinjectionPASS. Not all
otherMesaOOMpathsclaimedsafe; sustainedUIandactualpoolcountersstillneeded.
Newtest-pipe-oom.py runsagainstactualpatchedMesa afterextract inbuildscript.
RegressionMesaexecgates+samplerPASS, reversekernelpatchdryrunPASS.
No devicewrites/rebootyet; phoneTWRPstillv58/fullboot0518c2d9. Next ONEfullCI
(kernel+Mesa/userspace), stop perstandingpreference. Whenuserready verifyboth
artifacts andinstallmatchingkernel+updatedMesa/smoke; retainv58wrap/v57buttons.
ThenactualnewbootUUID/smoke552/pixels/backboarddframes/OOMcounters/userUIcheck.

V58 REAL UI FRAMES + OOM/NULL-BO CRASH DIAGNOSED (2026-12-06): user saw Siri,
no touch response and central spinner after screen wake; accidentally booted iOS
again before returningTWRP, so retained ring may be later run, not firstincident.
Phone alreadyTWRP; no more manualrecovery needed. Readonlysaved236466bytes flush29
research/lemon-v58-log.* +v58-phone-logs. Current readinessUUID
7DAFAA37-2776-4431-85CB-4F1E7EC1E26D. Allnewwrap(id/layout/livealias/bulk) and
public/CA/ca-wraprealGPU pixeltests PASSexit0; samebootready and runnerexit0.
First ACTUALbackboardd315 completedGPUframes, not merely context: renderer
render_update returns109808200, first3frames386799/300211/43016us, 4draws and
sharedIOSurfacetarget. Later180+frames, runs16.3/15.2/15.6FPS. Actual framebuffer
75/72frames per5seconds consistent. Oldselector6/nullstate crash absent.
Thus GPU UI rendering NOWPROVEN for this run, smooth/stableUI NOT achieved.

Newfailure: GL_OUT_OF_MEMORY0x505 starts(frame~40), thenTexImage/Draw505/506,
backboardd315 crashes address1c at bluegl+4eac80. Repeat354 fails samePCduring
initialcontextcreate;365startsagain. No kernelpanic. Exact local stripped
MachO disassembly + embedded string __fd_bo_map and pinnedMesa26.3.1 source
freedreno_bo.c identify actualfd_bo_map entry: ldrb w8,[x0,#28]; x0NULL.
Caller4eca8c callsmap afterfd_bo_new(4096,flags81) withoutcheckingNULL. The
crashreport exportnamebluegl_iosurface_importable+4e6950 is WRONG nearestexport;
do not callit an IOSurfaceimportcrash. Private abi dumpsv58-mesa-*.bin,
v58-mesa/src/freedreno/drm/*.c (pinnedtarball) retained.

ActualkernelLemonGPU.cpp global resident[256]/residentBytes128MiB. GEM_CLOSE
onlyclearsclient bos[], never returns resident slot/bytes/IOVA; clientClosealso
neverreclaims globalstate. This makes repeatedframes/processrestarts finite.
Existinghostrequesttest adapted PRIVATEresearch/reproduce_v58_bo_exhaustion.py
running actualsourcewithIOKit/GPUdoubles:250small4Kallocate/closecycles exhaust
remaining global256slots withonly1048576bytes; freshclientallocation fails too.
Savedresearch/v58-bo-exhaustion.txt. Proves realcode lifecyclebug; actualphone
limit hit(slotcount versus128MiB versusotherallocfailure) NOTinstrumented.
ObservedphoneOOM+NULLBO is consistent; do notclaim exactphonecounter256.
bluedrm USERPTR fallback unsupported bylemonkernel, so cannotrescueexhaustion.
NOFIX/APPLIED/noCI/no phonewrites/rebootthisturn. This turn was diagnosis.
NEXT implement safeBO reclamation/reuse with synchronousGPUcompletion + correct
SMMUunmap/TLBsync, ownership/CPUmaplifetimes, quarantining allmemoryon GPUfault;
recycle closedhandles/IOVA/slots acrossclients, failgracefully onactualOOM.
Do notjustincreasecapsorfreepageswhileGPUcouldstillaccessoldPTEs. Add sustained
allocation/close/restart regression beyond256objects/128MiB cumulatively and
fault/quarantine tests beforephonebuild. Mesa NULLfailure pathalso needsproper
handling, not map(NULL) hack tohideerror. Currentv58 fullboot0518c2d9 retained.
Powerdown/up pairs inring exceptfinalheldrecoveryattempt; eventtimestampsmissing,
Siri activationcause notproven (do notclaim buttonreleasebug fixed/confirmed).

V58 MATCHING KERNEL + EAGL INSTALLED / REBOOT COMMANDED (2026-12-06): user ready.
CI47631810887 SUCCESS exact5a0c515e03ccce31dd98d72ec804244508c518ff.
Native kernel/SDKbuild + IOSurfacewrap/keys/existingregressions allPASS.
Both downloaded artifact ZIPdigests verified against GitHub: kernel15980517757
67055903bytes SHA3d4e2e8f2ed22ce95d4f36eb9261e3a8acef828e56e10abc3bf9af417e556f49;
userspace15980570589 5343047bytes SHA0cb252435a455f56b83f31b1f57e47f733d2af1dbc000de78a8e148877d342eb.
All manifest filehashes and9MachO arm64/iOS16/4KiBcode slots verified; runner
libSystem-only and unchangedv56runner/v54Mesa confirmed. ONLY3changedfiles:
blueeagl-gl.dylib2550c108073cce4caba54ffe9b05fd2f079a770740688e8bd2342b3a3e43a558,
blueeagl.dylib361842edfab6bb2a227c50a177f7642098ecc5bf5e846d19d031c5b18233c39d,
eagl-testd885c2547b90e0353f05ced4a3ac4a3e7cdf8fcc8fab3858f1346e53ba72265b.
Fresh journal17transactions/1408home sectors allapplied; localCOW checkpoint,
HFSfsckpre/postOK, filehashes/rootwheel/modes/cachedlaunchd unchangedverified.
Guarded bundle36ranges741376bytes afterSHA7998b02175705376fc13816c1db007a391a0b0a0e3c892997bbdfc82a706a04f,
written/readback36/36 thenwholebundlechecked. Journalempty start=end7ddc00.
Then matchingkernel188a831cb115bc89a655748def8ebc6ba20338e9df3b226dc5d9f50f1b29ce30
packaged withIDENTICALv57ADT/all552bytebootargs. Wrap/key markers verified.
Image shim/out/lemon-gpu-stage1-v58/boot-lemon-gpu-stage1-v58.img17104896bytes
prefix664c13f34186fe06381c6e453819bbc1039c5ae5b261a033589f2c389d34cffb.
Guarded oldfullboot27e73e93 backupresearch/v58-previous-full-boot.img.
Bootwritten4176blocks/readbackverified. NEW FULL BOOT SHA
0518c2d9c0591bb3486e2d75a5527e5b63c94b03d3f1ee62a05378849df1dece.
Recovery/dtbo unchanged. adb reboot returned0. No new Actionsrun.
NEXT aftertests/UIobservation returnTWRP andreadNEWUUID; verify newwrapframework/
selector6+IOSurfaceAddress livealias/bulkattachments + ca-wrapactualGPU pixels,
allstrictgateexit0/samebootready; newbackboarddPIDmustlogLEMONCAFRAME notjust
contextON and nooldselector6crash. CheckUIperformance then; no guarantee yet.
Power/volume supportretained. Futureuserdata installers guard NEW0518c2d9.

V58 FULL CI STARTED: run47631810887 queued exact
5a0c515e03ccce31dd98d72ec804244508c518ff fork/lemon-bringup.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47631810887
Stopped after ONE launch as requested in standing workflow. No device writes.
Host wrap/keys/EAGLcurrent tests PASS; actual SDK/newnativeprobes awaitingCI.
Phone TWRP v57kernel/fullboot27e73e93, v56runner/v55EAGL/v54Mesa preserved.
NEXT when ready: verifybothkernel+GPUartifacts, installchanged EAGL/eagl-test
and matchingv58kernel together; never replace newer ready logic with oldrunner.
Do not claim UI acceleration until backboardd PID emits completed CA frames
and user confirms actual UI behavior. Buttons now confirmedworking.

V57 EXACT UI FAILURE FOUND / V58 WRAPPED IOSURFACE FIX PREPARED (2026-12-06):
user confirmed Power wakes and both volume keys work, then requested careful
investigation of absent acceleration while away. Phone TWRP connected. Readonly
kernel188045bytes flush20 research/lemon-v57-log.* and v57-phone-logs. NEWUUID
6A8C3439-8DED-4AF5-95BA-13156F1C4EE7 matches real readiness marker. GPU tests all
PASS actualexit0. Renderer-enabled backboardd280 creates FD610CA context,
real renderer1033040d0, display surface16, compiles initialvertex/fragmentshaders.
Then SWEET SURF selector6 -> SIGSEGV address30 in memmove, LR actual
IOSurfaceClientGetBulkAttachments+44, QuartzCore callers. Service restarts298.
No successful render_update/completed GPU CA frame shown. This is a crash
before frame completion, not evidence that GPU acceleration was already working.
Key logs actual Consumer0x30/e9/ea events, HID1client corroborate user report.

Exact actual20H392 exports/assembly read locally (private dumps never commit):
IOSurfaceClientWrapClientImage1a3986580, IOSurfaceWrapClientImage1a398a7b4;
selector6 input32B = address64,width32,height32,format32,bpe32,bpr32,size32,
outputa68lockresult. ClientFromLockResult accepts zeroed answer, caches zero
state pointer; BulkAttachments1a3983fb8 readsclient+70 (result+8), adds30,
memmoves<=70bytes. Our SweetSurface default acknowledged selector6 and zeroed
alloutput. This directly explains address30 crash. NOT just missing attachments.
Research/pixel3-donor patch0154 implements same wrap path; adapted with credit,
actualABI reverified, no guessed parent/address layout. Donor0182 double-release
fix also reviewed; not applied speculatively to this null-state creation failure.

New lemonpatch0051 (CI0132) adds real caller-backed descriptor/prepare/readonly
fallback, valid state mapping via existingreturnSurface; wiredquota accounting
and unwind on errors, complete on free, cachedaliases respectingreadonly.
Preserves exact row/lastrow byte size; checks dimensions/BPE/span/overflow/output.
Dictionary IOSurfaceAddress also maps caller pixels (previously zeroallocated).
Selector7 unknownWrapClientMemory explicitlyUnsupported instead of fake success.
Host actualvalidator/pinhelper C++14WallWextraWerrorASanUBSan PASS: unaligned,
shortlastrow, badsizes/overflow, RW/RO/failure/quota rollback. API doubles, not
actualdevice proof. ReversepatchdryrunPASS. Native SDK compile pending.
Native eagl-test adds real frameworkwrap/id/layout/livealias/bulkattachments
checks for selector6+dictionary and third ca-wrap GPUscene, oldpixelgateskept.
EAGL logs only first3 completed frames withPID/draws/shared/copied/timing to
separate test frames from actualbackboardd. No forcedmarkers, no testsweakened.
No phonewrites/rebootthisturn. Next ONEfullCI (kernel+GPUuserspace) thenstop;
afteruserready verify both artifacts, update eagl-test+changedEAGLlibrary and
v58kernel together; preserve v57buttons/allbootflags and fullbootguard27e73e93.
Need realnativePASS + no selector6crash + backboardd frame completion before
claiming any UIaccel/performance. More unsupported runtime paths remain possible.

V57 BUTTON BOOT INSTALLED / REBOOT COMMANDED (2026-12-06): user ready.
CI47629559536 SUCCESS exactc0812f6e7807484dccd165d7cce1034ec27afccd.
Native kernel build + new PM6125 button test + full existing regression suite
all PASS. Kernel artifact15978713783 ZIP67047074 SHA
00ebbfc0db6e5db869ad6ed08a7533609b8a9715ca60c608e79628a7f6312aee
verified against GitHub artifact digest. Kernel SHA
71485d9a6198908c01e9d2feba45f4afe13efb6716c007525718e0b1a8fc337c,
manifest and new LEMON KEYS markers verified. Packaged with existing v50 loader,
identical ADT and all552bytes bootargs (including graphics gates/touch/5cores/30Hz).
Image shim/out/lemon-gpu-stage1-v57/boot-lemon-gpu-stage1-v57.img17088512bytes,
prefixSHA7383abc21d1b4c5d2ce6be654acc526bf45de45256f33f72911437554a1bca40.
Beforewrite exact full v50boot94ce522b backed up research/v57-previous-full-boot.img.
Boot partition identity/size and recovery/dtbo hashes checked before/after.
Written4172blocks/readbackprefix verified. NEW FULL BOOT SHA
27e73e9338d90bc6003db831d94da2d0354a90ab1515efc71764ee9e51b5f885.
Recovery/dtbo unchanged; no userdata writes; v56controller/v55EAGL/v54Mesa retained.
adb reboot returned0. No new Actions run. Physical key/wake behavior not yet tested.
NEXT user: after clocks appear, short Power off/on (no long hold), then volume;
if display already dark short Power to wake. Report wake result, then TWRP for
new log: SWEET KEYS arbiter/APID/readstatus + LEMON KEYS edges/HIDclientcounts,
new UUID/GPU activation/frame results. Host PASS is not hardware wake proof.
Future userdata installers must guard NEW full boot27e73e93, not previous94ce522b.

V57 BUTTON KERNEL CI STARTED: run47629559536 in_progress exact
c0812f6e7807484dccd165d7cce1034ec27afccd branchlemon-bringup.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47629559536
Stopped after ONE launch per standing preference. Phone still TWRP, no writes.
Next check native build + new keys test, package v57 boot, preserve userspace,
install/reboot only after successful artifact verification/user ready.

V56 RENDERER ACTIVATED / V57 PM6125 BUTTONS PREPARED (2026-12-06): user
reported no perceived speedup, red clocks/black wallpaper and idle screen off;
requested working buttons. Phone returned TWRP/replugged. Readonly log168651bytes
flush16 research/lemon-v56-log.* +v56-phone-logs. NEWUUID
3D8CD744-C06E-4D35-A671-BFEF40FEC221 matches real readiness marker.
All actual GPU/pixel/EAGL/UI gates PASS0 again; controller signalled verified
backboardd56, replacement271 started. FIRST PROOF BLUEEAGL ON IN BACKBOARDD,
window-server hooks installed, new CA GLES3.2Mesa26.3.1/FD610context created.
No panic. This proves activation/context, NOT completed CA frames or UI speedup.
Only pre-restart framebuffer counters visible; do not claim acceleration.

Buttons were explicitly disabled by lemon minimal-board patch. Reuse existing
sweet_keys.c + sweet_hid_key power/volume HID service instead of new stack.
Actual running DT pulled research/v57-running.dtb/.dts, input/iomem snapshot
v57-button-device.txt: core01c40000, observer03e00000, config01c0a000, EE0.
TWRP dmesg confirms arbiter v5/0x50010000, PM6125 SID0. PON0810 bits0/1 =
Power/VolumeDown; DT linuxcodes116/114. VolumeUp DT gpio phandlePM6125,pin5,
active-low/code115 -> SID0 GPIO5c410, PPID0c4. Linux pinned pm8941-pwrkey.c,
pinctrl-spmi-gpio.c and spmi-pmic-arb.c confirm bits/registers/v5observer layout.
New patch0050 (CI0131) sets only lemon board addresses, enables existingworker,
read-only EXT_READL commands; no PMIC config/reset/IRQ writes. 20ms sampling,
2valid sample debounce, independent key states; failures do not invent releases;
observer timeout permanently quarantines lane to prevent stale completions.
GPIO input/enabled checks retained; badGPIO never disables working PON.
Existing sweetkeys=0 off switch retained. Physical deep-suspend wake not claimed:
current port only needs to wake idle userspace-blackened display.
Host actual-source C11WallWextraWerrorASanUBSan PASS: mapping/read commands,
all3press/release/bounce/hold/read failures/addresswhitelist/timeout quarantine.
Both lemon and original sweet full-source syntax checked; reverse patch dryrunOK.
Native kernel compile and actual key events/screen wake pending.
Launch ONE full kernelCI then stop. Phone remains TWRPv50kernel/v56runner;
no phone writes/reboot this turn. Next verifybuild, package v57boot preserving
currentflags and userspace, then test Power shortpress afterdisplayoff + logs.

V56 CONTROLLER INSTALLED / REBOOT COMMANDED (2026-12-06): user said ready.
Short CI47628440115 SUCCESS exact2db09ab76505f5440995006104c42f27a8521022.
Native supervision tests + actual iOS SDK build PASS. All3artifact hashes and
MachO arm64/iOS16/4KiBcode slots verified; controller libSystem-only guard PASS.
Installed ONLY /usr/local/bin/lemon-gpu-check SHA
 e159bb0dd6d6aaf4b9fcbfab3024ab8ee108580cfba7fc51171da1d6ab439b1f.
Fresh readonly journal audit17transactions/1344latesthome sectors all matched;
fresh local qcow2 checkpoint, HFS fsck pre/post OK, cached launchd unchanged.
Bundle research/gpu-v56-phone-update:7ranges/32768bytes, afterSHA 8d449591d76720e8ede55ef7dd603759ffc182dfe85281d9920ee4f25140f135.
Guarded installer checked every preimage, wrote/readback all7 then whole bundle;
boot94ce522bb26618ea478a78d7e0f03cb81dcdb75fd9836086a945b85717d27288,
recovery/dtbo unchanged. Journal start=end0x85400. adb reboot returned0.
v55EAGL/v54Mesa/v50kernel retained. No new Actions run this turn.
NEXT after observation/TWRP read NEW bootUUID, controller alltests PASS,
restart requested exact backboardd PID, NEW daemon/BLUEEAGL ON in backboardd,
real CA frames and UI performance. UI acceleration NOT YET verified.
Previous v55 real GPU/API tests already all PASS. Logs research/v56-install.log.

V55 ALL GPU GATES PASS / V56 SERVICE RESTART FIX PREPARED (2026-12-06): user
returnedTWRP. Readonlykernelring research/lemon-v55-log.bin/.txt184908bytes
flush43 +v55-phone-logs. NEWUUID3225353E-A0F0-47D8-B735-D51014053633.
Smoke170PASSexit0, triangle247PASSexit0(32640red/0wrong), EAGL267PASSexit0:
publicsetCurrentContextNOWPASS, getter/nilPASS, public+CAIOSurface/readpixels
all0wrong, GLerror0. CI268PASS0. ControllerwroteREALsamebootready37bytesmatching
UUID, loggedPASSMesa+IOSurface. AllrealGPUtestsfinallyPASS, no weakenedgate.
ActivationDIDNOTreachbackboardd: /bin/launchctl spawnfailedENOENT2, activate-end
err2; no backboarddrestart/ONinbackboardd (onlyONineagl-test). Initialdaemon
56stillsoftware. DoNOTclaimUIaccel. Exactmissingfilevsloadernotdisk-inspected,
buthelperunusable. Cachedactualjob com.apple.backboardd KeepAliveTRUE,
ProgramArguments/usr/libexec/backboardd; mobile/Interactive.
Newrunnerrestart_backboardd useslibprocenumeration exactname+fullpathwhitelist,
requiresuniquePID>1/notself andcompletePIDlist, sendsONLYSIGTERM (sameintended
launchctloperation). Existinglaunchdjobrespawnsnewdaemonwithactualreadygate.
No externalCLI/no arbitrarynamekill/globalpolicychange. HelpersABI verified
exactXNUlibprocprototypes AND actual20H392cacheexports:
proc_listpids1c2618120, proc_name1c2614f90, proc_pidpath1c26139a0.
HostactualcodeC11WallWextraWerrorASanUBSan: uniquecorrectsignal, missing/duplicate/
wrongpath/enumerationerror/truncation/misaligneddata/signalfailure allPASS;
existingrealchild/status/timeout/idle/flushregressionsPASS. NativeSDKcompilepending.
No phonewrites/rebootthisturn; currentTWRPv55EAGL/v54Mesa/v50kernel. PushONE
SHORTCIbranchlemon-gpu-runner thenstopperpreference. Afterartifactverifyinstall
ONLYrunner(freshjournal/COW, protectedfullboot94ce522bguard), retryalltestsand
lookforNEWbackboarddPID/constructorON/realCAframes, thenuserUIperformance.

V55 EAGL INSTALLED / REBOOT COMMANDED (2026-12-06): user said "готово".
Run47626576766 SUCCESS exact9a63c9bef1e8566837a63a780bdc855adaa99e85.
Nativepthreadownership/rollback/keyfailuretests+actualiOSSDKcompilePASS.
Downloadedresearch/v55-userspace all10manifesthashes verified; all9MachOplain
arm64iOS16/all4KiBcodeslots/platform/boundsPASS, minimalcontrollerdependency
regressionPASS. Newblueeagl-gl containsnativeMesa/TLSsettermarker. Comparedv54,
installedONLY3changedfiles:
blueeagl-gl.dylib 51690019e2ceb47f705b6962453c8a2c26df0ff79d834076b21847d3c8c51ee2,
blueeagl.dylib fe6e9027b568d9eca97a5e2b8d0193933f3ddc8e03f00f2e4eb5c010efbc25f0,
eagl-test a38a3d0c786c301dc034efd9baff9961d768c46dd424edea02a284e07907035a.
Mesaactualrenderprovenv54unchanged; supervisor8360157a...unchanged.
Freshjournal17transactions/1408latesthome sectorsALLalreadyondisk. Freshlocal
qcow2checkpoint, fsckpre/postOK, all3rootwheel0755/filehashes/cachedlaunchd
unchangedverified. Bundle research/gpu-v55-phone-update
34ranges/729088bytes afterSHA 1a19c3bd2c9b9850d8ab6d569bbc3e6bba69419e31040abff7a292f609669399.
Guardedinstaller verifiedallpreimages/protectedhashes, wrote/readbackall34,
thenrecheckedwholebundle; phonejournalstart=end0x420e00. Fullboot94ce522bb26618ea478a78d7e0f03cb81dcdb75fd9836086a945b85717d27288,
recovery/dtbo unchanged. adb reboot returned0; research/v55-install.log retained.
No newCI/kernelthisturn. Give~6min thenTWRP andreadNEWUUID+strictpublicsetter/
currentContext/nil/public+CApixels/actualEAGLexit0/samebootready/backboarddrestart.
Alltestgatesretained; noforceAPIbool/no markerfake. GPUoffscreenalreadyproven,
butnativeEAGLsetterfix andCAUIacceleration/performance stillawaitphoneproof.

V55 USERSPACE-ONLY CI STARTED: run47626576766 in_progress exact
9a63c9bef1e8566837a63a780bdc855adaa99e85 fork/lemon-gpu-mesa.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47626576766
Stoppedafterlaunchperpreference. PhoneTWRPv54libs/minimalrunner/v50kernel.
Nextverifynewreal-pthreadhosttest/nativeiOScompile/artifactsignatures/minimal
controllerdeps, comparev54manifestandinstallONLYchangedfiles viafreshjournal/
COW/fullboot94ce522bguard. Kernelunchanged. Thenstrictpublicsetter+nil+pixels/
EAGL+samebootready+backboarddrestart; CAUIacceleration/performanceunproven.
No phonewrites/rebootthisturn; no fakeBOOL/testskip/markerforce.

V54 REAL GPU RENDERING VERIFIED / V55 EAGL SETTER PREPARED (2026-12-06): user
returnedTWRP. Readonlykernelring research/lemon-v54-log.bin/.txt181786bytes
flush37 +v54-phone-logs. NEWUUID98229538-0866-4CBA-BF0B-65A8BFA66D26.
Guardrc0held1flags7; smokePASSexit0; trianglePASSexit0:32640red/65536,total0wrong,
fnv14ac59c5. MesaFD610/OpenGLES3.2 actualGPUshaderpixels NOWPROVEN. readonlyBO
normalizationworked. EAGLbothpublic/CArealIOSurface+readpixels0wrongof65536,
fnv4f511dc5 each, glerror0. ONLYfailurepublicsetCurrentContextBOOL; currentContext
readbackcorrect, drawsuccessful. EAGLexit1,parentexit1,no samebootready/GUIaccel.
Actual20H392privateassemblyresearch/inspect_v55_setcurrent.py andhelper.py:
+[EAGLContextsetCurrentContext:]1d3f517ec callshelper1d3f52764, writesTLS30then
secondkeyloadedfromglobal, returnsfalseonTLSerror. NativegetterreadsTLS30;
firststoreworked, auxiliaryAppleTLSpathfailed. Exactkeyvalue/errnonotcaptured;
notclaimedkernelAPIglobalfailure. Hoststandin nevermodeledsecondarykey.
NewiOS-onlyclasssetter forOWNshimcontexts bindsREALMesa, setsstandardTLS30,
andmaintainsownpthreadkeywithstrongownership/destructor. Correctnilunbind,
retainsnew/releasesold onlyaftercommit; bind/TLS/keyerrorsreturnNO+rollback.
Foreigndrivercontextsdelegatedonlywhennotmixingwithownedstate; mixedrequest
returnsNO. ActualMethodreturn/argABIcheckedbeforehook; Darwin getterunchanged.
Contextstatealready__thread. HostBLUE_HOST keepsitsstandin; newtestextracts
ACTUALiOSsetter andusesrealpthreadthreads/keys+ObjC/GLdoubles. C11WallWextraWerror
ASanUBSan: switch/idempotent/nil/2threadindependence/exitcleanup/foreignpolicy/
bindfailure/TLSfailure/keyfailure rollbackPASS; allocationfailuretestPASS.
No testweakened, no forcedready/pixelskip. gpu/build-lemon.sh runsnewtest inCI.
No phonewrites/rebootthisturn. PushONEuserspaceCI thenstopperpreference. Native
SDKcompile/phoneAPIresult/CAUIaccelerationpending; kernelv50unchanged.

V54 GRAPHICS INSTALLED / REBOOT COMMANDED (2026-12-06): user said "готово".
Run47578112520 SUCCESS exact32c2a788d0ccc8cd8d2af180b1f024b847cd37b1.
Downloadedresearch/v54-userspace all10manifesthashes verified; all9MachOplain
arm64iOS16/all4KiBcodeslots/platform/boundsPASS. Minimalcontrollerdependency
regressionPASS; itsSHAexact8360157a... matchesinstalledminimalv51, unchanged.
Comparedv52manifest+v53runneroverride, installedONLY4changedfiles:
bluegl.dylib 53f69c156d360a42d7b578533d1523bd8192a26c7e5adf34f1bd894182011ec1,
blueeagl-gl.dylib 013b889a64abe3b4256474b5e74413d1f1f21c3a5a8953d680a83bb69a7d0a48,
blueeagl.dylib 400db054b66271f5707fca8bb048429eff1fb54b730ea2c156fcabaf1e8ec5f0,
eagl-test 7ce897f5b2a9eddb15d5346188788090eeb380f5aac67f9b4eac03b6a1f115aa.
Freshjournal17transactions/1416latesthome sectorsALLalreadyondisk. Freshlocal
qcow2checkpoint, fsckpre/postOK, all4rootwheel0755/filehashes/cachedlaunchd
unchangedverified. Bundle research/gpu-v54-phone-update
133ranges/19005440bytes afterSHA 2adb836d6cc69cb3e3035484eed2e73664a56caf133b365860caae7cdbd7f234.
Guardedinstaller verifiedallpreimages/protectedhashes, wrote/readbackall133,
thenrecheckedwholebundle; phonejournalstart=end0x791800. Fullboot94ce522bb26618ea478a78d7e0f03cb81dcdb75fd9836086a945b85717d27288,
recovery/dtbo unchanged. adb reboot returned0; installlogresearch/v54-install.log.
No newCI/kernelthisturn. Give~6minfromreboot thenTWRP andreadNEWUUID+guard/
smokeactualexit0/Mesa submit/realpixels/EAGL/ready/restart. Patch0007normalizes
readonlyBOsubmitflags; runtimefix/GPUshaders/CAacceleration NOTyetproven.
Allrealpixel/exit0gatesretained. DoNOTclaimaccelerationfrominstallalone.

V54 USERSPACE-ONLY CI STARTED: run47578112520 in_progress exact
32c2a788d0ccc8cd8d2af180b1f024b847cd37b1 fork/lemon-gpu-mesa.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47578112520
Stoppedafterlaunchperpreference. Includesminimalfullbuildsupervisorfix/checker
from9ca3e43. PhoneTWRPv51minimalrunner+v52Mesa+v50kernel; no writes/reboot.
Nextverifyallartifactsignatures+minimalrunnerdependencygate; compareinstalled
v52manifest OVERRIDEmiminalrunner8360157a..., installONLYchangedfiles viafresh
journal/COW/protectedboot94ce522bguard. Thenrealpixels/EAGL; neverforcemarker.

V53 RESULTS / V54 READONLY SUBMIT FLAGS PREPARED (2026-12-06): user returned
TWRP. Readonlykernelring research/lemon-v53-log.bin/.txt182292bytes flush41,
v53-phone-logs. NEWUUID53DEB1B4-BADD-4150-8837-422A1378C2EF. Minimalrunnerguard
rc0 held1 flags7; smoke154PASS80actualexit0, triangle247actualexit1; CI280PASS0,
parent80normalexit1(noidleexit). Pre-mainregressionfixCONFIRMED. NoEAGL/ready.
Mesa0006exercised: bothcommands nowpad0/nr_relocs0/relocs0; stillselector46
EINVAL. Newdumpflags10 queue3 pad0 syncs0/0 stride0, 14BOs/2commands; commandBO
handle5/flags7, offsets32768/131072,size1020/304; all65536wrongpixels/red0.
PinnedMesa actualsourceRING_FLAGS=(FD_BO_GPUREADONLY|CACHED_COHERENT|HINT_COMMAND),
fd_bo_new_ring usesRING_FLAGS; BO initreloc_flags genericread/write; submit_sp
copiesreloc_flags, resultingcommandreadonlyallocationdeclaredWRITE (flags7).
ActualLemonGPU::submit rejectsWRITEagainstBLUE_GPU_BO_GPU_READONLY. This is
anotherconcretesourcecontractconflict; exactrejectionbranchnotprintedbykernel.
NewMesa0007 clearsONLYsubmitWRITEwhenallocationflagsGPUREADONLY, preserving
READ/DUMP/otherflags andkernelpermissionguards. Addsboundedallocationflagdump
onfailure. Actualkernelhostregression: readonlycommandBOwithREAD|WRITE|DUMP
rejected, sameBO READ|DUMP submitsactualcommandtoMODELGPU successfully. Existing
BO/range/queue/copyin/cache testsPASS ASanUBSan. patchdryrunafter0006PASS.
NoMesa/EAGL/CAaccelerationproof. Newbuildincludes9ca3e43 minimalrunnerlinkfix+
checker, sofullpackagecan'tsilentlyrestoreheavycontroller. No phonewrites/
rebootthisturn. PushONEuserspace-onlyCI toexistingwarmlemon-gpu-mesabranch and
stopperstandingpreference; nativecompile/hardwareresultpending.

V53 MINIMAL SUPERVISOR RESTORED / REBOOT COMMANDED (2026-12-06): continued
sameauthorizedfix/accelerationtask afterfindingv52pre-mainidleexit. ReusedEXACT
v51phone-proven8360157aa30b0d7bcade346993854c966160d1c12d316a4355bc9d92b740eaf4
runner, libSystemONLY+all4KiBsignaturesverified. No newCIrequired.
Freshv53journal/COWpre/postfsckOK, cachedlaunchdunchanged, rootwheel0755.
Bundle research/gpu-v53-phone-update 5ranges/20480bytes,
afterSHA ef22d1adaba4f56ee1b27887359415172bff69351632be08c77a4881d7386d02.
Guardedinstaller checkedallpreimages/protectedhashes, wrote/readbackall5 and
recheckedall; journalstart=end0x31c400. Boot94ce522bb26618ea478a78d7e0f03cb81dcdb75fd9836086a945b85717d27288,
recovery/dtbo unchanged. ALLv52Mesa/EAGLlibs retained; onlysupervisorreplaced.
adb reboot returned0. Await~6min thenTWRP, readNEWbootUUID+guardheld+actual
smokeexit0/MesaPIXELS/EAGL/ready/restart. v52controllerlogwasSTALEv51 untilnew
mainstart; MUSTchecknewUUID/kernelcorrelation. Sourcefix/checkercommit9ca3e43
localonly, notpushed toavoidunrequestedCI. Futurefullbuildusesonlysmokeframeworks
andassertsminimalcontrollerdeps. No runtimeGPUaccelerationproofyet.

V52 PRE-MAIN REGRESSION FOUND / V53 REUSE PREPARED (2026-12-06): user returned
TWRP. Readonlykernelring research/lemon-v52-log.bin/.txt188673bytes flush53,
v52-phone-logs. Kernelshowscontroller80idleexitSIGKILL reason1:9 again BEFORE
anyspawn. ControllerfileisSTALEUUIDA08CF344... fromv51, notcurrentbootoutput;
DO NOTinterpret itsoldtrianglefailureasv52runtimeproof. NewSMPsamples0/1
showdyld/ObjC/libSysteminitializersbeforemain, research/v52-symbols.txt.
Rootsourcefullgpu/build-lemon.sh linkedBOTHsmokeANDsupervisor againstIOKit,
IOSurface,CoreFoundation. ConfirmedMachOdependencies: v51shortbinaryONLY
libSystem; v52fullbinaryall3extra frameworks. This delaysbeforehold_active
(firstinmain) andallowsidleexitbeforeownassertion. Ioverlooked thisdifference
wheninstallingfullv52package. Mesa0006hasNOTbeenexercisedonphonethisboot.
Fixsource: onlysmokegetsgraphicsframeworks; controllerlinkminimal. Addedhard
MachOcheckerregression: lemon-gpu-check mustloadONLYlibSystem.B.dylib.
Knownv51minimalbinarypasses; v52fullbinaryfailsEXPECTEDdependencyguard.
BashsyntaxPASSafterLFnormalization. No newbuildneeded: reuseEXACTphone-proven
v51runner8360157aa30b0d7bcade346993854c966160d1c12d316a4355bc9d92b740eaf4,
keepALLv52Mesa/EAGLlibs. Freshv53audit17transactions/1464latesthome sectors
ALLmatchdisk; preparingfreshlocalCOWonlyrunner. Bootguard94ce522b...(v50).
No newCI; pendingguardedinstall/reboot. Futurefullbuildcannotreintroduceextra
startupdependencies silently. NoGPUgateweakening.

V52 GRAPHICS USERSPACE INSTALLED / REBOOT COMMANDED (2026-12-06): user said
"готово". Run47574479008 SUCCESS exact2c2c98c6409637a3903a4aa34be878c8f68edf40;
Mesaonlyworkflow actualrebuild5m38/nativeprocess/idle/CIhostchecks andall9iOS
MachOchecksPASS. Downloadresearch/v52-userspace all10manifesthashes verified;
local9MachOplainarm64iOS16/all4KiBcodeslots/platform/boundsPASS. Comparedactual
installedv46baseline+v51overrides, selected5changedfiles inresearch/v52-changed:
bluegl.dylib df60d3eba56b4dd2a3071ae85a6c80357fd796f59142774306762b18e84f00af,
blueeagl-gl.dylib 7c11b0bd0f79b0ca21d1e07f84598b7fb24cca87f50dcd951c46e837440a7ecb,
blueeagl.dylib 9ea4f6a38052cd14fab24c124b4ed383a3a7490c2541b743d219001ee05af9e0,
eagl-test 87e13571a4467a1f206a8c54210314828cc899d12f5ef63e38ed9e96f6b39660,
lemon-gpu-check 1df03bd3d282017ed3827eb0d3282ea13a47b48d7e415b4cd2a43d7be4863cf1.
Runnerstillv51idleguard; fullbuildlinkframeworksdifferfromshortworkflow.
Freshjournal17transactions/1808latesthome sectorsALLalreadyondisk. Freshlocal
qcow2checkpoint, fsckpre/postOK, all5rootwheel0755/filehashes/cachedlaunchd
unchangedverified. Bundle research/gpu-v52-phone-update
139ranges/19025920bytes afterSHA 46b7218bc074f120e262e294e8cc85a0f06b5fc5be93888bccd4befba3fb9fb1.
Guardedinstaller checkedallpreimages/protectedhashes, wrote/readbackall139,
thenrecheckedwholebundle; phonejournalstart=end0x2f4e00. Fullboot94ce522b...
(v50kernel), recovery/dtbo unchanged. adb reboot returned0. Installlog
research/v52-install.log, rollbackbefore.binretained. No newkernel/CIthisturn.
Give~6minfromreboot thenTWRP andreadNEWcontroller/kernelring. Lookguardheld,
smokeexit0, GEM_SUBMITaccept/pixels, EAGL/ready/restart. Patchzeroesunusedrelocs;
ifstillrejectednewerrorlogsprintflags/queue/pad/synccounts/stride/relocspointer.
Runtimefix/GPUshaders/CAacceleration NOTyetproven; allrealpixelgatesretained.

V52 USERSPACE-ONLY CI STARTED: run47574479008 in_progress exact
2c2c98c6409637a3903a4aa34be878c8f68edf40 fork/lemon-gpu-mesa.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47574479008
Stoppedafterlaunchperpreference. No phonewrites/reboot, TWRPv51runner/v50kernel.
NextcheckallnativeMesa/SDKchecks/artifact; comparewithinstalledfiles, keepidlefix
andkerneltrace. NewbranchmayneedfirstMesa cachefill; noXNUjobisrun.

V51 RESULTS / V52 MESA COMMAND FIX PREPARED (2026-12-06): user returnedTWRP.
Readonlyv51 kernelring175581bytes flush36 +v51-phone-logs. NEWUUID
A08CF344-C03F-4556-B3C4-550DEE7833A3. Guardrc0 held1 flags7; parent80 SURVIVED
alltests andnormalexit1(noidleexit). Smoke242 PASS80+actualexit0. Mesa246
realexec, FD610/OpenGLES3.2Mesa26.3.1; shadercompile/link1636.53ms,
clear/draw/read478.24ms butSUBMITselector46 EINVAL. 14BOs/2commands, bothIBs
inBO11 offsets32768/131072 size1020/304. 65536wrongpixels/red0, actualexit1.
EAGLcorrectlynotrun; CIstyling266PASSactualexit0; rendererremainssoftware/no
ready marker. Thus idle-exitfixCONFIRMED andMesa executionreached, NOTGPUrender.
Pinned MesaarchiveSHAverifiedlocal, extractedsource research/v51-mesa-source.
Sourcelevelincompatibility: msm_ringbuffer_sp allocatesuninitializedcmdsVLA,
setsfieldsincludingnr_relocs0 BUT neverinitializesunionrelocs/iova. Actual
LemonGPU::submit rejectsnonzero relocs_or_iova evenwithnr_relocs0. Phonev51log
omitsfield, so cannotclaimthiswasprovenexactrejectioncause. Patch0006 zeroes
entirecmdtablebeforefillingfields; preserveskernelstrictvalidation/VM_BIND
policy. Addsfailedsubmitflags/queue/pad/synccounts/stride +commandpad/nr_relocs/
relocsptrdiagnostics tofindotherrejectsnextboot. No syntheticpixels/marker.
Extendedactualkernelhosttest withpoisonedunusedrelocsptr=>reject; testsPASS
ASanUBSan. patchdryrunagainstactualpinnedsourcePASS. NativeMesa/iOScompile
pending. Newgpu-mesa.yml reusesexistingGPUuserspacebuildjob ONLY(noXNU),
branchlemon-gpu-mesa. No phonewrites/rebootthisturn. PushONEuserspacebuild,
thenstopperstandingpreference. Nextartifactneedsblueglchanged, checkallfiles
againstinstalledv51; installonlychangedbinaries usingfreshjournal/localCOW and
v50fullboot94ce522bguard. Kernelv50 andidleguardv51 retained. NoGUIaccelproof.

V51 IDLE-EXIT RUNNER INSTALLED / REBOOT COMMANDED (2026-12-06): user said
"готово". Run47572714868 SUCCESS exactdd9639d178f38b157697d7a0c020906bf13364d3.
NativeDarwin mockguard/realprocesscontrol/flushcounts checks andactualiOSSDKlink
PASS. Download research/v51-userspace all3SHAverified/runnerplainarm64iOS16/
all4KiBcodeslotsverified. UIbinariesunchangedv47; installedONLYrunner SHA
8360157aa30b0d7bcade346993854c966160d1c12d316a4355bc9d92b740eaf4.
Freshjournal17transactions/1512latesthome sectorsALLalreadyondisk. Freshlocal
qcow2checkpoint, fsckpre/postOK, cachedlaunchdunchanged. Bundle
research/gpu-v51-phone-update 9ranges/40960bytes,
afterSHA e270e2a842b5fd2944c362546a93a003c17156d3232283c9184b6b03b8989d5b.
Installer checked everypreimage/protectedhash, wrote/readbackall9 andrechecked;
phonejournalstart=end0x636800. Boot94ce522bb26618ea478a78d7e0f03cb81dcdb75fd9836086a945b85717d27288,
recovery/dtbo unchanged. Userspacev51/v50kernel; adb reboot returned0.
No newCI/kernelthisturn. Give~6minfromreboot foractualtestchain, thenTWRP.
NextreadNEWcontroller/kernelring: guardrc/held/flags, parentidleexitabsence,
smokeactualexit0, triangle/EAGLpixels/exit0, samebootready andbackboarddrestart.
Sixminutes isobservationwindow, NOTguaranteedfullchaincompletion; budgets
120+180+180+30+15s plusstartup canexceedthatiftestsapproachdeadlines.
NoMesa/EAGL/CAaccelerationproofyet; automaticactivationONLYonallrealtestgates.

V51 SHORT CI STARTED: run47572714868 in_progress exact
dd9639d178f38b157697d7a0c020906bf13364d3 fork/lemon-gpu-runner.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47572714868
Stoppedafterlaunchperpreference. Phone TWRP, v49runner/v50kernel. Nextverify
nativeDarwinhostchecks+iOSlibprocSDKlink/artifact/4KiBsignatures; freshjournal+
freshCOWONLYrunnerinstall withfullboot94ce522b...guard; bootandreadactualguard
held/flags andLEMON EXIT traces/triangle/EAGL/ready. Activationalreadyautomatic
ONLYonallpixel/exit0gates; doNOTforce/fakemarker. No phonewrites/rebootthisturn.

V51 TARGETED IDLE-EXIT FIX PREPARED (2026-12-06): user requested fixand
connectacceleration. Actual20H392cacheexports verifiedby
research/verify_v51_dirty_abi.py: proc_get_dirty1c261b5fc, proc_set_dirty1c26136f8,
proc_track_dirty1c2618b8c inlibsystem_kernel. ExactXNU8796libproc prototypes
int proc_get_dirty(pid_t,uint32_t*) /int proc_set_dirty(pid_t,bool), returnerrno
DIRECTLY(not-1). proc_dirtycontrol self/cansignal permitsownset; dirty_set
preventsidleexit whenbusy. NoSPIguess/no newkernelneeded.
Runner nowhold_active FIRSTinmain(beforelogI/O), readsownflags; ifidleallowed
andclean, setsownbusy andreadbackverifies4bit. Alreadybusy/untrackedpreserved.
EALREADY acceptedonlyifreadbackconfirmsbusy. FailureabortswithoutGPUenable.
active_held onlyonownsuccessfulset; atexitreleaseonlyownedstate, registered
beforeflushhandler sofinaldiskflush happenswhilebusy. No globaljetsamdisable,
no arbitrarypriority/memlimit/launchdconfigchange. Existingstrictall3GPUtests/
actualexit0/pixels/samebootmarker+backboarddrestart remainsactivationpath.
Onlyrunnerchanged; userspacev47UIhookandv50kernel retained. Tests actualCcode
C11WallWextraWerrorASanUBSan: ownedhold/release, priorbusypreservation,
untracked, directEPERM/EBUSY/EALREADY/readback mismatch, 25successchildren+
signal/nonzero/missing/timeout, exactstageflushcountsPASS. NativeSDKlink/compile
pendingSHORTCI. No phonewrites/reboot. PushONEshortCI thenstopperpreference;
afterverifiedartifactinstallONLYrunner withfreshjournal/COWandv50fullbootguard
94ce522bb26618ea478a78d7e0f03cb81dcdb75fd9836086a945b85717d27288.
Runtimeidleexitfix/Mesa/EAGL/CAacceleration NOTyetproven.

V50 ROOT CAUSE CONFIRMED (2026-12-06): user returnedTWRP. Readonlykernelring
research/lemon-v50-log.bin/.txt 178056bytes flush31 andv50-phone-logs.
NEWUUID37E83919-07DE-4F98-8088-7C01122DD438. Traceallspawnstagespass error0,
caller80->child180; realexecsmoke. Crucially parentexits BEFOREchild:
LEMON EXIT: name=lemon-gpu-check pid=80 status=0x9 jetsam=0x48000000 reason=1:0x9
andlaterchild:
LEMON EXIT: name=lemon-gpu-smoke pid=180 status=0 jetsam=0 reason=0:0
UserlogsmokePASS80 inclsharedIOSurface. Thus firsttestNOWconfirmedactualexit0,
controller isSIGKILLed byJETSAMidle-exit, cannotlaunchtriangle/EAGL. ActualXNU
bsd/sys/reason.h OS_REASON_JETSAM=1, bsd/sys/kern_memorystatus.h
JETSAM_REASON_MEMORY_IDLE_EXIT=9. kill_idle_exit_proc selectsidlecleanprocess
withP_DIRTY_ALLOW_IDLE_EXIT andwithoutP_DIRTY_IS_DIRTY orTERMINATED afterdeadline.
This isdirectevidenceforthisboot, notinferenceofspawn/kqueue/HFSdeadlock or
GPUhang. PriorlogI/Osampleswereincomplete; notestablishedrootcause.
Nexttargetedfix: controller mustholdactive/transaction stateforwholetestsequence,
releaseoncompletion. Verify libproc/vproc ABIinactual20H392 beforechoosing
proc_set_dirty orvproc/os_transaction assertion; doNOTgloballydisablejetsam.
Currentjobplist lacksEnablePressuredExit/EnableTransactions keys; doNOTassume
falsealonefixesitwithoutlaunchdbehaviorcheck. Kerneltracev50alreadyinstalled,
no newkernelfixneededunlessevidence. Preserveactualpixel/exit0/samebootgate.
NoMesa/EAGL/CAaccelerationproof. CurrentphoneTWRP, no writes/reboot/CI/codechanges
thisresultsread. Recovery/dtbo/rootfsunchanged.

V50 DIAGNOSTIC KERNEL INSTALLED / REBOOT COMMANDED (2026-12-06): user said
"готово". Run47570074061 SUCCESS exact0f50fc6a11083175432dbefe2a5be41c29f1821f;
allkernel/nativechecksPASS includingnewlifecycle andsampler. Downloaded ONLY
kernelartifact15954002887 ZIP67054020 SHA11254b14db32232df0c4ae2536546b63bac60a4cc776e43661e44dac5ae14383;
ZIPbounds/manifest verified, kernelSHA4cd6b426f469c1b670879c1c963d7fe336165cd3ca465d699cb1f0d66be4a1e1.
research/build_gpu_v50_boot.py verifiedAndroidv2layout/ADT/stockDTB/firmware/
loader/RAM/payloadbounds. Argsunchangedv46 pluslemongputrace=1 (552bytes),
cpus5/mode8/30Hz/touch/mesa/ci preserved. Newprefix17088512bytes/4172blocks SHA
6b2e26bb76a2cece689b26423107bf53246f4156e348fdd216ef1f0b094ef0f8
shim/out/lemon-gpu-stage1-v50/boot-lemon-gpu-stage1-v50.img.
Bootguard matchedprevious8bcd6c48...; EXACT134217728bytepreviousbootbackup
research/v50-previous-full-boot.img SHA8bcd6c489d5ea062a91f6f26bae679e6ae7795eac24606939fd915614508c3cd.
research/flash_gpu_v50.py wroteONLYboot/readbackprefix/protectedchecksPASS.
NEWFULLbootSHA94ce522bb26618ea478a78d7e0f03cb81dcdb75fd9836086a945b85717d27288.
Recovery/dtbo unchanged, NOuserdatawrites/rootfsoverlay. NormalXNUjournalreplay
retained. Userspacev49 unchanged. adb reboot returned0. Await~3minfromreboot,
thenTWRP andreadNEWpersistentkernelring LEMON SPAWN/LEMON EXIT (actualprefixes
LEMON). Lookforenter/fork/activate/signature/return andstatus/jetsam/reason.
No runtimeproofyet, no newCI thisinstallationturn.

V50 DIAGNOSTIC FULL CI STARTED: run47570074061 in_progress exact
0f50fc6a11083175432dbefe2a5be41c29f1821f fork/lemon-bringup.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47570074061
Stoppedafterlaunchperpreference. Localgate/hostASanUBSan/nonlemonnoop/sampler
checksPASS; actualkernelcompilepending. Phone remainsTWRP, no writes/reboot.
NextverifyCI+kernelartifact; userspacev49alreadyinstalled. Preparekernelboot
withlemongputrace=1 retainingallv46args/cpus5/mode8/touch. Verifyfreshbootimage,
protectedpartitionsandpreviousfullbootguard beforewrite; no rootfsoverlayneeded
unlessuserspaceartifactsactuallychanged. Runtimeproofstillpending.

V50 TARGETED KERNEL LIFECYCLE TRACE PREPARED (2026-12-06): user said "ищи".
SOURCECORRECTION: PROC_NOWAITTRANS doesNOTskiptransitioningprocs; it onlyskips
proc_transwait. proc_find stillhasseparateexecwait. Earliernotesaboutautomatic
NOWAITTRANSskipwereincorrect. proc_iterate excludesSIDL/shadowprocs; callback
absence alone stillnotexactexitcause. Freshreadonlyv49-after-journal-audit:
17transactions/1280latestsectors ALLmatchhome, no unapplieddiskjournalrecords.
Cannot locateexactruntimecausefromv49saveduserPCbeforestagebegin.
Newpatch0049 staged0130 addsbootarg lemongputrace=1 exactnamegate forcontroller,
smoke,triangle,EAGL,CItestonly. Default/off/nonlemonnoop. Kernelspawntrace
enter/forkbegin-end/childready/activatebegin-end/signaturebegin-end/return records
callerPID/childPID/error. exit_with_reason printsname/PID/rawwaitstatus/jetsamflags/
reasonnamespace/code, includingnormalexit. Useskernelprintf/persistentconsole,
no userspaceHFSlog and no scheduler/GPU/policychange. Explicitflagmustbeadded
tonewbootlater. Tracehelpsdistinguishpreentrydelay, execfailure, exitandsignal;
notclaimedrootcauseorfixedGPU. Newtools/test-lemon-gpu-lifecycle.py testsactual
helpergate/names/macrodisabledsideeffects/hookplacement withC11WallWextraWerror
ASanUBSan; nativekernelcompilepending. CurrentphoneTWRPv49runner/v46kernel,
NOphonewrites/reboot. Kernelchange requiresONEfullCI, thenstop perpreference.

V49 PHONE LOGS READ (2026-12-06): user returnedTWRP afterwait. Readonlykernel
research/lemon-v49-log.bin/.txt 170256bytes flush31, userspacev49-phone-logs.
NEW UUID D7D97FD2-CC99-4DA7-8AC8-3C0E51D23A0A. Controllerlogonlystart/UUID/
stagebeginlemon-gpu-smoke. No spawnreturned, smokeexec/PASS, triangle/eagl,
ready marker orfinalstatus observed. Unlikev48, firsttestexecutionNOTconfirmed.
SixSMPsamples0..5: controller80 onlysample0, actualstacktiny_malloc_should_clear
via__setenv_locked; research/v49-symbols.txt. This wasbeforestagebeginbecause
setenvinmain precedesrun. Cannot inferlaterfsync/spawnstallfromthatearlierPC.
AbsencefromlatersamplesNOTproventermination: samplerusesNOWAITTRANS andmay
skiptransitioningprocs. Midstageunsyncedlinesmaybelostafterforcedreset, but
no kernelchildexec either. No capturedpanic/CRASHSpringBoard, sameSpringBoard26.
Explicitdisplayoffpresent. Noevidencev49advancedGPUchain; doNOTclaimfixedI/O
orclearkernelwaitcause. Nextdiagnosisneedsactualpoststagebegincontrolflow/
kerneltransitionstate instead ofguessingfromabsence. Preservev48actualsmoke
PASS80 aspriorhardwareproof, notcurrentbootresult. No phonewrites/reboot/CI
orcodechangesduringlogreading. CurrentphoneTWRP, v49runner/v46boot.

README UPDATED (2026-12-06): user requested readableprojectstatus whilev49
phonebootruns. AddedRussianRedmi9TNFCoverview/status/limits/v48actualproof/
v49pendinglogs/realGPUtestgates andPixel3userspacepath. Originalsweetdocs kept
below explicitdifferentdeviceheading, sohardwarekeys/20fps/unflashedbootclaims
arenotmisrepresentedforlemon. No phoneactions/CI/codechanges. Documentationonly.

V49 RUNNER INSTALLED / REBOOT COMMANDED (2026-12-06): user said "готово".
Run47568531617 SUCCESS exact9fa481f937da840b1f99a042b52c69555fa032a7.
NativeDarwin ordinaryspawn/25fastchildren/status/errors/timeout and countedfsync
barriersonlyatstageboundaries PASS. Artifactsall3SHAverified; UIbinariesexactv47,
installed ONLYrunner SHA59e9032979e7279e54986e1226bc5dbb0cdfeab55578307511a4f5b404053fd1.
Freshjournal17transactions/1608latesthome sectors ALLalreadyondisk. Freshlocal
qcow2 checkpoint, pre/postfsckOK, cachedlaunchdunchanged. Bundle
research/gpu-v49-phone-update 7ranges/32768bytes,
afterSHA 66056f509ec192ba7708b47c0a53826d44c767bdd7a539d4f0e61e7ae7256673.
Installer checked everypreimage/protectedhash, wrote/readbackall7ranges and
recheckedall; journalstart=end0x63ee00. Boot8bcd6c48..., recovery/dtbo unchanged.
adb reboot returned0. No newkernel/CI. Await actualphoneoutcome; noMesa/EAGL/CA
accelerationproof. NextTWRP after~3minfromreboot: read NEWkernel/controllerlogs,
lookforactualchildexitstatus+triangle/EAGL. Blankmaynormaldisplayoff; buttons
unimplemented. Midstageforcedreset canloseunsyncedlines withnewloggingpolicy.

V49 SHORT CI STARTED: run47568531617 in_progress exact
9fa481f937da840b1f99a042b52c69555fa032a7 onfork/lemon-gpu-runner.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47568531617
Stoppedafterlaunch; phone remainsTWRP v48runner/v46kernel. Nextverify native
Darwintests/artifact; freshjournal+freshCOW install ONLYnewrunner andboot.
Thenreadactualfinishedstatus/triangle/EAGL, notjustsmokeinternalPASS.

V49 LOGGING I/O REDUCTION PREPARED (2026-12-05): user requested nextfix.
Actualv48spawnreturned+smokePASS80 verified; parent sampleswrite/fsync, not
kqueue. Candidate reducescriticalpathlogI/O: logmsg preserveserrno andwrites
withoutfsync. run_stage handles actualspawn/watch/monotonicdeadline/waitstatus;
run wrapper flushes onlybefore/afterstage includingerrors. Main registers
atexitflushlog fornormalterminalpaths/errors. Onecombinedspawnrecord and
finalstatus; removedperiodic/event/redundantprewaitrecords. NoGPUgatechange,
ready marker stillsameboot+all3testsactualsuccess. Forcedresetmidstage maylose
recentloglines; stagebegin alone cannotprovehungcall. Nativechildstdout still
inherited forrealpixels/testoutput. NoGPU/kernel/UIfallbackchanges.
Hostactualsource C11WallWextraWerrorASanUBSan tests cover25successchildren,
nonzero/signal/missing/timeout anderrno; countedfsync regression enforcesexactly
2barriersperstage, noneperline. NativeDarwintests/iOScompile awaitshortCI.
No phonewrites/reboot. Push ONEshortCI thenstopperstandingpreference.

V48 PHONE RESULTS READ (2026-12-05): user returnedTWRP. Readonly kernel dump
research/lemon-v48-log.bin/.txt 175571bytes flush22; userspace
research/v48-phone-logs. NEW UUID F046E94F-3D37-49B1-8650-CAB5038D39C7.
ORDINARYSPAWN WORKED: controller80 returnedrc0 child196, realexeclemon-gpu-smoke,
childprinted PASS80 userspacewrites/maps/fences +sharedIOSurfaceGPUwrite.
No triangle/eagl exec, no ready marker, no parentfinishedstatus innewlog;
smokeinternalPASS isnotverifiedexit0 or Mesa/EAGL/CAacceleration.
No capturedkernelpanic/CRASHSpringBoard, sameSpringBoard26 snapshots.
Controller logends afterspawnedPIDtimeout120s, BEFOREenteringwait (queue setup
liesbetween). Actualsamples parent0PC1fdc02e4c andparent1PC1fdc02890 with
slide3b5f0000 are respectively fsync+8 unslid1c2612e4c andwrite+8 unslid1c2612890,
CONFIRMEDactual20H392 exporttrie research/resolve_v48_parent.py. Notprovenkqueue
hang; snapshotshowsloggingI/O instead. Sameoldlocalsymbolicatorincorrectly
callsgettimeofday+largeoffset: ignore. Private research/v48-symbols.txt retains
smokedyldstartupstacks (platforminspection/fixupPage64), normalprogressnot
necessarilyhang. Parentabsentfromlaterscans; itsendstateunproven.
Nextcandidate: reducecriticalpath synchronouslogI/O (v47fsyncperline costs time),
keepdurablestageboundary/error/status records and actualexitstatus/timeoutgate;
checkbeforeassumingkernelwaitwatcherbug. ExactsourceoffsetLRs100e60544/100e60514
insidecurrentrunner logmsg. No phonewrites/reboot/CI/codechanges duringreading.

V48 RUNNER INSTALLED / REBOOT COMMANDED (2026-12-05): user said "готово".
Run47567490509 SUCCESS exactb0d9e80c93787090918e0bc5b21967e2eed0c805.
NativeDarwin ordinaryspawn/25fastchildexecutions/status/signal/missing/timeout
PASS; download research/v48-userspace all3manifesthashes verified. UIbinaries
byteidenticalv47, installed ONLYrunner SHA
7db1ebc9f539e9cfc6c3d59c71f400243892beb1f50cc6a3cd5f5e117bf72f5a.
Fresh journal17transactions/984latesthome sectors ALLalreadyondisk. Freshlocal
qcow2 checkpoint, fsckpre/postOK, cachedlaunchdunchanged. Bundle
research/gpu-v48-phone-update 7ranges/32768bytes,
afterSHA 901c23f1f6a9707456f7365af8d938ddf181da708c9dd15d473380b35bb09fd6.
Installer checked ALLpreimages/protected hashes, wrote/readbackall7ranges,
recheckedall; journalstart=end0x64a00. Boot8bcd6c48..., recovery/dtbo unchanged.
adb reboot returned0. NOnewkernel/Actions. Await actualphoneoutcome; noGPU
shader/EAGL/CAacceleration proofyet. NextreturnTWRP after~3minfromreboot for
newkernel/controllerlogs: spawnreturned/childexec/smoke/triangle/EAGL/ready.
Screenmaynormallydim/off; buttonsunimplemented. Do not equateblankwithpanic.

V48 SHORT CI STARTED: run47567490509 in_progress exact
b0d9e80c93787090918e0bc5b21967e2eed0c805, fork/lemon-gpu-runner.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47567490509
Stopped after launch; phone remains TWRP, v47files/v46kernel. Next verify native
Darwintests/artifact; freshjournal+freshCOW install ONLYnewrunner, preserveUIhook,
thenbootandlookforactualspawnreturned/smoke/triangle/EAGL. Notprovenphonefix.

V48 ORDINARY-SPAWN WORKAROUND PREPARED (2026-12-05): user requested fix.
Evidence: unsuspendedv45c actuallyexecuted smoke/PASS, whereas suspendedv47
parent sampled in___posix_spawn and childmh0/noexec. This supports removing
START_SUSPENDED diagnostic; does NOT establish exactkerneldeadlockcause.
Runner nowordinaryposix_spawn NULLattributes, noSIGCONT. Keepsactualexitstatus,
monotonicdeadline, nativeDarwinkqueue and durablelogs. waitpid WNOHANG runs
beforeeventwait, acceptsESRCH when fastchildalreadyexited beforewatchregistration;
never fabricatesGPUresults/marker. Added24rapidchildexits toactualsourcehosttests.
Local C11WallWextraWerrorASanUBSan success/nonzero/signal/missing/timeout and
25actualchildexecutions passed. NativeDarwintests/iOScompile awaitshortCI.
NoGPU/kernelchanges; onlyrunnerneedsupdatingonphone afterverifiedartifact.
No phonewrites/reboot. Push ONEshortCI andstop perstandinguserpreference.

V47 PHONE LOGS ANALYZED (2026-12-05): user saw clocks then gradualfade,
returned TWRP. Readonly dump research/lemon-v47-log.bin/.txt (157249bytes,
flush17), research/v47-phone-logs controller/UI/inventory. New controller UUID
6C139C30-9C8F-43C3-A946-A8E5F1C295A9. Two explicit SWEET FB display off records;
not evidence of devicepoweroff/panic. SpringBoard SAMEpid26 in all5 recorded
SMPsamples0..4, no CRASH SpringBoard or panic records in capturedring.
New LEMON UI hook installed pid26 (actual line LEMON UI), oldCPUhooklogs in
appendfile belong previousUUID and MUSTNOTbe confused withnewboot. Styling
bypass preventedprevious observedrepeatedcrash forcapturedwindow; no guarantee
ofallUIpaths. Clocksvisible peruser, screenoff commanded; buttons unimplemented.
Controller fsync log now contains boot/stagebegin/running lemon-gpu-smoke,
but NO spawnreturned/resumed/childexec/PASS or ready marker. Sample0 controller
in os_unfair_lock via tiny_malloc; sample1 parent80 inside actual___posix_spawn+8
and _posix_spawn+0x180, child204 stillparentname/mh0/pc0. Later samplesomitboth;
not proofpermanentstall or killcause. Actual exporttrie resolver
research/resolve_v47_spawn.py proves unslid1c2615538/1c2615f54 spawn; nearest
local symbolicator stillmislables these asgettimeofday+hugeoffset: ignorethat.
Private research/v47-symbols.txt and192byte snapshots retained.
GPUtest has NOTexecuted/proven, no Mesa/EAGL/CAacceleration. Next fixneeds
isolate whyspawnsyscall fails/blocks beforeexec (child204), independently of
normaldisplay-off. No devicewrites/reboot/CI/codechanges duringlogcheck.

V47 THREE-FILE UPDATE INSTALLED / REBOOT COMMANDED (2026-12-05): user said
"делай" after artifact verification. Fresh readonly journal audit:17transactions,
1528 latest home sectors all already committed on disk; no unapplied sectors.
Fresh LOCAL qcow2 only, HFS fsck before/after OK, cachedlaunchd unchanged,
three signed files/root:wheel0755 verified. Changed-sector bundle
research/gpu-v47-phone-update: 19ranges/102400bytes,
afterSHA 90dfbd4eff48692af586c5dafb1474f58d5fad8658b3462d145afd2f33232311.
Guarded installer checked every preimage, wrote and readback-verified ALL ranges,
then rechecked whole bundle; boot8bcd6c48..., recovery and dtbo unchanged.
Phone journal empty start=end0x5ca400. adb reboot returned successfully.
No new kernel or Actions run. Await actual iOS UI/GPU outcome; never claim
hardware acceleration from install. Next after observation: TWRP, fresh v47
persistent ring/controller/UI logs; correlate new bootUUID and GPU test results.

V47 ARTIFACT VERIFIED (2026-12-05): user requested checking only. Downloaded
lemon-gpu-check from run47566193471 to research/v47-userspace; exact3file
manifest, SHA256, plainarm64/iOS16, segmentbounds and every4KiB codeslot PASS.
NativeDarwin process supervision/SIGCONT/error/timeout tests PASS. Mac UIKit
stand-in + actualCoreGraphics pixel preservation PASS; realphoneUIKit untested.
Dylib SHA e989d10ecf0740a0f6e4544deebf538ef1df31f811b00d8f25186fa771b8a426
CItest SHA faebfbdc4913e74fc290af824bc106197f955409c631b61809fed720ab4f3094
Controller SHA 1a0f89477752984b5b0ad9d877064780871241f3b93df1d25ac7e2cf861ebcab
Imports only system libraries/frameworks. CI log research/v47-ci.log.
No device writes, boot changes or reboot. Ready for guarded3file installation;
phone runtime behavior and GPU shader/EAGL acceleration remain unproven.

V47 SHORT CI SUCCESS (2026-12-05): commit e4f81312d59e51e13b565c01b5bff36336864be1
pushed to fork/lemon-gpu-runner. Run 47566193471 completed SUCCESS:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47566193471
Stopped after confirming run, per standing user preference. No artifact download,
phone installation or reboot this turn. Phone remains in TWRP with v46 boot.
Next: verify artifact and three binaries, then prepare fresh guarded rootfs-only
update. Success of CI does not prove phone UIKit behavior or GPU acceleration.

V46 PHONE RESULTS ANALYZED / V47 USERSPACE WORKAROUND PREPARED (2026-12-05):
user said "Готово", then explicitly "продолжи". TWRP connected; phone remains
untouched during investigation/fixprep. Saved research/lemon-v46-log.bin/.txt
(179300ringbytes,flush36), research/v46-phone-logs controller+CIlogs+inventory.
FRESH UUID E047115B-6D08-4696-AE22-B3E93F23BBAE. New early controller log works.
Sampler FIX CONFIRMED: all6scans start/selected/tasks/done; actual PCs/BTs for
controller/CItest/UI/launchd nowavailable. GPU tests NOT reached: independent
CPUcheck launchedfirst, loggedinstall, then lemon-ci-test SIGSEGV pc0 inside
CI::GLContext::init SAME asSpringBoard. CPUcontext override WAS installed and
present in bothstacktraces, so public useSoftwareRenderer option does NOT
avoidGL initialization onthisiOS; hostMacCPUtestPASS never provedphoneCPU.
SpringBoard stillrestarts (~34 failures), eachhookinstalllogged but noCPU
contextcreated message. No ready marker or shader/EAGL/CAacceleration proof.

Private symbolicator research/symbolicate_v46.py resolvesCPUcrash chain.
IMPORTANT .symbols nearest-local guesses are WRONG for exportedlibsyscall
functions whenoffsethuge: controllerSMP sample0 actualPC1e55a5538 unslid
1c2615538 is___posix_spawn+8, LR1e55a5f54 unslid1c2615f54 is_posix_spawn+0x180,
verified by actual libsystem_kernel EXPORTTRIE inresearch/resolve_v46_clock.py
(and raw192byte snapshots). NOT provengettimeofday/clockhang. Parent only
present firstscan andchildCPUtestlatercrashes, so cannot call it a permanent
spawnstall justfromthissnapshot. Recoveryfilelogs mayloseunflushedHFSdata
onforcedreboot: rawwrite alone isnotdurability. All previous absence-of-log
inferences must bequalified; do not claimexactwait/clock/syscallfailed without
synchronizednewlogs. PersistentkernelSMP ring isseparatelyflushed.

Prepared USERSPACEONLYv47 compatiblewithcurrentv46kernel: legacyfilename
lemon-ci-fallback.dylib/flaglemonci1 retained toavoidnewkernelflash. Replaced
failedCPUoverride withABI-checked UIImage _imageWithStylePresets:tintColor:
traitCollection: bypass returning ORIGINALimage. Checks5ObjCargs/objectreturn/
threeobjectparameters; refusesunsupportedABI. Preservesimage/content, omits
stylingeffects temporarily; no persistentprefs/GPUfake. Exactselector is
confirmed in actual20H392 crashcaller; decodedmethodtypes notyetobtained,
so runtimeABIguard ismandatory. Constructorhookbeforelogging; removedUUID
sysctl dependency fromconstructor, logsLEMONUI/PID/installedorunsupportedABI
withfsync. UIlogsamepath/var/mobile/lemon-ci-springboard.log, legacyCPUkernel
printftext remains historicalinunchangedkernel, notmeaningnewhookusesCPUCI.

lemon-ci-test nowusesREALUIKit onphone andCoreGraphics16x16redpixelcheck;
requiresIMPchanged and resultidentity==source fornil/nonemptystylepresets.
Mac hasNOUIKit: explicitUIImage stand-in originalmethodTHROWS ifcalled, plus
REALCoreGraphicsbitmaproundtrip. This testsABI/dispatch/preservation logic,
NOT actualphoneUIKit orGPU. Newbuildscript noCoreImage dependency; targettest
linksUIKit, hoststandin -DLEMON_UI_HOST_TEST. Move independentUItest AFTER
smoke/triangle/EAGL sequence soUI failure cannotblockGPUattempts atstartup;
never substitutes forGPUchecks. GPU3tests stillstrict exit0/pixels gated.

Controller logmsg nowfsync aftereveryrecord andPRESERVESerrno (important
because fsync onhoststdoutpipe yieldsEINVAL); actual hostregression checks
EAGAIN surviveslogger. New stagebegin/clockerror/enter-wait records remove
silentearlyrunfailures. LinuxC11ASanUBSan success/nonzero/signal/missing/timeout
+loggererrnotestsPASS. NativeMac kqueue/SIGCONT/errno andnewstylehosttest/iOS
compile awaitSHORTCI. NoGPUCP/BOkernelchanges. Existingfullv46kernel stays:
FULLboot8bcd6c489d5ea062a91f6f26bae679e6ae7795eac24606939fd915614508c3cd.
Old10fileoverlay/dumps retained. Existing installed3fileSHAs in v46manifest;
nextupdateONLYcontroller+legacyCItest+legacyCIdylib, nofullMesa/kernelbuild.
Modifiedstandalonegpu-checkworkflow builds these3rootfsfiles+SHAmanifest and
validatesall4KiBsignatures; branchlemon-gpu-runner only. Push ONEshortCI then
STOP perstandingpreference. Aftercompletionverifyartifact, freshjournal+
freshCOWchangedsectorinstall3files preservingroot:wheel0755, samekernel,
thenreboot/readDURABLEnewlogs+SMP+actualUI. No newhardwareoutcome yet.

HISTORICAL V46 FULL PACKAGE INSTALLED / REBOOT COMMANDED (2026-12-05): user
reported "готово". NativeMac validation47538862939 SUCCESS exact
1c8f9b783ff9122eaf4df64de0034abface738da, fixedsampler testedagainstACTUAL
sourcefromcompiledc811buildtree. Parent47537686106 builtkernel+userspace and
allotherchecksPASS; onlyharnesscompatibilitywasfixed, runtimecodeunchanged.
Downloaded matchingc811 artifacts15940168731 kernelZIP67047992 SHA447ceab774821bccffc560913a84c34b57d0854a3c33df89f52adf4a1f4cefc1
and15940037834 userspaceZIP5341651 SHAf328531e481b605d83064d0e0d75b59012a4d3592cd4ece5b2c08c082f77432c.
ZIPsizes/digests/memberpaths/manifests verified. KernelSHA
64d3f589217233c24dd3cc814cb209c9f411c13482c80b5155e1b5690f99e188.
All9iOSMachOs local4KiBsignatures/platform/boundsPASS; allstrong/weak/reexport
paths matchactual20H392cache metadata or deliveredlibraries. Rootfs10files.
Fresh readonlyjournal audit research/v46-journal-audit:17lists/550blocks/
1928latestsectors/72ranges allhomebytesmatch, CRC/sequencevalid. New localCOW
/home/hadirpc/lemon-gpu-v46-phone.qcow2 checkpointedbeforefsck/mount. Pre/post
fsckvolumeOK. All10files uploaded root:wheel libs/bins0755/plist0644 andSHA
verified inlocalimage. ExistingcachedlaunchdGPUjob equalsdeliveredjob and
ENTIRE/System/Library/xpc/launchd.plist hash preserved before/after; no stale
cachedplist replacement. NewCIlib/test nowinstalledBEFOREnewkernel enables.
Export research/gpu-v46-phone-update:32ranges/245760bytes, afterSHA1022fb05af24e133916903aeb67942309917cecd48740ac20f3fbbde08ff25cb;
exactbefore rollbackretained. install_gpu_v46.py --flash validated allcurrent
preimages/protectedhashes/bundleemptyheader, wrote/readbackall32 thenrechecked
all32 again; HFSjournal start=end=0x55fc00, boot/recovery/dtbo thenunchanged.
Built NEWv46boot viaresearch/build_gpu_v46_boot.py: cpus5/30Hz/touch/firmware/
ADT/layout preserved, lemonmesa1+lemonci1, samplerNOW8names includeslaunchd,
SpringBoard,backboardd andall5test/controllerprocesses. This expandsmetadata
sampling tocatchUIandpre-mainfailures;45s first/30s intervals/6scans. Old6name
candidateboot191c... was NEVERflashed; usecurrenthashbelow. Path
shim/out/lemon-gpu-stage1-v46/boot-lemon-gpu-stage1-v46.img,
17088512bytes SHA d3b9bb118cd3226d40bd8384b688e0c5212b7ee9b3d1085a95ec73c12b141b12.
flash_gpu_v46.py requiredcorrectpriorFULLv45e f476... plusrecovery/dtbo/size/
target andemptyjournal, wrote4172blocks/readbackprefixmatch, protectedunchanged.
NEW FULL BOOT SHA8bcd6c489d5ea062a91f6f26bae679e6ae7795eac24606939fd915614508c3cd.
adb reboot returned0. NO phone result yet, doNOTclaimCoreImage/graphics/UIfix
confirmed. No Actions launchedthisinstallationturn.
NEXT: let~3min startup/progress test, askactualscreen. OnreturnTWRP saveNEW
v46kernelpersistlog +/private/var/mobile/lemon-gpu-check.log AND
/private/var/mobile/lemon-ci-springboard.log viareadonlyNBD/guestfish, current
bootUUIDmustbefresh. Lookcontrollerstart/sysctlerrors, kqueue exit/reap,
independentCoreImageCPUresult, smoke/triangle/EAGL realpixels andreadyUUID.
SMPselected/start/donelines nowearlyandtargetfiltered; symbolicatecached
PC/LR/BT with20H392 andappPCs withnewbinaries. If tests stillrunning, useactual
stage elapsed/logs ratherthanblind10min recommendations. Shader/EAGL/CA
acceleration/performance/stability remainPHONE-UNVERIFIED despitehostPASS.
Preservealloldlogs/bundles; useNEWfullboothash forfutureguards. FreshCOWand
freshjournal requiredafterthisboot forfutureofflineuserdatachanges.

HISTORICAL V46 QUICK NATIVE VALIDATION QUEUED: run47538862939 for
1c8f9b783ff9122eaf4df64de0034abface738da, branchlemon-sampler-check.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47538862939
Confirmedqueued, stoppedafterlaunch peruserpreference. Awaitcompletionreport;
no extra heavykernel/Mesa run, phoneuntouched. Originalv46build artifacts
listedbelow remainmatchingruntimecode; onlyhosttestcompatibilitychanged.

V46 CI FAILURE IS TEST-HARNESS MACOS COMPATIBILITY (2026-12-05): user
reported "фейл". run47537686106 exactc8116a073904c6a84433f875ee1102769fe61a29:
GPU-USERSPACE job145728680385 SUCCESS. Kernel actual Build SUCCESS and ALL
checks throughGPUuser-core/IOKit/model +dyldgates PASS. ONLY finalsampler host
harness failedcompile onmacOS: __unused macro already defined bysys/cdefs,
and its staticstrlcpy collidedwithsystemstring.h prototype. Kernel runtime
source not failing; no new GPU/firmware/kernel bug identified from thisCI.
Fixed ONLYtools/test-lemon-sampler.py: guard __unused and give stringcopy
stubunique sampler_strlcpy name (macro used by extractedsource). LocalWSL
sampler ASan/UBSan tests PASS afterfix. NativeMac validation stillpending.

Saved research/v46-userspace-ci-success.txt; log PROVES new nativeDarwin
suspendedspawn/kqueue/exitstatus tests PASS, and actualCoreImage CPU redpixel
test PASS fordefault+explicitGPUoptions with override installed. All9iOS
MachOs plainarm64/min16/4KiBsignatures/hash/bounds PASS. This is nativeMac
proof, NOT phone GPUshader/UI proof. Matching v46 artifactsALREADYUPLOADED:
xnu-kernel15940168731 ZIP67047992 SHA447ceab774821bccffc560913a84c34b57d0854a3c33df89f52adf4a1f4cefc1;
lemon-gpu-userspace15940037834 ZIP5341651 SHAf328531e481b605d83064d0e0d75b59012a4d3592cd4ece5b2c08c082f77432c;
xnu-buildtree15940004217 ZIP23279328 SHA2f7dd0edce393af8135b465b02168e9c19b9549db167bbf6bf7f14a296afe14c.
NO download/installyet. Do not rebuild kernel/Mesa just for hosttestnamefix.

Added ONE quicknativevalidation workflowvalidate-lemon-sampler.yml, pushed
ONLY onnewbranchlemon-sampler-check so neitherfullxnu norstandalonerunner
workflowbranchmatches. Downloads xnu-buildtree from47537686106, extracts ONLY
xnu/bsd/dev/sweet_sample.c, runsfixedtestagainstACTUALalreadycompiledsource
onmacos15intel/Xcode16.4 withASan/UBSan. Requiresgreenresultbeforeinstallation.
No runtime code, patch, overlay, kernel source or GPU settings changed byfix;
using originalcompiledc811artifactsafterthisvalidationdoesNOTskipactualtest.
Afterlaunchstopperstandinguserpreference. Phone staysTWRPv45e, no writes or
rebootthisturn. Nextaftergreenreport useBOTHparentv46artifacts withnewtest
validationrecord, freshjournal/COWinstallall10filesBEFOREnewv46boot. Parent
runwillremainredhistorically; newvalidationcoversONLYfailurewhileallother
requiredchecksandnativebuildsfromparentalreadyPASS. Currentbootguardstill
f476e7ddd7af2a8514f76670882cafaebe54d7a3d00c3045452dafd081279926.

HISTORICAL V46 COMBINED CI QUEUED / STOPPED AFTER LAUNCH (2026-12-05): pushed
c8116a073904c6a84433f875ee1102769fe61a29 to fork/lemon-bringup. ONE combined
xnu-lemon-4k run confirmedqueued (kernel and gpu-userspace jobs):
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47537686106
No separate runnerworkflow triggered (that watches lemon-gpu-runner only).
Stopped after run confirmation per standing userpreference; nativeMac/iOS
checks and finalCI result NOT read yet. User authorized bothgroups with
"делай всё"; work remainsactive pendingCI +hardware. Oncompletionreport,
inspectBOTH jobs/exactSHA; especially new nativekqueue tests and actualCoreImage
CPU pixels (host has60s guard). Do not deploypartialkernel if matchingnewCI
fallback dylib/test package failed or ismissing. All source committed/pushed;
phone remainsTWRP v45e, NO writes/reboot this combined-prep turn. Not claiming
fullGPU stack, SpringBoard repair, UI acceleration, performance orstability
until phone results. Nextinstallation uses fullv45e bootguard, freshjournal
and freshCOW, complete10fileoverlay FIRST thenmatchingnewkernel boot.

V46 COMBINED GRAPHICS/UI PACKAGE PREPARED (2026-12-05): user explicitly
asked "делай всё" after agreeing on two work groups: working graphics stack,
then accelerated/stable UI. Preparing ONE combined kernel+userspace CI run,
not claiming either group finished before phone results. No phone writes,
reboot or newActions yet in preparation. Current phone staysTWRP withv45e
FULLboot f476e7ddd7af2a8514f76670882cafaebe54d7a3d00c3045452dafd081279926;
installedcontroller remainsv45d SHA3bf632eb2039dcecedb766ee10f1c3f1f103b214a464add8e1183ef7bee37673.

New public0048-graphics-supervision-ci-fallback.patch changes three kernel
files after0047: (1) opt-in lemonci=1 inserts ONLY /usr/lib/lemon-ci-fallback.dylib
into SpringBoard; lemonmesa/backboardd path unchanged. Named AMFI90 policy
adds SpringBoard/lemon-ci-test only underlemonci=1; off/default and other
processes retainENOPOLICY. (2) sampler prefilters p_comm before PID collection,
PROC_NOWAITTRANS, avoids nestedproc_name lookup, holds selectedtask reference
underproc_lock. First45s then30s, six bounded scans; logs selectedtask+done.
All three source diffs zero-fuzz roundtrip to v45 and reproduce localXNU
/home/hadirpc/lemon-gpu-probe-xnu exactly. Bases private research/v46-patch-base.
Canonical research/kern_exec_v46.c and sweet_amfi_v46.c saved; CP/userGPU
allocation/submission code unchanged, not introducing speculative GPU DMA fixes.

Controller opens fresh rawlog BEFORE any bootargs/session early return;
logs disabled/errorstartup paths. Darwin supervised child remains suspended
until kqueue NOTE_EXIT registered, then SIGCONT. Uses monotonic stage budgets
and kevent1s waits, no sleep; waitpid only after process-exit event. Records
before/after reap, fail-closed onanybadexit; timeout no blockingreap. Atomic
sameboot readyfile writes use open/write/fsync/rename (no FILE buffering).
Root GPU gate still requires all three REAL smoke/triangle/EAGL checks.
Iflemonci1, independent30s CoreImage CPU pixeltest runs first and its result
NEVER substitutes for a GPU check. CPUtestfailure logs independently; GPU
pipeline may proceed. Kernel syscall blockage remains possible; do not
promise stage time limits force an uninterruptible syscall to return.

New gpu/lemon-ci-fallback.m temporarily overrides CIContext initWithOptions
ONLY in SpringBoard or explicitlemon-ci-test. Copies existingoptions and sets
Apple kCIContextUseSoftwareRenderer YES, preserving all otheroptions; no
persistentpreferences, no globalOpenGLpatch/zero-functionpretending. Targets
known SpringBoard CI::GLContext::init nullPC path. SpringBoard log
/private/var/mobile/lemon-ci-springboard.log (bootUUID/PID/contextsuccess).
New lemon-ci-test.m verifies override IMPactuallychanged and real16x16 BGRA
red pixels forniloptions and explicitlyGPU-requestedoptions. Official Apple
CIContext initWithOptions docs describe CPUoption; exactlocal20H392 initializer
symbol0x1949a2f1c matches earlierstack. Actual iOS CPUbehavior NOT proven.
NativeMacCPU pixeltest has60s subprocess limit, mustpass BEFORE iOSshim/test
build. Rootfs overlay now10files (previous8 +CItest +CIdylib); deploy ALL
requiredmatchingfiles BEFORE enabling newkernel flags or SpringBoard loader
would fail. Keep cached launchd GPUjob531 entries; alreadyinstalled, do not
replace whole launchdcache from stale copy. CIhostbinaries NOT packaged.

gpu/build-lemon.sh runs native process-control tests +build-ci-fallback.sh
before Mesa/EAGL build; all9MachO files signed4KiB andexistingbounds/platform/
hashchecker coversnewfiles. Fullworkflow stages0048 as0129 and adds actual
sampler hosttests; nativeMac kqueue/SIGCONT tests run inuserspacejob before
actualCPU pixels andtargetbuild. ExistingMesa/KDK/ccache preserved.
LocalWSL C11 -Wall -Wextra -Werror ASan/UBSan tests PASS forsuccess/nonzero/
signal/missing/timeout processpaths (Linuxpollfallback only, Darwin kqueue
awaitsCI), actual updateddyld policy/environment/marker and targeted sampler
schedule/references/defaultoff modes. Bashsyntax/YAML/diffchecks pass.

Prepared private research/build_gpu_v46_boot.py forNEWkernel artifact only:
expectsnewCPU/samplermarkers, lemonmesa1+lemonci1, targeted6-process sampler includinglaunchd forpre-main failures,
unchanged5CPUs/30Hz/touch/firmware. NOT run againstoldkernel. After ONE Actions
launch STOP per user's standing preference; wait completionreport. AfterCI
success downloadverify bothkernel+userspace manifests/digests, freshjournal
read-only audit+freshCOW, install10fileoverlay root:wheel withvalidHFSjournal,
then build/guardedflashnewboot usingCURRENTv45e fullhash. Read newcurrentboot
controller+CI fallback+kernelSMP logs, then validate realMesa/EAGL andUI/FPS.
Still-known driverlimits256retainedBO/16MiB perBO/128MiBwindow/no recycle or
GPUprocessisolation remain; any laterresourceproblem belongs to validation,
not a claim smoothness is solved. Do not equate hostpixeltests with phoneGPU
PASS; no fake pixel-skip environment values allowed.

HISTORICAL V45E RESULTS READ / NO USABLE STACKS (2026-12-05): user returnedTWRP
following sampler boot. Read ONLY this turn; no new boot/rootfs writes,
reboot or Actions. Saved research/lemon-v45e-log.bin/.txt (130934ringbytes,
flush13) and research/v45e-phone-logs. Correct new sampler bootargs confirmed.
Kernel logs exec lemon-gpu-check, NO exec lemon-gpu-smoke. SMP --- sample0
appears, but ZERO SMP task headers/thread traces for selected names. Do NOT
claim waitpid/sleep/exit stack identified. Runner log contains PREVIOUSv45d
UUID36B0236F-22C0-4D6C-A38B-166BBADDA6F1, so not a fresh result and must not
be treated as current smokePASS. No ready marker. This boot may have exited
before log initialization (main currently returns silently on bootargs/session
sysctl failure or disabled flag) or stalled before it; not distinguished.
Readonly journal audit research/v45e-journal-audit:17lists/550blocks/1928latest
sectors/72ranges ALL match disk, CRC/sequence valid; no unapplied committed
metadata hiding new log. LOCAL checkpoint header saved only, NOT phonewritten.
Sampler source weakness found: sweet_sample_thread uses proc_iterate with
PROC_ALLPROCLIST, no prefilter/PROC_NOWAITTRANS. kern_proc.c proc_iterate calls
proc_transwait on EVERY collected process BEFORE sweet_sample_proc tests its
name. Thus sampler can stall behind an unrelated exec transition; this is a
source-supported possibility, NOT a proven reason for missing traces. Also
selected process could have exited before90s sample. proc_name uses p_comm;
MAXCOMLEN16 accommodates both15-char target names, so no truncation issue.
Next diagnostic changes should cover ALL early controller returns with raw
startup/error logs (current file opens only AFTER bothsysctls), and make sampler
prefilter desired processes before waiting on unrelated transitions. Avoid
another unsupported assertion that spawn/stdio fix alone solved whole chain.
Phone staysTWRP withv45e FULLboot f476e7ddd7af2a8514f76670882cafaebe54d7a3d00c3045452dafd081279926;
runner stillv45d SHA3bf632eb2039dcecedb766ee10f1c3f1f103b214a464add8e1183ef7bee37673.
No fix/source modifications prepared in this log-reading turn. Preserve
all oldlogs, use v45e guardhash for futureflash and freshjournal/COW if editing
rootfs offline. First prerequisite remains a fresh current-boot controller
log/usable process trace; not more GPU command/register changes.

HISTORICAL V45D SPAWN RETURN CONFIRMED / V45E SAMPLER BOOT STARTED (2026-12-05):
user returnedTWRP after test. Saved research/lemon-v45d-log.bin/.txt (144039
ring bytes,flush29) +research/v45d-phone-logs. UUID36B0236F-22C0-4D6C-A38B-166BBADDA6F1.
NEW RAWLOG: spawnreturned rc0 PID107, spawnedPID107, resumedPID107, childBEGIN,
childPASS80 realuserspace writes/maps/fences/shared IOSurface. No waitpid
result/poll15 or timeout. Return from spawn now PROVEN, not a remaining spawn
call stall. Parent may be stuck in first waitpid(WNOHANG) OR sleep(1); child
exit teardown may also wait. Do NOT guess which without stack trace. Mesa/
EAGL not run; ready marker absent, rendererOFF. OldCoreImage nullGL UI crash
still separate. Existing kernel already has process sampler! Source
bsd/dev/sweet_sample.c first sample90s after UFS startup, then120s; prints
saved user PC/LR/backtrace of all threads. No CI/kernel source rebuild needed.
Prepared and installed boot-only diagnostic v45e, SAME v45 kernel SHA
41e4e49e56080048367ee764ef190195efe31f238800e1230da1238a9b280002.
research/build_gpu_v45e_sample_boot.py changes ONLY sweetsample=- to
sweetsample=lemon-gpu-check,lemon-gpu-smoke. Asserted old/new payload identical
outside fixed0x48:0x2a8 commandline, and exact single-argument replacement;
kernel/ADT/stockfirmware/layout/panel/touch/5CPUs/30Hz unchanged. Boot path
shim/out/lemon-gpu-stage1-v45e-sample/boot-lemon-gpu-stage1-v45e-sample.img,
17088512bytes SHAe98838288f14f0ba03221c4cfdbb8203a2736bce57b5b8419fb136460a1ee8b8.
research/flash_gpu_v45e_sample.py checked previousFULLv45boot SHA755276599e6ccb4042a84a0234b1075995ea0d97fa834832450d13895e41a37c,
boot target/size and recovery/dtbo hashes, flashed/readback4172blocks, protected
unchanged. NEW FULL BOOT SHAf476e7ddd7af2a8514f76670882cafaebe54d7a3d00c3045452dafd081279926.
No userdata/rootfs writes this turn; no offline HFS edits, so ordinary kernel
journal replay is retained (empty-journal guard needed for offline HFS updates,
not boot-only parameter change). adb reboot returned0. No Actions launched.
NEXT user waits~2min for first90s sample+logflush then returnsTWRP. Read NEW
v45e kernel persist log and look SMP --- /SMP lemon-gpu-check and smoke; resolve
PC/LR/BT using exact20H392 cache symbols AND newrunner binary where relevant.
This should distinguish __wait4 vs __semwait_signal/nanosleep vs other teardown
without another speculative CI build. Do not promise UI acceleration. Current
runner remainsv45d SHA3bf632eb2039dcecedb766ee10f1c3f1f103b214a464add8e1183ef7bee37673.
Preserve all oldlogs and useNEWfullboot hash in futureflashguards. FreshCOW
mandatory after this boot if rootfs updates later required.

HISTORICAL V45D WORKAROUND RUNNER INSTALLED / REBOOT COMMANDED (2026-12-05): user
reported build finished. run47533256335 SUCCESS exact90ae3c21f8dbe6d4c6b95da2cbda42eb67c6b019;
native macOS ASan/UBSan process tests PASS including suspended spawn/SIGCONT,
then native iOS compile+4KiB signing/platform/bounds checks PASS.
Artifact15937344921 ZIP4109bytes SHA58cec0df18942029263f3560c9a729342e6fc3971055ccbe01a70a7c32c9c01b;
new runner SHA3bf632eb2039dcecedb766ee10f1c3f1f103b214a464add8e1183ef7bee37673.
Saved research/v45d-runner; ZIP digest/member whitelist/manifest verified and
local signed Mach-O checker passed. Phone TWRP connected. Fresh audit
research/v45d-journal-audit:17lists/558blocks/1200latest sectors/49 ranges
ALL already match home disk. New localCOW /home/hadirpc/lemon-gpu-v45d-runner.qcow2
checkpointed exact audited header before fsck/mount. Pre/post fsck OK, old
runner SHA matchesv45c, new runner uploaded root:wheel0755 and hash verified.
No other files/kernel/Mesa changes. Final local journal header empty verified.
Bundle research/gpu-v45d-runner-update:7ranges/28672bytes, afterSHA5eae7d9571f03996bbfc02822ab1035026de2bdf8a41edb092c60e87f5fcb96c;
exactbefore rollback retained. install_gpu_v45d_runner.py --flash verified
all preimages/protected hashes/bundle header, wrote/readback all7 then checked
all7 again; boot/recovery/dtbo unchanged. Journal start=end=0xc0200 confirmed.
adb reboot returned0. Native Mac tests prove API path works there; actual
phone fix NOT yet confirmed. No new Actions run this installation turn.
Boot FULL remains755276599e6ccb4042a84a0234b1075995ea0d97fa834832450d13895e41a37c.
NEXT after TWRP return: saveNEW v45d kernel+runner logs. Look for spawnreturned
rc/PID (rawlogging), spawnedPID, resumedPID, waitstatus and nextstageexec.
If no returnedPID now, child should remain suspended so absence of child
BEGIN distinguishes syscall-side stall; if resumed+childPASS but no exit,
inspect process teardown. Do not equate smokePASS with Mesa/EAGL/renderPASS.
Wait up to10min from reboot for test sequence, but no guarantee for a blocked
syscall. Preserve TWRP/rootfs; freshjournal+freshCOW before any future write.

HISTORICAL V45D SHORT CI STARTED: run47533256335 in_progress for90ae3c21f8dbe6d4c6b95da2cbda42eb67c6b019
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47533256335
Stopped immediately after confirming run per user Actions preference.

V45D SPAWN WORKAROUND PREPARED (2026-12-05): user said "почини" after
confirmedv45c log boundary. Do NOT claim proven posix_spawn kernel deadlock:
post-spawn stdout locking/write could also explain absent parent messages.
Prepared candidate in gpu/lemon-gpu-check.c: explicit initialized spawnattr;
Darwin POSIX_SPAWN_START_SUSPENDED, logreturnedPID then SIGCONT child before
normal strict wait/exitstatus checks. Local XNU kern_exec handles the suspended
flag before user entry; kern_sig handles SIGCONT task resume. No GPU/kernel
submission changes. Raw stack-buffer vsnprintf+write parent logging replaces
shared stdout FILE buffering; O_APPEND log prevents offset overwrite races.
Logs rawspawn rc/PID immediately before attrdestroy. Child requires validPID,
successful resume and actual exit0. Failures still never write ready marker.
No fake PASS, pixel bypass, _exit shortcut or unconditional GPU activation.
Added tools/test-lemon-gpu-check.py extracting ACTUAL logmsg/run source and
compiling C11 -Wall -Wextra -Werror ASan/UBSan; real success,nonzero,signal,
missingpath,timeout cases pass WSL. StandaloneCI now also tests native macOS
suspended-spawn/SIGCONT path BEFORE building/signing iOS binary; tests require
parent receivedPID before childoutput and4 successful resumes.
Native iOS/phone outcome pending. Reuse standalone lemon-gpu-runner branch
only; no heavy kernel/Mesa build. No phone writes/reboot this fix-prep turn.
After launching ONE shortCI stop per user preference; wait completion report.
Current installedrunner v45c SHA7c149e73bb8ea3dd7625dd75786b80dc4f3be9e9b13c666f930059ff97851b14;
phone v45boot FULL755276599e6ccb4042a84a0234b1075995ea0d97fa834832450d13895e41a37c.
Preserve TWRP, freshjournal/localCOW before any future offline installation.

HISTORICAL V45C RESULTS READ / SPAWN-RETURN BOUNDARY IDENTIFIED (2026-12-05): user
waited per instructions then returnedTWRP and said "готово". ADB recovery
connected. Read ONLY; no phone writes/reboot/Actions this results turn.
Saved research/lemon-v45c-log.bin/.txt (160830bytes ring total,flush48),
research/v45c-phone-logs/lemon-gpu-check.log +inventory. New UUID
068DB34B-D21C-4EF3-AF78-7D3F675E9E8F. Again actual smoke PASS80 realuserspace
maps/submits/fences AND shared IOSurface GPU write. No triangle/eagl exec,
no ready marker, backboardd correctly OFF. NEW DIAGNOSTIC RUNNER CONFIRMED:
read phone binary back to installed-lemon-gpu-check; SHA7c149e73bb8ea3dd7625dd75786b80dc4f3be9e9b13c666f930059ff97851b14
matches expected new CI binary, containing spawnedPID/waiting/timeout strings.
Critically log has "running /usr/local/bin/lemon-gpu-smoke", child BEGIN/PASS,
but NOT the first "spawned pid=" immediately AFTER posix_spawn returns.
No wait polls, waitpid status, errno or timeout logs. Thus ordinary waitpid
loop diagnosis was premature: parent does not observably reach first post-
spawn printf. Need distinguish posix_spawn syscall/libc return stall from
post-return stdio lock/write stall, not claim GPU hang or stale old binary.
Current timeout begins AFTER posix_spawn, so 8/10min wait cannot guarantee
pipeline termination if spawn itself stalls. Do NOT repeat long waits hoping
for stage progression. This call boundary now needs separate logging (raw
write or independent parent-stage file), optional suspended-child spawn test
or kernel trace before changing GPU submission code. No new fix prepared or
build launched. User earlier prioritizes GPU over separate SpringBoard crash
(CI::GLContext::init nullPC, already seen v44). Same v45 boot and diagnostic
runner installed, TWRP preserved. Freshjournal/COW mandatory for future offline
writes; any preboot COW is stale after this test. Latest summary JSON in
research/v45c-phone-logs/summary.json. All Apple bytes stay ignored/private.

HISTORICAL V45C DIAGNOSTIC RUNNER INSTALLED / REBOOT COMMANDED (2026-12-05): user
asked "готово?" during authorized installation; run47531457219 SUCCESS for
ac42d3e7c917d9b5812fed5d800798fe97cf41f8, build job17s. Artifact15937965743,
ZIP3712bytes SHA0ee05803523cff9fdc7ad50caf8af0bf00ed3f6c1d1843bd531d24a52355d666;
runner SHA7c149e73bb8ea3dd7625dd75786b80dc4f3be9e9b13c666f930059ff97851b14.
Saved research/v45c-runner; ZIP digest/size/member whitelist/manifest checked;
local check-ios-binaries.py passed plainarm64/iOS16/4KiB SHA256 slots/bounds.
Phone TWRP connected. Fresh audit research/v45c-journal-audit:17lists/559blocks/
1928 latest sectors/75 ranges already match home data. Fresh local COW
/home/hadirpc/lemon-gpu-v45c-runner.qcow2 received audited checkpoint BEFORE
fsck/mount. Pre/post fsck volume OK. Replaced only /usr/local/bin/lemon-gpu-check,
root:wheel0755, oldSHA matched installedv45 and newSHA matches signedartifact.
No new kernel/Mesa/library/launchd changes. Final local journal checkpoint
header verified. Export research/gpu-v45c-runner-update:7ranges/28672bytes;
after SHA77a0650382c4e38dac5625077e45a181ca231af16b021bb2b4fbf9d0c801000e. Exactbefore rollback retained.
research/install_gpu_v45c_runner.py --flash validated all preimages/protected
hashes/bundle checkpoint header; all7 written and re-read twice, protected
boot/recovery/dtbo hashes unchanged. Journal start=end=0x6ac800. adb reboot
returned0. Phone screen and runner stage/exit status NOT observed yet.
Boot remainsv45 FULL SHA755276599e6ccb4042a84a0234b1075995ea0d97fa834832450d13895e41a37c.
NEXT after user returnsTWRP: save NEW v45c kernel persist log +runner log via
readonlyNBD/guestfish (don't overwritev45b). Look for spawnedPID, periodic
polls, child status/errno/timeout and next-stage exec. No promise this logging
update fixes CoreImage/nullGL crash or enables acceleration. No additional
Actions triggered in installation turn. Current user has not supplied
v45c phone results. Never reuse phone-backedCOW after boot.

HISTORICAL GPU RUNNER ONLY CI QUEUED / INSTALL PENDING (2026-12-05): user said
"установи" following diagnostic runner plan. No new native binary existed,
so added .github/workflows/gpu-check.yml: build ONLY lemon-gpu-check with
Xcode16.4/iPhoneOS arm64 A53/iOS16 flags,4KiB codesign +existing slot/platform
checker, upload runner+SHA256SUMS. No Mesa/kernel/dependency downloads.
Pushed ac42d3e7c917d9b5812fed5d800798fe97cf41f8 to fork branch
lemon-gpu-runner (existing xnu push workflow only matches lemon-bringup,
so heavy kernel/Mesa run not triggered). ONE run confirmed queued:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47531457219
Stopped after launch per user's persistent Actions preference; await user
completion report. Windows Python lacked yaml; WSL PyYAML validation passed.
User installation authorization persists for this runner update. Next: verify
run exactSHA/success +artifact ZIP digest+manifest +4KiB signatures, download
only this runner. Read current phone TWRP/target/size/unmounted/protected hashes;
fresh journal audit/checkpoint +fresh readonly-backed localCOW, replace only
/usr/local/bin/lemon-gpu-check preserving root:wheel0755, verify new filehash,
postfsck+journal empty BEFORE export; guarded changed-sector install/readback.
Do not repeat whole rootfs/Mesa install or flash kernel (same v45 sufficient).
Phone NOT modified/rebooted this turn; do not claim installed. After install,
start diagnostic boot under authorized test scope and read stage/exit status
on TWRP return. Preserve new logs separately (v45c), avoid stale COW bases.

HISTORICAL V45B LOGS ANALYZED / RUNNER DIAGNOSTICS PREPARED (2026-12-05): user
reported white fragment again, returned TWRP, asked investigation while away.
Read ONLY, phone remains TWRP. No flash/rootfs writes/reboot/Actions this turn.
Saved research/lemon-v45b-log.bin/.txt (ring total134945bytes,flush16),
research/v45b-phone-logs/lemon-gpu-check.log + inventory. New UUID
3ACD7E18-1A31-48B7-BFE5-534711933422. Registration fix WORKED: kernel logs
exec lemon-gpu-check and exec lemon-gpu-smoke. Real userspace smoke prints
PASS80 userspace writes/maps/fences and shared IOSurface GPU write. This
proves real user IOConnect/map/submit and shared CPU/GPU data visibility;
NOT Mesa shader execution, EAGL rendering or interface acceleration yet.
Runner log ENDS after smoke PASS: no next-stage start, exit status, FAIL,
triangle/eagl exec or ready marker. Backboardd OFF gate correctly preserved.
Exact reason parent did not advance cannot be determined from current logs;
do not call it a proven GPU hang or blame early user reboot. Kernel sampling
covers about155s of touch intervals; full8min run is not established.
Fresh readonly HFS audit research/v45b-journal-audit:17 block lists/559blocks,
1928 latest sectors/75 ranges ALL already match disk; header/list/nonzero
payload CRC +sequence verified. No hidden unapplied committed metadata found.
LOCAL checkpoint header prepared only, never written phone.
Separate UI issue symbolicated using exact local20H392 symbols/cache:
SpringBoard pc0, LR CI::GLContext::init+0xcc; callers CIContext initWithOptions,
CUIShapeEffectStack sharedCIContext, UIImage styling. Same null-PC pattern
already v44; not a new Mesa renderer crash (Mesa still gated OFF). Private
research/symbolicate_v45b.py resolves full first trace; Apple bytes not public.
Prepared gpu/lemon-gpu-check.c diagnostic changes: spawn PID/budget, periodic
wait polls, raw exit status, errno/EINTR handling, timeout/SIGKILL and reap
status. Removed unconditional blocking waitpid after timeout; failed test
still never writes ready marker. No assumption/test bypass and no _exit hack.
Extracted exact run() compiled host cc C11 -Wall -Wextra -Werror +ASan/UBSan;
real success/nonzero/signal/missing executable/timeout cases all pass
(research/v45b-runner-test.c). Native iOS build/hardware result still pending.
NEXT: build/install updated USERSpace runner diagnostics (same kernel is
sufficient), read a completed stage/exit status. Do not promise UI acceleration
or treat smoke PASS as triangle/EAGL PASS. Fix CoreImage software fallback or
verified EAGL support separately after deciding scope; user previously wanted
GPU work prioritized over independent SpringBoard crashes. Phone still v45,
full boot SHA755276599e6ccb4042a84a0234b1075995ea0d97fa834832450d13895e41a37c.
Any future offline writes require fresh quiescent-journal audit and freshCOW;
do not reuse prepared checkpoint after phone has booted again.

HISTORICAL V45 CACHED GPU JOB INSTALLED / REBOOT COMMANDED (2026-12-05): user
"чиним" authorized fixing the missing registration and testing it. Fresh
readonly journal audit research/v45-launchd-journal-audit:17 block lists,
568 blocks/1192 last-writer-wins sectors,52 ranges ALL match home sectors;
header/list/nonzero payload checksums and sequence valid. Fresh local COW
/home/hadirpc/lemon-gpu-v45-launchd.qcow2 (never reused preboot COW) received
verified journal checkpoint BEFORE fsck/mount. Pre/post fsck volume OK.
Replaced ONLY cached launchd plist definition with prepared531-job version;
all530 original jobs and all other parsed plist data identical. File checksum,
root:wheel0644, final empty journal header verified in local copy.
Export research/gpu-v45-launchd-update:5 ranges/602112bytes, exact rollback
before.bin retained; after SHA49641b7ca9f93a54f7c4f5c6b6f22ffb0c98d24ca53f5934feed29a990838b49.
research/install_gpu_v45_launchd.py --flash validated all preimages/protected
hashes, exact checkpoint header in bundle, wrote/readback all5 ranges, then
rechecked all5 hashes +protected partitions. Journal start=end=0x31b400.
Boot FULL SHA755276599e6ccb4042a84a0234b1075995ea0d97fa834832450d13895e41a37c
unchanged; recovery/dtbo untouched. adb reboot returned0. No Actions/kernel
rebuild. GPU runner is now REGISTERED; actual execution/pixel tests/UI outcome
await phone result. Do not claim test PASS or acceleration before reading
/private/var/mobile/lemon-gpu-check.log after next TWRP return. Earlier v45
SpringBoard null-PC crash already present in v44. If still blank, read new
kernel persist log (save separate v45b names) AND runner log. Preserve all
bundles, avoid stale COW bases, fresh journal audit before any offline write.

HISTORICAL V45 LOGS READ / RUNNER REGISTRATION FIX PREPARED (2026-12-05): user
reported persistent blank screen/small white fragment and returned TWRP.
Phone readonly ADB works. Saved research/lemon-v45-log.bin/.txt (175005bytes
ring total,flush63) and research/v45-phone-logs via readonly NBD/guestfish.
No kernel panic;5CPUs alive;stage1 real64x64 GPU pixels/fences PASS result7;
80IB userspace-backend kernel selftest PASS;128MiB/import API published.
Backboardd shim did load but logged OFF: Mesa/IOSurface tests have not passed
in this boot. NO exec lemon-gpu-check, NO runner log or ready marker.
Actual runner binary SHA matches artifact, owner0:0/mode0755. Installed
standalone plist exists/correct, BUT /System/Library/xpc/launchd.plist cache
contains530 jobs and NO com.lemon.gpu-check. This boot uses
launchd_unsecure_cache=1: standalone LaunchDaemons file does not register job.
Prepared PRIVATE research/v45-phone-logs/launchd-v45-fixed.plist: add exactly
/System/Library/LaunchDaemons/com.lemon.gpu-check.plist -> unchanged jobdict;
roundtrip proves ALL original530 jobs + all other plist data unchanged.
Not installed, no phone writes/reboot/Actions this log-reading turn.
SpringBoard crashes66 times at pc0; v44 log already has same null-PC crash
pattern, so do not claim new Mesa rendering caused them (renderer stayedOFF).
Next: install cached launchd job via guarded local COW changed-sector bundle,
AFTER fresh readonly journal audit/checkpoint (never reuse old phone-backed
qcow2 after boot); preserve current boot FULL SHA755276599e6ccb4042a84a0234b1075995ea0d97fa834832450d13895e41a37c.
No new kernel/Actions needed to register this runner. Need user authorization
for next rootfs write/start; previous install/start already completed.

HISTORICAL V45 INSTALLED / REBOOT COMMANDED (2026-12-05): approved rootfs+boot+start
completed. Fresh local overlay /home/hadirpc/lemon-gpu-v45-phone-v2.qcow2
checkpointed exact audited already-applied journal BEFORE fsck/mount. All8
files match artifact hashes; final fsck(-fn) volume OK; exact checkpoint
header verified again BEFORE export. Bundle research/gpu-v45-phone-update-v2:
149 ranges/21008384bytes, before SHA59743819521c1ed8a4195c8b74a9af5953af8cf116badcb71f3b2dbe17e1b2d4,
after SHAe60f92179e5230c8368d0233f88e3796792224554bad7ed79ce0abc7e21e7dd9.
research/install_gpu_v45_v2.py --flash validated all original preimages,
protected hashes, exported checkpoint header; wrote/readback every range,
then rechecked ALL149 hashes. Phone journal start=end=0xdca00 confirmed.
research/flash_v45.py also requires empty journal before boot write. Boot
prefix17088512bytes SHA107ccecd87078b3a57bd54eebc319325c1934dd97d07e59b1259935175bd1bb5,
FULL boot SHA755276599e6ccb4042a84a0234b1075995ea0d97fa834832450d13895e41a37c.
Recovery/dtbo hashes unchanged; userdata outside16GiB untouched. Sent adb
reboot successfully. Phone screen and real Mesa/EAGL results NOT YET KNOWN.
Wait up to8min for bounded GPU check pipeline; all-pass enables sameboot
marker then restarts backboardd once. Do NOT claim acceleration yet. Next:
ask screen/result; on returnTWRP read persisted kernel tail AND
/private/var/mobile/lemon-gpu-check.log via readonlyNBD/guestfish. Preserve
rootfs and all rollback bundles; a new boot must use new FULLboot hash above.
No Actions run launched in this installation turn. Earlier failed attempt
and exact rollback retained below as historical context.

HISTORICAL V45 INSTALL RECOVERY (2026-12-05): user approved rootfs+boot+start. First
148-range rootfs install/readback passed but final empty-journal guard FAILED;
boot was NOT flashed/rebooted. Exact148 original ranges restored and verified
(research/v45-rollback-result.txt); protected v44 boot/recovery/dtbo unchanged.
Linux fsck DOES NOT replay this Apple journal; earlier "fsck replayed" below
is incorrect. Readonly audit of original journal: offset0x82000,size0x800000,
wrapped start0x520800/end0xdca00,16 block lists/502 blocks/1792 latest home
sectors. Header+block-list+nonzero payload checksums and sequence verified;
ALL latest committed sectors already match home disk (68 coalesced reads).
Kernel journal replay returns immediately for start==end. Prepared LOCAL
checkpoint header only, no phone journal write; rebuilding fresh v2 overlay
with checkpoint BEFORE fsck/mount and an empty-journal export guard.
Original bundle and original qcow2 retained. DO NOT boot until v2 succeeds.

HISTORICAL V45 COMPLETE PACKAGE READY / NOT INSTALLED: run47518884695 BOTH build and
gpu-userspace SUCCESS on b4966966854c6a382a805e71a9367a99ed57e677. Downloaded
kernel artifact15932248047 (67041368bytes,ZIP SHA13b05ae6e6c5ac548f96db388870de20ff15b3e44523f90b0e6f22e87c1584a4)
and userspace15932815234 (5332666bytes,SHA4b98ed33b750235eae59a7169f332e71536bde1ebcab9ee9f8320178ea15cebd).
ZIP size/digest and extracted manifests verified. Userspace under
research/v45-userspace; all7 Mach-O files pass local4KiB SHA256 slot/platform/
segment checks. Every dylib dependency path matches local20H392 cache
metadata or delivered libraries (research/check_v45_framework_paths.py).
Kernel SHA41e4e49e56080048367ee764ef190195efe31f238800e1230da1238a9b280002.
Built shim/out/lemon-gpu-stage1-v45/boot-lemon-gpu-stage1-v45.img,
17088512bytes/4172blocks, SHA107ccecd87078b3a57bd54eebc319325c1934dd97d07e59b1259935175bd1bb5.
All markers/stock firmware/header/payload/RAM/loader/DTB checks pass;
5CPUs/30Hz/touch/mode8 unchanged, new lemonmesa=1 enables staged pipeline.

Phone readonly confirmed TWRP, userdata unmounted and no hfsplus recovery
driver. Prepared LOCAL qcow2 backed by READONLY tools/lemon-adb-nbd.py,
not a16GiB phone rewrite. First non-root guestfs failed due0600 /boot kernel;
resumed as WSL root, same guarded overlay/backing. No phone writes. Local
fsck replayed/repaired existing HFS hard-link metadata flags, then8 new files
installed inside overlay only (all8 destinations absent on phone snapshot).
Root/wheel ownership/libs+bins0755/plist0644, every file SHA matches artifact;
final HFS fsck reports volume OK. Full log research/v45-phone-prepare-result.txt.
Overlay /home/hadirpc/lemon-gpu-v45-phone.qcow2. Exported exact changed-sector
rollback bundle research/gpu-v45-phone-update:148 ranges,21004288bytes,
after SHA4f9b82b1c401115fe052923434becc29cfbb5c08268f718c60a01ac9f197dd2f;
before.bin and manifest retained. All offsets confined to16GiB HFS image.

Prepared research/install_gpu_v45.py (default NO FLASH; --flash writes only
reviewed ranges), research/flash_v45.py (guarded boot, no reboot). Ran only
installer default preflight: every current sector preimage and protected
partition hash matches; local rollback verified; after.bin staged to
/tmp/lemon-gpu-v45-update.bin with matching digest. READY NOT INSTALLED.
Current full boot remains v44
8203d803cca24b1260fda4d991c0dda4a48622428a7bd1d8afffc7787ce88cbe;
recovery/dtbo unchanged. No userdata/boot writes or reboot, no new Actions.
Await fresh explicit user approval for rootfs libraries/tests +v45 boot+start.
After approval: install_gpu_v45.py --flash, guarded flash_v45.py, adb reboot
ONLY if both verify. Let combined tests run up to8min; marker gates renderer,
then TWRP/read persistent kernel log AND/private/var/mobile/lemon-gpu-check.log.
Do not rerun overlay preparation over stale backing after phone boot.

V45 FIRST CI PARTIAL: run47517197861 kernel build SUCCESS (all tests passed),
gpu-userspace FAILED only while compiling new lemon-gpu-smoke.c: umbrella
IOSurface/IOSurface.h absent from iPhoneOS18.5 SDK. Real Mesa26.3.1 bluegl
(20200944bytes), gles-triangle, both EAGL libraries and eagl-test compiled,
linked and passed their existing checks. New helper/package final4KiB hash
checks not reached. Changed smoke include to IOSurface/IOSurfaceRef.h,
the SAME header used by already successfully compiled eagl-test.m.
Full failed log research/v45-userspace-ci-failed.txt. No phone I/O/install,
no boot prepared. Fix pushed b4966966854c6a382a805e71a9367a99ed57e677;
run47518884695 confirmed queued for that SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47518884695
STOP after launch; wait for user completion report, check both jobs.

V45 COMBINED MESA/IOSURFACE PREPARED: user explicitly requested combining
Mesa + IOSurface into one build and said "давай". No phone I/O/writes/reboot,
no SpringBoard investigation. Patch0047/DXB0128 builds on hardware-proven v44.
Adds IOSurface selector7e describe/import: SweetSurface retained, only wired
IOBufferMemoryDescriptor RAM, BGRA/plane0/BPE4/64byte pitch/geometry bounds.
Device/panel physical surfaces rejected; existing per-client surface handle
dedup. Imported cached RAM flushes before submits/after writes/CPU_PREP,
CPU map uses original default cache, owned BOs stay WC. No imported zeroing.
Shared window enlarged to128MiB/65 table pages, remaining256 BO/16MiB per BO
and retain-until-reboot limits unchanged; USERPTR/recycling/isolation absent.

Opt-in lemonmesa=1 only: kern_exec adds fixed DYLD_INSERT_LIBRARIES for
backboardd only, through normal bounded exec string helper/accounting. New
AMFI MAC syscall90 policy only for backboardd/eagl-test/gles-triangle/
lemon-gpu-smoke; flags73 (Apple dyld at/path/print/insert/interpose). Other
requests/feature-off return baseline ENOPOLICY. Actual local20H392 libamfi
disassembly confirms {input_flags,output_pointer} ABI (private helper
research/inspect_amfi_policy.py /amfi-policy-code.bin, never publish binary).
Apple flags source linked in gpu/COMBINED-TEST.md. No broad cs-enforcement
disable, no change to signature/hash validation or existing entitlement policy.

New GPU userspace CI job in SAME xnu.yml workflow (parallel to kernel):
Xcode16.4/macOS15intel, bison/flex/Python, Mesa source+compiler-output cache.
Builds real iOS arm64/A53 Mesa26.3.1/bluegl and EAGL shims/tests, signs4KiB;
check-ios-binaries.py validates platform/minos/subtype/segment bounds and
every SHA256 CodeDirectory slot. Only Mac SDK IOKit public header search
symlink is added (iPhoneOS SDK header fallback); linking stays iPhoneOS.
No Apple headers/binaries/firmware included in deliverable artifact.
Official91,661,844byte Mesa archive downloaded privately under ignored dl;
SHA4e4e438eac7b840a9383988cbb7c08dad8041da544b9319fc26d319fa7348961 verified,
all5 patches apply zero-fuzz. Source license notice bundled with existing
Pixel3/HakiOS notices. No HOST/fake build or pixel-skip verdict in package.

lemon-gpu-userspace artifact rootfs overlay:3dylibs under/usr/lib, binaries
lemon-gpu-smoke/lemon-gpu-check/gles-triangle/eagl-test under/usr/local/bin,
new/System/Library/LaunchDaemons/com.lemon.gpu-check.plist. Runner exits
without lemonmesa=1. With it, tests real IOConnect/map/copyin/80writes +GPU
write into shared IOSurface, then actual Mesa triangle pixels, then both
EAGL/IOSurface paths. Clears pixel-skip/force overrides. Each child bounded
120/180/180sec. Only success writes SAME boot-session UUID ready marker,
then launchctl kill SIGTERM system/com.apple.backboardd once. Shim refuses
missing/stale marker before crash counter/preferences/GL loading; donor
kill switches/crash fallback preserved. Log/private/var/mobile/lemon-gpu-check.log.
Rootfs installation NOT performed; requires fresh approval together with boot.
Install root:wheel, libs/bins0755/plist0644. Overlay must precede opt-in boot.

Host checks PASS: actual import/request+cache model,128MiB page-table/ring
model, named-policy/exec bounds/default-off/same-boot marker tests,49 CP
regression/full ARMv8 compile, all5 decoded20H392 CA hook targets, original
Mesa archive/patches, both workflow jobs/shell/plist,4KiB signing checker
positive/corrupt-code/wrong-page/arm64e/platform fixtures, runner POSIX C
compile with sysctl declaration stub. NO actual iOS userspace build or real
Mesa/IOSurface/CA result yet; next native CI validates full headers/linking.
Private logs gpu-user-v45-tests.txt,gpu-user-core-v45-tests.txt,
mesa-gates-v45-tests.txt,gpu-cp-v45-tests.txt,mesa-preflight-v45-tests.txt.
research/package_v45.py zero-fuzz/source identity across6 sources PASS.
Working XNU synced. Baselines *_v44 snapshots; new kern_exec_v45.c and
sweet_amfi_v45.c; canonical research/LemonGPU.cpp/lemon_gpu_cp.c/user.h.
Private build_gpu_stage1_v45_boot.py requires new kernel markers +lemonmesa=1,
no v45 boot built. Check BOTH jobs/artifacts/exact SHA before phone work.
Pushed5de979d0d4b6b932abc81704d0c19fc8d28f52a1; combined run47517197861
confirmed in_progress for exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47517197861
STOP after launch; user reports completion. Need BOTH build + gpu-userspace
jobs successful before preparing complete phone installation.
Phone last TWRP/v44 full boot8203d803cca24b1260fda4d991c0dda4a48622428a7bd1d8afffc7787ce88cbe.

V44 HARDWARE SELFTEST SUCCESS: user returned TWRP, read-only read_v44_log.py
saved research/lemon-v44-log.bin/.txt (133485bytes/flush15), NEW USER log.
No panic(. Prior CP checkpoints1f, PAS auth and64x64 offscreen result7 pass.
USER tables ready1, VA40000000/size04000000,135168bytes retained.
Real IOBufferMemoryDescriptor BOs: IB40000000/output40001000,4096bytes each.
Actual80 indirect GPU MEM_WRITEs/output checks/queue fence checks/ring wrap/
handle-close selftest PASS. Development msm API published. This verifies
the C++ BO creation/submission helpers and C backend on actual A610, NOT yet
a userspace IOConnectMapMemory/copyin boundary or Mesa shader render.
No new Actions/phone writes/reboot. Phone TWRP/v44 full boot
8203d803cca24b1260fda4d991c0dda4a48622428a7bd1d8afffc7787ce88cbe.

Next: real userspace API smoke test + Mesa offscreen rendering; then imports/
IOSurface/display integration and activation. Keep MesaSubmissionReady=false
until those are verified. Preserve developer limits/retention documented below.
User explicitly said ignore SpringBoard; do not investigate it now.

V44 FLASHED AND REBOOT REQUESTED: user answered "да" to flash AND start.
research/flash_v44.py passed previous full v43 boot, target/size and protected
hash guards. Wrote17088512bytes/4172blocks, readback prefix matches image
5a1e732b0c0c2aadb2ae117e8287442b8aa1ec396335416560b0d143f144d6e0.
Full boot SHA8203d803cca24b1260fda4d991c0dda4a48622428a7bd1d8afffc7787ce88cbe.
Recovery/dtbo unchanged, userdata not written. adb reboot returned0. Await
hardware observation/new log: clocks plus2-3minutes then TWRP, or panic photo.
Private result research/v44-flash-result.txt. No new Actions launched.

V44 READY, NOT FLASHED: run47512498182 SUCCESS, all steps passed, exact
SHA36b2f14f3c2edbf6f42f62933d14738a6d2f298f. Kernel artifact15929428895
ZIP67025464bytes/digest d692efa58e49df09be3bda2729ab145342fcb806814096f39107bc43872125f1
verified, extracted only kernel/SHA256SUMS; kernel manifest SHA matches
552d3c5027db2db1f6382b35a5e6a057b2de09e31ef7ee9d1ae1493673e160ff.
Built shim/out/lemon-gpu-stage1-v44/boot-lemon-gpu-stage1-v44.img,
17088512bytes/4172blocks, SHA5a1e732b0c0c2aadb2ae117e8287442b8aa1ec396335416560b0d143f144d6e0.
New USER/IB selftest markers, stock firmware, header/payload/RAM/loader/DTB
checks PASS,5CPUs/30Hz/touch/mode8 unchanged. No real new API result yet.
Prepared guarded research/flash_v44.py; NOT executed. Read-only phone checks:
recovery, boot/dev/sde49/134217728, prior full v43 boot
b9811dc2997fab8b48688fb9cde5084c416d259fa44ab1a701fcb3ef423c0527;
recovery/dtbo unchanged. No writes/reboot. Await fresh approval for flash AND
start, then run2-3minutes after clocks and return TWRP/read_v44_log.py; verify
new log USER tables/BOs/selftest80/PASS/publication, faults/cleanup if failed.
SpringBoard ignored per user; no UI acceleration or rootfs changes.

V44 DEVELOPMENT MSM API PREPARED: user explicitly said ignore SpringBoard,
continue GPU work. No SpringBoard analysis/changes, no phone I/O. Patch0046
(DXB0127) extends CP backend and LemonGPU service. Exact existing Pixel3 MIT
blue_gpu_uapi.h copied unchanged to IOKit (source/license gpu/pixel3); NO
donor A630 power/GMU/MMIO configuration imported.

New serialized shared GPU VA40000000..43ffffff (below bit31; leave verified
TCR/SCTLR untouched),33 contiguous private table pages, rootL1[1],32L3s.
Existing firmware/ring/private mappings preserved. BOs from wired4KiB
IOBufferMemoryDescriptor WC, physical segments verified<36bit.256 retained
BOs/64MiB total/16MiB per BO; per-client handles/maps, no freeing/reuse until
reboot, including failed mapping/TLB/submission. No GPU process isolation:
shared development window, raw IBs trusted as in donor, not production ABI.
GEM_NEW/INFO/CLOSE, CPU_PREP/FINI, synchronous GEM_SUBMIT, WAIT_FENCE,
MADVISE/queue NEW/CLOSE implemented. copyin arrays, exact sizes, handles,
IB ranges/flags/RO checks; GPU command tail flushes/four seq words verified.
Ring writes only after idle, indices modulo1024, bounded100ms then stop.
Queue seq numbers local to client/queue, no queue-id reuse. Imports/userptr,
IOSurface/display sharing, SET_PARAM/query extras and real Mesa render remain
unfinished. MesaSubmissionReady=false; no EAGL/library/system activation.

Service startup now allocates2 BOs and performs80 indirect MEM_WRITEs with
output/fence checks and ring wrap before publishing development type0.
Diagnostic typef610/selector0 preserved. Hardware result PENDING. New logs
LEMON GPU USER begin/BO addresses/failure iteration or selftest80 PASS.

Host checks PASS: actual C++ request code with IOKit/backend doubles; actual
user table/ring functions with independent4KiB walk/PM4 model (including2MiB
table boundary, RO PTE,80 IBs/wrap/fences, bounds, contiguous allocation and
TLB/timeout/fence failure retention); old49 CP scenarios and actual full CP
ARMv8.0 compile. These are models, not real IOKit/GPU proof. Private logs
research/gpu-user-v44-tests.txt,gpu-user-core-v44-tests.txt,gpu-cp-v44-tests.txt.
research/package_v44.py zero-fuzz/source identity and workflow checks PASS.
Canonical private research/lemon_gpu_cp.c,LemonGPU.cpp,lemon_gpu_user.h;
working XNU synchronized. Baselines lemon_gpu_cp_v43.c,LemonGPU_v43.cpp.
Private build_gpu_stage1_v44_boot.py prepared, requires new API markers;
no boot built. Full IOKit signatures checked against local headers, actual
macOS full build is next validation. Pushed36b2f14f3c2edbf6f42f62933d14738a6d2f298f;
run47512498182 confirmed in_progress for exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47512498182
STOP after launch; wait for user completion report. No phone flash/start.
Phone last TWRP/v43 full boot b9811dc2997fab8b48688fb9cde5084c416d259fa44ab1a701fcb3ef423c0527.

V43 HARDWARE DRAW SUCCESS: user returned TWRP, read-only read_v43_log.py
saved research/lemon-v43-log.bin/.txt (136947bytes/flush17). NEW mode8 log,
no panic(. CP checkpoints1f/executed1, no CP/SMMU faults. Metadata PA102de1000
passed cache-attribute change: prior physical-width panic fixed on hardware.
PAS13 query answer1; INIT201 rc0/answer0/retries2, MEM202 rc0/answer0,
AUTH205 rc0/answer0/retries1. Reserved55a15000/2000 stock ZAP. Secure-mode
RPTR/WPTR14; offscreen-2D de/de, idle1, CP errors0/FSR400(no fault)/GFSR0.
ALL4096pixels matched: bad_pixels0, firstffff8000/centerff00ff00; fences
a6100001/a6100002/a6100003/a6100004. result7. LemonGPU diagnostic published.
Real authenticated normal-mode A610 offscreen rendering is now proven;
NOT Mesa submission, IOSurface/display sharing or UI acceleration. Full GPU
stage remains incomplete: BO/map/submit/fences API and userspace integration.
No new Actions/phone writes/reboot this turn.

Separate userspace issue: SpringBoard SIGSEGV PC0/FAR0 three times (PIDs
26/276/292), identical LR1ded7c58c/backtrace, restarts. driverkitd SIGKILL
namespace1/code7. Do not equate this with kernel panic or claim GPU cause.
Next diagnose SpringBoard stack against correct dyld symbols; implement full
submission ABI before activation. Phone TWRP/v43 full boot
b9811dc2997fab8b48688fb9cde5084c416d259fa44ab1a701fcb3ef423c0527.

V43 FLASHED AND REBOOT REQUESTED: user answered "да" to explicit flash AND
start question. research/flash_v43.py passed previous full v42 boot SHA,
target/size, exact image SHA/size, recovery/dtbo guards; wrote17088512bytes/
4172blocks, readback prefix matches49484655957fe2a075d6d4e231575b893dfd1930b672bcf5c56c8b7cdacb4a66.
New full boot SHA b9811dc2997fab8b48688fb9cde5084c416d259fa44ab1a701fcb3ef423c0527.
Recovery/dtbo unchanged, no userdata write. adb reboot returned0. Await
hardware observation (panic photo if any; otherwise clock screen plus2-3min,
then TWRP/log extraction). No proven PAS/draw result yet. Private flash result
research/v43-flash-result.txt. No Actions launched this turn.

V43 READY, NOT FLASHED: run47509247451 SUCCESS on exact SHA
e4bc0dfc441ab8d1d5aa2c5633ab9fcd2a6c12c4, all steps passed including actual
cache-sync width test. xnu-kernel artifact15928651196 ZIP66994355bytes/digest
b10378d6a063e67100c36ded9598e382dfd225de3716c74a5a283685e5e1dae3 verified;
kernel/SHA256SUMS extracted to xnu/out-gpu-stage1-v43-kernel; kernel SHA
c0acad16336afb1f9e34e52da746c54cd52f0a83c993dcf1701debca4f023978.
research/build_gpu_stage1_v43_boot.py built
shim/out/lemon-gpu-stage1-v43/boot-lemon-gpu-stage1-v43.img,17088512bytes,
4172blocks, SHA49484655957fe2a075d6d4e231575b893dfd1930b672bcf5c56c8b7cdacb4a66.
New kernel markers, stock firmware, header/payload/RAM/loader/DTB checks pass;
same5CPUs/30Hz/touch/mode8. Actual hardware fix/PAS/draw still unverified.
Phone confirmed recovery, /dev/block/sde49/134217728, current full v42 boot
c435a4f719e854d03b73d208035ab7ef7f6e694bf7a39398e7addee75452dcfa,
recovery/dtbo hashes unchanged. No writes/reboot. Prepared guarded private
research/flash_v43.py; NOT executed. Need fresh user approval to flash AND
start, then inspect panic photo or persistent log after2-3minutes/return TWRP.

V42 PANIC ROOT CAUSE / V43 FIX PREPARED: user photo shows
phystokv_range: Illegal PA0x2dbf000 with RAM base0x100000000/size0x2fe00000.
Returned TWRP, read-only research/read_v42_log.py read log tail successfully,
but contents are OLD v41 (129747bytes/flush12, no stage1). V42 panicked before
new persistent flush; DO NOT treat the old CP success as v42 evidence.
Private research/symbolicate_v42_panic.py resolved photo addresses against
exact v42 kernel symbols (zero slide/kernel text base matches):
007ac2668 phystokv_range.cold.1+48,0074232a8 flush_dcache+78,
00741b3ec pmap_set_cache_attributes_internal+16c,00790bb2c ls_zap+38c.
Actual pmap_sync_page_attributes_phys uses `(vm_offset_t)(pp<<PAGE_SHIFT)`;
ppnum_t is uint32_t, so shift truncates above4GiB before cast. New metadata
cache-attribute change invokes this existing kernel defect. No actual ZAP
authentication/draw result can be inferred from this panic.

Patch0045 (DXB0126) moves the vm_offset_t cast BEFORE shift; no check bypass,
GPU sequencing or crypto changes. tools/test-lemon-cache-sync.py compiles
actual helper with ASan/UBSan, reproduces old0x102dbf000->0x2dbf000 loss,
verifies8 addresses including4GiB boundary/36bit-range. PASS; patch applies
with zero fuzz, workflow/YAML/shell checks pass. No hardware cache test yet.
Phone remains TWRP/v42; no writes/reboot this turn. Push once/start new build
then stop. Next CI success prepare v43 boot (same mode8, use new exact kernel),
fresh user approval before flash/start. Expected previous full v42 boot SHA
c435a4f719e854d03b73d208035ab7ef7f6e694bf7a39398e7addee75452dcfa.
Fix pushed e4bc0dfc441ab8d1d5aa2c5633ab9fcd2a6c12c4; run47509247451
confirmed queued for exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47509247451
STOP after launch; wait for user completion report.

V42 REBOOT REQUESTED: user explicitly instructed "ну чё ждешь перезапускай".
adb reboot returned0 after verified flash. Await boot observation; no claim
of PAS/draw success until persistent log read. Let phone run2-3minutes after
clock screen (if it appears), then user returns TWRP for tail-log extraction.

V42 FLASHED, NOT REBOOTED: user explicitly said "прошивай" after connecting
TWRP. research/flash_v42.py verified exact image size/hash, prior full v41
boot hash, boot target/dev/sde49 and134217728bytes, recovery/dtbo hashes.
Wrote17088512bytes/4172blocks; boot prefix SHA matches image
753b067918331a77cc16a517dff445d2741f70ccead7118e934e55cfca0c9827.
New full boot SHA c435a4f719e854d03b73d208035ab7ef7f6e694bf7a39398e7addee75452dcfa.
Recovery/dtbo unchanged; userdata not touched. Private result
research/v42-flash-result.txt. Remains TWRP, no reboot performed (announced
flash only). Await user launch instruction; then clock/use2-3minutes,
return TWRP/read tail log to verify actual PAS/draw result. No Actions launched.

V42 READY, NOT FLASHED: run47507256919 SUCCESS, all steps passed, exact
SHA953cbf3e30290fee1f0a55bfb391842d3eead63e. Downloaded xnu-kernel artifact
15926644547, ZIP66996959bytes/digest65fefa59af99efe84e761a63de5aedd080966de12374d545c07a251f0c233415
verified, extracted only kernel and SHA256SUMS. Kernel hash matches manifest:
1e4a47014dac8c2f363f4ce8f6dcb50ee03fe3d65f1cd30f690f0454f75155b7.
Built shim/out/lemon-gpu-stage1/boot-lemon-gpu-stage1-v42.img,17088512bytes,
4172blocks, SHA753b067918331a77cc16a517dff445d2741f70ccead7118e934e55cfca0c9827.
Builder passed guarded new kernel markers/firmware identities, header-v2,
payload/RAM bounds, unchanged loader/DTB,5CPUs/30Hz/touch and mode8. Updated
private mkbootimg path to existing ../Redmi9T-GitHub-Handoff/tools/mkbootimg.py
(old ../Redmi9T-Native-Linux/tools path absent). Result saved privately
research/v42-boot-build-result.txt. No actual GPU protected/draw result yet.

Prepared research/flash_v42.py with exact image size/hash, expected previous
full v41 boot3bfd13a729da0cf238e42748652afca42ac42157d25ff87792c6f6da1f3cae1f,
boot target/size and recovery/dtbo guards; NOT executed. ADB devices list empty
in this turn. No phone writes/reboot. Need user USB/TWRP connection and fresh
approval for flash/start; after approval guarded flash then reboot, wait for
clock screen/use2-3minutes, return TWRP and read tail log to check PAS result,
secure-mode command, fences/pixels/result7 and diagnostic publication.

Run47506565161 FAILED before compilation: staging Python lacks tarfile's
extractall(filter=...) keyword. User requested fix. Replaced bulk extraction
with extractfile/read/write for regular files only, rejecting absolute and
parent paths; pinned archive SHA256 remains checked before any target writes.
No source/firmware/kernel changes. Actual offline staging test rerun with
tarfile.extract/extractall explicitly disabled via sitecustomize and network
tools blocked: all30 output files byte-identical to working baseline;
duplicate/corrupt archive rejection and non-SWEET skip pass. Shell/YAML/
workflow checks pass. No actual old Python runtime available locally; path
uses long-established pathlib/tarfile APIs only. No phone I/O.
Pushed953cbf3e30290fee1f0a55bfb391842d3eead63e; run47507256919 confirmed
in_progress for that SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47507256919
STOP after launch; wait for user completion report.

BearSSL OFFLINE FIX: attempt2 of47504384746 also failed BEFORE compilation
with upstream HTTP502/RPC disconnect. User requested fixing/removing download.
Stored only the30 required BearSSL source/license files in
xnu/patches/bearssl/source.tar.gz (134490bytes), SHA256
457afd5a2c030d1571fdcf192d46305d56c1e5c5fcfada118835efea9cf94daf.
Recovered from previously pinned sources: every file matches between saved
/home/hadirpc/lemon-v23-xnu and lemon-gpu-probe-xnu (v41-tested) trees.
Reversed only inner.h kernel include adaptation before archiving; staging
reapplies it exactly. Original MIT license retained in archive and adjacent
LICENSE.txt. README records provenance and pin7bea48e5e850ab4cafbe68d3765cdaba13a86d6f.
New stage script verifies SHA256 and extracts local archive; no Git/network.
Workflow copies bearssl directory alongside staging script. No crypto code,
version or v42 GPU changes. research/check_bearssl_offline.py ran actual
script in copied CI layout with git/curl/wget blocked: all30 output files
byte-identical to prior working baseline, existing target/corrupt archive
rejected, non-SWEET skipped. Shell/YAML/cache checks pass. No phone I/O.
Pushed38e7ea25f2c9374a1589d989dd4d77cf68a1c807; run47506565161 confirmed
in_progress for exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47506565161
STOP after launch; user reports completion. No phone writes/start.

Run47504384746 attempt1 FAILED BEFORE compilation: official BearSSL git
server returned HTTP502 in0020-stage-bearssl.sh. Buildtree packaging failed
secondarily because generated headers/build directory did not exist yet.
Full log research/v42-third-ci-failed.txt. No new compiler result; no kernel
or boot. Reran failed job with gh run rerun --failed; API confirmed queued
on same run47504384746/SHA bb66d6b52fdbee1f036992f273f8ddf529f93fe9.
No code changes/push/new workflow dispatch; phone untouched. STOP and wait
for user completion report again.

Run47502064554 FAILED at Build: stage1.c lacked declarations of
pmap_set_cache_attributes and pmap_cache_attributes in BSD's exported pmap.h.
Checked original osfmk/vm/pmap.h and ARM implementations: void(ppnum_t,
unsigned int) and unsigned int(ppnum_t). Added matching private externs,
as already used for pmap_find_phys. No other compiler errors in full log
research/v42-retry-ci-failed.txt. Actual stage1 ASan/UBSan and real SMCCC
ARMv8.0 compile pass again; patch/ADT packaging checks pass. No phone I/O,
no boot prepared. Fix pushed bb66d6b52fdbee1f036992f273f8ddf529f93fe9;
run47504384746 confirmed queued for that SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47504384746
STOP after launch; wait for user completion report, no phone writes/start.

Run47500387029 FAILED at Build: stage1.c and CP.c could not resolve
<bsd/dev/lemon_gpu_stage1.h>. The header is local to both sources, so changed
both includes to "lemon_gpu_stage1.h" and adjusted host include stripping.
Full failed log saved privately research/v42-ci-failed.txt; no other compiler
errors found. No usable v42 kernel/boot and no phone I/O. Repeated actual
stage1/CP ASan/UBSan and ARMv8.0 compiles PASS, patch/source identity and ADT
packaging check PASS. Fix pushed as e22ce9ab9f4c1fe5898fbcb5d014b5e9326c1ef2;
new run47502064554 confirmed queued for that SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47502064554
STOP after launch; wait for user completion report. Phone remains untouched.

User resumed with "продолжи". Patch0044 stages as DXB0125 and adds opt-in
lemongpu=8; mode7/v41 remains the hardware baseline. No phone access, flash,
reboot or userdata writes during this turn. Phone last known TWRP/v41.

Actual stage1 C now passes host ASan/UBSan tests: SCM transport/result denial,
bounded resume/busy handling, exact ELF/DT layout, metadata retention,
independent PM4/2D model with four fences and all4096 pixels, plus29 fault/
boundary scenarios. Actual fixed-register SMCCC code cross-compiles ARMv8.0.
Existing CP49-scenario regression plus mode8 publication/cleanup guards and
outer power gating tests pass; actual CP/probe ARMv8.0 compilation passes.
These are MODELS/compile checks, NOT real ZAP authentication or GPU rendering.

Private research/check_v42_package.py verifies patch0044 with zero fuzz and
exact tested source identity, SQE/ZAP hashes, relocated reserved region,
ADT round-trip/baseline preservation and payload bounds. It uses old v41 kernel
as layout fixture ONLY; no v42 boot built and no kernel-marker bypass.
research/build_gpu_stage1_v42_boot.py requires the new CI kernel under
xnu/out-gpu-stage1-kernel; embeds private stock ZAP into/lemon-gpu and selects
mode8. Existing5CPUs/30Hz/touch/loader/DTB/RAM retained.

LemonGPU is a read-only diagnostic service (typef610/selector0,16u32),
published only after real stage1 result7; MesaSubmissionReady=false and
msm type0 rejected. Explicit IOPlatformExpert header added after checking
real XNU declarations. Full macOS C++/kernel build remains CI validation.
No BO allocation/mapping/submission ABI, Mesa integration, IOSurface sharing,
or UI acceleration implemented. Requested full driver stage remains unfinished.

Private logs: research/gpu-stage1-tests.txt, gpu-cp-v42-tests.txt,
gpu-gate-v42-tests.txt, gpu-package-v42-tests.txt. Workflow/cache checks pass.
Committed/pushed de149bab8e636cd8d4b2af61afc94ab09b4b4b42. Exactly one push
triggered Actions47500387029, confirmed in_progress for that exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/47500387029
STOP here as requested; user will report completion. No dispatch or phone I/O.
After CI success download/verify new kernel and build v42; explicit fresh
approval required before each phone flash/start. Hardware must establish
PAS/normal-mode/pixel proof before proceeding with the full submission ABI.
Above4G metadata acceptance and actual A610 blit remain hardware unknowns.

### HISTORICAL STOP / UNTESTED WIP, SUPERSEDED ABOVE (2026-11-22)

User explicitly said "останови". STOP until user resumes. No new Actions,
push, phone writes or reboot in this implementation turn. Phone last TWRP/v41.
The already verified v41 combined CP block remains the hardware baseline.

New requested stage1 = protected mode + first A610 draw + LemonGPU interface.
UNFINISHED private sources research/lemon_gpu_stage1.c/.h implement exact
stock ZAP metadata validation, PAS13 SMC64 query/init/mem_setup/auth, bounded
interrupt/busy handling, private Normal NC metadata retained, reserved code
copy/readback, CP_SET_SECURE_MODE0 and fixed64x64 two-rectangle blit with
four GPU fences/every-pixel verification. These modules HAVE NOT BEEN TESTED
OR COMPILED YET. No hardware secure-mode/draw result. Need independent SCM/
ELF/PM4/blitter model, fault cases and full ARM compile before any CI.

Read-only TWRP DT verified reserved-memory/gpu_region@55A15000 compatible
removed-dma-pool,no-map,phandle186,reg base55a15000 size2000. Stock private
a610_zap.mdt6860,b02=2096,ELF3phdrs: codePT_LOAD paddr5000,filesz=memsz2096,
flags08000007(relocatable),hash6712+header148. Relocate code to real reserved
region, never physical5000. Source metadata allocated dedicated8KiB contiguous
Normal NC via pmap attrs, can be above4G (SMC64); hardware acceptance unknown.
No direct SECVID_TRUST fallback, no assumed success after any SCM error.
PAS shutdown only after successful own INIT_IMAGE and caller CP halt/unroute.

Verified Mesa25.0.7 release archive SHA592272df3cf01e85e7db300c449df5061092574d099da275d19e97ef0510f8a6
downloaded privately, selected source files research/mesa-stage1, manifest.
research/fetch_stage1_mesa.py uses verified archive after Gitiles tag404.
A610 one CCU,sysmem color offset10000=>RB_CCU08000000,PC_MODEf/POWER0,
TPL1/GRAS/SP_CHICKEN/HLSQ magic0,UCHE_CLIENT_PF4 at e19 (corrected guessed
e0a before tests; e0a is high trap-base). Never copy A630 magic or2CCUs.
Module emits fixed linear BGRA64x64/256pitch into private GPUVA2000c000,
orange full image/green32x32 center, no framebuffer mapping. Verify all
registers/packets against pinned Mesa/XML; no claim image works yet.

research/integrate_stage1.py already modified working XNU and private CP:
new mode8 extends outer power/memory gates; mode7 keeps v41. CP image pages
c000..ffff mapped RW/NX in mode8,16KiB canary; existing code RO+X/ring RO+NX
preserved. Bounded ring1024words with overflow rejection; stage1 callback
only after CP marker proof. On stage result7/live context keeps GPU and tries
LemonGPUStart; otherwise existing halt/unroute/disable then own PAS shutdown.
Private lemon_gpu_cp_v41.c/lemon_gpu_v41.c and bsd-conf-files-v41/
iokit-conf-files-v41 snapshots are previous baselines. Current private
lemon_gpu_cp.c,lemon_gpu_v42.c and working tree carry WIP. Existing CP test
49cases + mode8 publication/failure gate stubs PASS; ARM full CP compile PASS
(research/gpu-cp-v42-tests.txt). Outer mode8 gate test PASS
(research/gpu-gate-v42-tests.txt). These DO NOT TEST actual stage1 module.

research/LemonGPU.cpp copied to working iokit/Kernel/arm/LemonGPU.cpp, NOT
COMPILED. Read-only diagnostic service, typef610/selector0 ->16u32 status,
published only after stage result7. Explicit MesaSubmissionReady=false;
rejects msm type0. No BO allocation/mapping or Mesa command submission ABI
implemented yet. This is a diagnostic foundation, NOT completed requested
stage1 driver. Need remaining real BO/submit user-client work after rendering
is established; do not claim full LemonGPU/MSM interface from this stub.

Tracked WIP modifications ONLY tools/test-lemon-gpu-cp.py and
tools/test-lemon-gpu-probe.py, left uncommitted intentionally. Working XNU
bsd/conf/files and iokit/conf/files append stage1 C/service CPP. No new public
patch0044, workflow staging/test, v42 boot builder or CI launched. Next resume:
test/audit actual stage1 module first, resolve failures, package all sources
and gated diagnostics into reviewable patch/build; preserve v41 regression.
Before any push/Actions respect user resume, and stop after Actions launch
per preference; explicit approval required for each phone flash/start.

### V41 HARDWARE SUCCESS: COMBINED BLOCK1 COMPLETE (2026-11-22)

User returned TWRP. Read-only research/read_v41_log.py saved private
lemon-v41-log.bin/.txt:129747bytes/flush12. Actual hardware FULL SUCCESS:
LEMON GPU CP: combined checkpoints=0x1f expected=0x1f
LEMON GPU CP: executed=1 marker=0x600df00d scratch=0xcafe6101
Final stepMEM_WRITE,RPTR12/WPTR12 (hex18dwords),STATUS1 idle,
HW_FAULT0,CP_INT0,INT0,FSR400/Format2/faults0,GFSR0. Thus actual owned
SMMU translation, SQE instruction fetch, ME_INIT and GPU memory write/scratch
proof passed. No longer merely a host model or register-readback checkpoint.
Old FAR381508282486/syndrome50004 unchanged with no fault bits: stale state.
No secure-mode switch, graphics draw, GPU user client or UI acceleration yet.

Cleanup halted1/unrouted1/disabled1/restored0,77824bytes retained. Old initially
invalid S2CR4a20ff restoration still reads0; separate reporting correct, owned
SMR0 and SCTLR0 confirmed. All referenced memory retained until reboot, no
unsafe free.5/5CPUs SGI,power stage5,core config all pass; memory-prep PA102d9c000,
CP table PA102db1000. SpringBoard/backboardd exec found,no panic( found.
No phone writes/reboot or Actions during log read. Phone TWRP/v41, full boot
SHA3bfd13a729da0cf238e42748652afca42ac42157d25ff87792c6f6da1f3cae1f.

User-authorized combined block1 is now COMPLETE. Next separate block2:
proper A610 protected-mode/ZAP requirements + first real draw, then driver
service and Mesa/CA. Do not claim Metal or interface acceleration from CP
memory-write proof. Apollo review above is a candidate source, no production
donor code imported. Stop here and report concrete hardware success.

### V41 FLASHED; REBOOT REQUESTED, AWAIT HARDWARE LOG (2026-11-22)

User explicitly approved flash/start with "да". research/flash_v41.py passed
previous full v40 boot SHA, exact target/size and protected hashes.
Wrote17055744bytes/4164blocks. Prefix readback matches image SHA256
938a8c0284262532afc519dc899e14c6a160fe79a5820b68967751ac3d4265a3.
Full v41 boot SHA256
3bfd13a729da0cf238e42748652afca42ac42157d25ff87792c6f6da1f3cae1f.
Recovery/dtbo unchanged; flash script did not write userdata. Separate adb
reboot completed successfully. Hardware result UNKNOWN. User waits20-30sec
after lock-screen clocks appear then returns TWRP; if no clocks within3min,
returns recovery anyway. Adapt research/read_v40_log.py output names to v41,
read persistent log without writes. Check RO+X permission marker, PF/IND at
SQE start, combined checkpoint mask1f/executed marker+scratch, ME_INIT/WPTR,
faults and cleanup halt/unroute/disable/restored. No new Actions. Do not
claim combined block1 complete until actual GPU write proof.

### V41 BUILD SUCCESS; BOOT READY, AWAIT FLASH APPROVAL (2026-11-22)

User reported completion. gh confirms run44955375967 SUCCESS at
efc4b59d4295f6739788d0e7e51683ce53db6533. Kernel artifact14727458177,
66872534-byte ZIP verified SHA256
a32273865f4303c0b3b6623a7b3eaef7eeca3aaeaf83b3ef39543c18d4709c0d.
research/download_v41.py extracted kernel/SHA256SUMS only; signed JSON removed.
xnu/out-gpu-cp-exec-kernel/kernel.development.sweet ARM64 Mach-O and
SHA256SUMS verified; kernel SHA256
8ce75015251093f366c4923ab62a5ba4e64d552d6019383c8f3a3a97ffd8b489.
research/build_gpu_cp_exec_v41_boot.py passed permission/cleanup/combined
markers and firmware/ADT/layout/RAM/DTB checks. Image
shim/out/lemon-gpu-cp-exec/boot-lemon-gpu-cp-exec-v41.img,
17055744bytes/4164blocks SHA256
938a8c0284262532afc519dc899e14c6a160fe79a5820b68967751ac3d4265a3.
research/flash_v41.py prepared/compiled, NOT EXECUTED; previous full v40 boot
SHA8c227733a7d7149470fcfc4303195ddc3de4c9965de4e91c0894503063c452b4,
exact target/size, protected recovery/dtbo and prefix readback checks retained.
ADB recovery visible. No phone write/reboot or new Actions. Await explicit
flash/start approval; combined block1 hardware proof still incomplete.

### V41 ACTIONS STARTED; STOPPED (2026-11-22)

Pushed efc4b59d4295f6739788d0e7e51683ce53db6533 to fork/lemon-bringup.
gh confirmed run44955375967 in_progress at exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44955375967
STOP after launch per user preference; await completion report. No phone
writes/reboot, artifacts downloaded or v41 boot built. Phone last TWRP/v40.
Then verify CI/artifact, use private v41 builder below and request explicit
flash/start confirmation. Combined block1 still incomplete until GPU proof.

### V40 HARDWARE LOG; V41 FIX READY FOR COMBINED-BLOCK CI (2026-11-22)

User returned TWRP. Read-only research/read_v40_log.py saved private
lemon-v40-log.bin/.txt:130661bytes/flush17.5/5CPU SGI,power stage5, memory
prep PA102dbd000,core-config all pass. SCTLR0127 fullmask11f7 PASS; new TTBR
PA102dd2000, S2CR0,SMR80010000, SQE/RB/base controls readbacks pass. SQE1
accepted, combined checkpoints7 (context/route/SQE). Then instruction fetch
at firmware VA20000000 fails permission: FSR408 (Format400+PF8), FAR20000000,
FSYNR050043 (IND1/WNR0),CP_INT80,GFSR0,RPTR0/WPTR0,STATUS1. ME_INIT was
not submitted because live guard detected fault before WPTR. executed0,
marker11111111 untouched/scratch0. No successful instruction/command/DMA
proof. SpringBoard/backboardd exec present, no panic( found.

Cleanup halted1; owned SMR successfully restored0. Saved S2CR4a20ff requested
but read0, causing old combined restored/unroute verdict false and disabled0.
77824bytes retained as intended. Returned recovery since then, phone TWRP/v40.
No flash/reboot/Actions while reading log; boot full SHA recorded below.

Continuing user's combined-block1 objective, patch0043/workflow0124 fixes
SQE PTE permissions: ONLY code8pages RO+X, ring RO+NX/data RW+NX, guards/tables
unmapped. All code had PXN+UXN set in v40; instruction fetch now explicitly
modeled. Updated test fails against originalv40 at positive executed assertion,
passes actual fixed module49 scenarios under ASan/UBSan + ARMv8.0 compile.
Private logs gpu-cp-v41-before.txt (expected failure),gpu-cp-v41-tests.txt.
New cases force execute fault and reproduce ignored saved S2CR restore.

Cleanup separates inactive S2CR restoration from actual unroute: verify owned
SMR invalid and scan every other route before disabling halted context; still
report restored0 if old S2CR rejected, never free referenced memory or touch
foreign routes. No new MMIO registers/secure-mode changes. Complete combined
ME_INIT/memory marker proof remains required; hardware fix not tested yet.

research/package_v41.py checks zero-fuzz patch equals tested source; YAML/
all shell/pinned edits and diff check pass. Private lemon_gpu_cp_v40.c is old
baseline, current lemon_gpu_cp.c and working XNU CP source nowv41.
research/build_gpu_cp_exec_v41_boot.py expects
xnu/out-gpu-cp-exec-kernel/kernel.development.sweet, requires RO+X/cleanup
and combined markers, same firmware/ADT/layout checks. Output
shim/out/lemon-gpu-cp-exec/boot-lemon-gpu-cp-exec-v41.img, not built yet.
Next push one v41 Actions run then STOP per preference; no flash until later
explicit approval. No Apollo donor production code imported.

### V40 FLASHED; REBOOT REQUESTED, AWAIT COMBINED HARDWARE LOG (2026-11-22)

User explicitly approved flash/start with "да". research/flash_v40.py passed
previous full v39 boot SHA, exact target/size and recovery/dtbo checks.
Wrote17055744bytes/4164blocks. Prefix readback matches image SHA256
36b51ab745f9398dbaf07e9844914dcdc76ed95cf85ea234d633af4f5d3e2997.
Full v40 boot SHA256
8c227733a7d7149470fcfc4303195ddc3de4c9965de4e91c0894503063c452b4.
Recovery/dtbo unchanged; flash script did not write userdata. Separate adb
reboot completed successfully. Hardware result UNKNOWN. User instruction:
after iOS lock-screen clocks appear, wait20-30sec then return TWRP; if no
clock screen within3min, return TWRP anyway. Adapt read_v39_log.py output
names to v40 and read persistent log without writes. Key: SCTLR0127 full
mask11f7, combined checkpoints expected1f, final step, executed, GPU marker/
scratch, SMMU/global/CP faults and halt/unroute/disable cleanup. No new Actions.
Do not infer GPU DMA/execution from successful iOS boot alone.

### V40 BUILD SUCCESS; COMBINED BOOT READY, AWAIT FLASH APPROVAL (2026-11-22)

User reported completion. gh confirms run44953230197 SUCCESS at
3a3d33524352434627289680da0244dd06ab0307. Kernel artifact14727255223,
66871551-byte ZIP verified SHA256
94d7eee93e7fd2110e0ddb24d56d451b6578c6aadf71ecf53b8a24917d5fff5b.
research/download_v40.py extracted kernel/SHA256SUMS only; signed JSON removed.
xnu/out-gpu-cp-combined-kernel/kernel.development.sweet ARM64 Mach-O and
SHA256SUMS verified; kernel SHA256
a95fd5fa1c21401842db0a6b3f0e27cb63f3a41cb1975c89293b55116130fa0a.
research/build_gpu_cp_combined_v40_boot.py passed combined/checkpoint and
existing markers, exact stock SQE/ADT/layout/RAM/DTB/touch checks. Image
shim/out/lemon-gpu-cp-combined/boot-lemon-gpu-cp-combined-v40.img,
17055744bytes/4164blocks SHA256
36b51ab745f9398dbaf07e9844914dcdc76ed95cf85ea234d633af4f5d3e2997.
research/flash_v40.py prepared/compiled, NOT EXECUTED; previous full v39 boot
SHA3549b1784e291e1f9a94570ea97b5c517f88f663f29c475fd775bf8032beeebd,
exact target/size, protected recovery/dtbo and prefix readback checks retained.
ADB recovery visible. No phone write/reboot or new Actions. Await explicit
flash/start approval. Combined hardware outcome still unknown.

### APOLLO FORK REVIEW ONLY (2026-11-22)

User requested assessment of aTechGeekDev/ios-apollo branch
claude/awesome-einstein-qskxih. Resolved exact SHA
a4e3579354cf111e99213289004950cbf27146b9. Reviewed tree and selected README,
kernel patches0097/0098/0100/0101/0102/0104/0105/0112/0163/0170/0174/0179,
Mesa build/DRM shim, CA loader, GPU test, Metal/Metal2 README/ABI/fetch scripts.
Private copies under research/apollo-review; no donor files imported into
production, no implementation changes, Actions or phone access. V40 launch
below remains pending user completion report; did not poll it for this task.

Target is Mi10T/SM8250/Adreno650, not SM6115/A610. Useful donor candidates:
0112 SweetGPU IOKit GEM/BO mapping, real GPU-written fences and submissions;
0170 SweetAccelerator NativeAdreno ABI for Turnip (BO/import/map/submit/wait);
userland/mesa25.0.7 freedreno Darwin shim and CA loader with service wait/
software fallback; later0163 recovery/0174 watchdog and0179 map/cache-call
instrumentation. Watchdog recovery treats old fences as passed; do not import
this as proof failed work completed. Port loss/error semantics deliberately.

Metal2 includes NativeAdreno ABI + Turnip Darwin backend fetch/patch pipeline
+ Metal-to-Vulkan frontend/bridge. This is a possible future path; README
claims Turnip tests passed on A650 and describes staged Metal enablement.
No hardware verification performed here; root README still calls Metal WIP.
Legacy userland/metal README contains inherited upstream test claims/fake GPU
tests, not independent evidence of working Metal on our phone. Favor the
smaller GL/service reuse first, after real v40 GPU command proof.

Direct-copy blockers: A650 chip06050002/GMEM120000,39-bit IOVA/UBWC3 and
bank/swizzle fields hardcoded in0170; ours A610chip06010000/GMEM21000/32-bit
IOVA/4K kernel. Different power/GMU/HFI/SMMU physical addresses/stream masks,
SQE/ZAP firmware. 0100 SCTLR_ON still sets ASIDPNE bit12; it is not a ready
fix for our v39 readback. Keep v40 explicit hint0 contract. 0104 uses user
SMR mask401 from apollo DT; do not copy over lemon mask1. No boot/DTB/whole
kernel replacement. Main repo MIT; component license/credit files include
HackiOS/IOS-26-Hot/UniXNU, preserve relevant notices on any actual import.

### V40 COMBINED FIRST BLOCK ACTIONS STARTED; STOPPED (2026-11-22)

Pushed3a3d33524352434627289680da0244dd06ab0307 to fork/lemon-bringup.
gh confirmed run44953230197 in_progress at exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44953230197
STOP after launch per user preference; await completion report. No phone
access, flash/reboot, artifact download or boot packaging. Phone last TWRP/v39.
Then verify CI/tests/artifact, use private combined v40 builder below and
obtain explicit flash/start approval. Combined hardware result still unknown.

### V40 COMBINED FIRST BLOCK READY FOR CI (2026-11-22)

User explicitly requested combined block1: SMMU + SQE + first GPU memory
write. Patch0042 (workflow0123) retains the complete chain and adds stage
mask bits1=context,2=route,4=SQE control,8=ME_INIT completed,16=verified GPU
marker+scratch. Expected1f only after all complete, no intermediate required
user reboot/build. Setup bits alone are not translation/DMA proof.

Consulted official Arm IHI0062D.c sections1.6.5/16.5.9: ASIDPNE is a private
ASID/TLB-maintenance hint, not M. v40 explicitly requests hint0, SCTLR0127,
with UNCHANGED strict mask11f7 including bit12 checked zero. No pretending
v39 bit12 read-zero is architecturally guaranteed RAZ/WI. Isolated ASID0,
explicit local TLB invalidation retained; no sharing of CPU page tables.
M/TRE/AFE/CFRE/HUPCF and forbidden CFIE/CFCFG/E remain checked.

Added live SCTLR/TTBR/owned SMR+S2CR/fault validation before SQE start and
before/during both submissions. Context loss after route or during ME_INIT
blocks subsequent work. SQE halt3/idle, no foreign route removal, disabled
context only after halt/unroute and unconditional retention unchanged.
No ZAP/PAS, secure register changes, graphics or user client added.

Actual module47-scenario ASan/UBSan host PM4/PTE model and ARMv8.0 compile
pass: research/gpu-cp-v40-tests.txt. Includes observed bit12-zero model,
forced ASIDPNE1/wrong TRE/CFIE failures, M loss after route/during ME_INIT,
strict0x1f final proof and existing timeouts/permissions/default-off tests.
Model evidence only; hardware outcomes unknown. Linux ME_INIT payload/order
cross-checked; Linux starts CP_ME_INIT before loading ZAP in hw_init.
research/package_v40.py confirms zero-fuzz patch reproduces tested source;
check_ci_cache.py YAML/shell/pinned edits and git diff --check pass.

Private research/lemon_gpu_cp_v39.c is old baseline; current lemon_gpu_cp.c
and working /home/hadirpc/lemon-gpu-probe-xnu/bsd/dev/lemon_gpu_cp.c are v40.
research/build_gpu_cp_combined_v40_boot.py expects
xnu/out-gpu-cp-combined-kernel/kernel.development.sweet, requires combined
marker/checkpoint and existing firmware/ADT/layout checks. Output
shim/out/lemon-gpu-cp-combined/boot-lemon-gpu-cp-combined-v40.img; not built.
Next commit/push single v40 CI run under user's combined-block request, then
STOP per preference. No phone I/O/flash/reboot in implementation turn.
Flash/start later requires explicit approval, previous v39 full boot SHA below.

### V39 HARDWARE: ROQ/POOL PASS; STOP AT SCTLR BIT12 (2026-11-22)

User returned TWRP. Read-only research/read_v39_log.py saved private
lemon-v39-log.bin/.txt:127604bytes/flush13.5/5CPU SGI, power stage5, owned
memory prep pass (PA102dbd000,FSR400/Format2,faults0,GFSR0). GPU HWCG top
aaa8aa82 accepted; same diagnostic100/533 differences as v38.

After full known config batch ALL readbacks matched, wait_us0/healthy1:
ROQ2=00800060,ROQ1=40201b16,POOL48,POOL_DBG47,CP_ADDR1 and GBIF/QOS.
Previous ROQ blocker passed on hardware. This establishes batch path works,
not whether elapsed time or a particular later register caused visibility.
AHB_CNTL1 accepted. TTBR0 replacement PA102dd2000 readback matches.

Next stop at context-enable: SCTLR requested1127 returned0127, mask11f7.
Only requested bit12 absent (Linux header names S1_ASIDPNE); M1 did read
back, but no stream attached and no SQE/command started. FSR400/GFSR0,
RPTR/WPTR0,STATUS1,HW_FAULT0/CP_INT0/INT0,SQE0; executed0,marker11111111,
scratch0. Cleanup halt1/unrouted1/disabled1, SCTLR0 readback confirmed;
77824bytes retained. No GPU DMA/execution proof. FAR281508202486/syn50004
without fault bits is not a new fault. SpringBoard/backboardd exec present;
no panic( found. No flash/reboot/Actions during log read; phone TWRP/v39.
Next investigate ASIDPNE implementation/meaning and required SCTLR contract
for this SMMU before changing mask/value. No new patch or CI prepared.

### V39 FLASHED; REBOOT REQUESTED, AWAIT HARDWARE LOG (2026-11-22)

User explicitly approved flash/start with "да". research/flash_v39.py passed
previous full v38 boot SHA, exact target/size and recovery/dtbo checks.
Wrote17055744bytes/4164blocks. Readback prefix SHA256 matches image:
1359b936d69bdb8e7e6d8c9fe679e4889513ab430d730d88258db69c2c93f809.
Full v39 boot SHA256
3549b1784e291e1f9a94570ea97b5c517f88f663f29c475fd775bf8032beeebd.
Recovery/dtbo unchanged; flash script did not write userdata. Separate adb
reboot completed successfully. Hardware outcome unknown. Wait2-3min then
user returns TWRP. Adapt research/read_v38_log.py output names to v39 and
read persistent log without writes. Key: config reg8c2/8c1/8c3/90e readbacks,
wait_us/healthy, CP final step/executed marker/scratch, faults and cleanup.
No new Actions. Do not infer GPU execution from successful iOS lock screen.

### V39 BUILD SUCCESS; BOOT READY, AWAIT FLASH APPROVAL (2026-11-22)

User reported completion. gh TLS timeout; connector confirms run44950310523
SUCCESS at1372139f1e5b065f03172055db2c759f3e992bd8. Kernel artifact14725503105,
66869450-byte ZIP verified SHA256
3aade1d4fb65575cdd1d22264776922276bb5f7ebc295b2a1acb94696edaf50b.
research/download_v39.py extracted kernel/SHA256SUMS only; signed JSON removed.
xnu/out-gpu-cp-config-kernel/kernel.development.sweet ARM64 Mach-O and
SHA256SUMS verified; kernel SHA256
1d8dcca808f742f315247767bedddeff0022f9360501ed895f6b2fb3a497d4db.
research/build_gpu_cp_config_v39_boot.py passed new batch/clock/CP markers,
firmware/ADT/layout/RAM/DTB checks. Image
shim/out/lemon-gpu-cp-config/boot-lemon-gpu-cp-config-v39.img,
17055744bytes/4164blocks SHA256
1359b936d69bdb8e7e6d8c9fe679e4889513ab430d730d88258db69c2c93f809.
research/flash_v39.py prepared/compiled, NOT EXECUTED; requires previous full
v38 boot SHAecd7282aa0f90786ecccc947a07630558e9b3afa6c5a0493b766f741b1dc17dd,
exact target/size, recovery/dtbo checks and readback. ADB recovery visible.
No phone write/reboot or new Actions. Await explicit flash/start approval.

### V39 ACTIONS QUEUED; STOPPED (2026-11-22)

User explicitly approved Actions launch with "да". Pushed
1372139f1e5b065f03172055db2c759f3e992bd8 to fork/lemon-bringup.
GitHub connector confirms run44950310523 queued at exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44950310523
STOP after launch per user preference; await user completion report.
No phone access/write/reboot, artifacts downloaded or v39 boot packaged.
Phone last TWRP/v38. Verify build/tests/artifact, package using private
builder below, then obtain explicit flash/start approval.

### V39 PREPARED LOCALLY; NO ACTIONS/PHONE WRITES (2026-11-22)

User left phone in TWRP. Compared Linux hw_init/state capture and Pixel3
0137 CP patch. Linux completes ROQ1/2/pool writes without immediate equality
checks; ROQ read is later in snapshot. Donor logs readbacks but does not gate
ROQ. No donor empirical ROQ log found. This does NOT prove WO or delayed
readback on our A610. Do not present timing/dependency as established cause.

Patch0041 stages existing known core writes as a batch, then exact readback
of EACH with up to1ms bounded delay/fault checks. Logs all results even after
a mismatch. All values must match and be fault-free before AHB default-error
response, table pointer, translating stream/context or SQE start. No new GPU
register addresses/values, no retries of writes, no secure-register bypass.
Permanent ROQ0 remains a hard stop. Improves diagnostics of ROQ1/pool too;
no claim that v39 will fix hardware. Existing clock/ownership/halt/retention
guards preserved. Private research/lemon_gpu_cp_v38.c is previous baseline;
current lemon_gpu_cp.c and working XNU module now v39.

Actual CP module41-scenario ASan/UBSan host model and ARMv8.0 compile pass,
research/gpu-cp-v39-tests.txt. New scenarios: delayed read response (5us),
ROQ response dependent on pool setup, ignored ROQ1/pool and fault during
validation. These are MODEL cases only. An initially misplaced injected
fault fired before config; test injection corrected to validation phase.
research/package_v39.py confirms zero-fuzz patch reproduces tested source;
workflow stages0041 as0122; check_ci_cache.py YAML/all shell edits pass;
git diff --check passes. Existing Apple Clang explicit casts preserved.

Private research/build_gpu_cp_config_v39_boot.py expects
xnu/out-gpu-cp-config-kernel/kernel.development.sweet, requires new batch
marker and existing v38 markers/firmware/ADT/layout/RAM/touch checks. Output
shim/out/lemon-gpu-cp-config/boot-lemon-gpu-cp-config-v39.img; no kernel or
boot built yet. Changes LOCAL ONLY, no push/Actions, no phone writes/reboot.
Only phone access: adb get-state confirmed recovery. Phone remains TWRP/v38.
Next launch request: push fork/lemon-bringup, confirm exact run SHA/ID then
STOP. User reports completion. Flash/start later requires explicit approval,
previous full v38 boot SHA below. Hardware root cause still unknown.

### V38 HARDWARE: CLOCK CONFIG ACCEPTED, ROQ2 STILL ZERO (2026-11-22)

User returned TWRP. Read-only research/read_v38_log.py saved private
lemon-v38-log.bin/.txt:142376bytes/flush54.5/5CPU SGI, power stage5 and
owned disabled memory prep pass (PA102d9b000,FSR400/Format2,no faults,GFSR0).
SQE firmware identity valid. GPU-side46-entry HWCG programmed, top clock
readback aaa8aa82 matches. Most entries match; exceptions explicitly observed:
dword100 RBBM_CLOCK_HYST_RB_CCU0 requested40f00 returnedf00; dword533
RBBM_ISDB_CNT requested182 returned0. These individual reads were diagnostic,
not success guards. Do not infer every clock block is operational from top
register acceptance alone. Clock setup did NOT resolve v37 ROQ blocker.

ROQ2 byte2308/dword8c2 still requested00800060 returned0. CP stopped at
core-registers, RPTR/WPTR0,STATUS1,HW_FAULT0/CP_INT0/INT0,SQE0,
FSR400/GFSR0. Marker11111111 untouched, scratch0, executed0. Cleanup
halted1/unrouted1/disabled0;77824bytes retained. No SQE start, translating
stream/context or GPU command was attempted. FAR38150c202086/syndrome50004
without a fault bit is not proof of a new translation fault. SpringBoard/
backboardd exec present; no panic( found. No flash/reboot/Actions in this turn.
Phone stays TWRP with v38 installed. Next investigate CP register visibility,
internal reset/protection/clock prerequisites; do not bypass ROQ blindly or
claim GPU DMA/acceleration. Hardware root cause remains unconfirmed.

### V38 FLASHED; REBOOT REQUESTED, AWAIT HARDWARE RESULT (2026-11-21)

User explicitly approved flash/start with "да". research/flash_v38.py passed
previous full v37 boot SHA, exact boot target/size, recovery/dtbo checks.
Wrote17055744bytes/4164blocks. Prefix readback matches image SHA256
d9c631c6ba317a5bdf72d2b966d3c09f7f20b9319e496c8283e7182c8427231d.
Full v38 boot SHA256
ecd7282aa0f90786ecccc947a07630558e9b3afa6c5a0493b766f741b1dc17dd.
Recovery/dtbo unchanged; userdata not written by flash script. Separate adb
reboot completed successfully. Hardware outcome unknown. Allow2-3min then
user returns TWRP; adapt read_v37_log.py output names to v38, read persistent
log without writes. Key: core-clock readbacks/top aaa8aa82, ROQ2, CP step,
executed marker/scratch, SMMU/global faults and halt/idle cleanup. Do not
infer successful GPU execution from lock screen alone. No new Actions.

### V38 BUILD SUCCESS; BOOT READY, AWAIT FLASH APPROVAL (2026-11-21)

User reported completion. gh TLS timeout; GitHub connector confirms run
44947366043 SUCCESS at aa78c46f8c4a42bec39ae8863bb8d80d933a0c34.
Artifact14724199372 xnu-kernel,66873431-byte ZIP, verified SHA256
9e7a73cc9355067beae23c844eb3a49c3c6a374ec1db8ddb5449d2a9c94ad55f.
Private download_v38.py extracted kernel/SHA256SUMS only; signed JSON removed.
xnu/out-gpu-cp-clocks-kernel/kernel.development.sweet ARM64 Mach-O and
SHA256SUMS verified. Kernel SHA256
22ec8d60f613d64106b42f810fe99d3fc2767beed3f90234f186965938f815c3.
research/build_gpu_cp_clocks_v38_boot.py passed required clock/CP/memory
markers, exact private SQE/ADT round-trip, boot layout/RAM/DTB checks.
Image shim/out/lemon-gpu-cp-clocks/boot-lemon-gpu-cp-clocks-v38.img,
17055744bytes/4164blocks, SHA256
d9c631c6ba317a5bdf72d2b966d3c09f7f20b9319e496c8283e7182c8427231d.
research/flash_v38.py prepared/compiled, NOT EXECUTED. Previous full v37
boot SHA6d5e002bd6a626660d2a82638c881caf48bdbd16d94f9fe09086cdda85bd6bf4,
exact target/size/recovery/dtbo and prefix readback checks retained.
ADB recovery visible. No phone writes/reboot or new Actions. Await explicit
flash/start confirmation; then execute guarded script and separate adb reboot.

### V38 ACTIONS STARTED; STOPPED (2026-11-21)

User said "делай" after v38 preparation. Pushed
aa78c46f8c4a42bec39ae8863bb8d80d933a0c34 to fork/lemon-bringup.
GitHub connector confirmed run44947366043 in_progress at exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44947366043
STOP after launch per user preference; user will report completion.
No phone I/O, flash/reboot, artifacts downloaded or v38 boot packaged.
Phone last TWRP/v37. Next verify build/tests/artifact and use private v38
builder below; flash/start still needs explicit approval.

### V38 PREPARED LOCALLY; NO ACTIONS/PHONE ACCESS (2026-11-21)

User left phone in TWRP; investigated v37 ROQ2 zero readback. Mainline
a6xx_gpu_state.c:a6xx_get_cp_roq_size directly reads this A6xx register.
Do NOT label it write-only or bypass the guard. a6xx_gpu.c enables HWCG
before ROQ; our v37 omitted it. This is a missing prerequisite, not proof
that clocks caused v37 failure. Patch0040 programs GPU-side A61046-entry
a612_hwcg table, then top RBBM_CLOCK_CNTL aaa8aa82/fault validation before
ROQ. Every readback logged; strict ROQ check retained. Does not write GMU AO,
SECVID/TRUST, graphics state or framebuffer. Full GMU-side CGC not added.

Also found Linux SQE halt uses3, unlike donor's0. Cleanup now requests3 and
polls RBBM idle up to2ms; only then may it disable an unrouted owned context.
If SQE start was not attempted, verify0/idle without writing SQE. Start
validates both low bits, cold guard rejects any nonzero control. Retention
remains unconditional after MMIO. This is CP initialization, not acceleration.

tools/test-lemon-gpu-cp.py actual-module36-fault-case ASan/UBSan model and
ARMv8.0 compile pass; private research/gpu-cp-v38-tests.txt. Tests cover clock
ordering/top failure/fault, unchanged ROQ rejection, halt ignored and halt
acknowledged while engine stays busy, plus existing DMA/permission guards.
research/package_v38.py confirms all46 addresses/values/order against local
pinned Linux catalog/XML and patch zero-fuzz/reproduces tested source. CI
stages0040 as0121. check_ci_cache.py YAML/all shell edits pass; diff check pass.

Private research/lemon_gpu_cp_v37.c is v37 baseline; current lemon_gpu_cp.c
and /home/hadirpc/lemon-gpu-probe-xnu/bsd/dev/lemon_gpu_cp.c contain v38.
research/build_gpu_cp_clocks_v38_boot.py expects new kernel at
xnu/out-gpu-cp-clocks-kernel/kernel.development.sweet; requires new core-clock
marker, preserves v37 firmware/ADT/touch/5CPUs/30Hz/RAM/DTB checks. Output
shim/out/lemon-gpu-cp-clocks/boot-lemon-gpu-cp-clocks-v38.img. Not built yet.
Changes committed LOCAL ONLY; no push/Actions launched, no phone access.
Next user launch request: push to fork/lemon-bringup (triggers run), confirm
exact SHA/run ID, then STOP per earlier preference. Flash later requires
explicit approval and previous full v37 boot SHA below. Phone stays TWRP.

### V37 HARDWARE LOG: STOP AT ROQ2 READBACK, NO CP EXECUTION (2026-11-21)

User saw lock screen and returned TWRP. Read-only research/read_v37_log.py
saved lemon-v37-log.bin/.txt: total120110 bytes/flush14.5/5CPU SGI, power stage5,
owned memory preparation pass (PA102d9a000,20KiB,SCTLR.M0,FSR400/GFSR0).
ADT stock SQE valid bytes32264/version016ee197. Cold CP: RPTR0/WPTR0/status1,
HW_FAULT0/CP_INT0/INT0/SQE0. Logs FAR281508282486/syndrome50004, but FSR
contains FORMAT only; do NOT infer a fresh translation fault from stale FAR.
Initial CP register readbacks pass through CP_ADDR_MODE_CNTL. First failure:
ROQ_THRESHOLDS_2 byte offset2308 (dword8c2), requested00800060, returned0.
Step core-registers; executed0, marker11111111 untouched, scratch0. Cleanup
halted1/unrouted1/disabled0,77824bytes retained; pointer was never changed,
context/stream never enabled, SQE/ME_INIT/test command never started.
SpringBoard/backboardd exec present; no panic( found. No device writes/reboot
or Actions during log collection. Phone in TWRP, v37 boot remains installed.

Next investigate ROQ register access/readback and CP/core initialization
prerequisites before changing a strict guard. Local mainline a6xx_gpu.c lines
1302-1304 writes same A610 values00800060/40201b16 but does not verify readback.
That alone does NOT prove ROQ is write-only or prove successful hardware write.
No new code fix or CI launched. No GPU DMA, CP execution or rendering proven.

### V37 FLASHED; REBOOT REQUESTED, AWAIT HARDWARE LOG (2026-11-21)

User explicitly approved flash/start with "да". ADB recovery visible.
research/flash_v37.py passed previous full v36 boot SHA, exact boot path/size,
recovery/dtbo checks. Wrote17055744 bytes/4164blocks; readback prefix SHA256
185b4c2d8cd6d0e9edd92196e69512aff34884b5bb47c5d75dd0a7762084de7e.
Full v37 boot SHA256
6d5e002bd6a626660d2a82638c881caf48bdbd16d94f9fe09086cdda85bd6bf4.
Recovery/dtbo unchanged; userdata not written by flash script.
Separate adb reboot completed successfully. Hardware outcome UNKNOWN.
Wait2-3min, ask screen result, then user returns TWRP for persistent GPU CP
log read. Existing research/read_v36_log.py reads userdata tail without writes;
adapt output names for v37. Do not infer CP execution from iOS lock screen.
No Actions launched. Original v37 run red only due known host-test cast error,
fixed in65c4880 (not rerun on macOS); kernel/boot unchanged by harness fix.

### V37 TEST HARNESS FIXED; BOOT READY, AWAIT FLASH APPROVAL (2026-11-21)

User supplied exact failed-step log: Apple Clang -Werror,-Wconstant-conversion
rejects test mock smmu[0x8020/4]=prepared (64-bit PA4342759424 truncated to
low32). Fixed test only with explicit uint32_t casts for low/high register
halves. No kernel/patch/workflow/boot changes and no kernel rebuild needed.
Actual-module32-fault-case ASan/UBSan model and ARMv8.0 cross-compile pass
again; research/gpu-cp-v37-cast-tests.txt. git diff --check passes. macOS test
has NOT been rerun; original CI run remains red due this harness diagnostic.
Existing compiled kernel and verified v37 boot remain as recorded below.
No new Actions launch. Request explicit flash/start approval before executing
research/flash_v37.py; ADB last no devices, may need replug while in TWRP.

### V37 KERNEL/BOOT READY; CI TEST FAILURE NEEDS LOG (2026-11-21)

User reported completion. Connector confirms run44943150288 FAILURE at exact
b3795827fe65ab0dd671c5c1c11ee9c6557ab132. Build succeeded; only failed step:
Verify guarded A610 CP checkpoint (step25), job136964552375. Do not call CI
green or flash before identifying this test failure. gh run view/logs and
direct API requests fail TLS/connect timeout; connector job-log fetch repeatedly
returns Transport closed. Async user question requests error lines from step.
No guessed test fix or new Actions run. Local prior GCC/ASan model passes;
macOS Clang-only warning is a hypothesis, NOT an observed cause.

Connector artifact14722372724 xnu-kernel,66868307-byte ZIP verified digest
cd5d94dfdd2162009cd04e29826bc27873a349e84c25df58296c2639105e1f14.
Extracted xnu/out-gpu-cp-kernel/kernel.development.sweet,16710664 bytes,
ARM64 Mach-O magic verified, SHA256SUMS matches kernel SHA256
93201f524ca549bf3380b13e5e77cc3134490a3cf5a34dc3060163a546b355e1.
Private download_v37.py used; temporary signed-link JSON removed.
build_gpu_cp_v37_boot.py passed all required markers, private SQE identity,
ADT/layout/RAM/DTB checks with REAL new kernel. Boot
shim/out/lemon-gpu-cp/boot-lemon-gpu-cp-v37.img,17055744 bytes/4164blocks,
SHA256185b4c2d8cd6d0e9edd92196e69512aff34884b5bb47c5d75dd0a7762084de7e.
research/flash_v37.py prepared, NOT EXECUTED; previous full v36 boot SHA,
exact boot path/size, protected recovery/dtbo and readback checks retained.
ADB get-state: no devices. No phone writes/reboot. After test is resolved,
request explicit flash/start approval and replug if still missing.

Attempted local Clang install in WSL for reproducing CI compiler differences;
Ubuntu mirror unreachable, apt-get terminated, no compiler installed. No
project dependencies changed. Do not repeat unbounded network retries.

### V37 ACTIONS STARTED; STOPPED (2026-11-21)

Pushed b3795827fe65ab0dd671c5c1c11ee9c6557ab132 to fork/lemon-bringup.
gh confirmed run44943150288 in_progress at the exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44943150288
STOP after launch per prior user instruction; wait for user completion report.
No phone access/writes/reboot, artifact download or real v37 boot packaging.

### V37 READY FOR CI; USER RESUMED (2026-11-21)

User resumed with "продолжи". Finished v37 first CP/SQE checkpoint patch0039,
staged as0120 in workflow with actual-module CP model verification. No phone
I/O, flash or reboot. Phone last TWRP/v36; installed rootfs remains intact.
No graphics acceleration, ZAP/PAS, secure-mode switch or GPU user client.

Actual CP module: independent PM4 decoder/PTE walker,32 fault scenarios,
ASan/UBSan and ARMv8.0 compilation pass. Memory owned-query/60-case regression
and outer mode7 power/memory gates also pass. Private logs gpu-cp-tests.txt,
gpu-cp-memory-tests.txt, gpu-cp-gate-tests.txt. Final target flush covers failure
diagnostics too; success still requires completed second submission. Minimal
CP-only core init remains untested on hardware; no GPU DMA/execution proven.

research/check_v37_package.py: patch0039 applies with zero fuzz and reproduces
all tested sources (line endings normalized); exact SQE SHA/32264-byte length,
ADT round-trip/unchanged baseline, payload embedding/RAM bounds pass using
v36 only as a layout fixture. check_ci_cache.py: YAML/all shell steps/exact
pinned build edits pass. git diff --check passed. See gpu/README.md for guards.

Private research/build_gpu_cp_v37_boot.py requires new CP kernel markers and
xnu/out-gpu-cp-kernel/kernel.development.sweet. Embeds private local stock
research/lemon-gpu-firmware/a630_sqe.fw in /lemon-gpu ADT node with chip-id
06010000. Firmware not committed. Output shim/out/lemon-gpu-cp/
boot-lemon-gpu-cp-v37.img; lemongpu7,5CPUs,30Hz,4K,766MiB, existing touch,
loader/DTB preserved. No real v37 boot built yet. Next: commit/push to trigger
Actions, confirm exact run SHA, then STOP per prior instruction. User reports
completion. Successful CI/artifact verification/packaging precedes requesting
explicit flash approval. Do not flash from this resume alone.

### HISTORICAL PAUSE; V37 CP WORK IN PROGRESS (2026-11-21)

User explicitly said "остановись пока что"; subsequently resumed (see above).
No Actions/push/phone I/O/flash/reboot during this implementation turn.
Phone last TWRP/v36. Existing v36 disabled memory preparation remains verified.

Unfinished v37: private research/lemon_gpu_cp.c and working XNU
/home/hadirpc/lemon-gpu-probe-xnu/bsd/dev/lemon_gpu_cp.c implement opt-in mode7
first CP/SQE checkpoint. Independent A610 wrapper path (GBIF/QSB/ROQ48-pool),
private77824-byte allocation,8 SQE pages RO/ring RO/data+shadow RW, guard page
and table pages unmapped, full36-bit PA, user SID0/1 mask1, refuse overlapping
streams/occupied CB0. Bounded TLB/RPTR/idle polls; stock SQE read from proposed
/lemon-gpu ADT node; CP_ME_INIT then NOP/scratch/MEM_WRITE/WAIT_IDLE.
Result requires actual marker+scratch+no fault; execution/teardown outcomes
separate. No ZAP/PAS/secure-mode switch/TRUST/graphics/framebuffer/user client.
Retains every referenced buffer, removes only owned stream, disables context
only after halt and unrouted confirmation; no power drop/reset assumptions.

Private research/lemon_gpu_memory.c + working XNU expose owned-context query;
original backed up research/lemon_gpu_memory_v36.c. Query tests added to
tools/test-lemon-gpu-memory.py, NOT RUN yet after query change. Outer probe
working XNU bsd/dev/lemon_gpu.c opts mode7 into existing power/memory gates,
then CP; private original research/lemon_gpu_v36.c/new lemon_gpu_v37.c.
Working bsd/conf/files has CP source added, private xnu-files-v36/v37 snapshots.
tools/test-lemon-gpu-probe.py updated for mode7 gates, NOT RUN yet.

New untracked tools/test-lemon-gpu-cp.py actual-module ASan/UBSan independent
PM4 decoder/PTE walker passed default-off/re-entry/positive model and32 fault
cases. ARMv8.0 actual module compile PASS. Private research/gpu-cp-tests.txt.
This is MODEL evidence only. No patch0039, workflow staging, v37 builder/ADT
firmware packaging, complete gate regression, macOS build or hardware result.
Stock SQE is local private a630_sqe.fw32264 bytes/version016ee197; no firmware
added to git. Proposed ADT chip-id06010000 + sqe-firmware still unimplemented.

Review item before resuming tests/package: target page is flushed only on the
successful second-submit path; failure diagnostics currently may print cached
target data (executed stays false). Consider a safe final target flush for
diagnostics without turning a failed submit into success. Core init is a
minimal CP-only subset, not full A610 graphics init/HWCG/UBWC/ZAP. Preserve
this limitation; do not copy Pixel3 GMU/HFI constants or claim acceleration.
Leave current uncommitted WIP tests/private sources in place; only this stop
handoff is committed. Wait for user before further work.

### V36 HARDWARE: DISABLED MEMORY CONTEXT PREPARED SUCCESSFULLY (2026-11-21)

User returned TWRP, read-only research/read_v36_log.py -> private
lemon-v36-log.bin/.txt,total133018/flush31. Power stage5/5CPUs pass.
Allocation/table/software walk ready PA102d94000,size20480. All programmed
register readbacks match: CBA2R1,CBAR1f300,TCR2=38071,TCR=a0a02020,
TTBR0=102d94000,TTBR1=0,CONTEXTIDR0,MAIR0=44,MAIR1=0.
Final state SCTLR14536108 (M0),FSR400,Format2,faults0,unknown0,GFSR0,
control_ok1. Exact outcome:
LEMON GPU MEMORY: prepared=1 owned=1 retained=20480 translated=0; disabled/unrouted, no GPU DMA
Memory PREPARATION checkpoint passes on hardware.20KiB intentionally retained
for that XNU boot; user has since rebooted recovery. Do NOT infer a live GPU
mapping, hardware page walk, DMA, CP execution or rendering from this result.
No stream route/SCTLR enable/ATS/TLB operations occurred on this path.
SpringBoard/backboardd exec found, no panic( found. Phone remains TWRP/v36,
full boot SHA68458cf7a976c97a4772f94573b291541d91a62981ba9b4359350a958b84a914.
No new code/Actions/phone writes/reboot during log read. Next implementation
must connect an owned stream/context safely and bring up A610 firmware/core/
ring to prove a real GPU-written marker, using prior consolidated preflight;
ATS is unavailable, so register readback is not the translation proof.

### V36 FLASHED AND REBOOT REQUESTED (2026-11-21)

User explicitly approved flash/start with "да". research/flash_v36.py passed
prior v35 partition hash, exact boot target/size and protected hash checks;
wrote17018880 bytes/4155 blocks. Prefix readback matches image SHA256
65cea65f4a15f504d09c06a70e4c8bf879e7ea3dfe67afa79631c1e2033956d2.
Full boot SHA25668458cf7a976c97a4772f94573b291541d91a62981ba9b4359350a958b84a914.
Recovery/dtbo unchanged. adb reboot completed successfully. Await user return
to TWRP after2-3min to read v36 persistent log. Hardware outcome unknown.

### V36 BUILD SUCCESS; BOOT READY, AWAIT FLASH APPROVAL (2026-11-21)

Run44932829878 success at3752ea4a09a13f3457b43af3ba7e38a6409a0ff4.
gh artifact fetch TLS timeout; connector artifact14719075356,66843171 bytes,
ZIP SHA25667a7b1f276f1dcac043b26b43733b47de63466cc998d1b22282f6dc3d73317e6
verified against metadata before extracting kernel/SHA256SUMS. Temporary
signed-link JSON removed. Kernel xnu/out-gpu-memory-fsr-kernel SHA256
7116537ed3eaca14c556f9dcab83b237697bcb02a2abc7b4d64a9106ea070d6d,
SHA256SUMS/ARM64 Mach-O verified. research/build_gpu_memory_v36_boot.py
passed required markers/layout/RAM/ADT/DTB. Boot
shim/out/lemon-gpu-memory-fsr/boot-lemon-gpu-memory-fsr-v36.img,
17018880 bytes/4155 blocks SHA256
65cea65f4a15f504d09c06a70e4c8bf879e7ea3dfe67afa79631c1e2033956d2.
Private research/flash_v36.py prepared with prior full v35 boot SHA
9bea0af425b4dc92c9b125b9b0f97b1e45cc82323775acbc47bbdef7a0a586c9,
exact target/size/readback/protected hashes. ADB recovery confirmed. No phone
writes/reboot; await explicit flash/start approval.

### V36 ACTIONS STARTED; STOPPED (2026-11-21)

Pushed3752ea4a09a13f3457b43af3ba7e38a6409a0ff4 to fork/lemon-bringup.
GitHub connector confirmed run44932829878 in_progress at exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44932829878
Stopped after launch; no wait/download/phone writes/reboot. User reports build
completion; next verify kernel/boot and ask explicit flash approval.

### V35 READ; ROOT CAUSE FOUND, V36 FSR FIX READY (2026-11-21)

After user replug, read-only research/read_v35_log.py saved private
lemon-v35-log.bin/.txt,total138098/flush53. Power stage5/5CPUs pass, all SMMU
programming readbacks match. State configured and cleanup show SCTLR unchanged
14536108,FSR400,GFSR0. Both local/global fault masks are zero: FSR400 is
Format=2 (AArch64), not a fault. Previous exact-SCTLR hypothesis was not the
observed cause. Existing full FSR zero checks falsely rejected format bits
and attempted clearing a read-only format indicator, causing retained20KiB.
SpringBoard/backboardd exec found; no panic( found. User has returned TWRP.

Continuing requested fix with earlier auto-Actions-after-checks instruction:
port0038 staged0119 separates FSR Format mask600 and fault maskc00001fe.
Capture/state/cleanup accept format-only status; unknown other status still
blocks. Cleanup writes ONLY owned W1C fault bits, never Format. Diagnostics
include raw FSR,format,faults,unknown. No new SCTLR/routing/global writes/DMA.
Actual-module60-case ASan/UBSan and ARMv8 compile PASS, model now supplies
read-only Format0/200/400 according to context. Tests reproduce v35 Format2,
reject real/unknown faults and retain on uncleared faults. Existing56 cases
still PASS. Private research/gpu-memory-fsr-tests.txt. Port0038 clean apply
reproduces module; workflow YAML/bash/pinned-script/diff checks PASS.
Private research/build_gpu_memory_v36_boot.py expects
xnu/out-gpu-memory-fsr-kernel; output
shim/out/lemon-gpu-memory-fsr/boot-lemon-gpu-memory-fsr-v36.img, new marker.
Full macOS/hardware verification pending. No phone write/reboot. Last phone
TWRP/v35, full boot SHA9bea0af425b4dc92c9b125b9b0f97b1e45cc82323775acbc47bbdef7a0a586c9.
Next push/run v36 then stop after launch; do not claim hardware preparation
success until a real log reports prepared=1/owned=1.

### V35 FLASHED AND REBOOT REQUESTED (2026-11-21)

User explicitly approved flash/start with "да". research/flash_v35.py passed
prior v34 partition hash, exact boot target/size and protected hash checks;
wrote17018880 bytes/4155 blocks. Prefix readback matches image SHA256
f70977dc708942a0c6427654c11c251b733ed0fa3ff9a12d78bbe6d71de5dfaf.
Full boot SHA2569bea0af425b4dc92c9b125b9b0f97b1e45cc82323775acbc47bbdef7a0a586c9.
Recovery/dtbo unchanged. adb reboot completed successfully. Await user return
to TWRP after2-3min to read v35 persistent log. Hardware outcome unknown.

### V35 BUILD SUCCESS; BOOT READY, AWAIT FLASH APPROVAL (2026-11-21)

Run44929649097 success at63e69fc67626b658fee1d64ed39b413f90f421d8,
confirmed via GitHub connector after gh TLS timeouts. Artifact14717870811,
xnu-kernel66841654 bytes; connector download URL used privately, ZIP SHA256
1059a45565b21486cfb8f9937e4e40fea2d2317e7a560dc1010001c4ba81ab21
verified against artifact metadata before extracting kernel/SHA256SUMS only.
Temporary signed-link JSON removed. Kernel xnu/out-gpu-memory-state-kernel,
SHA2568e9bf673970c25a8ce016e785875ce955ff0952c738c92f80f18ab8ad87a1ce2;
SHA256SUMS/ARM64 Mach-O verified. research/build_gpu_memory_v35_boot.py PASS
markers/layout/RAM/ADT/DTB. Boot
shim/out/lemon-gpu-memory-state/boot-lemon-gpu-memory-state-v35.img,
17018880 bytes/4155 blocks, SHA256
f70977dc708942a0c6427654c11c251b733ed0fa3ff9a12d78bbe6d71de5dfaf.
Private research/flash_v35.py prepared for prior full v34 boot SHA
c8f86303a9042781cf7ccb9cd56a4789a714032ff37b4464b36bbc68639351a3,
with exact target/size/readback and recovery/dtbo checks. ADB recovery confirmed.
No phone writes/reboot; await explicit flash/start approval.

### V35 ACTIONS STARTED; STOPPED (2026-11-21)

Pushed63e69fc67626b658fee1d64ed39b413f90f421d8 to fork/lemon-bringup.
gh run listing timed out twice; GitHub connector read-only API confirmed exact
SHA run44929649097 in_progress (no duplicate dispatch):
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44929649097
Stopped after launch, no wait/download/phone I/O/flash/reboot. User reports
completion. Next verify source/run, build v35 boot and ask flash approval.

### V35 FINAL STATE GUARD FIX READY (2026-11-21)

User requested fixing v34 failure; continuing earlier instruction to launch
Actions after fixes/checks, then stop. Port0037 staged0118. For an originally
unsupported reset TYPE0 bank only, final/cleanup SCTLR check now requires M0,
not raw equality across TYPE0->Stage1. Existing supported Stage1 retains full
SCTLR equality. Exact programmed-register readbacks and stream ownership gates
remain unchanged. No SCTLR writes or GPU activation added.
New lm_state logs all fields regardless prior failure: initial/current SCTLR,
FSR,GFSR,CBAR,CBA2R,reset and control_ok at configured/cleanup-begin/cleanup-end.
Configured success requires FSR0/GFSR0; cleanup temporarily allows CB faults
for owned clearing, then requires FSR0. GFSR faults always block and are not
cleared. Exact v34 post-state still unknown until hardware retest; no claim
that a non-M change is already confirmed as its sole cause.

Actual-module56 alternate-case ASan/UBSan test and ARMv8.0 compile PASS.
Added reset non-M acceptance, active M refusal, local/global fault cases,
strict supported-S1 non-M mismatch, changed-reset-state failure cleanup.
Private research/gpu-memory-state-tests.txt. Port0037 clean-applies to v34 and
reproduces tested module; YAML/bash/exact pinned-script/diff checks PASS.
Private research/build_gpu_memory_v35_boot.py expects
xnu/out-gpu-memory-state-kernel, requires new state diagnostic marker, output
shim/out/lemon-gpu-memory-state/boot-lemon-gpu-memory-state-v35.img.
Working XNU source updated. No phone I/O/flash/reboot. Last phone TWRP/v34.
Next push approved ongoing fixes to Actions, record run ID and stop.

### V34 LOG READ: ALL CONFIG WRITES MATCH; FINAL GUARD FAILED (2026-11-21)

USB recovery reappeared after user replug. Read-only research/read_v34_log.py
saved private lemon-v34-log.bin/.txt,total133179/flush32. Power stage5/5CPUs
success. Same capability IDs/GFSR0/ATS0; initial CBAR/CBA2R0,SCTLR14536108,
reset=1. Allocation/table/software walk ready at PA102d92000,size20480.
ALL programming readbacks match: CBA2R1,CBAR1f300,TCR2=38071,TCR=a0a02020,
TTBR0=102d92000,TTBR1=0,CONTEXTIDR0,MAIR0=44,MAIR1=0.
Then config=0; cleanup unconfirmed, retained20480,detached=0. No owned-success.
No stream rejection log; no cleanup pointer-clear logs. Current source final
guard requires same full SCTLR plus FSR0 and unrouted state. Likely format-
dependent SCTLR changed or FSR became nonzero; post-config SCTLR/FSR were not
logged, so exact cause is NOT established. Do not call SMMU memory ready or
claim GPU translation. Need inspect SCTLR register-format-dependent fields and
log both SCTLR/FSR at final guard/cleanup; validate disabled M and ownership
without assuming full raw SCTLR equality across TYPE0->Stage1 format change.
No SCTLR writes, stream routing, ATS/TLB/GPU DMA. User has rebooted TWRP.
No new code/Actions/partition writes/reboot during log read. Phone TWRP/v34,
boot full SHAc8f86303a9042781cf7ccb9cd56a4789a714032ff37b4464b36bbc68639351a3.

### V34 FLASHED AND REBOOT REQUESTED (2026-11-21)

User approved flash/start with "да". research/flash_v34.py passed prior v33
partition hash, boot target/size and protected hashes; wrote17018880 bytes.
Prefix readback matches image SHA256
9c46808ce0cc7d563ce802329cbdebf541ccbfdc677c1859efdf096865776837.
Full boot SHA256c8f86303a9042781cf7ccb9cd56a4789a714032ff37b4464b36bbc68639351a3.
Recovery/dtbo unchanged. adb reboot completed successfully. Await user return
to TWRP after2-3min to read v34 persistent log; hardware outcome unknown.

### V34 BUILD SUCCESS; BOOT READY, AWAIT FLASH APPROVAL (2026-11-21)

Run44919803108 success at626c28f10fe7e69d07fcd86cf95efcd09ba487ad.
gh download succeeded after one TLS retry; artifact xnu-kernel in
xnu/out-gpu-memory-contract-kernel. SHA256SUMS and ARM64 Mach-O verified.
Kernel SHA256d84ef6bb2f2baebd2f62e6d7d8b0c7276776868410f6dd86adb9fd34c2ab6d1e.
research/build_gpu_memory_v34_boot.py passed markers/layout/RAM/ADT/DTB.
Boot shim/out/lemon-gpu-memory-contract/boot-lemon-gpu-memory-contract-v34.img,
17018880 bytes (4155 blocks), SHA256
9c46808ce0cc7d563ce802329cbdebf541ccbfdc677c1859efdf096865776837.
Private research/flash_v34.py prepared with NEW length/count and prior full
v33 partition SHA76213c15046a6113d9e19da4aef1747d694831ab6827a15e79d1924525a516d7,
exact target/size/readback and recovery/dtbo preservation. ADB recovery confirmed.
No phone write/reboot. Await user approval to flash/start v34. Job timing API
timed out; no new elapsed-time claim.

### V34 ACTIONS STARTED; STOPPED (2026-11-21)

Pushed approved grouped change626c28f10fe7e69d07fcd86cf95efcd09ba487ad
to fork/lemon-bringup. Run44919803108 confirmed in_progress for exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44919803108
Stopped after launch; no wait/download/phone I/O/flash/reboot. User reports
completion. Next verify run/source, download/build v34 boot, ask flash approval.

### V34 GROUPED SMMU CONTRACT READY; ACTIONS AUTHORIZED (2026-11-21)

User requested grouped fixes, then explicitly instructed starting Actions when
done. Port0036 staged0117; no phone I/O during implementation/testing.
TCR2 explicit SEP=upstream/TBI0/TBI1/AS/OAS (0x38071 for observed OAS1), no
ignored-bit masks. TCR gives both regions valid4K/32-bit size/OSH, TTBR1 walks
disabled. Every32/64-bit write logs requested/returned and exact comparison.

Qualified the earlier audit: CBAR.TYPE0 is Stage2, whose TTBR1, TCR2,
CONTEXTIDR/MAIRs are undefined; do NOT interpret it as Stage1 short-descriptor
format. New snapshot reads only common SCTLR/FSR/ownership registers there.
Existing Stage1: choose TTBR width using VA64/EAE, save supported registers,
restore only attempted writes with format/control before table words. Abort
restoration on format/control mismatch; never write tables in wrong format.

Exact disabled/unrouted CBAR0/CBA2R0/no-S2/no-ATS case is treated as unconfigured
bank (stable repeated snapshots required), not a restorable supported context.
Success deliberately retains20KiB plus its new disabled/unrouted Stage1 context
for this boot, logs prepared=1 owned=1 translated=0, blocks duplicate entry.
This is a declared lifecycle change: no claim of exact initial TYPE0 restoration.
No SCTLR/stream/global/other-bank writes, ATS/TLB/GPU DMA/service on this path.
Failure never retries invalid TYPE0 rollback. If table pointers were attempted,
detach them only under confirmed S1/64-bit and unchanged ownership before free;
otherwise allocation was never installed. Uncertain cleanup retains memory.

Actual-module ASan/UBSan50 alternate scenarios + bounded table tests PASS:
TBI/type0 normalization, no undefined reset-S2 reads, short/long/AArch64 access,
control-before-table restoration, critical/control/table rejection, supported
S2/nested refusal, fault clearing, changed stream ownership, retention/detachment
and duplicate entry. ARMv8.0 module compile PASS. Port0036 clean applies to v33
and reproduces tested source. Workflow YAML/bash/exact pinned-script tests and
non-patch diff checks PASS. Private research/gpu-memory-contract-tests.txt.
Working XNU module updated. Private research/build_gpu_memory_v34_boot.py:
input xnu/out-gpu-memory-contract-kernel, new contract marker required; output
shim/out/lemon-gpu-memory-contract/boot-lemon-gpu-memory-contract-v34.img.
Full macOS compile/hardware result pending. Next push to launch approved v34,
record run ID, then STOP as user preference. Last phone TWRP/v33, no writes.

### END-TO-END GPU PREFLIGHT COMPLETED; AUDIT ONLY (2026-11-21)

User asked to inspect upcoming problems before another one-fix/one-boot loop.
Added consolidated review/batching plan near top of gpu/README.md. No driver
code/workflow changes, Actions, download of large assets or phone I/O.
Reviewed current memory module, donor ABI/DRM/EAGL/build scripts, SweetSurface
patch, stock FW metadata, primary ARM SMMUv2 and Qualcomm/mainline GPU sources.

Immediate grouped findings for next SMMU change:
- TCR2 0x11->0x71 difference is defined TBI0/TBI1 bits5/6 (ARM16.5.39),
  not reserved bits or proof of denied access. Need explicit IOVA/tag policy.
- Initial CBA2R.VA64=0 requires checking original TCR.EAE before selecting
  32/64-bit TTBR snapshot/restoration width; current unconditional64-bit access
  is not generally valid for an original AArch32 short-descriptor context.
- Cleanup restores TTBR before TCR/TCR2/format. Qualcomm writes controls
  before table registers because they affect field interpretation. Restore
  original interpretation first, remain disabled, verify modified fields.
- CBAR restore0 failure still unresolved. Initial type0 means stage2 while
  ID0 advertises no S2; this is a lead, not a confirmed cause. Do not silently
  mask the failure or claim exact restoration. Need model hardware-normalized
  fields, context type restrictions and format-specific access/order together.

Broader dependencies confirmed: no real memory routing/DMA path, firmware/PAS13
loader, A610 CP/ring/fence implementation, LemonGPU user client, built iOS Mesa/
EAGL binaries or SweetSurface GPU import/coherence/presentation integration.
A610 uses wrapper path/132KiB GMEM/4GiB GPU-VA quirk, not A630 GMU/HFI setup.
ZAP ELF PT_LOAD PA5000 is relocatable, not absolute destination; preserve
loader ownership/authentication and full physical addresses above4GiB.
Documented userptr lifetime/cache/fence/IOVA/import constraints; fake backend
cannot prove hardware completion. Current Intel CI cannot run HOST=1 arm64
macOS binaries; supply actual Xcode/Python paths for future userspace build.

Rechecks PASS: tools/test-lemon-gpu.py actual bridge/fake ABI/4K16K/gates and
ARMv8 crosscompile, private research/gpu-preflight-tests.txt; all5 local20H392
cache hook targets via check-lemon-gpu-cache.py (gpu-preflight-cache.txt).
Private gpu_preflight_assets.py verified all stock FW manifest hashes/sizes,
parsed ZAP headers; Mesa archive HEAD200/91661844 bytes only (no tarball
download/hash/build claim). git diff --check PASS.
Next: prepare grouped SMMU contract/model fixes based on audit, not an Actions
run yet. Hardware uncertainties cannot all be eliminated through static review.

### V33 LOG: BUFFER READY; TCR2 READBACK/CBAR RESTORE MISMATCH (2026-11-21)

User returned TWRP. Read-only log research/read_v33_log.py -> private
lemon-v33-log.bin/.txt,total131775/flush38. Power stage5 succeeds,5/5 CPUs.
Same SMMU capability snapshot/GFSR0/ATS0. Bank0 CBAR/CBA2R0,FSR0,
SCTLR0x14536108,TTBR0=0x2c087ded1242b8a0,TTBR1=0x110910d908433260.
Three snapshots stable and bank unrouted; allocation/table/software walk
reached ready PA0x102d90000,size20480. Then TCR2(offset8010) strict readback
expected0x11,actual0x71. Could be hardware normalization/fixed fields; not yet
proven an access denial. Context config aborted before TTBR installation.
Cleanup CBAR(offset1000) restore expected0,actual0x1f300, so restored=0 and
20KiB intentionally retained for this boot. No SCTLR writes, context enable,
ATS/TLB/GPU DMA/stream routing. User subsequently rebooted to TWRP; record
does not claim previous hardware context restoration. Need investigate writable
CBAR/TTBCR2 field masks and reset/type behavior before next kernel test;
do not blindly ignore discrepancies. No new code/Actions/flash/reboot in log read.
Last phone TWRP/v33; boot full SHA76213c15046a6113d9e19da4aef1747d694831ab6827a15e79d1924525a516d7.

### V33 FLASHED AND REBOOT REQUESTED (2026-11-21)

User explicitly approved flash/start with "да". research/flash_v33.py passed
prior v32 partition hash, boot target/size and protected hashes; wrote
17002496 bytes to boot. Prefix readback matches image SHA256
74824815cdeb8c682dd454db800fc8e18e8b372243380cca7740009de4a9f130.
Full boot SHA25676213c15046a6113d9e19da4aef1747d694831ab6827a15e79d1924525a516d7.
Recovery/dtbo unchanged. adb reboot completed successfully. Await user return
to TWRP after2-3min to read persistent v33 log. Hardware test outcome unknown;
no hardware translation/rendering claim.

### V33 SUCCESS; BOOT READY, AWAIT FLASH APPROVAL (2026-11-21)

Run44916435156 success at e2279aed37adebf07ab3266794785afec445152b.
Job9m44s (14:55:33..15:05:17Z). KDK and compiler caches restored;
1074/1075 cacheable calls hit (99.91%), one miss. <=6min not reached.
Private log research/v33-actions.log. Downloaded xnu-kernel to
xnu/out-gpu-memory-disabled-kernel; SHA256SUMS/ARM64 Mach-O verified.
Kernel SHA256b073e66ae5b0150e52f523f3b967cfbcfba6e10e6c2c43c925e6bd93df09403c.
research/build_gpu_memory_v33_boot.py passed layout/RAM/ADT/DTB/marker checks.
Boot shim/out/lemon-gpu-memory-disabled/boot-lemon-gpu-memory-disabled-v33.img,
17002496 bytes SHA256
74824815cdeb8c682dd454db800fc8e18e8b372243380cca7740009de4a9f130.
Private research/flash_v33.py prepared for prior full v32 boot hash
d07838d7f3202f061de10a088541a701987fd31b6be4176e433c28734cb6b7ea,
with exact target/size/readback and recovery/dtbo hash checks. ADB recovery
confirmed. No partition writes/reboot; await explicit user flash approval.

### V33 ACTIONS STARTED; STOPPED (2026-11-21)

User explicitly approved launch with "да". Pushed
e2279aed37adebf07ab3266794785afec445152b to fork/lemon-bringup.
Run44916435156 confirmed in_progress for exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44916435156
Includes port0035 stable disabled-bank handling and existing CI caches.
Stopped after launch; no waiting/download/phone I/O/flash/reboot. User will
report completion. Phone last observed TWRP/v32.

### V33 DISABLED BANK STATE CHECK PREPARED; NO ACTIONS (2026-11-21)

User approved investigating Qualcomm access path. Read-only TWRP queries:
arm-smmu bound at59a0000.kgsl-smmu, GPU Adreno610v1, user/secure IOMMU groups
20/21 in dmesg; /proc/iomem confirms59a0000..59affff. No debugfs directory,
/dev/mem or loadable modules interface available; no raw recovery MMIO reads
attempted. Source comparison uses official Xiaomi lime-q-oss arm-smmu.c,
arm-smmu-regs.h/kgsl_iommu.c saved privately research/qualcomm-smmu.
Downstream CB base=resource_size/2 matches59a8000. Live FDT skip-init skips
context-bank reset; handoff/bitmap reservation uses valid translating SMR/
S2CR entries, not zero TTBRs. Static-cb property absent, so no evidence to
invoke SCM restore-sec-cfg blindly. V32 SCTLR.M=0 despite nonzero other fields.
This identifies an overly strict all-zero guard, not proof that all observed
register values are valid/accessible or that GPU translation already works.

Port0035 (staged0116) permits stable nonzero SCTLR/TTBR only on no-ATS path,
with M=0, FSR0, existing CBAR/CBA2R ownership guards and no translating stream
to CB0. Three snapshots of configuration/TTBR/SCTLR/FSR plus repeated stream
surveys must agree before allocation/context writes. ATS path keeps prior
empty-bank requirement. No-ATS never writes SCTLR, ATS/PAR/ATSR or TLB regs.
Save/restore original TTBR0/1 instead of assuming zeros, verify before free.
No routing/global/secure/other-bank access added, no GPU DMA or rendering.

Actual module ASan/UBSan host model36 alternate cases plus table corruption
checks PASS, including exact v32 nonzero state restored, active/routed/unstable
refusal and failed original TTBR restoration retaining buffer. Full module
ARMv8.0 compile PASS. Port0035 clean-applies to v32 and reproduces tested
module. Workflow YAML/bash/pinned build script checks and diff checks PASS.
Private research/gpu-memory-disabled-bank-tests.txt, source in working XNU.
Builder research/build_gpu_memory_v33_boot.py expects
xnu/out-gpu-memory-disabled-kernel; new stable-bank marker required, output
shim/out/lemon-gpu-memory-disabled/boot-lemon-gpu-memory-disabled-v33.img.
Full macOS compile/hardware pending. No push/Actions/partition writes/reboot.
Phone remains TWRP/v32. Next user authorizes Actions, then stop after launch.

### V32 LOG READ: BANK0 UNKNOWN STATE; NO CONTEXT WRITES (2026-11-21)

User returned TWRP. Read-only userdata log via research/read_v32_log.py:
private lemon-v32-log.bin/.txt,130416 bytes,flush29. Power stage5 succeeds.
CR0=0x220406 ID0=0x4c017e04 ID1=0x20000005 ID2=0x5511 ID7=0x24 GFSR=0 ATS=0.
No-ATS fallback correctly reached bank0 survey without unsupported ATS access.
Bank0 CBAR=0 CBA2R=0 SCTLR=0x14136108 FSR=0,
TTBR0=0x2c087de51242b820 TTBR1=0x110910d908433320.
Stopped bank0 occupied/unknown before context writes or allocation. These
unexpected values do NOT establish a valid inherited mapping; firmware/HYP
mediation, access/layout or unknown state remain to investigate. Do not clear
the registers or borrow another bank blindly. Need compare downstream Qualcomm
SMMU ownership/register access path and live recovery driver state first.
5/5 CPUs/SGI verified; SpringBoard/backboardd exec found, no panic( found.
No code changes/Actions/partition writes/reboot during this log check.
Last phone TWRP with v32; full boot hash unchanged from flash record.

### V32 FLASHED AND REBOOT REQUESTED (2026-11-21)

User explicitly approved flash/start with "да". research/flash_v32.py passed
prior v31 partition hash, exact boot target/size and protected hashes, wrote
17002496 bytes to boot. Prefix readback SHA256 matches prepared image
e5fbdbb788b4fa22a232d8d8e41ea666630daf32dca56443e1b24ed4992199d3.
Full boot SHA256d07838d7f3202f061de10a088541a701987fd31b6be4176e433c28734cb6b7ea.
Recovery/dtbo unchanged. adb reboot completed successfully. Await user return
to TWRP after2-3min to read persistent v32 SMMU no-ATS test result.
Hardware outcome unknown; this fallback checks disabled-context configuration,
not hardware GPU translation or rendering.

### V32 SUCCESS; CACHES SAVED, BOOT READY (2026-11-21)

Run44912933122 success at exact e384d62417d7a4fa7231700fae4572679d94bef2.
Job19m45s (14:15:00..14:34:45Z), Build16m29s; cold run did not speed up.
ccache1075 cacheable calls/1076,0 hits/1075 misses,~0.1GB. Both compiler and
KDK cache saved successfully. Warm run performance still unmeasured; <=6min
not established. Private full log research/v32-actions.log.
Downloaded xnu-kernel to xnu/out-gpu-memory-no-ats-kernel; SHA256SUMS and
ARM64 Mach-O checked. Kernel SHA256
876e207b2351fecab97c34819511613eac5edb1780f2570f0b472fd52208c034.
research/build_gpu_memory_v32_boot.py passed layout/RAM/ADT/DTB/marker checks.
Boot shim/out/lemon-gpu-memory-no-ats/boot-lemon-gpu-memory-no-ats-v32.img,
17002496 bytes SHA256
e5fbdbb788b4fa22a232d8d8e41ea666630daf32dca56443e1b24ed4992199d3.
Private research/flash_v32.py prepared for previous full v31 boot hash
63de7c4f5eba57058ecfd98d67b159f85118558709847f60b64b45cae1a4951f,
with exact target/size/readback and protected recovery/dtbo checks.
ADB recovery confirmed. No partition writes/reboot; await user flash approval.

### V32 WITH CI CACHES QUEUED; STOPPED (2026-11-21)

User approved launch with "давай". Pushed
e384d62417d7a4fa7231700fae4572679d94bef2 to fork/lemon-bringup.
Run44912933122 confirmed queued for exact SHA:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44912933122
Includes port0034 no-ATS fallback plus KDK/ccache/header parallelism changes.
First run populates caches; no speed guarantee yet. Stopped after scheduling,
no waiting/download/flash/reboot/phone I/O. User will report completion.

### ACTIONS SPEEDUP PREPARED LOCALLY; NO PUSH/RUN (2026-11-21)

User asked to speed up Actions. v31 job lasted11m18s, Build10m29s; KDK
installation ~64s, XNU installhdrs ~113s, kernel build ~5m56s. Queue excluded.
Workflow now caches installed default KDK13.5_22G74 only (not all KDKs), and
uses native XNU CCACHE support (MakeInc.def KCC/KC++/AS). Brew adds ccache;
cache2GiB, compiler_check=content, no sloppiness/ignored headers. Compiler cache
restore prefix scopes OS/arch/Xcode16.4/DXB SHA/macOS/config/machine; unique
commit/attempt keys save updated results across edits. No object tree/fakeroot
cache that could silently skip the build or retain stale exported headers.
Pinned build.sh installhdrs gains -j8 (same parallelism as kernel build).
Cache stats zeroed after restore and printed after build for real hit counts.
Runner-owned KDK parent permits cache restore; KDK path retained for existing
build.sh install/detection. Existing tests/artifacts/ARMv8 flags unchanged.

Private research/check_ci_cache.py PASS: YAML parse, bash -n all run steps,
executes actual inline edit against GitHub-fetched exact DXB SHA build.sh,
asserts xcconfig and parallel headers edits. git diff --check PASS.
Runtime macOS/cache performance unverified; first build populates caches and
may be as slow/slower. No <=6min guarantee. No Actions/push/phone I/O.
V32 no-ATS change remains prepared in prior commit e6e4485. Next user may
authorize push to trigger one combined v32+CI-speedup run, then stop.

### V32 NO-ATS CHECK PREPARED LOCALLY; NO ACTIONS (2026-11-21)

User requested changing the failed v31 check. Added port0034 after0033,
workflow stages0115. ATOSNS no longer rejects the whole memory probe.
All existing layout/stage1/ownership/clock/physical bounds guards retained.
Logs now include GFSR and ATS availability. A bounded software table walk
checks both data mappings and the unmapped following page before any context
configuration. ATOSNS path programs/readbacks known idle, unrouted CB0 while
keeping SCTLR disabled, then restores original registers and releases memory
only after restoration is verified. No ATS1PR/PAR/ATSR or TLB operations on
this path. Logs explicitly distinguish configured=1 from translated=0.
ATS-capable path retains hardware test and disable/drain cleanup. No streams,
global reset or other banks modified. No real GPU DMA/translation proof yet.

Host actual-code ASan/UBSan tests PASS (31 alternate cases plus table corruption
checks), including exact v31 ID/CR0 snapshot, no-ATS ignored config write,
failed restoration retaining allocation. Mock forbids unsupported register
accesses/context enable on all ATOSNS cases. Existing ATS cases still PASS.
ARMv8.0 actual module cross-compile PASS. Patch0034 clean apply to tested v31
source reproduces tested module. Non-patch git diff --check PASS.
Private tests research/gpu-memory-no-ats-tests.txt; working XNU module updated.
Prepared private research/build_gpu_memory_v32_boot.py; expects kernel in
xnu/out-gpu-memory-no-ats-kernel, requires new no-ATS marker, output
shim/out/lemon-gpu-memory-no-ats/boot-lemon-gpu-memory-no-ats-v32.img.
Full macOS XNU build and phone outcome pending. No push/Actions/phone I/O.
Last phone TWRP with v31, full boot hash
63de7c4f5eba57058ecfd98d67b159f85118558709847f60b64b45cae1a4951f.
Next: user authorizes Actions; after launch stop and wait for completion report.

### V31 LOG READ: ATS UNSUPPORTED GUARD; NO CONTEXT WRITES (2026-11-21)

User returned to TWRP; ADB recovery confirmed. Read-only userdata tail via
research/read_v31_log.py saved private lemon-v31-log.bin/.txt,128005 bytes,
flush24. All4 RPM requests accepted; GPU power stage5 again succeeds.
SMMU survey: CR0=0x220406 ID0=0x4c017e04 ID1=0x20000005 ID2=0x5511 ID7=0x24.
Stopped at unsupported/protected/global-fault guard before context writes,
buffer allocation or table/ATS tests. ID0 bit26 ATOSNS is set, sufficient to
trigger this guard. Local primary Linux arm-smmu.h defines ATOSNS BIT26;
arm-smmu.c enables TRANS_OPS for SMMUv2 only when this bit is clear.
Thus the proposed ATS self-test is unavailable here, not evidence that normal
GPU stream translation is unavailable. Other unprinted guard state (GFSR)
not ruled out. Need adapt validation path rather than simply remove guard
and issue unsupported ATS. Bank0 state/ownership still unexamined in hardware.
5/5 CPUs/SGI verified, SpringBoard/backboardd exec found; no panic( found.
No new Actions, code changes, partition writes or reboot in this log check.

### V31 FLASHED AND REBOOT REQUESTED (2026-11-21)

User explicitly approved flash/start with "да". research/flash_v31.py passed
prior boot hash, target/size and protected partition checks; wrote17002496 bytes
to boot only. Prefix readback SHA256 matches prepared image
f9784eaac1166b34b7b5e696f5d7629783c947b14dc05090904e1ee63b8762b9.
Full boot SHA25663de7c4f5eba57058ecfd98d67b159f85118558709847f60b64b45cae1a4951f.
Recovery/dtbo hashes unchanged. adb reboot completed successfully.
Await visible boot result, then return to TWRP to read persistent v31 log.
SMMU translation test hardware outcome still unknown; no GPU rendering claim.

### V31 BUILD SUCCESS; BOOT READY, AWAITING FLASH CONFIRMATION (2026-11-21)

Run44910287337 success for607947bf9611ca39773c8d17e5f751950ad2aa5d.
Downloaded xnu-kernel to xnu/out-gpu-memory-kernel; SHA256SUMS verified,
ARM64 Mach-O and expected markers checked. Kernel SHA256
65701e946da13c5f349ba9d97a36341822006e077338fc509d0a47c26d7eae53.
research/build_gpu_memory_boot.py passed layout/ADT/RAM/DTB checks.
Boot shim/out/lemon-gpu-memory/boot-lemon-gpu-memory-v31.img,17002496 bytes,
SHA256 f9784eaac1166b34b7b5e696f5d7629783c947b14dc05090904e1ee63b8762b9.
Private research/flash_v31.py prepared with prior v30 full partition hash
bf897d4b1069d12e188bb2305cb315d5f0207a380134ac424efe53fc0cfa6203,
exact boot target/size and recovery/dtbo preservation/readback checks.
Not executed; no partition writes or reboot. Next: user confirms flash/start.

### V31 ACTIONS STARTED; STOPPED (2026-11-21)

User approved launch with "да". Pushed commit
607947bf9611ca39773c8d17e5f751950ad2aa5d to fork/lemon-bringup.
Run44910287337 confirmed in_progress:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44910287337
Stopped after launch as requested; no waiting, artifact download or phone I/O.
User will report when the build finishes. Last phone state remains v30/TWRP.

### COMBINED MEMORY TEST PREPARED LOCALLY; NO ACTIONS (2026-11-21)

User requested combining SMMU survey, buffer/tables and translation check.
Patch0033 adds opt-in lemongpu6. Existing power probe now returns stage5 bool;
memory runs only after verified config/RPM/domain/clocks success. Old mode5
behavior unchanged. New bsd/dev/lemon_gpu_memory.c checks required buses/CX,
sets GPUCC HLOS SMMU vote5000 then reads SMMU59a0000 (size10000).
No phone I/O/push/Actions/flash/reboot in this work; last phone state v30/TWRP.

Conservative capability guard: SMMUv2 major2,4KiB registers/4K translation,
CB base8000,1..8 banks, NUMS2CB0, NUMSMRG1..128, SMS/S1TS, ATS available,
OAS code0..5, no EXID/client-disabled/global fault state. Only known Adreno
GPU-user CB0 (Linux arm-smmu-qcom pins GPU to0 + live FDT gpu-offseta8000).
No other/secure context pages accessed. Refuse CB0 if valid translation SMR
references it, SCTLR/FSR/ATSR active, retained TTBRs, unknown CBAR/CBA2R VMID.
Do not infer firmware ownership solely from disabled translation.

When guards pass: allocate contiguous20KiB (3 table pages+2 data pages), verify
all physical pages and OAS bounds, three-level4K AArch64 stage1 tables mapping
IOVA20000000/20001000 only; clean dcache. Save bank registers, writable probe,
configure private CB0 with no SMR/S2CR changes, no DMA. ATS1PR checks two expected
PAs and fault at20002000. No shader/firmware/CP execution or GPU data test.
Disable/drain ATS+TLB, restore saved config/readbacks, clear only bank faults
from initial FSR0. Free only if cleanup is confirmed; otherwise retain20KiB
to avoid a page walker using freed memory. No global reset/unvote. Explicit
x9/w9 STR for SMMU MMIO avoids Qualcomm HYP WZR/XZR store bug noted by Linux.

Actual-code ASan/UBSan MMIO model with independent PTE walker and28 guard/fault
cases PASS; module ARMv8.0 compile PASS including real assembly. Known mapped/
unmapped translations, blocked writes, physical bounds/contiguity, active or
protected state, bad ATS PAR, timeout, disable/restore failures/retention tested.
Mode6 stop-before-memory gates and existing power tests PASS. This is MODEL
evidence; full macOS XNU compilation/hardware unverified. Logs private
research/gpu-memory-tests.txt, memory-gate-tests.txt, memory-power-tests.txt.
Local workflow stages0114 + memory test. v31 builder research/build_gpu_memory_boot.py
prepared, input xnu/out-gpu-memory-kernel/kernel.development.sweet, output
shim/out/lemon-gpu-memory/boot-lemon-gpu-memory-v31.img; lemongpu6, memory marker
required. No new kernel/image. Next user authorizes Actions, then flash approval.
References documented in gpu/README.md; donor Pixel3 used only as reference,
no A630 bank/GMU constants copied into A610 mapping.

### REQUIRED CLOCK FIX PREPARED; MEMORY SETUP DEFERRED, NO ACTIONS (2026-11-21)

V30 HARDWARE SUCCESS: returned to TWRP, ADB recovery available. Read-only
userdata tail via research/read_v30_log.py; private lemon-v30-log.bin/.txt,
SWEETLOG total122501/flush15. GLINK handshake lcid1/rcid2 complete; all4 RPM
requests accepted with matching ACKs again. CX/GX ON. Exact final lines:
LEMON GPU POWER: optional CX clocks unchanged snoc=0x80000000 gfx=0
LEMON GPU POWER: ready core320MHz GMU200MHz configuration; no GPU commands
LEMON GPU POWER: end stage=5 cx_status=0x80001fe0 gx=0xf8222000 gfx=0x4221 gmu=0x4221
Stage5 COMPLETE, required GX/GMU enable bit0 set and CLK_OFF31 clear. PLL/rate/
RCG readbacks passed; nominal320/200MHz inferred from configuration, not measured.
Optional GPUCC108c/10a4 untouched. Original line blocker resolved in this run.
5/5 CPU/SGI verified; SpringBoard/backboardd exec found, no panic found. No GPU
firmware/command execution/SMMU or accelerated drawing tested yet.
Next GPU step: inspect inherited Adreno SMMU59a0000 (with required HLOS vote
5000 + GCC buses/CX guards) before mapping memory; respect secure/user streams
and skip-init state. No SMMU writes or new CI/flash/reboot during collection.
Phone remains TWRP with v30 installed. Do not claim Metal/GLES acceleration.

V30 FLASHED AND REBOOT SENT: user explicitly confirmed "да". flash_v30.py
verified prior full v29 boot checksum, sde49/134217728 target, image/transfer
hashes and protected recovery/dtbo hashes. Wrote only boot17002496 bytes;
prefix readback matches53a4189f22377d40c8685b65596da9fb82105e2f1567593c7403e8cc04321f84.
Full boot SHA bf897d4b1069d12e188bb2305cb315d5f0207a380134ac424efe53fc0cfa6203.
Recovery/dtbo unchanged, userdata untouched. adb reboot succeeded; device
disconnected. Hardware result unobserved. Next wait60sec, return TWRP, read
RPM POWER/GPU POWER end-stage and required GMU/GFX branch state from log.
No SMMU setup, firmware or rendering in this image.

V30 READY: run44906323319 SUCCESS source0cf914a78f874ba628990b69abf53cd7409de8ec.
Downloaded xnu-kernel via gh; SHA256SUMS, ARM64 Mach-O and new clock marker PASS.
Kernel SHAc7b35fc0fb5d2e486c67160276c54f2d9c72fc6f9ff9986e7b773a94d42bdd99.
Packaged research/build_gpu_required_boot.py; layout/ADT/RAM/DTB checks PASS.
Image17002496 bytes: shim/out/lemon-gpu-required/boot-lemon-gpu-required-v30.img
SHA53a4189f22377d40c8685b65596da9fb82105e2f1567593c7403e8cc04321f84.
lemongpu5, other args unchanged. ADB recovery connected. Prepared private
research/flash_v30.py with exact prior v29 full boot checksum, protected
recovery/dtbo and prefix readback checks. NOT executed; awaiting boot write/
launch confirmation per AGENTS. Phone remains v29/TWRP. No new CI/phone writes.

V30 ACTIONS STARTED; STOPPED: user explicitly said "запускай". Pushed
0cf914a78f874ba628990b69abf53cd7409de8ec to fork/lemon-bringup. Run44906323319
confirmed IN_PROGRESS https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44906323319
Stopped after launch per earlier preference. No waiting/download/phone writes
or reboot. Next check this run/source and package v30 after user reports done.

User: investigate108c, combine memory setup if possible, otherwise line only.
Compared official Xiaomi MiCode lime-q-oss gpucc-bengal.c and clk-branch.c:
108c CX_SNOC_DVM is HALT_DELAY, waits10us, no enable-bit readback requirement.
Definition EXISTS/registered; do not call it nonexistent or broken. Its zero
readback in v29 does not prove clock-off (CLK_OFF31 clear). Live GPU/SMMU
consumer lists omit GPUCC108c and10a4, require GCC36018 SNOC instead. Mainline
SM6115 consumers agree. Patch0032 removes requests for both unneeded GPUCC
CX branches, logs their read-only state, keeps checks on all required buses,
GMU1098/GX1054. Cold consumer ownership guard on10a4 still preserved to prevent
retuning a possibly used PLL. Required-stage failures remain fail-closed.

Full memory/SMMU setup not combined: live kgsl-smmu59a0000 has qcom,skip-init,
dynamic/3-level properties and separate secure/user streams; inherited XNU
SMMU identity/context/stream state not yet observed, no ready A610 mapper.
This is the user's allowed line-only fallback, not a claim SMMU can never be
in the same image. No SMMU/core access, page-table writes or extra votes added.

Actual MMIO model uses observed108c0 and forbids writes to108c and10a4. Final
required clocks succeed in model; optional values stay unchanged. Existing
fault cases + new stuck required GMU case14 stop as expected. ASan/UBSan and
ARMv8.0 compile PASS; research/required-clocks-tests.txt. No hardware proof yet.
Local workflow stages patch0113. Private builder research/build_gpu_required_boot.py
ready for v30: input xnu/out-gpu-required-kernel/kernel.development.sweet;
output shim/out/lemon-gpu-required/boot-lemon-gpu-required-v30.img, lemongpu5,
requires optional-CX log marker. No new kernel/image, CI/push or phone I/O.
Next user may authorize Actions; then package and confirm flash as usual.
References stored in gpu/README.md. Current phone remains v29/TWRP.

### COMBINED GPU POWER TEST PREPARED LOCALLY; NO ACTIONS (2026-11-21)

V29 HARDWARE RESULT: returned TWRP, ADB recovery available. Read-only userdata
tail via research/read_v29_log.py -> lemon-v29-log.bin/.txt, total133642/flush35.
GLINK handshake COMPLETE lcid1/rcid2; actual extra channel is glink_ssr rcid3,
successfully skipped. All4 RPM requests have matching ACK accepted=1:
MX floor256, CX floor128, MX enable1, CX enable1. First proven RPM request path.
GPU: begin cx222001/cx_status5ff4/gx222001; CX on and GX on both logged.
PLL1 cold mode0/user1/L0 configured; PLL lock/readbacks and core/GMU RCG
updates passed (otherwise stage4 unreachable). Frequencies only config-derived.
Stopped stage4 at GPUCC CX_SNOC_DVM branch108c:
LEMON GPU POWER: timeout reg=0x108c value=0 mask=0x80000001 wanted=0x1
LEMON GPU POWER: end stage=4 cx_status=0x80001fe0 gx=0xf8222000 gfx=0x80004220 gmu=0x80004220
CX/GX physical PWR_ON bits verified. Earlier three GCC bus branches returned
success, then108c enable-bit readback failed. Do not assume CLK_OFF: value0
has CLK_OFF31 CLEAR but enable0 CLEAR too. Could be unsupported/RO/optional
branch or overly strict readback; exact cause requires downstream Bengal
clock driver/live FDT comparison. Do not blindly remove safety checks.
GMU/GFX final branches not enabled (sequence short-circuited before1098,
10a4,1054). No GPU commands/rendering/firmware/SMMU yet. Mainline generic
108c branch may be unnecessary on this board; next inspect required clocks.
5/5 CPUs/SGI and SpringBoard/backboardd exec seen; no panic found.
No new code/Actions/phone writes/reboot during collection. Phone stays TWRP/v29.

V29 FLASHED AND REBOOT SENT: user explicitly confirmed "да". flash_v29.py
verified prior full v28 boot SHA, sde49/134217728, image/transfer hashes and
protected recovery/dtbo hashes. Wrote only boot17002496 bytes; prefix readback
matches70abbcd0a748a7ec39646dcf7e3bd76164b855999df2d4a7bd728d2ee32a781a.
Full boot SHA0e3d79490d09ad0743af86119e379fe3998994540379840ee3d704464baa9c79.
Recovery/dtbo unchanged, userdata untouched. adb reboot returned success;
device disconnected. Actual combined RPM/power/clock results unobserved.
Next wait60sec, return TWRP, read LEMON RPM OPEN / RPM POWER / GPU POWER logs.
No claim of GPU power or graphics acceleration until real hardware log checked.

V29 READY: run44900330721 SUCCESS, source182087ceb445b0a3a613365557b19e7e984d6080.
Downloaded xnu-kernel via gh; verified SHA256SUMS, ARM64 Mach-O, combined power
markers. Kernel SHAe14e4e8032b4d055f1de4815a81035bd582fe8772e9388c98e9bc8eb54b9a45c.
Packaged research/build_gpu_combined_boot.py, all boot layout/ADT/RAM/DTB PASS.
Image17002496 bytes: shim/out/lemon-gpu-combined/boot-lemon-gpu-combined-v29.img
SHA70abbcd0a748a7ec39646dcf7e3bd76164b855999df2d4a7bd728d2ee32a781a.
lemongpu5, other args unchanged. Phone ADB recovery available, v28 still installed.
Prepared research/flash_v29.py with exact prior v28 full boot hash, protected
recovery/dtbo checks, transfer/readback hashes; NOT executed. Await concrete
boot write/launch confirmation per AGENTS. No new CI/phone writes/reboot.

V29 ACTIONS STARTED; STOPPED: user explicitly said "запускай". Pushed
182087ceb445b0a3a613365557b19e7e984d6080 to fork/lemon-bringup. Run44900330721
confirmed IN_PROGRESS https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44900330721
Stopped after launch per user's earlier preference. No waiting/download/phone
writes/reboot. Next check this run/source and package v29 when user reports done.

Final checks also cover the observed target OPEN -> extra OPENs -> ACK order,
and rejected reset/clamp writes before GX power-up. Final logs:
research/combined-rpm-tests-final.txt and combined-power-tests-final.txt.
Reset/clamp assertion/deassertion readbacks required; source/hardware models
still match after regenerating patch0031. All patches0025..0031 were checked
sequentially against v23; new kernel has not been compiled by macOS CI yet.

User requested merging channels + RPM request + domains/clocks in ONE boot.
Prepared patches0030/0031, mode lemongpu=5 (default off, old modes unchanged).
No new CI/push/phone writes/reboot; existing phone remains v28/TWRP.

0030: skip/log multiple well-formed unbound channel OPENs (no target ACK for
them), keep exact rpm_requests matching; bounded names<=32 as GLINK source.
Handle unbound signals/close. Generic bounded FIFO TX for control/data.
After handshake send four sequential ACTIVE requests: rwmx0/vfl256,
rwcx0/vfl128, rwmx0/swen1, rwcx0/swen1. Corner enums NOT microvolts; preserve
normal vlvl and SLEEP keys. Each needs valid req service/length and matching
msg# ACK with no err; malformed/stale/error/fragmented ACK/timeout stops.
Only single-frame ACK<=256 supported, intentionally fail closed otherwise.
Uses RPM-SMD over intentless GLINK per mainline smd-rpm.c/rpmpd.c + live FDT.

0031: only after ALL ACKs, call new bsd/dev/lemon_gpu_power.c. Config clock
guards, cold GX/disabled consumers, shared GPLL0 read-only verified600MHz.
CX collapse clear then poll hardware status1540 (not GDSCR106c!), bounded2ms.
AHB/CXO on, GX reset1008/clamp1508/collapse100c sequence + status poll.
Dedicated GPU PLL1 cold configure640MHz from upstream config, masks/readback,
lock poll; running unknown/FSM PLL rejected (never retune running PLL).
Core RCG101c config303 ->320MHz, GMU1120 config505 ->200MHz; bounded update/
root status, bus/GPU branch enables/readback; no shared PLL writes, GPU core,
SMMU, firmware or DMA. Log end stage0..5. Frequencies inferred from config,
not measured. A stop retains reached state/floors, avoiding an unvote underneath
potentially powered domains. Recovery must reinitialize power; clearing these
retained RPM votes on reboot has not been verified. This is a short diagnostic,
NOT a runtime power manager or working rendering driver. RPM ACK does not
itself prove physical voltage; domain/clock hardware status still checked.

Actual-code host ASan/UBSan tests PASS:12 extra channels, ACK good/stale/error/
length/timeout, four exact ACTIVE KVPs, old control modes, default off and
stop-before-power gate. Actual power module MMIO model validates sequence,
readbacks, cold and already-correct running PLL, timeout/failure cases and
register write masks. Full modules Cortex-A53/ARMv8.0 compile PASS. Logs in
research/combined-all-tests.txt. All is host/model evidence, NOT hardware.
Workflow locally stages0111/0112 and power test; no Actions started.
Private builder research/build_gpu_combined_boot.py ready for v29, requires
RPM POWER/GPU POWER markers and lemongpu5; input xnu/out-gpu-combined-kernel,
output shim/out/lemon-gpu-combined/boot-lemon-gpu-combined-v29.img. No image yet.
Next user authorizes Actions; build once, package and confirm boot write.

### V27 RESULT / OPEN_ACK FIX PREPARED; NO ACTIONS (2026-11-21)

V28 HARDWARE RESULT: returned TWRP, ADB recovery connected; read userdata tail
only via research/read_v28_log.py. Private lemon-v28-log.bin/.txt saved;
SWEETLOG total127162/flush31. Version1/features0 and remote rpm_requests OPEN
rcid2/name len13 accepted, then:
LEMON RPM OPEN: rejected hdr=0x30002 param=0xa tail=0x28 head=0x48
LEMON RPM OPEN: result=0; no voltage, power or GPU commands
Decode: cmd2 OPEN, remote channel3, name length10. This is ANOTHER channel OPEN,
not OPEN_ACK. Actual channel name was not logged; do not assert glink_ssr
even though length fits. The earlier nonzero ACK-param hypothesis was not
the demonstrated failure; patch0029 is protocol compatibility + diagnostics,
not a proven fix of the v27 failure. Need handle/skip unrelated channel OPEN
with bounded name/frame validation, log actual name and preserve strict target
rpm_requests matching. Linux handles multiple channels; single-channel code
currently aborts on the extra OPEN before seeing any target ACK behind it.
5/5 CPUs/SGI and SpringBoard/backboardd exec seen, no panic found; CX/GX still
222001. Physical target handshake not complete. No voltage/power requests.
No new code/Actions/phone writes/reboot this collection; phone stays TWRP/v28.

V28 FLASHED AND REBOOT SENT: user explicitly confirmed "да". flash_v28.py
verified prior full v27 boot SHA, sde49/134217728 target, local/transfer image
hash and recovery/dtbo hashes. Wrote only boot17002496 bytes; prefix readback
matches da8e181a27da42467a62e5d4150963c277f136888fa1ba29762e60af33277f7c.
Full boot SHA5c1a42fc0563d7958548ba82990f6d2b36c95851801f655b6ef58a5483e1e817.
Recovery/dtbo unchanged, userdata untouched. adb reboot returned success,
device disconnected. Hardware result not yet observed. Next wait60 seconds,
user returns TWRP, read persistent log OPEN success or rejected header/TX error.
No voltage/GPU power requests in v28; physical channel success unconfirmed.

V28 READY: run44893157363 SUCCESS source dd773cf033eb406b9a7bf538b551c3f6df0f15dd.
Downloaded xnu-kernel via gh to xnu/out-rpm-ack-kernel. Kernel SHA256SUMS,
ARM64 Mach-O and v28 rejected-header marker verified. Kernel SHA:
8c29cfd19092152a9c759be9d06403a83bbbe75f6ee37801a41f7d5916ec5de6.
Packaged research/build_rpm_ack_boot.py; layout/ADT/RAM/DTB checks PASS.
Image17002496 bytes: shim/out/lemon-rpm-ack/boot-lemon-rpm-ack-v28.img
SHA da8e181a27da42467a62e5d4150963c277f136888fa1ba29762e60af33277f7c.
lemongpu4, other args unchanged. Phone recovery connected. Prepared private
research/flash_v28.py with exact prior v27 full boot checksum, protected
recovery/dtbo hashes and prefix readback; NOT executed. Awaiting confirmation
for boot write/launch per AGENTS. No new Actions or phone writes/reboot.

V28 BUILD STARTED; STOPPED: user explicitly said "запускай". Pushed
dd773cf033eb406b9a7bf538b551c3f6df0f15dd to fork/lemon-bringup. Run44893157363
confirmed IN_PROGRESS https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44893157363
Stopped after launch per earlier preference. No waiting/download/flash/reboot.
Next check this run/source, download kernel, package v28 when user says done.

User stopped next build then said continue. Continued LOCAL work only; do not
push kernel/workflow changes or start Actions until user authorizes build.
v27 log read already: research/lemon-v27-log.bin/.txt, total123937/flush19:
GLINK version tx0/v1/features0, rx VERSION and VERSION_ACK success, tx OPEN
rpm_requests lcid1, rx OPEN rcid2/name len13, then result0. No local OPEN_ACK
received/accepted in log. Rejected header NOT logged, so actual cause unknown;
do not claim confirmed firmware OPEN_ACK param2 value. 5/5 CPU/SGI verified,
SpringBoard/backboardd exec, no panic found; live valid touch events also seen.
Phone remains TWRP/v27, boot full SHA e063cea8a32150b35a1ea544da8fb6a08241b1b6034a88156fdcdbf6d0c7690c.

Patch0029 fixes an independent protocol mismatch: OPEN_ACK matched by local
CID only as Linux qcom_glink_rx_open_ack; remove ungrounded param2==0 check,
keep open_sent and CID1 checks. Log rejected RX header/param/indices and TX
full/invalid index errors. No power/voltage/data requests or extra writes.
Added peer scenario6 nonzero ACK param2: reproduces failure before fix, passes
after fix in both OPEN/ACK orders. Existing invalid CID and other rejection
tests still PASS. Actual-module ASan/UBSan + all GPU/RPM tests and Cortex-A53
cross compiles PASS. Logs research/rpm-ack-before-fix.txt / after-fix.txt.
Workflow stages patch0110 locally. Private v28 builder prepared from v27:
research/build_rpm_ack_boot.py, input xnu/out-rpm-ack-kernel/kernel.development.sweet,
output shim/out/lemon-rpm-ack/boot-lemon-rpm-ack-v28.img; requires new reject
marker, lemongpu4 unchanged. No full kernel/image built, no new CI or phone I/O.

### RPM GLINK OPEN PREPARED; STOP AFTER ACTIONS LAUNCH (2026-11-21)

V27 FLASHED AND REBOOT SENT: user explicitly confirmed "да". flash_v27.py
verified prior v26 full boot hash, sde49/134217728 target, image/transfer hash
and recovery/dtbo checksums. Wrote only boot17002496 bytes, readback prefix
matches7882bddc1fdff8d7652f961ab30eb02dbbe766147bdf2875e8111c2da5b4b745.
Full boot SHA e063cea8a32150b35a1ea544da8fb6a08241b1b6034a88156fdcdbf6d0c7690c.
Recovery/dtbo unchanged; userdata untouched. adb reboot succeeded, phone
disconnected. Actual RPM OPEN result not yet observed. Next wait60 seconds,
user returns TWRP, read persistent log LEMON RPM OPEN lines. No voltage/GPU
power requests in this image; OPEN success still needs hardware confirmation.

V27 READY: run44845635960 SUCCESS source894910f85dda59ef3161840dc3bcf74281ad82b8.
Downloaded xnu-kernel via gh; kernel SHA256SUMS, ARM64 Mach-O and OPEN marker
verified. Kernel SHA314080ee802d24f7535e858f6fa631961b10467777698c98b87cc01c75b11983.
Packaged v27 via research/build_rpm_open_boot.py; layout/ADT/RAM/DTB PASS.
Image17002496 bytes: shim/out/lemon-rpm-open/boot-lemon-rpm-open-v27.img
SHA7882bddc1fdff8d7652f961ab30eb02dbbe766147bdf2875e8111c2da5b4b745.
lemongpu=4; other boot args unchanged. ADB recovery available. Prepared
research/flash_v27.py with exact prior v26 full boot SHA, protected partition
checks and prefix readback. NOT executed; awaiting boot write/launch confirmation
per AGENTS. Phone remains v26/TWRP. No new Actions or phone writes/reboot.

FIX BUILD STARTED; STOPPED: source894910f85dda59ef3161840dc3bcf74281ad82b8
run44845635960 confirmed IN_PROGRESS:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44845635960
Do not inspect old run for current outcome. No waiting/download/flash/reboot;
user will report completion. Full kernel fix not yet CI-verified.

ATTEMPT2 COMPILE FAILURE FIXED (2026-11-21): run44841697461 attempt2 FAILURE,
job136658847414 Build. Actual compiler error lemon_rpm.c:199 undeclared delay.
Forgot kern/clock.h; previous host harness supplied delay declaration and
masked this missing kernel include. Added include via regenerated patch0028;
test now requires this include and extracts actual delay declaration from
osfmk/kern/clock.h instead of injecting a guessed one. Actual handshake,
snapshot, GPU regression tests and Cortex-A53 cross-compiles all PASS again.
Saved failed CI log research/rpm-open-attempt2-failed.log, local retest output
research/rpm-open-local-retest.txt. No other true compiler errors identified;
optional upstream patch-skip warnings are unrelated. Next push fixed source,
launch fresh Actions run and STOP as requested. Phone unchanged in TWRP/v26.

RESTARTED: user reported Actions had been disabled and they re-enabled it.
Ran gh run rerun44841697461; API confirmed attempt2 IN_PROGRESS, same source
79bcd48bc778d6015b68aa33a7c1efe002df848c, conclusion null. Stopped after launch
as requested earlier. No download/phone writes/reboot. Next check attempt2,
not cancelled attempt1, when user reports completion.

BUILD BLOCKED (2026-11-21): user reported done, checked exact run44841697461
source79bcd48. Actual conclusion CANCELLED, not success. Job136651405449
started00:07:44Z, completed00:16:35Z. Check-run annotation exactly:
"repository invocation blocked". Check output summary/text null; cause not
explained. Do NOT assume billing, user cancellation, compiler failure or code
bug without evidence. No newer run for branch among latest4. No successful
v27 kernel available; did not package/flash/reboot or start another Actions.
Next user needs inspect GitHub run/account notice to resolve invocation block,
then rerun same source. No code changes indicated by this infrastructure result.

ACTION STARTED, STOPPED AS REQUESTED: pushed79bcd48bc778d6015b68aa33a7c1efe002df848c.
Run44841697461 confirmed in_progress:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44841697461
No waiting/download/flash/reboot. User will report completion. All four patches
apply sequentially from v23 and match tested source byte-for-byte. Next session
check this exact run and source, download kernel, package v27; hardware OPEN
still untested. No claim that a physical channel has been opened yet.

User: open channel, launch Actions, then STOP; user will report build done.
Patch0028 adds opt-in lemongpu=4, modes0/1/2/3 unchanged. Includes existing
config vote then GLINK OPEN only. Require valid TOC and fresh ALL ZERO FIFO
indices from v26 handoff; no resets/old queue adoption. Map APCS0f111000,
IPC+8 BIT0, validated live FDT + Linux sm6115 mailbox data. Negotiates
version1/features0, sends OPEN rpm_requests lcid1, checks matching ACK and
exact remote name/CID, replies remote OPEN_ACK. Accepts both OPEN/ACK orders,
handles version, READ_NOTIF and known channel signals. No RPM data packets,
rail/voltage requests, GPU power/PLL changes. Single50000x100us max poll5s,
invalid layout/index/packet/mapping/congestion aborts; no unbounded waits.
On success endpoint only opened, no background RX worker or voltage API yet.

Actual-module ASan/UBSan peer tests PASS: both OPEN orders, silent/wrong
version/ACK CID/name/length, partial frame, nonzero handoff, TX full and TX/RX
wrap, map failure, real entrypoint; host-write whitelist and no data/rail
commands. ARMv8.0 cross compile PASS. Existing RPM snapshot and GPU tests
including mode4 gate PASS. Reverse patch dry-run PASS. Working XNU tree
/home/hadirpc/lemon-gpu-probe-xnu updated. CI stages patch0109 + handshake test.
Private v27 builder research/build_rpm_open_boot.py: requires OPEN marker,
lemongpu=4; input xnu/out-rpm-open-kernel/kernel.development.sweet; output
shim/out/lemon-rpm-open/boot-lemon-rpm-open-v27.img. No image built yet.
Phone left TWRP with v26; no phone writes/reboots in this work.
NEXT: launch build and record run, STOP without waiting/downloading/flashing.

### GPU POWER REQUEST: RPM TRANSPORT PREREQUISITE FOUND (2026-11-21)

V26 HARDWARE READOUT (2026-11-21): returned to TWRP, recovery ADB connected.
Read-only userdata tail4198400 bytes via research/read_v26_log.py; private
research/lemon-v26-log.bin/.txt, SWEETLOG total120781/flush14. Exact RPM lines:
LEMON RPM: GLINK toc=0x67727430 entries=10
LEMON RPM: ap2r offset=0x200 size=0x6f8 tail=0 head=0
LEMON RPM: r2ap offset=0x900 size=0x6f8 tail=0 head=0
LEMON RPM: snapshot valid=1; channel not opened, no rail or FIFO writes
TOC/FIFO layout valid and both queues empty; this is NOT proof of endpoint
open, remote reply, request acceptance or rail readiness. Need implement
bounded GLINK version/channel handshake, rpm_requests request + matching ACK
before any CX/GX voltage/domain/PLL changes. No stale pending bytes to adopt.
Config vote succeeds4be0->4bf0; CX/GX still222001 and internal branches gated.
5/5 CPUs and SGI verified; SpringBoard/backboardd exec found, no panic( found.
Idle touch checksum failures continue; no touch interaction tested. No phone
writes/reboot/new CI in this collection. Phone remains TWRP with v26 installed.

V26 FLASHED AND REBOOT SENT: user explicitly confirmed "да". flash_v26.py
verified prior full v25 boot checksum, target sde49/134217728 and protected
recovery/dtbo checksums, transferred image hash, wrote only boot and verified
prefix SHA34cd0931a314bab894117f078f9b45aa3d3c7c27fdf03aa370ae911d0cb5f98d.
Full boot SHA a31e382336dfe7331cfa562fd8352fb9d29b02b2d993afbe2726f7868feac092.
Recovery/dtbo unchanged; userdata untouched. adb reboot returned success,
device disconnected. Hardware RPM result not yet observed. Next wait60sec,
user returns to TWRP, read persistent log LEMON RPM lines. v26 does not open
RPM channel or enable CX/GX; it is read-only RPM handoff inspection.

V26 READY: CI44838698400 SUCCESS, source3ca4f61; all tests including RPM PASS.
Downloaded xnu-kernel via gh to xnu/out-rpm-probe-kernel. CI SHA256SUMS,
ARM64 Mach-O and RPM marker verified. Kernel SHA:
fd6d556524757abffbae9262461e4338a096df7b1cc9c356a3ce369c0f53e6d8.
Packaged v26, layout/ADT/RAM/DTB checks PASS, image17002496 bytes:
shim/out/lemon-rpm-probe/boot-lemon-rpm-probe-v26.img
SHA34cd0931a314bab894117f078f9b45aa3d3c7c27fdf03aa370ae911d0cb5f98d.
Prepared research/flash_v26.py with exact current v25 full boot checksum,
protected recovery/dtbo and readback checks; NOT executed. ADB recovery
available; phone still v25. Awaiting concrete boot write/launch confirmation
per AGENTS. v26 is RPM transport READ-ONLY diagnostic, not CX/GX power enable.

Checkpoint build3ca4f6197271b97645bd7dbd8ee5c0394553de47 pushed;
run44838698400 https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44838698400
observed in_progress Build. v26 builder research/build_rpm_probe_boot.py:
input xnu/out-rpm-probe-kernel/kernel.development.sweet; output
shim/out/lemon-rpm-probe/boot-lemon-rpm-probe-v26.img, lemongpu=3 and RPM marker.
No image or new phone flash yet. Failed debugfs mount left no mount;
empty /tmp/lemon-debug directory removed afterwards.
RPM LOW_SVS enum is64 (not128), source include/dt-bindings/power/qcom-rpmpd.h.
Do not replace an inherited shared CX lvl128 request with lvl64: apps-level
aggregation/ownership must be respected; floor-key strategy needs validation.

User requested enabling CX/GX and internal clocks. Do NOT just clear GDSCs:
live FDT CX/GX parent supply is pm6125_s3_level, GPUCC also votes MX S5.
TWRP sysfs read-only: CX/GX disabled, S3 level128 enabled, S5 level256 enabled.
These are RPM corner enums, NOT microvolts and NOT XNU inherited voltage proof.
Linux sm6115.dtsi GPU320MHz requires RPM LOW_SVS; rpmpd uses rwcx0/lvl.
Existing sweet_rpmh.c targets PM6150L/SM7150 and must not be reused here.
Transport is RPM-SMD messages OVER GLINK RPM: live FDT message RAM045f0000
size7000, mailbox0f111000, IRQ194. Mainline dtsi and qcom_glink_rpm.c agree.
Do not assume legacy SMD SMEM channel despite rpm-smd compatibility node.

Patch0027 prepares opt-in lemongpu=3: reuse verified config vote/snapshot,
then read RPM RAM TOC/pipe indices/first64 pending bytes per direction.
No channel opening, FIFO pointer writes, mailbox, voltage, PLL, power writes.
Needed to determine firmware handoff before active request/ACK implementation.
Actual parser ASan/UBSan tests PASS malformed magic/count, offset overflow,
FIFO overlap/duplicates, invalid alignment/indices, wrap and no memory writes;
ARMv8.0 cross compile PASS. GPU modes0/1/2 regressions and mode3 gate PASS.
Reverse patch dry-run PASS. Actual GPU power remains OFF, not implemented yet.
TWRP debugfs mount attempt /tmp/lemon-debug failed No such device; no mount
was established, no regulator or voltage changes. No phone flash/reboot.
Next build diagnostic boot, collect RPM FIFO handoff, then add RPM request/ACK
and only then bounded CX/GX/clock sequence. Do not call this power enable.

### GPU CONFIG CLOCK ENABLE PREPARED (2026-11-20)

HARDWARE RESULT v25 (2026-11-21): user returned to TWRP, ADB recovery available.
Read userdata log tail only via research/read_v25_log.py; private .bin/.txt
saved (4198400-byte area, log total121652, flush19). Exact clock/readout:
LEMON GPU CLOCK: QMIP enabled before=0x4be0 after=0x4bf0 status=0x8
LEMON GPU PROBE: A610 snapshot cfg=0x9 qmip=0x8 vote=0x4bf0 memnoc=0x80004221 snoc=0x80000000
LEMON GPU PROBE: cx=0x222001 gx=0x222001 ahb=0x80000001 cx_gmu=0x80004220 cxo=0x80000001 gfx3d=0x80004220
Configuration vote succeeded, guarded GPUCC reads completed. CX/GX PWR_ON31
clear and SW_COLLAPSE0 set (gdsc.c definitions checked), both domains off.
Listed internal branches CLK_OFF31 set; do not claim GPU execution enabled.
Next stage requires SM6115 CX/GX power/clock prerequisites; no power/PLL/reset
or GPU core/SMMU access attempted. 5/5 CPUs/SGI verified; SpringBoard and
backboardd exec present, no panic( found. Touch identifies PID5940/ready but
later all checksum failures while idle; no live motion/interactive result
confirmed, do not infer new touch regression from this alone.
No writes/reboot/new Actions during collection. Phone remains TWRP, v25 boot.

V25 FLASHED AND REBOOT SENT: user confirmed "да". research/flash_v25.py
verified prior full v24 boot SHA, target sde49/134217728, image/transfer hashes,
recovery/dtbo hashes. Wrote only boot17002496 bytes; readback prefix matches
a889370d03326e9a907ee0a115c69e9ac579832370e978a7f1fef9ae3707215f.
New full boot SHA ca773dae1d24d2fef9fe91f1847bd9a621feec0fc837342e30eebc8601d42ad4.
Recovery/dtbo unchanged; userdata untouched. adb reboot returned success,
device disconnected as expected. Actual screen/clock result not yet observed.
Next: wait60sec then user returns to TWRP; read persistent log and inspect
LEMON GPU CLOCK / LEMON GPU PROBE lines. No acceleration expected yet.

RESULT: run44809918008 SUCCESS for370b316, all tests passed. gh download
repeated TLS timeout; GitHub connector downloaded artifact14668700210, then
local urllib fetch succeeded. Archive SHA verified against API digest
ef5fe0ecf0e50b79b921fd85da7719a971598e8d2e1fdbc7b6ea39b68281ccc7.
Extracted only kernel/SHA256SUMS; kernel checksum, ARM64 Mach-O/marker PASS:
a22b6e528b35af6b577783ec98521683afa16c1a3c406532bd9f1c3b46438d79.
Packaged v25 boot17002496 bytes, all layout/ADT/RAM/DTB checks PASS:
shim/out/lemon-gpu-clock/boot-lemon-gpu-clock-v25.img
SHA256 a889370d03326e9a907ee0a115c69e9ac579832370e978a7f1fef9ae3707215f.
lemongpu=2; five CPUs,30Hz,v23 args unchanged. Phone recovery connected.
Prepared research/flash_v25.py with exact prior v24 full boot SHA, protected
recovery/dtbo hashes and prefix readback checks; NOT executed. Hardware remains
v24. Awaiting confirmation for this boot write per AGENTS. No actual clock
enable on phone yet. After launch wait60sec then recover/read persistent log.

Build started for user's "включи": source370b3167f612e62728cb96ee4633be55bf9cc581,
run44809918008 https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44809918008
Last observed in_progress Build. research/build_gpu_clock_boot.py prepared
for v25: input xnu/out-gpu-clock-kernel/kernel.development.sweet, output
shim/out/lemon-gpu-clock/boot-lemon-gpu-clock-v25.img, requires CLOCK marker,
lemongpu=2. Patches0025+0026 sequential application from v23 matches tested
source byte-for-byte. No v25 kernel/boot on disk or phone yet.

User requested "включи" after v24 readout. Patch0026 adds lemongpu=2 opt-in:
require existing CFG_AHB enabled/not halted, RMW only GCC7900c bit4 QMIP
configuration vote, read back vote and QMIP CLK_OFF with200 x1us max polling.
On timeout clear only owned bit, preserving current other votes. Success
retains config vote and runs existing guarded GPUCC snapshot. No GPU core,
SMMU, firmware, power/reset/PLL, MEMNOC/SNOC writes or acceleration yet.
Moved GPU init before input workers; mode2 executes synchronously to avoid
racing touch setup RMW on same7900c word. Mode1 stays read-only/default0 off.
Grounded in local Linux05441d gcc-sm6115.c and clk-branch.c; upstream primary
sources also checked. Actual-module mock ASan/UBSan tests PASS for successful
vote, already voted, CFG off/halted, failed mapping/write,200us timeout,
owned rollback/other-bit preservation and ordering. ARMv8.0 compile PASS.
Reverse patch dry-run PASS. Working tree /home/hadirpc/lemon-gpu-probe-xnu.
Next full kernel build and v25 packaging with lemongpu=2; no new phone writes.

### A610 READ-ONLY KERNEL CHECKPOINT PREPARED; no build/flash yet (2026-11-20)

HARDWARE RESULT v24: returned to TWRP, ADB recovery connected. Read only
userdata tail (4198400 bytes), decoded research/lemon-v24-log.bin/.txt:
SWEETLOG version1, total119047, flush27. Exact snapshot:
LEMON GPU PROBE: A610 snapshot cfg=0x9 qmip=0x8 vote=0x4be0 memnoc=0x80004221 snoc=0x80000000
LEMON GPU PROBE: config clocks not proven on; GPUCC skipped
CFG_AHB enable bit0 set, CLK_OFF31 clear. QMIP CLK_OFF31 clear, but local
vote7900c bit4 absent. Do NOT infer clock physically off solely from missing
local vote: another voter may keep a voted clock running. Conservative guard
therefore correctly skipped GPUCC. MEMNOC/SNOC CLK_OFF31 set. Source register
mapping rechecked in Linux gcc-sm6115.c. Next hardware bring-up needs explicit
SM6115 config/bus clock votes and bounded readback before downstream access;
do not simply remove guard. No GPUCC/CX/GX/core/SMMU state observed yet.
5/5 CPUs and SGI verified, SpringBoard/backboardd exec seen, no panic( in log.
These logs do not prove an interactive desktop. No writes/reboots/new CI during
this log collection. Phone remains TWRP. GPU acceleration still absent.

PHONE TEST STARTED: user explicitly said "запускай". research/flash_v24.py
verified prior full boot v23 SHA df269ab5..., exact boot target/size, recovery
and dtbo checksums. Flashed ONLY boot with v24, prefix readback SHA matches
6bde139f36c090a6fb1442c7177a79b608abb1718b332f8a435935053f6e19ce.
New full boot SHA05f02aae6d650336d12290af78ad6e3b508a91a23d046aa4e5440cc2ca27a3ca.
Recovery/dtbo unchanged; userdata untouched. adb reboot command sent.
Next: let kernel boot 40-60 seconds, return to TWRP, read persistent log
LEMON GPU PROBE lines. Actual screen/snapshot not yet observed.

RESULT: run44801353816 completed SUCCESS at source741404a; GPU checkpoint
CI test also success. Downloaded xnu-kernel to xnu/out-gpu-probe-kernel.
Kernel SHA256SUMS verified, ARM64 Mach-O and GPU marker checked:
af0f6b59010b1ddb4f67da730aa880e1006c392b0c07a608087799966ff1a2ac
Packaged v24 with research/build_gpu_probe_boot.py; all boot layout/payload/
ADT/RAM/DTB checks PASS. Image17002496 bytes (4151 blocks):
shim/out/lemon-gpu-probe/boot-lemon-gpu-probe-v24.img
SHA2566bde139f36c090a6fb1442c7177a79b608abb1718b332f8a435935053f6e19ce
Phone ADB recovery available. No phone writes/reboot. Ready for boot flash
and launch; requesting confirmation per AGENTS before destructive step.
No additional Actions started. Hardware snapshot still pending.

UPDATE: user explicitly authorized Actions and requested stopping immediately
after launch. Pushed741404a10d082f659740d0b78455fba87a2bd475 to fork/lemon-bringup.
Run44801353816 confirmed in_progress:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/44801353816
Stopped without waiting, downloading, flashing or rebooting. Next session:
check this run result before packaging v24. Earlier NO ACTIONS restriction
is superseded for this run only.

Patch0025 adds bsd/dev/lemon_gpu.c and a Lemon-only UFS attach hook after
persistent logging starts. Default off; lemongpu=1 starts a snapshot worker.
Reads GCC CFG_AHB36004/QMIP36040/vote7900c/MEMNOC3600c/SNOC36018.
Only when CFG enabled/not halted and QMIP voted bit4/not halted, reads GPUCC
CX/GX GDSC and four clock status registers. Addresses grounded in live FDT
and Linux SM6115 drivers. No register writes, GPU core/SMMU access, firmware,
LemonGPU service or acceleration. This is NOT a working GPU initialization.

Applied locally to /home/hadirpc/lemon-gpu-probe-xnu (copy of lemon-v23-xnu).
tools/test-lemon-gpu-probe.py PASS: actual code with ASan/UBSan MMIO mocks,
default off, single start, parent clock guards, mapping failures, read whitelist;
full module with real barrier cross-compiled for Cortex-A53/ARMv8.0 PASS.
Workflow stages patch0106 and this test; local edits only, no Actions run.
Private research/build_gpu_probe_boot.py prepared from v23 builder: requires
new kernel marker, adds lemongpu=1, retains five CPUs/RAM/30Hz/touch/v23 args.
Input xnu/out-gpu-probe-kernel/kernel.development.sweet; output
shim/out/lemon-gpu-probe/boot-lemon-gpu-probe-v24.img. No new kernel/image yet.

Phone remains TWRP with v23 installed; no writes/reboot this stage.
Previous NO ACTIONS restriction retained pending explicit clarification for
this specific diagnostic build. Do not push kernel changes (push triggers CI)
until resolved. Next: full XNU CI build, package/validate boot, hardware log.

### PIXEL3 GPU USERSPACE PORT STARTED: imported/adapted, host tests PASS; no GPU boot (2026-11-20)

User requested "попробуй pixel3". Previous NO ACTIONS restriction retained.
Cloned pinned737278ac173883599cfade65627e69b0376083a6 to ignored research/pixel3-donor.
Imported ONLY32 userspace source/build/doc files to gpu/pixel3, preserving root
MIT (LICENSE-pixel3-ios) and HakiOS notices. No kernel/GMU/power code imported.
gpu/README.md records actual stage/limits; donor READMEs remain reference only.

Adaptations: LemonGPU service; real EAGL gpu_present checks610/chip06010000 /
GMEM0x21000 before activation. Donor crash/kill guards retained. BO fallback
rounding uses actual page size, rejects zero/overflow; build flags explicit
Cortex-A53/ARMv8.0+crypto/no outline atomics. Fake backend has A610 ID fixtures
and synthetic500MHz model only (NOT hardware clock configuration).
gpu/.gitattributes keeps shell scripts LF after Windows checkout; bash -n PASS.

tools/test-lemon-gpu.py --linux /home/hadirpc/Redmi9T-Native-Linux/linux-05441d...:
ASan/UBSan compile/execution of actual bluedrm + fake IOKit backend PASS:
Linux DRM struct/offset ABI assertions, BO map, submission/fences, CPU_PREP,
close and stale handle. Actual EAGL gate tests absent/wrong service/GPU/chip/
GMEM/response size/errors; actual allocation rounding tested4K/16K/overflow.
Also AArch64 Linux cross-compile PASS with Cortex-A53 flags. This fake executes
NO GPU commands and renders NO pixels. Full Mesa/EAGL iOS dylibs NOT built:
no local macOS/Xcode and Actions forbidden; signatures/page sizes still pending.

tools/check-lemon-gpu-cache.py /home/hadirpc/lemon-cache-4k PASS: all5 donor
vtable targets match the prepared local20H392 cache after slide-info2 decoding.
Raw values include delta bits (initial un-decoded comparison looked different);
do not compare raw on-disk pointers directly. Not a runtime graphics test.

Phone reconnected after async request, recovery available. Read-only KGSL sysfs:
Adreno610v1; freq table950/900/820/745/600/465/320MHz, current TWRP320MHz,
reset_count0. Not XNU clock measurements. Current mapper/vendor and saved
vendor-slot0 image did not present an ext4 superblock at1080; refused to mount
or extract them. Modem mounted temporarily vfat read-only, no A610 files found,
then unmounted. No phone writes/reboot/clocks/power/firmware commands.
Previously extracted files already exist under sibling
Redmi9T-Native-Linux/downloads/v7-personal/firmware. Staged privately with
research/stage_known_gpu_firmware.py: all sizes match old extraction report;
ELF/MDT/b00/b01/b02 consistent. a630_sqe32264bytes SHA57eece0d..., a610_zap.mdt
6860bytes SHA75e47ff4...; manifest in research/lemon-gpu-firmware. No FW loaded.

NEXT: A610-specific kernel bring-up (not A630 GMU/HFI), SMMU/VA, BO/submit/
fences and IOSurface sharing; publish LemonGPU only after real submission works.
Saved FDT GPU0x5900000/GPUCC0x5990000/SMMU0x59a0000 differ from Pixel3 addresses.
Then macOS build/sign/validate4KiB-compatible dylibs and opt-in test. Do not
inject these staged sources/libraries into existing root now. Current v23 stays.
No workflow or new boot image created. Commit local only; no push that triggers CI.

### IMPORTANT CORRECTION: Pixel forks already accelerate CA via GLES, no Metal needed (2026-11-20)

User pointed to Pixel forks after earlier generic GPU estimate. Paginated all
direct ios-sweet forks using gh read APIs, then inspected original Pixel1 fork
joranv1/ios-sailfish and Pixel3 descendant andyleenz/pixel3-ios. Earlier advice
overemphasized Metal/Vulkan and missed an existing CoreAnimation GLES path.
For iOS16 UI acceleration, native Metal or Metal-on-Vulkan is NOT prerequisite.
Use these existing integration donors before proposing writing everything anew.

Pixel1 donor: joranv1/ios-sailfish main6f27e41ff249f2680540ebe8ee5ab982c5e641c9;
README reports Adreno530 GPU UI20-40fps, explicitly no Metal. tools/sweetgl/
contains actual Mesa Freedreno + DRM stand-in + EAGL shim source and build
scripts; kernel patches0119..0164 implement GPU power/SMMU/firmware/BO/submit/
present. SavoryBanana and devilAPI forks carry this same implementation.

Closer GPU-family donor: andyleenz/pixel3-ios master
737278ac173883599cfade65627e69b0376083a6. README reports Adreno630 GLES3.2,
Settings/Safari55-62fps, still no Metal. gpu/README.md, gpu/mesa-ios/README.md,
gpu/eagl-ios/README.md and actual blueeagl.c / blue_gpu_uapi.h inspected.
Mesa26.3.1 built for iOS arm64 into bluegl.dylib; bluedrm maps msm ioctls to
BlueGPU IOKit client. EAGL shim supplies CoreAnimation's private function table
and IOSurface imports; Metal lookup fails then EAGL API3 is used. Pixel3 uses
iPhone X16.7.16/20H392 path, promising match for our root, but cache-offset/UUID
hooks must be validated against our actual converted cache before use.
gpu/eagl-ios has guards/kill switches/crash-loop fallback; kernel0153,0157-0160
provide required BO/submit/import ABI. GPU route uses freedreno, NOT Vulkan.

Not plug-and-play: A630 donor uses GMU/HFI, ours A610 uses GMU-wrapper path.
Local mainline Linux05441d... a6xx_catalog.c741..772 confirms A610/SM6115,
chip06010000,132KiB GMEM,4GiB-VA quirk,a630_sqe FW name,a610_zap,gmuwrapper.
Do NOT copy A630 clock/power/firmware/register setup or its1MiB GMEM values.
Port candidates: Mesa/EAGL glue and ioctl/IOSurface ABI, then A610-specific
kernel implementation grounded in local SM6115 Linux and this phone's DT/FW.
Also adapt ARMv8.0 compile flags,4KiB kernel pages and signatures/mappings;
donor phones support16KiB. No speedup or timeline on our phone established.
Research only: no source import, Action, build, root change or flash this turn.

### GPU API OPTIONS RESEARCHED: Mesa GL/Vulkan and Metal translation (2026-11-20)

User asked whether OpenGL/Vulkan can replace writing native Metal support.
Primary references: docs.mesa3d.org/drivers/freedreno.html describes Freedreno
GL/GLES and Turnip Vulkan for Adreno6xx. Exact A610 support/version was not
verified from the device table (official GitLab/AOSP source fetch unavailable),
so do not call A610/XNU support tested. Mesa expects a kernel GPU interface;
this port still has no GPU submission/memory/firmware/sync implementation.
Changing API alone does not give CoreAnimation/SpringBoard acceleration.

Found github.com/darlinghq/indium: Metal-on-Vulkan C++ library, explicitly NOT
drop-in ABI-compatible Metal. github.com/steelbrain/metal2vulkan: beta Metal
AIR/metallib->SPIR-V translator plus runtime; no demonstrated iOS16/XNU/Adreno
integration. Potential reuse, not a ready driver. MoltenVK is Vulkan-on-Metal,
the reverse direction, so cannot replace missing Metal. ANGLE translates GLES
to backing APIs; its documented iOS backend uses Metal. Candidate research
path is XNU GPU support + Turnip + iOS-compatible Metal/CoreAnimation integration;
GL/Freedreno is another bring-up option, not an automatic system-render switch.
Only read-only local/web research this turn. No Actions/build/flash initiated.

### UPSTREAM TOUCH REVIEW: no ready IRQ handler to reuse (2026-11-20)

User stopped IRQ-handler preparation; only initial reads ran, no kernel code
changed. Then requested upstream check. Read current dipa-studio/ios-sweet main
45263bee51df4a0f55cdf9c649af886399488ddb through GitHub read APIs. Patch0060
uses touch_wait(10) polling for Goodix/Focaltech; sweettouchirq is irq_hint,
only reading GPIO level in that loop (still periodic reads). No actual touch
interrupt registration/wakeup handler there. Patch0071 adds HID edge-gesture
flags, not hardware IRQ handling. Thus no upstream Novatek/TLMM handler ready
to copy. Actions/flash prohibition remains; no remote write in this check.

### IRQ ROUTE / HOLD CHECK COMPLETE; NO ACTIONS OR FLASH (2026-11-20)

User requested next check, retaining previous prohibition on Actions. Read live
FDT (503580 bytes) to research/touch-irq-live.dtb/.dts and IRQ sysfs only; no
raw SPI, MMIO register writes, pin changes, firmware upload, root write/reboot.
Read pinned primary Xiaomi pinctrl-bengal.c, pinctrl-msm.c and qcom-mpm.c via
GitHub read APIs (not Actions). Saved ignored research/irq-* sources.
research/check_touch_irq_route.py PASS against actual live FDT and those files.

Route: GPIO93 / TLMM phandle0x11 -> SPI227 level-high -> inherited wake-gic
phandle1 -> GIC phandle0xf / INTID259. The first local route assertion assumed
direct GIC parent and correctly FAILED; followed actual wake-gic and verified
qcom-mpm forwards the same3-cell fwspec unchanged to GIC. SPI227+32=259 remains
correct, but do not skip resolving the hierarchy. Linux IRQ277 is GPIO child93;
Linux IRQ259 is an unrelated pmic_arb number, NOT physical GIC259.
GPIO93 is WEST: flat TLMM base0x400000 + WEST0x100000 +93*0x1000 gives
cfg0x55d008/status0x55d00c. Rising edge confirmed by native source/live dmesg.
Bengal intr_ack_high defaults0: native ack reads status and clears bit0, then
writes it back. Do NOT use W1C here. Keep raw-status enable set for edge IRQs;
toggling it can create spurious status according to native driver comments.

Second passive capture under research/touch-irq-hold: user first unlocked TWRP
by swipe. analysis separated tracking IDs instead of discarding arbitrary log
lines. Contact0 short tap0.085s; contact1 unlock0.851s; contact2 nearly stationary
hold12.218s, X391..399 /Y2135..2165,42 changed-input reports. Middle hold window
10.97s:658 IRQs (~59.98Hz), SPI message/transfer deltas655/654 (sequential
non-atomic sysfs snapshots, do not treat small differences as exact loss),
errors/timeouts0. No new checksum dump; only boot-time15.950s dump predates
capture. Thus sensor continues issuing IRQs while held even when input event
changes are sparse. A stationary hold does not require blind polling reads.

XNU review: sleh_irq passes external INTIDs to optional per-CPU callback and
EOIs; SweetCPU does not install a TLMM handler. New IRQ mode would need an
explicit route/dispatch and must wake a sleepable SPI worker (no SPI/HID in
hard IRQ), acknowledge TLMM before GIC EOI, handle shared-parent non93 sources,
and prevent lost wakeups around assert_wait using an atomic generation plus
post-registration recheck. These are reviewed requirements, NOT implemented
or hardware-tested IRQ code. No kernel patch/build prepared this turn.
Phone remains TWRP/v23. Findings committed locally; do not trigger Actions.

### PASSIVE TOUCH CHECK COMPLETE; user forbids Actions (2026-11-20)

Latest user instruction: do the next check, DO NOT start an Action. No workflow
dispatch, kernel changes, build, flash, reboot or firmware/raw SPI access this
turn. Phone remains TWRP with v23 installed. Findings committed locally only.

Confirmed live event5 NVTCapacitiveTouchScreen, native IRQ277 = msmgpio93 Edge.
Live dmesg says int_trigger_type=1 (vendor header IRQ_TYPE_EDGE_RISING) and
request irq277 succeeded. Thus do NOT assume falling edge or gate reads solely
on the current GPIO level. Vendor source reads one67-wire-byte transaction
in a threaded IRQ handler, skips one dummy RX byte, returns65 report bytes;
XNU command/dummy-byte layout and checksum range match that convention.

User performed long swipes. research/capture_touch_passive.py collected30s
getevent and36 passive IRQ/SPI snapshots under research/touch-passive-v23/.
Measured snapshot window29.25s: IRQ+214, messages+214, transfers+214,
errors+0, timedout+0. Input capture201 active-contact SYN_REPORTs in10 recorded
contact segments (last contact truncated at capture end, not evidence of a
stuck finger). Within-contact spacing median16.664ms, p95 16.780ms;
max85.339ms,4 intervals>40ms (stationary motion can suppress events; not a
direct packet-loss metric). Dmesg has one checksum-failure dump at15.950s,
before capture241..271s; none logged during capture. No NVTSPI helper used,
so no competing raw reader consumed reports or changed event pages/ESD state.

Important prior control: recovery raw-poll capture already had31 valid /
1969 invalid out of2000 reads while native touch worked. Thus a large invalid
fraction alone does not prove damaged reports or hardware. Current native
IRQ-driven capture corroborates event-ready timing as next target, but does
NOT yet prove that IRQ-driven XNU fixes gestures. XNU v23 regular20ms polling
is unsynchronized with native~16.7ms ready events. Next implementation would
need properly routed TLMM93 rising IRQ to wake a sleepable SPI worker, keeping
SPI out of hard interrupt context, plus checksum/contact-release validation.
Do not simply raise SPI speed, remove checksum, stretch grace or read arbitrary
firmware addresses. Wait for user's next instruction; Actions remain forbidden.

### v23 RESULT: second boot reaches iOS, user slightly faster; log captured (2026-11-20)

First attempt: user saw Apple logo disappear progressively, then blank lit
screen. User rebooted into iOS again (not immediately TWRP), successfully
reached iOS and reports slightly faster but still far from smooth. Returned
to TWRP. Read-only captured4198400 bytes -> research/lemon-v23-log.bin/.txt,
total131020 bytes / flush21. Captured log contains only one CPU-start sequence
and describes the second attempt; no reliable first-attempt failure diagnosis.
No flash/reboot/root changes during this analysis turn.

5/5 CPUs + SGI1 verified. UFS logs sleep-after-spin=1 cache-maintenance-opt=0;
this confirms configured mode, not how many commands actually slept. 44 frame
samples,27 nonzero:195 frames; peak16/5021ms=3.19fps, median nonzero sample
1.20fps; present_ms/frame11.32. Different activity/duration vs v22's12fps peak,
so cannot establish a speedup/regression from these samples alone. User feel
is positive. Only driverkitd SIGKILL captured; no panic( or SPI stopped entries.
Bluetooth/FairPlay each20 execs, still retrying; no root-service changes made.

41 touch summaries:9350 polls,1297 valid (1206 contact /91 zero-contact),
8016 checksum failures,37 other invalid,0 recovery signatures,0 whole-zero
packets. Many checksum failures also occur in idle pre-contact intervals;
do not call86% a motion-packet-loss rate. Max poll-start gap26ms, max SPI-read
wall3.751ms. Worker starvation for100ms is not seen in these summaries, yet
18 stale-contact releases occur: there are stretches without a valid report
despite regular polling. Whether these are after real finger-up or during
continuous swipes remains unmeasured. Next target: IRQ/report-read timing and
invalid packet content, compared with known working vendor/TWRP behavior;
keep checksum validation and release deadline unchanged until evidence.
Phone remains TWRP, v23 installed; no new build started.

### v23 INSTALLED AND REBOOTED: awaiting real responsiveness/touch test (2026-11-20)

User approved proceeding ("делай") after v23-ready report. TWRP preflight:
boot sde49/134217728, full v22 SHA2d4b22b6..., protected hashes matched,
battery76% charging. research/flash_v23.py staged verified v23 image, wrote
ONLY17002496 bytes (4151 blocks) to boot, synced and verified prefix SHA
d88d451cdeeb8a1ffed2ecd3dbdf441441c8b786a3c8324b388ce28c7f874fac.
New full boot SHA256
df269ab5e41a57f5061c53e5b3c710ad644b73f1ba3ca2749a0147a61bb9d7b8.
Recovery/dtbo unchanged. adb reboot completed successfully. This confirms
installation/reboot request, NOT successful iOS startup or a performance gain.
NEXT: user waits for home/lock screen, tests swipe and responsiveness vs v22;
after return to TWRP read persistent log, inspect UFS wait mode, LEMON PERF
and new LEMON TOUCH PERF summaries. Do not format Data. v22 rollback remains.

### v23 READY: CI successful, boot packaged/validated, NOT FLASHED (2026-11-20)

User returned after CI finished. Confirmed CI44746893042 SUCCESS, exact source
f7f69e43a21b019b858547cead6a21dbfbbd1bb7, no failed steps. Downloaded ONLY
xnu-kernel via gh to research/v23-ci-kernel. Kernel SHA256SUMS, ARM64 Mach-O,
v23 diagnostic/logging strings and Kryo260 markers verified by
research/verify_v23_artifact.py. Kernel copied to xnu/out-perf-v23-kernel:
90ec80e2c72d2bcf981655b425f736c3d5a3b769075c28fecb76de327886d31a.

research/build_perf_v23.py PASS. Image:
shim/out/lemon-perf-v23/boot-lemon-performance-v23.img
17002496 bytes (4151 blocks), SHA256
d88d451cdeeb8a1ffed2ecd3dbdf441441c8b786a3c8324b388ce28c7f874fac.
Verified Android v2 header/layout, gzip loader bytes, unchanged DTB/loader,
payload segments within selected RAM and ADT byte-identical to v22. Command
line retains cpus=5/766MiB/30Hz/touch, adds ufswait=1 ufscache=0 sweetaks_log=0
lemontouch_stats=1. Full console/persistent logging and exec/crash logs remain.
No device writes, staging or reboot in this turn. No measured v23 speedup yet.
NEXT: user authorizes boot test, preflight current boot/protected hashes,
stage/verify image, guarded boot-only write/readback, reboot, test responsiveness
and continuous swipe; later collect LEMON PERF / LEMON TOUCH PERF from TWRP.
v22 rollback image and all protected partitions/root stay intact.

### Previous: v23 prepared and CI started (2026-11-20)

BUILD RUNNING: commit f7f69e43a21b019b858547cead6a21dbfbbd1bb7,
CI44746893042 / job136324416582. Deps and atomics passed, Build in progress.
Local builder now rejects kernels lacking all3 new v23 strings and asserts
ADT is byte-identical to v22. Output boot-lemon-performance-v23.img.
Eight touch functions also compared byte-identical with working v20-v22 code.

User explicitly requested remaining analysis followed by a build, not flashing.
Read installed HFSX through read-only nbdkit/guestfish (root WSL required for
supermin kernel access); private files in /home/hadirpc/lemon-v23-diagnostics.
Confirmed Bluetooth/FairPlay KeepAlive entries and ReduceMotionEnabled=0.
PosterBoard IPS confirms switcher initial setup SIGTRAP; assetsd IPS identifies
an Objective-C exception in a photo-library operation, with no exact exception
reason in inspected fields. No root writes or new hardware accesses.

v23 retains v22 5 CPUs/766MiB/30Hz/working touch. Builder
research/build_perf_v23.py expects xnu/out-perf-v23-kernel; new output directory
shim/out/lemon-perf-v23. Adds ufswait=1 (existing guarded runtime yielding,
50us spin/200us sleep), ufscache=0 (unchanged DMA maintenance), sweetaks_log=0,
lemontouch_stats=1. Patch0024 implements opt-in AKS log gate and touch summary,
plus one UFS mode print. No touch behavior change or background-service removal.
Yielding may trade I/O completion latency for free CPU; not yet phone-tested.

Local patched tree /home/hadirpc/lemon-v23-xnu: copied verified through0016
source, applied0017..0023 with fuzz0 then0024. Host tests PASS: full touch worker
syntax + decoder/FIFO/grace tests, readiness, SMP, framebuffer/RAM profile, and
new actual UFS wait-loop guards/timeouts + touch diagnostic counters. Added
0024 and new test to CI. NEXT commit/push, wait for CI, retrieve verified kernel,
package v23 and validate layout; leave phone TWRP, do not flash on build request.

### v22 LAG INVESTIGATION: frame supply, daemon retries, touch ambiguity (2026-11-20)

User requested diagnosis and timing estimate. Read existing driver/vendor source
and compared v20/v21/v22 logs; no phone writes or reboot. Details and next
bounded test are in docs/LEMON_PERFORMANCE.md (v22 section). Key distinction:
present() wall time is only 2.4% of intervals containing frames, not a CPU-load
measurement. Frame supply / userspace work is the next profiling target.
bluetoothd/fairplayd.H2 exec counts55/56 and xpcproxy381 show process churn;
v20 already had52/54, so it predates SMP. Crashes include PosterBoard SIGTRAP
and assetsd SIGABRT twice, not just driverkitd. Local UUID-checked cache-symbol
lookup (research/symbolicate_v22.py) puts PosterBoard near initial switcher
setup/extension prewarming; nearest-symbol matches are approximate, not exact
assertion diagnosis. Do not disable FairPlay on this evidence alone.

Correction to earlier audit wording: invalid first=00:00 does NOT prove an
all-zero packet. Only first two bytes are logged. Decoder error22 conflates
checksum/ID errors; 21 stale releases do not prove21 broken swipes. Vendor uses
IRQ reads, ours20ms polling. Need report-reason/transfer/scheduling counters
to distinguish missed motion from absent finger-up. No SPI stop found.
Confirmed same classes of retries/touch expiry before SMP; no established SMP
regression. Native canvas saves only7.8% pixels, not a large temporary fix.
No new boot prepared/flashed; phone remains TWRP with v22 installed. Next:
bounded diagnostics above and verified Reduce Motion/Transparency preferences.

### v22 AUDITED: 5/5 CPUs alive, log read, boot/protected hashes match (2026-11-20)

Resumed after Claude's work at e3e20bc (remote branch matches local; clean tree).
Reviewed 6084b08: lemon-only MPIDR validation/name, opt-in ADT expansion and CI
test. CI44740417458 confirmed success. Host ADT test passed against real perf
ADT; full patched-source checks were run in CI, not repeated locally. Kernel
and packaged image hashes match the recorded v22 values. Read-only device
checks: full boot 2d4b22b6... matches installed v22; recovery 1737005c... and
dtbo 6fd8b752... unchanged. No device writes/reboots in this audit.

Fresh 4198400-byte userdata log tail saved to research/lemon-v22-log.bin/.txt.
SWEET CPU explicitly confirms MPIDRs 0,100,101,102,103 alive, SGI1 OK on each,
and "5/5 CPUs initialized, SGI1 verified". This establishes CPU startup, not
actual CPU clock frequency or even workload distribution. ADT clock-frequency
values are declarations, not measured hardware clocks.

115 LEMON PERF samples, 59 with frames, 598 total frames. Peak 60 frames in
5016ms = 11.96 presented fps; v21 peak 15/5011ms = 2.99 fps. Sessions differ
in duration/activity, so this is NOT a controlled 4x speedup measurement.
Active v22 samples usually 1-25 frames per 5s, with one 60-frame sample;
30Hz notifications work but are not a 30fps render rate. Accumulated present
time/frame 11.95ms (v21 5.23ms), including scheduling/locking/preemption.
Copy alone does not explain the long intervals between most presented frames;
software rendering / scheduling remains a hypothesis requiring profiling.
No panic( entries found in captured log. Touch has invalid all-zero reports
(counter reaches 22001) and 21 stale-contact releases after 100ms. This may
split gestures and must be distinguished from slow frame rendering; whether
SMP changed the error rate is unmeasured. Do not increase grace blindly.

NEXT: separate render stalls from touch gaps; inspect CPU load/actual frequency
and safe userspace motion/transparency settings before another boot. cpus=8
is only an untested option, not a demonstrated fix. Current phone is in TWRP,
v22 remains installed, no new flash authorized by the audit request.

### v22 SMP BOOTS TO iOS; user: iOS "чуть чуть быстрее", boot not faster (2026-11-20)

User report after v22 reboot: boot time not noticeably shorter, iOS itself works
slightly faster. So v22 boots to usable iOS with cpus=5 (boot A53 + A73 cluster
requested). Log NOT yet read: number of CPUs actually alive ("SWEET CPU: N/5
CPUs initialized") and LEMON PERF fps are UNVERIFIED. Phone left running v22
(boot 2d4b22b6...). Second-PC work synced to home PC workspace (commits +
ignored build outputs). NEXT: TWRP, read v22 log tail, confirm 5 CPUs and fps;
then consider userspace-side load (backboardd/SpringBoard render cost), CPU
frequency (ABL-left, unknown), cpus=8, and boot-time profile (UFS/launchd).

### INSTALLED: v22 SMP (cpus=5) written, rebooted; awaiting result (2026-11-20)

User explicitly approved ("Да, записывай"). Guarded script (sde49, size, staged
SHA, old v21 full SHA) wrote ONLY 17002496 bytes; 4151-block prefix SHA
8afe76ea... matches v22. New full boot SHA256
2d4b22b6f3c52fd7fbf69955fb402d69ab2c5e1062dc2089edb8d376ce5da75f.
recovery/dtbo unchanged. adb reboot issued. Rollback images: v21
shim/out/lemon-perf/boot-lemon-performance-v21.img, v20 lemon-boot grace.
NEXT user feedback; TWRP log tail -> research/lemon-v22-log.*; check SWEET CPU
lines (5 alive?) and LEMON PERF frames.

### READY: v22 SMP CI success, staged in TWRP; awaiting boot approval (2026-11-20)

Commit 6084b08 pushed by user from home PC (SSH sessions cannot read Windows
credential store; second PC git is logged in as another account). CI44740417458
SUCCESS incl. "Verify opt-in lemon SMP topology". Artifact14630633482 via
nightly.link; kernel SHA256
67c5aaa6378b9f86cfc6377b6aac6621082934bd1e2abce67b1e02b2457c833a matches
SHA256SUMS; contains "Kryo 260", not "Kryo 470". Copied to xnu/out-smp-kernel.
research/build_smp_boot.py 5 PASS -> shim/out/lemon-smp/boot-lemon-smp5-v22.img
17002496 bytes (4151 blocks) SHA256
8afe76ea780fe1f7ef3d3f4b28956d71ad9fba7ba37bb79d58293f433a43cbab.
Preflight TWRP: boot sde49/134217728, current full boot d4bde338... (v21),
recovery 1737005c..., dtbo 6fd8b752..., battery76. Staged /tmp SHA matches.
NEXT concrete boot-write approval; verify 4151-block prefix; reboot; expect
"SWEET CPU: cpu=1..4 mpidr=0x100..0x103 came alive" and LEMON PERF lines.

### Previous: v22 opt-in SMP (boot A53 + four A73) prepared; CI next (2026-11-20)

User approved preparing SMP ("Да, готовь SMP"). Audited CI44717407897 build tree:
GICR lookup (pe_fiq find_gicr_pe_base), SGI1R routing (SweetCPU::signalCPU uses
target Aff1/Aff0), start.s reset search (#0xFFFF vs cpu_phys_id) and
ml_get_cpu_number all use full Aff1:Aff0; LOAD_PMAP_CPU_DATA (cluster_offsets)
is PPL-only and was unused on sweet SMP. Only blocker: SweetCPU::start's Sweet
MPIDR rule (Aff0 must be 0) would panic on lemon 0x001..0x003/0x100..0x103.
xnu/ports/lemon/0023-smp-topology.patch (CI 0104): LEMON_4K rule
(phys_id & ~0x103)==0, name "Kryo 260". Kernel is -mcpu=cortex-a53 ARMv8.0,
valid on A73. tools/lemon_smp_adt.py expands real phone ADT /cpus to
0x000,0x100-0x103,0x001-0x003 (only /cpus changes, new unique phandles);
tools/test-lemon-smp.py PASS on patched files + real perf ADT, FAILS on
unpatched tree; added to workflow. research/build_smp_boot.py [CPUS] (default5)
dry-run PASS with v21 kernel (output discarded; v21 kernel would panic with this
ADT). v22 args = v21 minus 15Hz, + cpus=5 sweetfb_vsync_hz=30 sweetfb_hz=30.
NEXT commit/push, CI, download artifact to xnu/out-smp-kernel, build, stage,
concrete boot-write approval. Expect "SWEET CPU: cpu=N came alive" x5 in log.
Risk: secondary start hang -> panic naming cpu; lemon drivers never ran SMP.

### v21 RESULT: no felt improvement; bottleneck is userspace CPU rendering (2026-11-20)

User: "Так же или хуже". Phone returned TWRP; read ONLY 4198400byte userdata tail
(sda11 50573750272bytes, skip12346082; TWRP sh 32-bit arithmetic overflows, compute
offset on host) -> research/lemon-v21-log.bin/.txt, total154881/flush18.
26 LEMON PERF lines: vsyncs 73-75/5s (=15Hz pacing works); frames mostly 0,
interactive peaks 2,6,4,15,1,3 per 5s => <=3 fps presented; present_ms ~5.4ms per
frame (82ms/15 frames). Kernel copy is NOT the bottleneck; CoreAnimation software
render on ONE CPU is. No crash loops (driverkitd sig9 x3, sel x3 only). Log:
"SWEET CPU: requested=1 selected=1 (limit=8)", boot CPU mpidr0x0 = little A53
cluster on SM6115. 15Hz cap and +256MiB RAM don't help a CPU-bound renderer.
Biggest lever: SMP on lemon, esp. A73 big cores (DT MPIDR 0,1,2,3,100..103;
Sweet SMP code assumes Aff1 numbering 0,100..700, docs/LEMON_4K.md says keep
cpus=1 until lemon topology handled). Secondary: CPU clock (unknown, ABL-left).
v21 currently installed (boot d4bde338...); functionally same as v20.

### INSTALLED: v21 performance boot, rebooted; awaiting user feel/LEMON PERF (2026-11-20)

Second PC, adb (Android SDK platform-tools) sees lemon in recovery. Preflight:
boot /dev/block/sde49 134217728bytes, full boot fad51c7b... (v20), recovery
1737005c..., dtbo 6fd8b752..., battery60. Staged /tmp v21 SHA matched. User
explicitly approved write ("Да, записывай"). Guarded script wrote ONLY16998400
bytes dd bs4096 + sync. Readback4150block prefix SHA 806f8212... matches v21.
New full boot SHA256 d4bde338d49e46a858dda4f1d40fefbc5093f600faa861c3c2d96e20468e9373.
recovery/dtbo unchanged. adb reboot issued. Rollback: write
shim/out/lemon-boot/boot-lemon-touch-grace-v20.img (a3e7e8d2...) the same way.
NEXT user reports responsiveness; return TWRP, read 4198400byte userdata tail to
research/lemon-v21-log.bin/.txt, extract LEMON PERF frames/elapsed/present_ms.

### READY: v21 performance boot PACKAGED on second PC; not staged (2026-11-20)

Work moved to second PC (C:\Users\Ya\Desktop\ios-sweet\ios-lemon), copied by SSH
from home PC workspace (Downloads\platform-tools_r37.0.1-windows\ios-lemon):
.git, tracked tree, research/ (without ci-* logs and *.zip), shim/out/lemon-perf,
v20 assets of shim/out/lemon-boot, dtb/boot-current, xnu/out-touch-grace-kernel,
../Redmi9T-Native-Linux/tools/mkbootimg.py+gki. backup/ NOT copied (stays home).
CI44717407897 (21f58a1) SUCCESS; xnu-kernel artifact14620588673 via nightly.link,
kernel SHA256 73e4450a1b4092abdd7f23877fc04f58c6f4751557a42476c8340ed7867ba6f9
matches SHA256SUMS; sweetfb_vsync_hz/sweetfb_stats/LEMON PERF strings present.
Copied v20 image SHA a3e7e8d2... matches. research/build_perf_boot.py run with
Windows Python: all asserts PASS -> shim/out/lemon-perf/boot-lemon-performance-v21.img
16998400bytes SHA256
806f8212b7720a41e593f4a66b9f9737deb61927aaa3c44fbe084fbba013fa38,
loader SHA 28a527c4407e242949b2b06b351115b4d125ac577daa1603fa5ae1df17d6a73c.
Cmdline = v20 + sweetsample=- sweetnull=- sweetfb_vsync_hz=15 sweetfb_hz=15
sweetfb_stats=1. test-lemon-perf.py not rerun locally (CI ran it). Second PC has
no git/gh/adb/WSL yet; nothing committed. No phone contact/write this session.
NEXT install tools, stage image via TWRP, preflight hashes, get concrete
boot-only write/reboot approval, then collect LEMON PERF lines + user feedback.

### Previous: temporary CPU-graphics optimization requested; v21 building (2026-11-20)

User requests reducing lag without waiting for Adreno/Metal; phone returned TWRP.
ADB connected. Read ONLY4198400byte v20 tail to research/lemon-v20-log.bin/.txt,
total280605/flush60. v20 had510MiB/oneCPU,60Hz vsync notifications but15Hz panel
copies, explicit heavy process sampler and stderr tee. No quantitative FPS baseline.
Do not promise all lag gone. Keep working v20 image/loader for rollback.

Implemented patch0022: opt-in sweetfb_vsync_hz (10..60, default60), matching
copy-tick pacing, optional5s LEMON PERF counters for active notifications,
presentations and presentation walltime. Default60Hz cadence preserved. No
pixel format/resolution/touch changes. Explicit sweetsample=- sweetnull=- needed
because omitting these enables defaults (checked actual source). Sampling thread
may return safely: ARM64 Call_continuation automatically thread_terminates it.

Added physical lemon_perf RAM profile in mkadt, same4GiB base, total768MiB,
usable0x2fe00000=766MiB, panic0x12fe00000/2MiB, end0x130000000. Live/proc/iomem
saved ignored research/lemon-perf-iomem.txt: covering SystemRAM80000000..13fffffff,
first overlapping-bank reservation13b546000, no selected-range reservations.
Actual MemTotal3801116kB. Do NOT apply Sweet's highmem profile to lemon.
Loader guard now allows ONLY old510 and this766 usable MiB at unchangedbase.
Loader compiled locally with-Werror/relocation check into shim/out/lemon-perf/Image
(77824bytes); original shim/out/lemon-boot loader preserved. Build script now
accepts optional output directory. Host C/C++ tests actual pacing/stats and exact
loader guard + ADT identity preservation passed, including live iomem overlap check.

Code commit21f58a1 pushed; CI44717407897 in progress. Workflow applies0103 and
runs tools/test-lemon-perf.py. Builder prepared research/build_perf_boot.py,
expects xnu/out-perf-kernel/kernel.development.sweet; creates
shim/out/lemon-perf/boot-lemon-performance-v21.img, payload-performance-phone.bin,
cloned real identityADT with ONLY dram-size/pram address changed. Intended args
15Hz notify/copy, stats1, sampler-/tee-, rest v20 unchanged, lemontouch2 retained.
See docs/LEMON_PERFORMANCE.md. No userdata/partition write/reboot this turn.
NEXT CI success, artifact SHA, package/verify RAM/layout/touch, stage image and
obtain concrete boot-only write/reboot approval. Installedv20 fullbootfad51c7b... .
After test collect small tail and LEMON PERF lines, user responsiveness feedback.
Cold boot firmware, extra CPUs, GPU and CPU-clock control are outside this change.

### MILESTONE: v20 touch swipe reaches iOS HOME SCREEN (user-confirmed, 2026-11-20)

User selected "Открылся следующий экран" after v20 slow upward swipe. Asked
destination; user explicitly confirmed "Рабочий стол с иконками". Thus physical
touch/swipe navigation to real iOS home screen is now USER-CONFIRMED on Redmi9TNFC.
This builds on v19's logged real HID input; v20 invalid-frame grace resolves the
reported fragmented unlock path in this test. No new photo or v20 log collected
yet; do not label those as independently verified. Preserve interactive success:
phone left running v20 in iOS, no reboot/TWRP request or device write this turn.

Current boot image boot-lemon-touch-grace-v20.img16998400bytes imageSHA
a3e7e8d22800e1c4df436f63d01543ad4c6e993db05b311430cb7b74f81745e5;
installed fullbootSHA fad51c7be045eaa01a341514dca2e01a68659a0b3b7640e488838ce48567742d.
Kernel12821796d5a0882d65f079220f396b40994c48d42041331918de9582f324f699,
CI44712167874/e62c516. Root/recovery preserved. Touchscreen request has achieved
basic interactive home-screen navigation. App launching, performance, physical
keys/display wake and cold-boot firmware retention remain separate/unverified;
do not change working build without a new concrete task/approval.

### INSTALLED: v20 invalid-frame grace; awaiting continuous swipe test (2026-11-20)

User explicitly approved concrete v20 boot-only write/reboot: "да".
Preflight sde49/134217728bytes, stagedSHA, oldv19/protected hashes matched.
Wrote ONLY16998400bytes boot, dd4096 conv=fsync+sync. Readback4150block prefix
SHA matches a3e7e8d22800e1c4df436f63d01543ad4c6e993db05b311430cb7b74f81745e5.
New full boot SHA256
fad51c7be045eaa01a341514dca2e01a68659a0b3b7640e488838ce48567742d.
Recovery/dtbo original hashes unchanged. No manual userdata writes or sensor
commands. Issued adb reboot successfully. NEXT user watch clock appear and
promptly try2-3 slow upward swipes (first establishes checked live motion).
Physical v20 gesture reliability NOT yet confirmed. If black/no unlock, return
TWRP/read ONLY4198400byte tail to research/lemon-v20-log.bin/.txt and inspect
continuous HID path vs stale-contact timeout, valid UP and display-off request.
v19 already confirms basic iOS HID input; no cold-boot firmware claim.

### READY: v20 gesture grace CI success, staged; awaiting boot approval (2026-11-20)

CI44712167874 fore62c516 SUCCESS. Downloaded xnu-kernel artifact14619145512
through GitHub download_workflow_artifact (66779160byteZIP), extracted ONLY
kernel.development.sweet/SHA256SUMS to xnu/out-touch-grace-kernel. Kernel SHA256
12821796d5a0882d65f079220f396b40994c48d42041331918de9582f324f699
matches artifact checksum; stale-contact timeout string present in linked kernel.
research/build_touch_boot.py grace ->16998400byte
shim/out/lemon-boot/boot-lemon-touch-grace-v20.img SHA256
a3e7e8d22800e1c4df436f63d01543ad4c6e993db05b311430cb7b74f81745e5,
payload-touch-grace-phone.bin. Same identityADT/settings+lemontouch2, new kernel.
Androidv2/gzip/knownDTB/4Kloadranges/timer19 PASS. Staged
/tmp/boot-lemon-touch-grace-v20.img; device SHA matches. ADB recovery, boot link
sde49 size134217728, currentv19 fullboot42595e17... and original recovery/dtbo
hashes matched. No partition write/reboot this turn. Full build and decoder/
FIFO/readiness/motion/grace tests passed. All completed changes committed/pushed.
NEXT get concrete v20 boot-only write/reboot approval, dd16998400bytes+fsync/sync,
verify4150block prefix/protected hashes, reboot. Ask user start slow swipe(s)
promptly when clock appears, before display sleep; confirm continuous gesture.
v19 established real iOS HID input after THIS warm reboot from TWRP. Cold boot
after sensor power loss remains untested; no reset/upload support claimed.
If v20 fails, returnTWRP/read4.2MiB tail, check fewer false UPs vs timeout releases,
valid releases, display power requests. Preserve root/recovery/backups.

### MILESTONE: v19 real iOS HID touch CONFIRMED; fix false releases for v20 (2026-11-20)

User returned TWRP during photo discussion. ADB connected without replug. Read
ONLY4198400byte tail to research/lemon-v19-log.bin/.txt, total230895/flush26.
PID stable fallback enters reportmode2; ~3500bad idle packets then two checked
contacts and "live checked movement confirmed; enabling HID". Actual SWEET HID
down at477,2292 edge, continuous changing coordinates, valid release696,483.
Thus physical iOS touch delivery is now CONFIRMED, beyond TWRP-only validation.
Reliable unlock/home navigation NOT yet established. Photo transition alone was
ambiguous but HID log now proves real input.

Root of fragmented swipes found in our invalid-frame branch: every corrupt sample
called lt_report0. First monotonic upward gesture split into7 down segments;
six early UPs lack a valid mask0 event, followed by actual mask0 at frame126.
Vendor checksum failures go to XFER_ERROR/drop frame, not immediate release.
Patch0021 drops invalid packets, holds last valid contact for at most100ms using
clock_interval_to_deadline/clock_get_uptime. Valid reports refresh deadline;
valid mask0 and SPI transport failure retain immediate release. No timing,
firmware, reset, power, display policy or userland changes.
Tests pass whole-worker syntax + actual FIFO/decoder + short bad gaps, refreshed
deadline, exact100ms expiry/one release, immediate valid finger-up, existing
identity/motion gate. Workflow applies0102. Commite62c516 pushed; CI44712167874
in progress. Packaging: research/build_touch_boot.py grace, kernel expected in
xnu/out-touch-grace-kernel, boot-lemon-touch-grace-v20.img /
payload-touch-grace-phone.bin. Prefer connector download_workflow_artifact if
local gh API repeats TLS timeouts; fetch plain /actions/runs works for run list.

Black-screen evidence: display off at log1401, on1459, off2221 amid later input;
SpringBoard/user daemons continue afterward, no kernel panic or SpringBoard/
backboardd crash in this log. Baseline driverkitd sig9 only at843. Framebuffer
RequestPowerChange0 explicitly fades pixels while keeping panel powered, matching
user's smooth fade/lit black report. Exact reason for userspace request unknown;
do not call it a kernel crash or successful unlock. Next test should start when
clock first appears, before display sleep (power-key wake still not ported).

NEXT build/package v20, stage/verify, obtain concrete boot-only write/reboot
approval. Installed v19 fullboot42595e17..., root/recovery preserved. Previous
photo-note commit13a3be5 push completed successfully; no pending session.

### v19 OBSERVATION: shifted lock screen then black; await TWRP/log (2026-11-20)

User supplied photo while trying to document no reaction: clock partially at
panel top, camera affordance and home indicator higher than earlier lock screen.
Then user reports smooth fade to black with panel still lit. This resembles a
lock-screen transition but does NOT establish successful touch, unlock, crash
or display sleep. Preserve distinction; need actual kernel/HID logs.
Original photo copied to ignored research/lemon-v19-lockscreen-transition.png.
ADB currently empty, consistent with running XNU. Asked user return TWRP (no
Data format) to read ONLY4198400byte tail into research/lemon-v19-log.bin/.txt.
NEXT inspect live movement confirmation, SWEET HID touches/positions and any
panic/process exits/framebuffer activity around transition. No new device
write/reboot or driver changes this turn. Keep v19 installed/root/recovery.

### INSTALLED: v19 live-report fallback; awaiting physical swipe test (2026-11-20)

User explicitly approved concrete v19 boot-only write/reboot: "да".
Preflight sde49/134217728bytes, stagedSHA, currentv18/protected hashes matched.
Wrote ONLY16998400bytes boot via dd4096 conv=fsync+sync. Readback4150blocks SHA
f4fb3a6ca4c63648ac426ce49a7cdb6b3ae681e73414c93ffb0c56717f400316 matches.
New full boot SHA256
42595e17149709595b8fcbcd8d06160f167306a65dfff89ddba4e878aead12e4.
Recovery/dtbo original full hashes unchanged. No manual userdata writes or
sensor commands. Issued adb reboot successfully. NEXT allow lock screen, user
slow swipe(s) to establish checked movement; physical iOS touch NOT yet confirmed.
If no response, returnTWRP and pull ONLY4198400byte tail into
research/lemon-v19-log.bin/.txt, inspect PID-stable fallback/report mode,
checked-contact awaiting movement/live movement confirmed/HID. Preserve root
and recovery; do not assume TWRP packet success proves SRAM retention in XNU.

### READY: v19 CI success, staged/verified; awaiting boot approval (2026-11-20)

CI44708711146 for6a8f449 SUCCESS (build + native actual-driver tests). Local
gh artifact download hit TLS timeout twice. Used GitHub connector's dedicated
download_workflow_artifact, repoelakpedro-cyber/ios-sweet artifact14616387841;
downloaded returned temporary file URL to ignored research/v19-xnu-kernel.zip
(66780460bytes), extracted ONLY kernel.development.sweet and SHA256SUMS into
xnu/out-touch-live-kernel. Kernel SHA256
a36dd239863cbbfe30b89d599903bffad6a5985f62762fb03e69147438caf62b
matches artifact checksum. Linked fallback and motion strings present.
research/build_touch_boot.py live packaged16998400byte
shim/out/lemon-boot/boot-lemon-touch-live-v19.img SHA256
f4fb3a6ca4c63648ac426ce49a7cdb6b3ae681e73414c93ffb0c56717f400316,
payload-touch-live-phone.bin. IdentityADT/settings same as v14+lemontouch2;
new kernel only. Androidv2/knownDTB/gzipshim/4Kloadranges/timer19 PASS.
Staged /tmp/boot-lemon-touch-live-v19.img, device SHA matches. ADB recovery,
boot link sde49 size134217728, current fullboot42681fe0... (v18) and original
recovery/dtbo rechecked/matched. Only4096bytes userdata read for HFSX header:
signature valid. No partition write/reboot or sensor reset/upload this turn.
NEXT obtain explicit concrete v19 boot-only write/reboot approval; prior unattended
authorization applied v18. Then dd16998400bytes boot+fsync/sync, verify4150block
prefix and protected hashes, reboot. User slow swipe to provide live movement;
first valid movement confirms fallback. Physical iOS touch still UNPROVEN.
If no response, returnTWRP/read4.2MiB tail for stablePID/reportmode/checkedcontact/
movementconfirmed/HID logs. Preserve installed root/recovery and current backups.

### ACTIVE: v18 no touch; real TWRP packets validate metadata fallback for v19 (2026-11-20)

User corrected initial "Есть реакция": NO touch in v18. Returned TWRP, USB absent
even after ADB restart; user replugged and ADB recovery connected. Read ONLY
4198400byte tail to research/lemon-v18-log.bin/.txt, total180159/flush15.
Inherited gran=0, configured gran0 word4 pack7f8fe/ffefe MCLK101 CS0. All20
identity attempts fail like v17 (shorta1:06, rawmostly9zeros/ff/a0:04:a7:cf:8b:00,
PID5940 except oneffff). Thus BYTE_GRAN was not the cause. No new boot write.

No speculative SPI timing changes made. Stock DT has no set-miso-sampling;
source's version-specific CFG108/109 patch is conditional, do not enable blindly.
Noted stock long67byte transfers choose DMA vs small FIFO, but longer metadata
reads alone did not repair addressing; valid FW5/1080x2340 appears shifted28bytes
in a65byte reply. Do not reinterpret arbitrary offsets as a fix.

Captured event5 while user tapped (at least167 evdev lines) to ignored
research/lemon-twrp-touch-events.txt: real NVT touch, not FTS. FTS temporarily
registers input6 at boot then fails GPIO ownership and unregisters; current
input list only NVT. Read-only raw report collector /proc/NVTSPI (READ0x80,len66,
command0) observed2000polls: good31,bad1969,contacts30, while stock IRQ driver
also consumes reports. research/lemon-twrp-live-report.txt saves12 raw examples;
actual XNU lt_decode and new motion gate accept all12 with matching coordinates
(research/test-real-nvt-reports.py, ASan+UBSan). All dumps/helpers ignored.
Helpers' exact READ/header/page-only requests checked by native host mocks;
compiled recovery NVTSPI.read7fbd40/fileops16c21e0 confirms headeroffset2 and
READ bit7, CTP reads copy RBUF+2. Temporary helpers removed from /tmp afterward.
No reset/power/fw upload or partition write during these diagnostics.

Key distinction: metadata query fails even in working TWRP, whereas live
checksummed contact packets decode correctly. Vendor nvt_get_fw_info falls
back to known dimensions on invalid metadata; nvt_update_firmware logs its
failure without disabling input. Primary FW updater fetched from MiCode commit
02ca1a919564a9b176a79cce09c40977f833e9ac, lines978-982. Our unconditional
metadata gate was stricter than the working driver's behavior.

Patch0020 adds bounded metadata fallback ONLY with last2 PID5940. Valid/readable
wrong version/geometry still reject; transport error stops. Fallback withholds
HID until two valid checksummed frames with same active contacts show movement,
then uses normal checked reports. Static/empty/bad frames do not enable HID.
First slow swipe may confirm it; physical iOS result still UNPROVEN. Tests pass
whole-worker syntax + FIFO/decoder/gates + identity classes/motion, and actual
recorded packets. Workflow applies0101. Commit6a8f449 pushed; CI44708711146
in progress. Packaging: research/build_touch_boot.py live, kernel expected in
xnu/out-touch-live-kernel, boot-lemon-touch-live-v19.img and
payload-touch-live-phone.bin. NEXT build/package
v19, stage/verify, obtain concrete boot-only write/reboot approval (prior unattended
authorization was v18). Installed v18 fullboot42681fe0..., preserve root/recovery.

### INSTALLED: v18 SPI byte granularity boot; user away, waiting touch test (2026-11-20)

CI44703558816 for6efc617 SUCCESS, full build and both actual-driver tests passed.
Downloaded ONLY xnu-kernel to xnu/out-touch-gran-kernel. Kernel SHA256
d8f57e24cf0f7f73bb3d04fed7bc54b6854fd220ccbf8af01ad256577eb23bb9
matches artifact SHA256SUMS; new config/readiness diagnostic strings present.
research/build_touch_boot.py gran generated16998400byte
shim/out/lemon-boot/boot-lemon-touch-gran-v18.img, SHA256
fcb6d48e0645d0ff17d1d8ce913d08b75ffea46928219f9a2b1ce11cc275aba9.
Payload-touch-gran-phone.bin retains exact identityADT/settings+lemontouch2.
Androidv2/gzip/DTB/4Kloadranges/timer19 verified. ADB recovery, targetboot sde49
size134217728, stagedSHA and oldv17/protected hashes matched before write.
Using user's explicit unattended-v18 authorization below, wrote ONLY16998400
bytes boot (dd4096 conv=fsync+sync). Readback4150block prefix SHA matches above.
New full boot SHA256
42681fe0ea69441cc790fa57097a6864f7cb725f2469a45441ed59912a12744b.
Recovery/dtbo full hashes unchanged. No manual userdata writes or sensor commands.
Issued adb reboot successfully. Allow~2min for iOS while user away; GUI/touch
NOT yet physically confirmed. NEXT user slow swipe test. If no response, return
TWRP/read ONLY4198400byte log tail to research/lemon-v18-log.bin/.txt, inspect
LEMON TOUCH awake gran=... / SPI config gran=0 and identity. Whether inherited
granularity was wrong is still unknown; do not assume this fixes physical input.

### AUTHORIZED: finish v18 build, write boot and start iOS while user away (2026-11-20)

User explicitly instructed: when compilation finishes, upload boot, flash it and
start iOS so it is ready when they return to test touch. This grants concrete
v18 boot-only write/reboot authorization; do NOT ask again. Still verify successful
CI44703558816, artifact SHA/layout and staged SHA/current boot/protected hashes,
write ONLY boot, readback prefix/protected hashes, then reboot. Preserve recovery,
root and all other partitions. Current installed v17 fullboot f243791d... .
After reboot report ready and await user's physical touch result. No firmware
upload/reset additions authorized or implemented by this v18 change.

### ACTIVE: v17 retries fail; complete SPI BYTE_GRAN setup for v18 (2026-11-20)

Read ONLY4198400byte tail after user returned TWRP, saved
research/lemon-v17-log.bin/.txt, total183437/flush16. All20 attempts err0;
short FW mostlya1:06; full raw FW mostly00:00:00:00:00:00:00:00:00:ff:a0:04:a7:cf:8b:00.
Reset firsta0:04:a7:cf:8b, laterff:ff:85:fe:0a. PID5940 except try19ffff,
whose full data shifts to8b:00:00:ff:ff:ff:85:fe:0a:00:00:72:66:03:00:00.
Bounded waiting did not fix identity; worker stops. No firmware absence proven.
No NVTSPI probing/reset/reboot/partition write this turn.

Source audit found omitted GENI SE_GENI_BYTE_GRAN(0x254) setup. Mainline
drivers/soc/qcom/qcom-geni-se.c:209,580-590 sets bpw/16=0 for8bit4word packing,
in addition to the four vector registers. Our earlier setup omitted it.
Patch0019 explicitly sets0, logs inherited granularity, reads back configured
gran/word/packing/MCLK/CS; requires gran0. Actual inherited HW value UNKNOWN,
so omission is established, causality is not. All decoder/FIFO/gate and readiness
tests plus whole-worker syntax pass. Setup test now starts gran2, requires0.
Workflow applies0100. Commit6efc617 pushed; CI44703558816 in progress. Packaging
ready: research/build_touch_boot.py gran, kernel xnu/out-touch-gran-kernel,
boot-lemon-touch-gran-v18.img / payload-touch-gran-phone.bin. NEXT build/package v18 with same
identityADT/settings+lemontouch2, stage/verify, obtain concrete boot-write/reboot
approval. Preserve recovery/root. Installed v17 fullboot f243791d... unchanged.

### v17 RESULT: no touch reported; waiting TWRP/log (2026-11-20)

User selected "Касания не работают" after v17 test. ADB currently empty;
asked return TWRP without formatting Data. Next action is small tail-log read
below; do not infer the cause or flash another boot without reading it.

User explicitly approved concrete v17 boot-only write/reboot: "да".
Preflight sde49/134217728bytes, staged image SHA, old v16 full boot and original
recovery/dtbo hashes matched. Wrote ONLY16998400bytes boot, dd4096 conv=fsync
plus sync. Readback4150block prefix SHA matched
d0601d0885c79a49edced6ddd127609bad2f5eb4c75f0f5fd56846816ae6c7a3.
Full boot SHA256 now
f243791d05a4b157036dccfae06e07edeb4f9012b2daa7977311b2510e14d720.
Recovery/dtbo remain original. No manual userdata write. Issued adb reboot.
NEXT allow lock screen to load and user try slow upward swipe. If no touch,
return TWRP and read ONLY4198400byte log tail to research/lemon-v17-log.bin/.txt;
inspect LEMON TOUCH identity try/reset/short/raw FW/PID progression. This is
bounded readiness diagnosis, not a proven touch fix. No reset/power/upload.

### READY: v17 build SUCCESS; staged in TWRP, awaiting boot approval (2026-11-20)

User said "продолжм" during build wait. CI44617296656 for14ce591 SUCCESS,
including full compile/link, whole-worker syntax and actual decoder/FIFO/
readiness tests. Downloaded ONLY xnu-kernel into xnu/out-touch-ready-kernel;
kernel.development.sweet SHA256
c80c149489fd2ab8ae0fcea289092f730849f0716729d23112d7061435fc6515
matches artifact SHA256SUMS; identity/rawFW diagnostic strings present.
Packaged research/build_touch_boot.py ready ->
shim/out/lemon-boot/boot-lemon-touch-ready-v17.img16998400bytes SHA256
d0601d0885c79a49edced6ddd127609bad2f5eb4c75f0f5fd56846816ae6c7a3,
payload-touch-ready-phone.bin. Unchanged identityADT and boot settings, new
kernel/lemontouch2. Androidv2/knownDTB/gziploader/4Kloadranges/timer19 PASS.
Initially USB absent; user reconnected and confirmed TWRP. ADB recovery now
connected; staged /tmp/boot-lemon-touch-ready-v17.img, SHA matches d0601d08...
above. Boot link /dev/block/sde49 size134217728. Full current v16 boot and
original recovery/dtbo hashes rechecked/matched. No partition write/reboot.
NEXT obtain explicit concrete v17 boot-only write/reboot approval per AGENTS.md.
Write16998400bytes boot only, verify4150block prefix and protected hashes, reboot.
Installed
v16 last verified fullboot e975d1e1..., original recovery/dtbo match; battery61.
After physical test collect log regardless of swipe result if input fails.

### ACTIVE: v16 SPI responds but FW info invalid; readiness patch0018 (2026-11-20)

User returned TWRP; read ONLY4198400byte tail to research/lemon-v16-log.bin/.txt,
SWEETLOG total170993/flush13. Active setup succeeded: awake FW register0x102,
status0; retained read err0, version160/complement04, PID5940, geometry35584x0,
IRQ40000001. Worker refused input as designed. Actual touch still not working.
User confirms TWRP touch works. Its fresh initial firmware update logs FW5/PID5940,
but later /proc/nvt_fw_version also fails (FF/FF), while PID query5940 succeeds.
Thus invalid metadata is not proof of lost sensor SRAM firmware.

Read local recovery backup into ignored research/twrp-Image,30978064bytes SHA
4e9946d0160031469fe1d664e75d1e282539ca92dddd21349bd34188154ccdba.
Binary trim0Axxxx726603 at16c1d48 points to map16c1f9c, event base21c00;
get_fw_info code7f8b70 uses offset78/read17. CTP read7f7de0 clears bit7.
Actual vendor Truly file pulled118784bytes, SHA36dccc95785b40bb5bc0cc4764bc80dc066ce358dd7fb3c1afebaca670b9276f;
metadata at1a000 is06/f9, unlike runtime5. Do not upload this based on name alone.

DIAGNOSTIC ERROR/RECOVERY: ignored research/nvt-read-info.c initially inverted
NVTSPI direction flag. Source enum is WRITE0/READ1; first helper inadvertently
sent zero writes to volatile sensor event memory instead of reads (no phone
partition write or firmware-flash command). Disclosed to user immediately,
corrected direction, executed adb reboot recovery; fresh TWRP initialized/reset
and successfully reloaded its firmware (FW5/PID5940). User separately confirmed
AFTER that reboot/diagnostics that TWRP touch still works. Tested helper on host;
live page-only counter delta messages1/RX0/TX3 confirms corrected WRITE flag.
Later corrected bounded reads (only page-select writes) still returned unstable
metadata; not reliable evidence of firmware absence. No more NVTSPI probing
needed; use driver single-owner diagnostics. Helper is temporary/ignored.

Patch0018 adds bounded20x100ms readiness, reset-state/short+full metadata/PID logs,
keeps strict FW5/complement/PID/geometry gates, requires short/full agreement,
stops immediately on SPI error. No reset/power/upload. Actual helper tests pass
ASan/UBSan: delayed readiness, disagreement, wrong PID/geometry/complement,
bounded invalid state, transport error, restored event page. Whole worker also
passes native syntax/type check with kernel interface stubs. Final14ce591 CI
44617296656 in progress; supersedes cancelled547e156 run44617175805 (caught
removed report-loop err declaration locally before the first build completed).
Packaging prepared: research/build_touch_boot.py ready, kernel expected in
xnu/out-touch-ready-kernel. Produces boot-lemon-touch-ready-v17.img and
payload-touch-ready-phone.bin with unchanged identityADT/settings +lemontouch2.
NEXT push/build, package same v14 ADT with new kernel+lemontouch2 as v17, verify,
stage /tmp then obtain explicit boot-only write/reboot approval. Installed v16
full boot remains e975d1e1...; recovery/root preserved. No new boot written.

### v16 RESULT: user reports no touch; waiting TWRP/log (2026-11-20)

User selected "Касания не работают" after v16 swipe test. No claim of working
physical input. Failure stage unknown until log is collected; do not guess
DFS, GENI firmware, sensor SRAM or HID as established cause. ADB currently
has no devices, consistent with XNU running. Asked user to return TWRP without
formatting Data. No device write/reboot this turn. NEXT read ONLY4198400byte
tail to research/lemon-v16-log.bin/.txt and inspect LEMON TOUCH mode2 output.
Keep v16 installed, preserve root/recovery; new boot requires concrete approval.

### INSTALLED: v16 active touch handoff, awaiting physical result (2026-11-19)

User approved concrete active v16 boot-only write/reboot: "да".
Preflight recovery, boot sde49/134217728bytes, staged v16 SHA, current v15 full
boot and original recovery/dtbo hashes matched. Wrote ONLY16998400bytes boot
using dd4096 conv=fsync+sync. Readback4150block prefix SHA matched
1839c1ec9b31e9c7ef6e88ec2a11ce5dc7709a8266080653df3202f096a44b43.
Full boot SHA256 now
e975d1e1bc7f3b61db84da6f388745659c2d17fe5b3b457ddbf068d5284a1739.
Recovery/dtbo unchanged. No manual userdata write. Issued adb reboot successfully.
v16 lemontouch=2 attempts narrow SPI setup and retainedFW validation; actual
input NOT yet confirmed. NEXT allow UI to load and user try swipe-up. If no
response, return TWRP and pull ONLY4.2MiB log tail, inspect LEMON TOUCH lines
for DFS/protocol/FW/report result. No reset/power/firmware upload implemented.

### v15 RESULT: SE2 clock gated/pins unconfigured; active v16 staged (2026-11-19)

User returned TWRP. Read ONLY4198400byte tail to research/lemon-v15-log.bin/.txt,
SWEETLOG total164315, flush11. Actual LEMON TOUCH snapshot:
vote0x4be0 rcg0x80000000 cfg0x100000 dfs0x21;
branches1f004=0,1f008=8,1f00c=4220,1f014=4220,1f3a4=80004220.
GPIO6/7 cfg0/io0;71 cfg200/io3;80 cfg0/io1;93 cfg1/io1.
Driver correctly skipped SE reads because SE2 branch halted, then stopped.
No proof yet of GENI protocol/SRAM firmware retention. SPI pins not qup2.
Existing v16 active mode can narrow-vote clocks, require DFS level0 XO, read
protocol/idle state, configure SPI and validate retained FW5/PID5940. It may
stop safely if those conditions fail. No new build needed, same tested kernel.
Staged /tmp/boot-lemon-touch-active-v16.img; SHA matches
1839c1ec9b31e9c7ef6e88ec2a11ce5dc7709a8266080653df3202f096a44b43.
Current full boot remains v15 c5f381ce9def49c6eb1b0bec0cc6a9c6d5822c6fe034fcd24d882d378b6c381f;
recovery/dtbo match originals. NO partition write/reboot this turn.
NEXT obtain concrete v16 boot-only write/reboot approval. Then readback and
protected hashes, reboot, test swipe if UI appears. If no touch, return TWRP
and read tail for LEMON TOUCH awake/DFS/FW/report diagnostics. No reset/upload.

### INSTALLED: v15 snapshot boot, rebooted; awaiting physical result (2026-11-19)

User explicitly approved concrete v15 boot-only write/reboot: "делай".
Preflight recovery, boot link /dev/block/sde49 size134217728, staged SHA,
old v14 full boot and original recovery/dtbo hashes all matched.
Wrote ONLY16998400bytes boot via dd4096 conv=fsync+sync. Prefix4150blocks SHA
3d607568355c7dd577cb7cac703b9b2701f3daff2e65b63d8b9e07364576c104 matches.
New full boot SHA256
c5f381ce9def49c6eb1b0bec0cc6a9c6d5822c6fe034fcd24d882d378b6c381f.
Recovery/dtbo full hashes remain original. No manual userdata writes.
Issued adb reboot successfully. v15 lemontouch=1 is read-only hardware snapshot;
physical touch is still disabled. NEXT user allow normal GUI boot, return TWRP
via Power+VolumeUp, then read small persistent4.2MiB tail and LEMON TOUCH lines.
Do not flash active v16 before interpreting clock/protocol snapshot and obtaining
separate concrete boot-write approval. Keep installed root/recovery intact.

### READY: touch CI SUCCESS; v15 snapshot staged, awaiting boot approval (2026-11-19)

CI44609929903 for70642f3 SUCCESS, including full XNU link and actual touch
decoder/FIFO/gate tests. Kernel downloaded ONLY xnu-kernel (not buildtree) to
xnu/out-touch-kernel/kernel.development.sweet, SHA256
9fe189b564ca1e497efc7b56c5688094e87261131c7b77b943c9cdf16f0fb73e,
matches artifact SHA256SUMS. Linked driver strings/boot flag present.
research/build_touch_boot.py packaged two16998400byte Androidv2 images:
- shim/out/lemon-boot/boot-lemon-touch-probe-v15.img, lemontouch=1,
  SHA2563d607568355c7dd577cb7cac703b9b2701f3daff2e65b63d8b9e07364576c104.
- shim/out/lemon-boot/boot-lemon-touch-active-v16.img, lemontouch=2,
  SHA2561839c1ec9b31e9c7ef6e88ec2a11ce5dc7709a8266080653df3202f096a44b43.
Payloads payload-touch-probe-phone.bin/payload-touch-active-phone.bin retain
exact v14 identityADT and cmdline plus ONLY lemontouch flag; new kernel. Boot
header/load addresses/known DTB/gzip shim/4K payload/ranges/timer19 all verified.
Staged ONLY v15 in recovery /tmp/boot-lemon-touch-probe-v15.img, device SHA
matches. ADB recovery, boot link /dev/block/sde49, battery56. No partition write
or reboot. Latest full boot hash remainscf01389b... (v14); recovery/dtbo match
original full hashes (read this turn). All changes committed/pushed to fork.

NEXT obtain explicit approval for concrete boot-only v15 write/reboot per
AGENTS.md. Write dd4096 conv=fsync+sync only boot; verify16998400byte prefix
and protected hashes before reboot. First test is read-only MMIO snapshot,
not yet expected functional touch. ReturnTWRP/read4.2MiB tail, grep LEMON TOUCH
to assess SE clocks/protocol before choosing same-kernel active v16. No firmware
upload/reset implemented; hardware input still UNPROVEN. Keep root/recovery.

### ACTIVE: NT36672A touch driver prepared; phone in TWRP (2026-11-19)

User requested actual touchscreen after v14 lock-screen success, returned TWRP.
ADB connected. Fresh recovery input/sysfs/dmesg confirms NT36672A, SPI1.1 NVT-ts,
FW5/PID5940, 1080x2340, ten slots. Stock runtime CS0, despite DT address1.
Read local primary Xiaomi/mainline sources and sibling corrected stage1-r2 notes.
GCC0x01400000, GENI SE2 0x04a88000, TLMM WEST0x00500000 (GPIO6/7/71/80/93).
Reset103 and display-shared regulators deliberately untouched. No device writes,
reboots, raw SPI commands or new boot flashed during preparation.

Patch0017 adds lemon_touch.c, guarded default-off lemontouch=0. Mode1 snapshots
GCC/pins and clock-safe SE without writes. Mode2 narrow clock/pin/FIFO setup,
CS0, retainedFW-only validation, checksummed reports -> existing SweetHID.
No firmware upload/reset/PMIC; no assumption SRAM survives ABL. HID height fixed
to2340 for LEMON only. See docs/LEMON_TOUCH.md. Actual decoder/FIFO1..67byte,
errors/timeouts/gates/setup/HID release tests pass ASan+UBSan on local Linux.
Workflow applies0098 and runs tests. Commit70642f3 pushed to fork; CI44609929903
in progress (compiling). Patch dry-run against prior patched XNU passes. Full
repo validation passes under WSL. Read-only v14 log pulled:4198400bytes,
ring total241422bytes/flush47 to research/lemon-v14-log.bin/.txt.
Prepared ignored research/build_touch_boot.py for v15 snapshot/v16 active packaging.
NEXT build CI, prepare concrete v15 snapshot boot, verify layout, obtain explicit
boot-write/reboot confirmation per AGENTS.md. Then collect LEMON TOUCH log from
4.2MiB tail after returnTWRP; same kernel can test active mode later. Do not
claim working touch before a physical successful test. Installed boot remainsv14.

### MILESTONE: v14 iOS LOCK SCREEN CONFIRMED BY PHOTO; touch disabled (2026-11-19)

User supplied clear photo: Wednesday, December31,4:06, charging battery icon,
camera affordance, actual iOS lock-screen layout. First GUI on Redmi9TNFC now
VISUALLY CONFIRMED, beyond earlier user report. Preserved original unedited photo
in ignored research/lemon-v14-lockscreen-confirmed.png (not committed/published).
This milestone validates real Apple userspace/display after4K cache signatures
and chosen MAC identity properties; does NOT establish home navigation or input.
Phone still running v14. No device reads/writes/reboots this photo-confirmation
turn. Touch hardware polling remains disabled; performance and RTC still pending.

### Previous: v14 user reports iOS LOCK SCREEN; physical touch disabled (2026-11-19)

Physical v14: user reported Apple logo disappeared very slowly (~1fps), black
screen, then "ЕСТЬ ЕСТЬ Я ВИЖУ ЧАСЫ ВРЕМЯ 4:04 ДЕКАБРЬ 31". This is reported
iOS lock-screen UI after identity fix, NOT yet verified by a new photo/log pull.
No home-screen navigation established. Wrong date consistent with unset RTC/
epoch0 seen in prior boot logs. Current phone still running v14, not in TWRP.

Assistant prematurely asked user to swipe; user reports no response, suspects
lag. Corrected that request: physical touch is NOT ported/enabled. Confirmed
0005-minimal-board.patch makes sweet_touch_init() and sweet_keys_init() return
immediately under LEMON_4K. SweetHIDTouch/Buttons IOKit services can register
without actual hardware events. Do NOT attribute no swipe response solely to
lag or enable the Sweet Goodix/PM6150 path on lemon blindly.
Saved live lemon DTS has focaltech@0 and novatek@1 (NVT-ts-spi) alternatives;
active boot panel nt36672d_xinli_v2 suggests Novatek, but actual bound controller
MUST be confirmed in TWRP /proc/bus/input/devices/sysfs before driver work.
No MMIO/driver/partition write this turn. Performance still oneCPU + CPU display
copy, but actual lag cause not measured yet. Need photo of first lock screen,
then collect v14 small tail log when user returns TWRP; preserve running UI for
photo first. Future stages: input port and measured performance work. Could use
existing sweethidtest fake-Home for a bounded diagnostic if separately approved;
that would not be real touch support. Don't promise touch/USB/Wi-Fi functioning.

### Previous: identity v14 INSTALLED/VERIFIED, rebooted; awaiting screen/log (2026-11-19)

User explicitly approved "делаем" for concrete v14 boot-only write/reboot.
Preflight ADB recovery, boot /dev/block/sde49 size134217728, staged SHA, old v13
and protected hashes matched. Wrote16982016 bytes ONLY boot, dd4096 conv=fsync
and sync. Readback prefix SHA exactly
ccafcfa6f5827861163ef4265196f3362e04be3c24342f8393adf6426413863e.
Full boot SHA256cf01389ba2e079701fba9fc6e9e55025b1cf457ca809b83096d375c19b6e5f25.
Recovery/dtbo original hashes unchanged. No manual userdata/cache/persist write.
Issued adb reboot successfully. NEXT allow~2min and collect display result;
if still logo, return TWRP and read ONLY4.2MiB tail to research/lemon-v14-log.bin
and decode .txt. Check lsd seeding/MobileGestalt wait resolved versus new blocker,
SpringBoard/backboardd exec/crash/sample state and framebuffer swaps. Keep root.
This is the physical test of ADT identity fix; GUI success not assumed yet.

### Previous: v13 pinpoints missing Wi-Fi identity; ADT-only v14 staged (2026-11-19)

User returned TWRP after same logo/static tiny line. Read ONLY4.2MiB tail to
research/lemon-v13-log.bin/.txt: SWEETLOG v1,total148895,flush30,no wrap.
Samples0/1 have same lsd wait; no new core crashes (only driverkitd sig9 again).
Genericized ignored research/symbolicate_v12.py to accept log path/regex and
infer cache slide; v13 slide0x4b0c4000, lsd99 mh0x100308000.
lsd t0 _LSInstallProgressService performJournalRecovery -> dispatch_sync,
t2 restoreInactiveInstalls -> dispatch_group_wait, t4 clients waiting DB seeding.
Worker t1: MIInstalledInfoGatherer -> MIExecutableBundle installationIdentity ->
MIInstallationIdentity -> _GenerateBuiltInAppInstallSessionID+0x30 -> MobileGestalt
deep callbacks -> dispatch_semaphore_wait forever. cfprefsd idle, not blocker.

Disassembled exact PC cache (read-only) with aarch64 objdump, helper cache_read.py:
InstalledContentLibrary _GenerateBuiltInAppInstallSessionID at0x1b11b9ee0 passes
CFString0x1d8bc7708 to MGCopyAnswer: "re6Zb+zwFKJNlkQTUeT+/w" = UniqueDeviceID.
Confirmed MD5/Base64("MGCopyAnswer"+"UniqueDeviceID") and primary key table
https://github.com/PoomSmart/MGKeys/blob/master/deobfuscated.py .
MG UniqueDeviceID callback then requests WifiAddress (hashgI6iODv8MZuiP0IA+efJCw),
which requests WifiAddressData (hasheZS2J+wspyGxqNYZeZ/sbA). Current stack contains
0x19c568938,0x19c571770,0x19c57c0f8,0x19c57c6e8,0x19c57c4bc (unslid).
MGIOKitSupport.c worker is waiting for IOServiceMatched IONetworkController,
walking IOService parents looking for local-mac-address. No networking driver.
Read actual getter0x19c5716e8: BEFORE network-controller fallback it reads
IODeviceTree:/chosen "mac-address-wifi0". BluetoothAddressData getter0x19c56883c
likewise first reads chosen "mac-address-bluetooth0". Both absent in our ADT.
Thus a minimal ADT identity supply can avoid hardware-service wait, no kernel patch.

tools/mkadt.py now adds TWO6-byte locally administered unicast TEST identities
to chosen for LEMON ONLY (including its QEMU profile), analogous to synthetic ECID.
They are placeholders for userspace identity, NOT real Redmi MACs or network
drivers; no Wi-Fi/BT hardware support claimed. Sweet profile unchanged.
test-lemon-adt.py PASS6-byte binary type/length, unicast+local bits, distinctness,
lemon hardware/QEMU profiles and no change to Sweet; existing RAM/GIC/etc PASS.

Prepared boot-lemon-identity-v14.img16982016 bytes SHA256
ccafcfa6f5827861163ef4265196f3362e04be3c24342f8393adf6426413863e.
ADT shim/out/lemon-boot/lemon-identity-phone.adt (cloned OLD exact real-product
ADT, appends only2 properties), payload-identity-phone.bin. Kernel SAME ca32...,
v13 command line unchanged (keeps lsd sampler/null tee/quiet display/tail log).
research/build_identity_boot_v14.py proves pruning2 properties restores exact
old ADT; all kernel segments and cmdline unchanged. Boot header differs only
payload size/Android checksum. Existing v2/gzip/DTB/load ranges/timer19 PASS.
No kernel rebuild/CI needed for this ADT-only change. No actual phone success yet.
Staged ONLY /tmp/boot-lemon-identity-v14.img, device SHA matches. Current v13 full
boot9e4ace85... and original recovery/dtbo hashes verified. NO partition writes
or reboot this turn. NEXT explicit approval for v14 boot-only write/reboot;
collect screen and then tail log to see whether lsd passes identity/seeding.
Keep4K root caches; do not reinstall root or change real network/persist data.

### Previous: v13 lsd sampler INSTALLED/VERIFIED, rebooted; wait120s then collect log (2026-11-19)

User explicitly approved "делай" for reviewed v13 boot-only write/reboot.
Preflight TWRP, boot /dev/block/sde49 size134217728, staged SHA and old v12/
protected hashes matched. Wrote16982016 bytes ONLY boot, dd4096 conv=fsync+sync.
Readback prefix SHA exactly85e89ee91d2f9ff3aeb4c3acb1c4619f53d63087277d1d1fd9fd5cb0d961c652.
Full boot SHA2569e4ace850d6f4c26dc09fce9a3aa2430fca004674c788393fd795ac3db45b088.
Recovery/dtbo original hashes unchanged. No manual rootfs/cache/userdata writes.
Issued adb reboot successfully. NEXT wait~120s (first sampler90s + logger10s),
then if still Apple logo return TWRP, replug only if ADB absent. Read ONLY tail
4198400 bytes (skip12346082 count1025 bs4096) into research/lemon-v13-log.bin,
decode to .txt with tools/sweet-log.py. Inspect SMP lsd/cfprefsd/installd along
with SpringBoard/backboardd, then symbolicate using matching cache .symbols.
v12 complete log retained in research; v13 will overwrite device tail normally.
No GUI fix claimed: this run diagnoses observed LaunchServices synchronous wait.

### Previous: v12 log identifies LaunchServices wait; v13 lsd sampler staged (2026-11-19)

User saw Apple logo with tiny stationary element, waited, returned TWRP.
ADB recovery connected. Read ONLY4198400 bytes userdata tail block12346082;
ignored research/lemon-v12-log.bin + .txt. SWEETLOG v1, ring4MiB, total152707,
flush51, NO wrap: full saved log. Kernel remained alive ~510s; samples0..3.
exec counts: SpringBoard1,backboardd1,lsd1,cfprefsd1,datamigrator3,installd0;
bluetoothd49,fairplayd.H2 50. No CRASH SpringBoard/backboardd or panic/OOM in log.
Only reported CRASH is driverkitd sig9. Actual backboardd IOSurface2/3 created
1125x2436,BGRA,bpr4608,4 framebuffer swaps (2..5), then static display.
Thus graphics pipeline works, but no home screen observed.

Read phone preferences via READ-ONLY NBD (research/read_v12_prefs.py), no writes:
/home/hadirpc/lemon-v12-prefs/{migration,springboard,purplebuddy,SystemVersion}.plist.
Migration file uid/gid501,mode0600, LastSystemVersion20H392, disposition build20H392,
SyntheticDidUpgradeFalse. SystemVersion20H392/16.7.16, SetupDone/etc true,
BKNoWatchdogs true, migration sentinel /private/var/datamigrator/migrate ABSENT.
ADT already includes synthetic unique-chip-id/chip-id and display-scale3.
Do NOT blindly repeat old upstream migration fixes or add com.apple.DataMigration
domain: old notes explicitly say that domain did not work; com.apple.migration
is correct and present. Current stack gate is LaunchServices, not proven migration.

Extracted .symbols592101376 bytes from pristine PC root READ-ONLY into
/home/hadirpc/lemon-cache-4k/dyld_shared_cache_arm64.symbols. No downloads required.
research/symbolicate_v12.py uses mmap/nlist64/strings, validates symbolFileUUID
against main header offset400, resolves nearest local symbols (global syscall
symbols absent: large-offset syscall names are approximate, don't overinterpret).
Exact relevant SpringBoard t0 frames (subtract slide0x33238000):
0x181cb0f34 ___LAUNCH_SERVICES_WAS_ASKED_TO_PERFORM_BLOCKING_IO_ON_THE_MAIN_QUEUE__+0x10
0x181bf98d8 __LSCopyServerStore+0x300
0x181c898e4 _LSContextInitCommon+0x200
0x181bdfbb8 -[LSApplicationRecord _initWithNode:...]+0x8c.
backboardd t2: 0x181cb0f4c ___LAUNCH_SERVICES_IS_RESEEDING_ITS_DATABASE_AND_MAY_BLOCK__+0x10,
__LSCopyServerStore+0x310. Both wait synchronous XPC; lsd launched once but default
sampler only collected SpringBoard/backboardd, so lsd internal blocker unknown.
Do NOT call lsd corrupt or delete its database without evidence.

Prepared v13 SAME kernel/ADT/boot layout as v12, only adds:
sweetsample=lsd,SpringBoard,backboardd,cfprefsd,installd
sweetnull=lsd,SpringBoard,backboardd (stderr/stdout null tee diagnostics).
Keeps quiet graphics, tail logger10s,4K caches,root flags,510MiB and oneCPU.
shim/out/lemon-boot/boot-lemon-lsd-sample-v13.img16982016 bytes SHA256
85e89ee91d2f9ff3aeb4c3acb1c4619f53d63087277d1d1fd9fd5cb0d961c652.
Payload payload-lsd-sample-phone.bin; build research/build_lsd_boot_v13.py.
Matching mkpayload rebuild + byte comparison outside608-byte cmdline PASS;
v2 header/gzip/known DTB/load ranges/timer19 validation PASS. No kernel CI needed.
Staged ONLY /tmp/boot-lemon-lsd-sample-v13.img, device SHA matches.
Current boot still v12 fullb700159c..., recovery/dtbo original hashes verified.
NO partition write/reboot this turn. Tail log v12 preserved on PC before next boot.
NEXT explicit approval for boot-only v13 write/reboot, then wait~120s (sampler
first90s + next10s log flush), return TWRP, read same small tail, inspect lsd
and cfprefsd stacks. This is targeted diagnostic, not a claimed fix. Keep root.

### Previous: quiet/logging v12 INSTALLED/VERIFIED, rebooted; awaiting display (2026-11-19)

User explicitly approved "делай" for concrete v12 boot/reboot + logger proposal.
Preflight ADB recovery, boot /dev/block/sde49 size134217728, staged v12 SHA,
current v11/protected hashes matched. Wrote ONLY16982016 bytes to boot with
dd4096 conv=fsync + sync. Readback prefix SHA exactly
f9ee563f00ec0adbf0734f9925cd7e045cd4779d01a5adc220a7ecd02b44e259.
Full boot SHA256b700159cf7c413637a530ada54cd6a3220dcd50893549b2e0c81bdea557a90ef.
Recovery/dtbo original hashes unchanged. No manual userdata/rootfs writes;
v12 will save logs in the approved backed-up unused tail (details below).
Issued adb reboot successfully. NEXT wait30-60s, user reports/photo unobscured
display (logo/progress/UI/black). Do not assume GUI success. If no UI after a
short bounded wait, return TWRP, replug USB if needed, read ONLY last1025*4096
bytes of userdata at byte offset50569551872 (block12346082), decode with
tools/sweet-log.py, inspect SpringBoard/backboardd/CRASH/panic/VM pressure.
No new kernel CI required for current flags-only v12; installed4K caches preserved.

### Previous: real services running; quiet/logging v12 staged, awaiting boot approval (2026-11-19)

After installed4K caches user reports Apple logo behind console, then repeated
exec messages/slowing. Photo rotated upright in ignored research/phone-cache-boot-
upright.png: repeated bluetoothd/fairplayd.H2/xpcproxy; other processes contactsd,
privacyaccountingd,suggestd,assetsd,adid,medialibraryd. SWEET AKS (NOT RAS/RMS)
selector17/0/7 calls return0x0 success; "suggestd" was initially misread as
"suppressed". This photo has no panic/CRASH or proof SpringBoard/backboardd died.
Peripheral loops alone do NOT establish GUI failure; upstream Sweet also saw
bluetoothd/fairplayd.H2 relaunch with working GUI. Apple logo is user's observation,
not visible in supplied photo. Need unobscured image and full log next.

Prepared boot-lemon-quiet-log-v12.img16982016 bytes, SHA256
f9ee563f00ec0adbf0734f9925cd7e045cd4779d01a5adc220a7ecd02b44e259.
Same matching ca32dfac... v11 kernel/real-product ADT/loader/DTB/510MiB/oneCPU.
Byte comparison proves ONLY608-byte payload command-line field changes:
sweetfb_noconsole0->1 (mute panel text after first graphics presentation),
sweetlog0->1, explicit ufslogsecs=10; removed -enable_kprintf_spam. Keeps root
flags, sweetfb_hz15 and lemonpid1hold1. Header/layout/load addresses and known
gzipImage/payload/DTB/timer19 tests PASS. No new kernel build/QEMU required:
unchanged kernel already tested, hardware currently executing actual iOS services.
Build reproducible ignored research/build_quiet_boot_v12.py.

Logger is existing sweet_log_thread: writes ring+header ONLY last4198400 bytes
of userdata, offset50569551872 (device block12346082), every10sec under UFS lock.
Pinned userdata50573750272 bytes; HFS volume header confirms logical16GiB.
Log area is beyond HFS, within existing userdata, no GPT/partition geometry change.
Saved exact ORIGINAL area to ignored backup/lemon-pre-v12-log-tail.bin, SHA256
06955cde7f98b9503653b906e9634732d59a17a6dc2cb1a0e453fbdd4adaab86.
If needed, after next return TWRP read ONLY that4.2MiB and decode with
tools/sweet-log.py (no full filesystem scan needed). Console muting does not
disable ring append, and logger starts for lemon root mode when su.writable=true.

User returned TWRP on request; ADB recovery connected without replug this time.
research/stage_quiet_v12.py exit0: staged ONLY /tmp/boot-lemon-quiet-log-v12.img,
device SHA matches; current v11 full boot7ced79c0... and original recovery/dtbo
hashes verified. NO partition write/reboot in this preparation. Installed4K caches
preserved. NEXT explicit approval for v12 boot write/reboot + enabling logger in
unused userdata tail (AGENTS each-step rule). Verify boot prefix/protected hashes
then reboot. Await unobscured image; if still logo, return TWRP and retrieve small
saved log to locate actual SpringBoard/backboardd faults. Do NOT reinstall root.

### Previous: 4K cache update INSTALLED/VERIFIED, rebooted; awaiting screen (2026-11-19)

User explicitly approved "да" after reviewing21MiB userdata-cache update/reboot.
Ran python research/install_cache_update.py --flash, exit0. Before ANY write:
all113 exact physical preimages, backup/replacement hashes, TWRP, unmounted Data,
userdata device/size and boot/recovery/dtbo hashes matched. Staged bundle SHA
729bd5940ed5a64ae92171fbdb2786fa9d68b843e60eda2a5ff760f4d757d08d matched.
Wrote ONLY113 bounded existing userdata ranges, total21573632 bytes (4K aligned),
dd skip/seek/count conv=notrunc,fsync + sync. EACH range readback SHA matched;
second COMPLETE113-range readback verification also passed. Original rollback
bundle research/cache-phone-update/before.bin + manifest retained unchanged.
Boot remains v11 full7ced79c0a4d1c14e62729257a6854ef4423a39961ada7964c8516e51438269b5;
recovery/dtbo original hashes unchanged. No boot image replaced or recovery write.
Physical HFSX attributes0x80002100, free4637523968 bytes, journal0x82000,
start=end0x1f200 EMPTY verified. Root cache now has4K signatures.
Issued adb reboot successfully after ALL checks. NEXT photo/last lines after
30-60s, especially dyld/shared cache, launchd, panic or PID1 HOLD. This fixes
the observed signature-registration blocker; GUI/next-stage success NOT assumed.
DO NOT rerun installer (preimages now intentionally differ), format Data or
restore original root. TWRP remains available via Power+VolumeUp if next boot fails.

### Previous: 4K cache update staged/verified, awaiting userdata-write approval (2026-11-19)

User resumed: "давай делай новый boot я вернул телефон в тврп", then replugged
USB on request. ADB recovery connected. Explained current v11 boot/kernel already
supports verified4K signatures; the observed failure requires CACHE update,
not another kernel build. NO new boot image/build needed for this fix.
No userdata cache-write approval yet: current request explicitly names boot.

Completed FAST identity checks: ALL43 phone files match pristine PC root in
size, full4096-byte header and complete original signature table. No repeated
2.6GiB body checksum scans. This verifies identity metadata/signature hashes,
not complete integrity of every phone payload byte (user requested faster checks).
ALL86 canonical/preboot-alias paths in local phone-backed overlay have exact
expected new sizes, headers and signature tables. Full local converter4K hashes
and QEMU/HFS tests from d6ecb65 remain valid; not repeated unnecessarily.

Corrected journal handling: Linux fsck540.1 -fy does NOT checkpoint it. Actual
pending journal consists of ONE transaction, one4096-byte block at root offset0,
and that data ALREADY MATCHES physical phone disk byte-for-byte. Validated Apple
journal header44-byte and transaction32-byte checksums, descriptor/data bounds;
only then changed LOCAL overlay journal start to end and recalculated checksum.
No transaction payload replay or phone write. New journal start=end0x1f200.
research/checkpoint_journal.py refuses any unapplied block or corrupt checksum;
test_checkpoint_journal.py PASS read-only planning + positive/corrupt/unapplied
cases. Actual checkpoint validated independently by reading updated journal.
After cache edits fsck -fn says iOSRoot appears OK, journal still empty.

Successful overlay: /home/hadirpc/lemon-cache-phone-next2.qcow2 (~27MiB), backed
by read-only phone nbd+unix:///?socket=/home/hadirpc/lemon-cache-next2.sock.
Preparation research/prepare_cache_fast.py completed exit0; all servers stopped
and its socket cleaned. Do NOT rerun preparation over completed overlay.
Metadata snapshots /home/hadirpc/lemon-cache-fast2/{original,phone-original,
updated-canonical,updated-alias}. Source phone remains untouched v11/old caches.

Fixed range export: research/nbd_read.py is a read-only fixed-newstyle NBD client,
tested against4MiB random raw image (whole, offset130, unaligned and first reads
match exactly). Export uses read-only qemu-nbd instead of broken qemu-img dd.
Successful research/export_cache_overlay.py exported exact changed4K sectors,
FRESH original preimages from phone, bounded to first16GiB userdata only.
Ignored research/cache-phone-update/: 113 ranges,21573632 bytes (~20.57MiB).
before.bin SHA2561b48566ff67f56b2be0fab32ddeafe696aa4b4d52a63d3fa0497792092b3e10a
after.bin SHA256729bd5940ed5a64ae92171fbdb2786fa9d68b843e60eda2a5ff760f4d757d08d
manifest.json SHA25608593cf70901ba1aa2bc9d9074be9cf21d5a0f675125b498655098dbf0daf110.

Ran research/install_cache_update.py WITHOUT --flash, exit0: validated local
backup/replacement hashes, sorted/bounded/aligned113 ranges, userdata geometry,
TWRP+unmounted Data, ALL fresh physical preimage hashes, v11 boot/original recovery
and dtbo hashes. Staged ONLY /tmp/lemon-cache-update.bin, device SHA matches
after.bin. NO userdata/boot writes, NO reboot. This is concrete and ready.
NEXT obtain explicit approval for userdata cache+completed-journal update and
reboot (AGENTS rule). Then python research/install_cache_update.py --flash;
it rechecks all originals before writing, writes only bounded sectors with fsync,
verifies readback+protected hashes+empty journal. Reboot only after success.
After installation DO NOT rerun installer: preimages intentionally no longer match.
Keep v11 boot; preserve TWRP and full rootfs, no formatting/reinstallation.

### Previous pause: no phone writes; 4K cache fix prepared locally (2026-11-19)

User explicitly requested stop now, continue later: "ладно всё закончи быстро
вот прям щас быстро закончи потом продолжим". Stopped phone preparation/checksum
processes (session24172, Python2233, guestfish3420/3441, NBD2231 SIGTERM).
Phone remains TWRP, installed v11 boot, ORIGINAL installed16K-signature root cache.
NO userdata/boot writes this turn, no flashing/reboot approved for cache update.

Original full-cache phone checksum pass was too slow (~6MiB/s). User asked for
faster file identity checks: on resume compare sizes/headers/signature tables
instead of re-reading all file payloads (we already verified pristine source
and original installation readback). Explain this is narrower than full integrity
verification. Local converted43 files, full independent hashes and QEMU/HFS tests
already PASS; do not repeat them unnecessarily.

IMPORTANT NEW SAFETY FINDING: phone HFS journal pending (raw journal0x82000,
start0x1c200,end0x1f200, volume attrs0x80002000). Must replay/checkpoint in LOCAL
phone-backed overlay BEFORE Linux force RW edits, then ensure journal empty
before applying sectors, or stale replay can overwrite filesystem edits.
research/probe_hfs_journal.py reads/prints and currently ASSERTS empty (fails on
untouched phone, expected). guestfish appliance CAN run host /usr/sbin/fsck.hfsplus:
run; debug-upload /usr/sbin/fsck.hfsplus /tmp/fsck.hfsplus 0755;
debug sh "/tmp/fsck.hfsplus -f -y /dev/sda". Use --rw LOCAL qcow2 only, backing
NBD stays read-only. NO need install packages. Then -f -n check after edits.
Confirmed fsck -fn on PC test overlay: volume appears OK. Phone-v2 fsck -fy
also says volume appears OK, but journal header after replay NOT YET verified.

Local phone overlays: /home/hadirpc/lemon-cache-4k-phone.qcow2 (read-only attempt,
no cache edits); /home/hadirpc/lemon-cache-4k-phone-v2.qcow2 (~324KiB after fsck,
no cache edits). Backing nbd+unix:///?socket=/home/hadirpc/lemon-cache-phone.sock.
These require restarting read-only NBD server; stale socket may remain after
shutdown, remove only socket after confirming no server/fuser. Never apply PC
test-overlay sectors to phone. User pause overrides pending preparation.

Optimized tools/lemon-adb-nbd.py to8MiB reads,8-entryLRU (still64MiB total).
Actual8MiB binary read matches independently read first+last1MiB,0.74s for3reads.
Change committed with pause notes in1a4fc48. New server was restarted with8MiB reads.

Ignored helper scripts now available: research/test_cache_overlay.py (optional
--base,--overlay,--existing-overlay,--replay-journal; BEFORE full source hashes,
then tail/size writes ONLY local overlay, then full86 path hashes and hardlink
checks, fsck -fn), prepare_phone_cache_overlay.sh wrapper, export_cache_overlay.py,
install_cache_update.py. Exporter NOT successfully run; no bundle/staging exists.
BUG TO FIX BEFORE USING EXPORTER: qemu-img dd -f qcow2 if=... of=... bs=4096
skip=130 count=1 FAILED "cannot skip to specified offset". Do not trust range
extraction until tested (use qemu-io read export or NBD client/libnbd instead).
Also add explicit post-fsck journal-empty check to preparation/export before
any approval/write. install_cache_update.py default only preflight+/tmp staging,
--flash writes bounded exact userdata sectors with preimage/protected/readback
checks, then journal-empty assertion. Script NOT run, requires review/completed
export first and explicit user approval. Do not execute while paused.

### Previous: v11 exposes 16K signature rejection; prepare 4K cache update (2026-11-19)

Physical v11 photo finally preserves the actual error: libignition opens
/System/Library/Caches/com.apple.dyld, then kernel says "disallowing unsupported
code signature page shift: 14", "unable to create a validated cs_blob object: 85",
dyld reports shared-cache signature registration failure and missing libSystem.
PID1 HOLD works physically. This is NOT a missing cache/directory or GUI success.
ubc_subr.c accepts PAGE_SHIFT_4K or PAGE_SHIFT (both12 here). Simply accepting14
is unsafe: cs_validate_hash hashes16K from a4K page and asserts on other offsets.
Do not implement that blind kernel acceptance or fake successful validation.

Added tools/lemon-cache-4k.py: SOURCE read-only, OUTPUT separate; limited to
the actual ad-hoc SHA256 v0x20400 cache format with empty CMS and no scatter.
Verifies ALL original page hashes and requirements special hash, rebuilds4K
CodeDirectory, changes ONLY header codeSignatureSize8 bytes and signature tail.
UUID/mappings/library payload preserved. Rejects real CMS instead of stripping it.
Unit tests verify hashes, unchanged source/body, idempotence, corrupt payload,
CMS rejection and existing output preservation. Syntax/diff checks PASS.

Prepared ALL43 non-symbol cache files in /home/hadirpc/lemon-cache-4k (~2.6GiB).
Original source /home/hadirpc/lemon-ios16-root.img was mounted read-only only.
Independent full4K hash + payload-byte digest checks PASS for all43.
Manifest SHA256 fb089409647b9319a1b98c9b9fc6011d83de5a2037b07b13b4b1a4eda6f74a58.
Signature/8-byte-size patches /home/hadirpc/lemon-cache-4k-patches (~22MiB),
total file growth16039936 bytes. Original main SHA76874e83... matches phone.

Actual unchanged v11 XNU/QEMU Cortex-A53 + HFS test of REAL main cache:
original16K returns EBADEXEC85 (negative control), converted4K F_ADDFILESIGS_RETURN
succeeds with correct full coverage, executable mmap succeeds, reads ALL signed
pages: "LEMON CACHE4K: ALL SIGNED PAGES READ OK". No panic/fail markers.
Framebuffer decoder incomplete_decode/4 unknown old glyphs; targeted markers
verified, not a clean entire-screen claim. /home/hadirpc/lemon-cache-sign-test.
Fixture research/cache-sign-probe.S built with aarch64-linux-gnu-as, no relocations,
objcopy .text, mkinit.build_code (no clang present in current WSL).

Local filesystem integration /home/hadirpc/lemon-cache-4k-root-test.qcow2 backed
by pristine PC root: only signature tails/size uploaded in-place, hard links
preserved. ALL86 canonical/preboot-alias paths match new full-file checksums;
main inode identical,nlink2. PC source image NOT modified. This overlay is ONLY
a test: NEVER apply its sectors to the phone (phone HFS metadata differs).

User returned TWRP then replugged USB; ADB recovery connected, userdata unmounted,
boot remains v11 full7ced79c0..., recovery/dtbo originals verified. No phone write.
Preparing FRESH phone-backed read-only NBD + LOCAL qcow2 overlay using
research/prepare_phone_cache_overlay.sh (exec session4058). It checks all original
file hashes before local overlay writes, then all86 updated path checksums,
hard links. research/export_cache_overlay.py will export ONLY changed4K sectors
with exact preimages in ignored research/cache-phone-update/{before,after}.bin
and manifest.json. NBD server auto-stops after export. Phone always read-only.
NEXT collect preparation result, inspect/verify bounded sector bundle + backup,
then request explicit approval for userdata cache update/reboot (AGENTS rule).
Boot/kernel/recovery unchanged; no new CI needed for this rootfs-only solution.
Do NOT format Data or rerun entire root installer. No phone cache write approved yet.

### Previous: v11 installed and rebooted; awaiting held diagnostic screen (2026-11-19)

User explicitly approved "делаем" for prepared v11 boot-only write/reboot.
Preflight TWRP, boot target /dev/block/sde49 size134217728, staged SHA and
old v10/protected hashes matched. Wrote exactly16982016 bytes with dd4096
conv=fsync, sync. Readback prefix SHA matches v11
c09d893d7ada8c85676a35509e686d70326678f104bb47999cbe32320acee0c2.
Full boot SHA7ced79c0a4d1c14e62729257a6854ef4423a39961ada7964c8516e51438269b5.
Recovery/dtbo original hashes unchanged. No userdata write or root reinstall.
Issued adb reboot successfully. NEXT collect photo after30-60s, especially
messages immediately preceding LEMON PID1 HOLD; this is diagnostic, no GUI fix.

### Previous: v11 diagnostic ready, staged; awaiting boot-only approval (2026-11-19)

CI44555149569 for a464e2fe51271a8086d4eae6aea3713938cf6e1c succeeded.
Matching kernel SHA256 ca32dfac654912a448ea2dbf7fa69297bfdfba11d28a2b0e4cbd256398788f22.
QEMU Cortex-A53 real-shim deliberately-exiting PID1: option0 gives original
initproc panic, exit status0; option1 preserves exit message and LEMON PID1 HOLD
marker with no panic string. Snapshot decoder reports5 unknown glyphs on ON
screen (incomplete_decode), so this is targeted marker verification, not a
claim of clean full-screen decode. Outputs /home/hadirpc/lemon-pid1-hold-{0,1}.

Prepared boot-lemon-pid1-hold-v11.img16982016 bytes, SHA256
c09d893d7ada8c85676a35509e686d70326678f104bb47999cbe32320acee0c2.
Baselinev9 root flags plus lemonpid1hold=1; unsuccessful v10 dyld_flags removed.
Matching kernel/payload/ADT/root flags and boot header/load ranges validated.
Staged only /tmp/boot-lemon-pid1-hold-v11.img; device SHA matches local.
ADB sees TWRP. Boot remains v10 full SHA4c4d7e70419b4a0e270685be9131acd2c2d8934e12859082fd6f8571be3e1bed;
recovery/dtbo original hashes verified unchanged. NO boot/userdata writes.
Next: obtain explicit approval for v11 boot-only write/reboot, verify readback
and protected hashes, then collect preceding dyld cache error from held screen.
Preserve existing iOS root; do not run root installer or format Data.

### Previous: v10 same dyld cache failure; prepare PID1 pre-panic hold diagnostic (2026-11-19)

Photo v10 repeats namespace6/subcode1 Library not loaded libSystem.B.dylib,
no such file/no dyld cache. dyld_flags0x19 did NOT resolve it. Root intact;
no GUI/main launchd reached. User returned TWRP ("вернуо"), device check next.

Optional0016 adds lemonpid1hold=1 to preserve preceding dyld/kernel messages
instead of overwriting screen with panic dump. Hook in proc_handle_critical_exit
AFTER existing sync(), only p==initproc; helper defaultoff/2 returns normally,
exact1 prints marker and loops delay1s (no device IO). Original panic unchanged
when off or for other critical processes. Not a fix or continuation after failure.
Actual helper/hook ASan/UBSan PASS option0/2/1, onlyPID1, delayiteration.
Workflow applies0097 and tests helper. Repo31Python/12shell/81basepatches PASS.
Next full CI, QEMU own deliberately-exiting PID1 with hold ON/OFF to verify
preserved marker versus original panic, then root v11 with baselinev9 command
line plus lemonpid1hold=1 (remove unsuccessfuldyld_flags0x19), no rootfs change.
Before new boot write get approval for concrete image. Preserve installed HFS.

### Latest: v10 boot-only installed/verified; next cache-path boot result (2026-11-19)

User approved "делаем" for staged v10 boot-only retry. TWRP/staged v10 and
current v9 boot/protected hashes matched. Wrote16982016 bytes ONLY boot,
dd4096 conv=fsync+sync. Read-back prefix SHA exactly
3cbf15273f788a0959c556b6dc6d970d8b5aac20f249021c61161613d859cdde.
Full boot SHA256 4c4d7e70419b4a0e270685be9131acd2c2d8934e12859082fd6f8571be3e1bed.
Recovery/dtbo original hashes unchanged. Existing iOS rootfs preserved;
no userdata write this step. Next reboot, photo/last lines after30-60s;
look for dyld/cache failure versus launchd progress. No assumed fix yet.

### Latest: v9 Apple dyld fails shared-cache load; v10 cache-path test staged (2026-11-19)

Physical photo v9: initproc failed to start, exit namespace6/subcode1,
Library not loaded /usr/lib/libSystem.B.dylib, referenced /sbin/launchd,
reason no such file/no dyld cache. This is real Apple launchd/dyld reaching
loader, NOT proof of GUI. Cache failure cause not yet established.
User returned TWRP, replugged USB when ADB absent; recovery now connected.
Do NOT reinstall root image: it is intact and writable HFS state changed normally.

Added tools/lemon-adb-nbd.py, read-only nbdkit Python2 API proxy of first16GiB
userdata through adb exec-out1MiB reads,64-block cache. Requires TWRP and exact
userdata device/size, rejects non-readonly opens, no pwrite callback. Installed
nbdkit + python plugin (8.8MB downloads), server socket only in WSL home.
Actual Windows binary capture returned1MiB with HFSX header; guestfish --ro
--format=raw via NBD mounted PHONE filesystem. /cores empty. ALL44 cache files
exist at /System/Library/Caches/com.apple.dyld. Main384KiB cache: UID0,GID80,
mode0755,nlink2,inode318416, SHA256
76874e8375252ee643011ff8063f0cce12355f05cf5f9897a34e5679667a65aa.
No partition writes. Stopped nbdkit PID719 after clients closed; discard cache
between boots. Reproduce command in tool docstring, use --format=raw (initial
automatic format probe failed). Read-only proxy useful for future logs/files.

Read Apple dyld1066.10 source at /home/hadirpc/lemon-dyld-1066,
commit3e5ba1a2d04c3a221eab66b99e0e0dd90a470150. DyldDelegates.h bits:
forceCustomerCache1,skipIgnition8,useSystemCache0x10. v10 adds dyld_flags=0x19
to test direct system-cache lookup, bypass ignition directory selection.
This is a bounded TEST, not a confirmed fix. No kernel patch or FS change.
Kernel/ADT/loader/DTB match v9; payload byte comparison verifies ONLY608-byte
command-line field differs. Header/payload/ranges/timer19/root flags validated.
No repeated QEMU needed: unchanged kernel passed HFS test already.
shim/out/lemon-boot/boot-lemon-cache-path-v10.img16982016 bytes SHA256
3cbf15273f788a0959c556b6dc6d970d8b5aac20f249021c61161613d859cdde.
Staged ONLY /tmp/boot-lemon-cache-path-v10.img; device SHA matches.
Current boot remains v9 fullcf155ee3...; recovery/dtbo original hashes.
Syntax30Python/12shell/81basepatches PASS. NEXT approval for v10 boot-only
write/reboot; preserve existing rootfs. If cache still fails, obtain earlier
dyld/cache diagnostic (e.g. PID1-exit hold before panic wipes console), do not
assume a 4K/16K fix: PAGE_SIZE_FOR_SR_SLIDE is fixed4096 even upstreamSweet.
Upstream ignition cache failure history saved research/upstream-notes-current.md;
v9 ADT already has /chosen/asmb lp-sip0=0x6f,lp-sip1=1, so don't blindly repeat SIP.

### Latest: REAL ROOTFS + V9 INSTALLED AND VERIFIED; next first boot (2026-11-19)

User explicitly said "запускай" after reviewing userdata+boot+launch proposal.
Completed python research/install_ios_root.py --flash, exit0. Unmounted/data,
wrote exactly16GiB to verified /dev/block/sda11 in64MiB chunks with fsync.
FULL16GiB device prefix SHA matched original root image
c783b998c83c0a7b3d7920fd665fdd8a84fa5b20d5165c605c633c82abb3328a.
Script rechecked unchanged v8 boot + original recovery/dtbo, then cleaned temps.
No GPT/bootloader/modem/persist write. Userdata NOW CONTAINS HFS+ iOS root;
old Android/data filesystem replaced as explicitly authorized (phone empty).

Then checked local/staged v9 SHA and v8/protected hashes again. Wrote ONLY
boot16982016 bytes, dd4096 conv=fsync+sync. Read-back prefix SHA matches
58e6ae6a54681bd5ffb5f03431ea4cbf6d8e932ac2f66112336ac19b954dbeac.
Full boot SHA cf155ee3fe372b61014ac0ee234e741bd1fa3fafc9d30c5f79df4de81b3425cb.
Recovery/dtbo retain original hashes. No original boot restoration.
NEXT reboot to first REAL Apple userspace attempt, ask screen/photo after30-60s;
if text continues, allow boot more time. Actual Apple launchd/UI still unobserved.
Do not run initial installer again merely because HFS hash changes after RW boot;
normal journal/daemon writes will change image. TWRP/data is no longer F2FS;
do NOT format it if recovery cannot mount it. Preserve installed root for debugging.

### Previous: user authorized installation; transfer started (2026-11-19)

User replied "запускай" to concrete userdata+boot+launch proposal. Previous
wait-for-confirmation boundary is revoked for these reviewed actions.
Started python research/install_ios_root.py --flash, exec session57553.
Preflight passed source SHA/HFSX, device/extent and protected hashes; /data
unmounted and checked by script. Transfer subsequently completed and verified
as recorded above. No new approval needed for the already-authorized first launch.

### Latest: ALL PREPARATION COMPLETE; wait for user's install/launch confirmation (2026-11-19)

User away and explicitly wants to confirm phone launch on return. Do NOT
write userdata/boot or reboot until that confirmation. Phone in TWRP.
ONLY /tmp files written in this stage; current boot remains v8 full
11abe53dc2ad5a644d709777d6f40eefa43e4593c56fec288df1fcb747b4d2c1;
recovery/dtbo original hashes rechecked. User says phone completely empty.

CI44543155402 ef6664a SUCCESS. SHA256SUMS verified kernel
xnu/out-ufs-root-kernel/kernel.development.sweet:
ee90c84170f9003e418d1d00e59ce6b1ca6ae10319e64ad027414962ed7a4167.
New kernel actual HFS-root integration on real shim/Cortex-A53 QEMU55s:
"hfs: mounted LemonTest on device b(1,0)", own PID1 + FOUR alive messages.
No visible panic. Decoder unknown5 old glyphs, not clean-decoder pass.
Output /home/hadirpc/lemon-hfs-root-kernel-a53. No Apple launchd run yet.

V9 for REAL root (not own RAMDisk init):
shim/out/lemon-boot/boot-lemon-ios-root-v9.img16982016 bytes SHA256
58e6ae6a54681bd5ffb5f03431ea4cbf6d8e932ac2f66112336ac19b954dbeac.
Staged /tmp/boot-lemon-ios-root-v9.img; device SHA matches. Known loader/DTB,
fresh lemon-root-phone.adt with real D22AP /product. SAME510MiB managed RAM,
one CPU, timer19. No XNU chosen/memory-map RAMDisk, payload exactly rebuilt
from matching kernel/ADT; header/gzip/payload/DTB/ranges all validated.
Command line: debug=0xc serial=3 cpus=1 keepsyms=1 rd=ufsroot0 lemonufsroot=1
ufsroot=userdata ufsrw=1 rootrw=1 unentitled_ios_sim_launch=1 ignition_level=1
launchd_unsecure_cache=1 wdt=-1 wdt_test=no_user_checkin sweetlog=0
sweetfb_noconsole=0 sweetfb_hz=15 -enable_kprintf_spam
Console intentionally left visible for first real Apple bootstrap diagnostics.

Root image /home/hadirpc/lemon-ios16-root.img16GiB is prepared, fsck clean,
SHA c783b998c83c0a7b3d7920fd665fdd8a84fa5b20d5165c605c633c82abb3328a.
research/install_ios_root.py READ-ONLY preflight PASSED, --flash NOT run.
It is the tested64MiB chunk transfer helper; do NOT use failed stdin gzip route.
It pins userdata block/size/extent, unmounts/data and verifies before writing,
does complete16GiB prefix hash + protected partition hashes, never reboots.
Installer expects current v8 boot hash and therefore MUST run BEFORE boot-v9
installation. If phone restarted TWRP, re-push volatile /tmp v9 as needed.

After user's explicit approval covering userdata+boot+launch:
1) python research/install_ios_root.py --flash (monitor until verified success).
2) Recheck/stage v9, write ONLY boot dd4096 conv=fsync+sync, verify16982016-byte
prefix SHA and unchanged recovery/dtbo. Record new full boot hash.
3) Reboot, ask user for last screen lines/photo. Actual Apple launchd/dyld/
SpringBoard first run may need fixes; UI not yet proven. No automatic restore.
Do not widen RAM blindly: TWRP /proc/iomem shows reserved allocations around
0x13b546000..0x13fffffff despite broad System RAM range. Kept proven510MiB.
Some GitHub status requests had transient TLS timeouts; artifact hashes and
final success were verified. No active local preparation process remains.

### Active: user away; finish preparation ONLY, await install/launch approval (2026-11-19)

User: "я отойду от пк так что доделай там что надо и дождись меня я подтвержу
запуск на телефоне". Agreed: prepare/verify PC artifacts, leave phone in TWRP;
NO userdata/boot writes or reboot until user returns and confirms.
CI44543155402 (ef6664a) building0015; full result pending.

Meaningful HFS integration test with EXISTING v8 kernel: built32MiB case-sensitive
journaled HFS+ in guestfish containing our static init at /sbin/launchd + /dev.
Booted real shim/A53 QEMU55s: "hfs: mounted LemonTest on device b(1,0)",
PID1 + FOUR still-alive messages. No visible panic. Decoder unknown4glyphs in
older text, not clean-decoder pass. Output /home/hadirpc/lemon-hfs-a53;
image /home/hadirpc/lemon-test-hfs.img; ignored research/make_hfs_test.sh.
Thus actual HFS mount + exec works on4K, independently of physical UFS DMA.

Prepared ignored research/install_ios_root.py: default READ-ONLY preflight
passes original16GiB SHA/HFSX signature, current v8 boot+recovery+dtbo hashes,
pinned userdata device /dev/block/sda11 size50573750272 and sysfs extent.
--flash intentionally NOT run. It would unmount /data via TWRP and verify,
copy64MiB raw chunks via adb push + bounded dd seek/notrunc/fsync, then verify
full16GiB prefix SHA and unchanged protected partitions; never reboots.
--flash needs explicit user authorization for rootfs install.
Actual transfer helper tested with binary1MiB+7bytes at two offsets into
/tmp ONLY: SHA readback exact, seek/notrunc/short-final-write pass. Cleaned temp.
research/test_root_stream.py reproduces. No user partition writes.
An attempted stdin gzip/exec-in route failed TEMP-only tests (empty/short data,
gzip Illegal seek); abandoned. Do NOT reuse it for installation. Chunked
adb push helper is the verified path. /data currently mounted f2fs in TWRP;
must unmount and verify immediately before any explicitly approved root write.

Optional host backup compressed (not used by installer):
/home/hadirpc/lemon-ios16-root.img.gz,~5.8GiB, gzip-t passed, SHA256
6d310b1605ed24609dc206b08cf3422decf3c92195dfb63181a8b1fbcf75d3da.
Raw SHA remains c783b998...; host~46GiB free. No extra network download.
Next await CI; repeat actual HFS QEMU on new kernel; build real-product ADT
and boot-v9 ROOT payload (NO RAMDisk/init, rd=ufsroot0 lemonufsroot=1,
ufsroot=userdata ufsrw=1 rootrw=1 sweetlog=0 etc). Validate/stage ONLY /tmp,
record exact checksums and ask concrete userdata+boot installation approval.

### Active: PHYSICAL v8 reads correct GPT; preparing real UFS root mode (2026-11-19)

Photo v8: LEMON UFS READ result=0,LUN=0,first=0x20d918,blocks=12347107,
then own PID1/still-alive. EXACT match to TWRP GPT/sysfs. XNU DMA/SCSI READ
on this phone is now proven. User returned to TWRP and clarified phone is
completely empty (no Android personal data to preserve). No userdata write yet.

Optional0015 prepares root on verified userdata, gated lemonufsroot=1.
Default/diagnostic stays read-only. Kernel permits WRITE10 + SYNCHRONIZE_CACHE
only in root mode AND after su.writable enabled with exact ufsrw=1, after disk
registration and pinned LUN0/first0x20d918/count12347107 geometry check.
Any other named partition rejected before controller use; existing writer
checks all write ranges against partition bounds. Nonlemon behavior preserved.
Actual-function ASan/UBSan tests PASS: opt-in0/2/1, all256 command opcodes and
directions in diagnostic/RO/RW modes, wrong LUN/extent, valid first/last writes,
outside/crossing/zero/oversized/overflow writes rejected without mock transport,
rootmode/ufsrw0/1/2 gating. Full CI next. Prepare actual HFS-root QEMU test
and a concrete PC rootfs installation script before asking approval to write
userdata + new boot. Do not write until that explicit confirmation.

### Latest: v8 installed and verified; next reboot/read GPT result (2026-11-19)

After reviewing prepared v8, user instructed "продолжи". Continued with v8
boot-only installation. TWRP ADB confirmed, current v7 boot/recovery/dtbo
hashes matched. Volatile /tmp image was absent; re-pushed exact local v8,
verified SHA before write. Wrote16977920 bytes ONLY boot, dd conv=fsync+sync.
Read-back prefix SHA256 matches
4cb98e0e4bf09b3034ce67119a519b39fa78fb610ab68164c2031f1d13dc0b68.
Full boot SHA256 11abe53dc2ad5a644d709777d6f40eefa43e4593c56fec288df1fcb747b4d2c1.
Recovery/dtbo unchanged; no userdata write and no original boot restore.
Next reboot/read LEMON UFS READ result/LUN/first/blocks or timeout/panic.
Expected result0,LUN0,first0x20d918,blocks12347107. No physical DMA result yet.

### Latest: v8 read-only GPT test built/checked/staged, approval pending (2026-11-19)

CI44514064375 (051b6ed) SUCCESS, including actual command guard/GPT parser
ASan/UBSan and prior diagnostic tests. Kernel artifact SHA256SUMS verified:
xnu/out-ufs-read-kernel/kernel.development.sweet SHA256
1433d24419ac89128a095e1a474224d57d653203699dff252ea6786edca61cac.
Real-shim A53 QEMU55s, physical UFS options OFF: PID1 and SIX still-alive
messages, no visible panic. Two unknown old glyphs remain; automated clean
decode criterion did not pass. /home/hadirpc/lemon-xnu-ufs-read-a53.
This does not test physical DMA; next phone run is the first such test.

shim/out/lemon-boot/boot-lemon-ufs-read-v8.img16977920 bytes, SHA256
4cb98e0e4bf09b3034ce67119a519b39fa78fb610ab68164c2031f1d13dc0b68.
Same v6/v7 ADT/loader/DTB/test init/RAM, new kernel and command line includes
lemonufsprobe=1 lemonufsread=1, still rd=md0 sweetlog=0. Validated header,
gzip Image, payload, DTB, load ranges, timer19. Staged ONLY
/tmp/boot-lemon-ufs-read-v8.img; device SHA matches.
Current TWRP boot remains v7 full6137965e...; recovery/dtbo original.
No device partition write this turn. NEXT explicit v8 boot-only approval,
verified dd/fsync/readback then reboot and photograph LEMON UFS READ line.
Success must show result=0,LUN=0,first=0x20d918,blocks=12347107 matching
TWRP GPT/sysfs. Test returns before disk registration, forbids all data-out
and non-TUR/READ10 SCSI commands. No userdata write/rootfs install yet.

### Active: physical v7 UFS ready; opt-in GPT read test prepared (2026-11-19)

Photo clearly shows CAP=0x1587031f, VER=0x300, HCE=1, HCS=0x10f,
DBR=0, RSR=1 and PID1/still-alive. CAP bit24 supports64-bit DMA;
HCS DP/UTRLRDY set, no outstanding transfer doorbell. This verifies register
handoff only; no XNU DMA/SCSI read has yet run. User returned to TWRP ("готово").

Optional0014 enables existing host takeover + TUR/READ(10) GPT lookup ONLY
when lemonufsread=1. Uses verified0x04804000 MMIO base; LUN0, known4KiB blocks.
LEMON build command guard permits ONLY TUR/READ(10) with data-in/no-data;
all data-out and other opcodes return EROFS before descriptor/MMIO access.
After reporting result/LUN/first/blocks it returns BEFORE disk registration,
writable enable, log/input/USB services. rd=md0 test init remains root.
GPT count bounds changed to division to avoid uint32 multiplication overflow.
Actual guard/parser ASan/UBSan: all256 opcodes/data-out, known partition,
missing partition, invalid extent/count, overflow count and read-error PASS.
Existing0013 diagnostic/hook test updated for read-test-off default, PASS.
Repo syntax29Python/12shell/81basepatches PASS. Next full CI, A53 QEMU default
OFF, concrete v8 phone image with explicit approval before boot-only write.
Rootfs remains PC-only; no userdata writes. Existing v7 remains installed.
CI44514064375 (051b6ed) started; ADB confirms recovery. Await full build result.

### Latest: v7 written and verified; collect physical UFS registers (2026-11-19)

Physical user report: some "framework" startup text, then repeating
SWEET init: still alive. Kernel/test userspace survived v7, but no UFS
register values transcribed yet. Do NOT infer controller readiness from this.
Hook is before rd=md0 branch in IOFindBSDRoot; inspect screen/photo first,
lines may have been overwritten by repeated init output. No new write planned.

User explicitly approved v7 boot-only write. Staged image and current v6
boot/recovery/dtbo hashes rechecked before writing. Wrote16977920 bytes ONLY
boot using dd conv=fsync + sync. Prefix SHA256 matches
829a62ad4bb6873fc1af9f4ea2ea4cdf43abee44e02099bd886b82ae4828615f.
Full boot SHA256 6137965e4b0c2df85da9143511c9a820b3791c441564904b7a139806eddce419.
Recovery/dtbo hashes unchanged. No userdata write or original boot restore.
Next reboot and read LEMON UFS CAP/VER/HCE/HCS plus DBR/RSR, or panic/last line.
Probe only reads controller registers; no DMA/SCSI/controller writes enabled.

### Latest: iOS rootfs prepared + v7 UFS register diagnostic staged (2026-11-19)

Rootfs preparation COMPLETED, not XNU-boot-tested:
/home/hadirpc/lemon-ios16-root.img, logical17179869184 bytes (16GiB), about12GiB
allocated. SHA256 c783b998c83c0a7b3d7920fd665fdd8a84fa5b20d5165c605c633c82abb3328a
(also adjacent .sha256). OS/SystemOS/AppOS streamed successfully into HFS+
using IOSROOT_GUESTFS=1; script exit0, fsck clean. Applied existing
sweet-root-tweaks.py, verified unchanged SHA256 of Apple launchd/dyld and
root ownership, SpringBoard executable exists, SetupDone/BKNoWatchdogs and
mobile501 ownership. Final read-only fsck clean; finish script exit0.
Logs /home/hadirpc/lemon-ios16-root-{build,finish}.log.
Host guestmount gives different synthetic per-path st_ino for hard links:
initial host ino equality assertion was wrong. Appliance guestfish statns
shows SAME inode318416,nlink2,size393216 for both shared-cache aliases.
Host content/nlink checks pass. No actual link repair was needed.
Ignored research/{finish_ios_root.sh,verify_prepared_root.py} reproduce finishing.

CI44510231343 (66f53f0) SUCCESS including new UFS diagnostic host test.
xnu/out-ufs-probe-kernel/kernel.development.sweet SHA256
8f5166d1ce69fb77be876bb842e1f11419c3e9238276b95bc2622604c03d209c.
Real-shim A53 QEMU55s, diagnostic OFF (physical MMIO absent on virt):
PID1 and SIX still-alive messages, no visible panic. Decoder still has2unknown
glyphs in an older line; clean-decode criterion did not pass.
Output /home/hadirpc/lemon-xnu-ufs-probe-a53. Probe opt-in/no-write path covered
by actual-function ASan/UBSan host test and CI; hardware result pending.

Prepared shim/out/lemon-boot/boot-lemon-ufs-probe-v7.img16977920 bytes SHA256
829a62ad4bb6873fc1af9f4ea2ea4cdf43abee44e02099bd886b82ae4828615f.
Same loader, DTB, v6 phone ADT and own test init; only new kernel and added
lemonufsprobe=1 command line. Validated v2/gzip/payload/DTB/ranges/timer19.
Staged ONLY /tmp/boot-lemon-ufs-probe-v7.img; device SHA matches.
Current TWRP boot remains v6 full hash0ca20d0b...; recovery/dtbo original.
NO partition writes during rootfs stage. NEXT specific v7 boot-only approval,
then verified write/reboot and collect LEMON UFS CAP/VER/HCE/HCS/DBR/RSR.
Do NOT write userdata yet: UFS driver still disabled before DMA/SCSI and
register-only diagnostic is the next physical step. Rootfs is PC-only.

### Active: downloaded iOS verified, rootfs building, UFS diagnostic prepared (2026-11-19)

User finished download and resumed. All four components SHA384 match Apple
BuildManifest 20H392/d22ap erase identity. OS=4730814044 bytes,
SystemOS=2743074816, AppOS=10485760, DeviceTree=33719. Read-only OS APFS mount
works, real arm64 launchd/dyld present. Extracted LZFSE d22ap ADT into ignored
research/ipsw-x/d22ap.adt, mkadt with real /product succeeds.
TWRP ADB confirmed. READ ONLY storage facts: Micron MT064GASAO2U21, LUN0,
4096-byte logical blocks, userdata=/dev/block/sda11. GPT header/entry CRCs
validated against local backup/lemon-ufs-gpt.bin; userdata first0x20d918,
12347107 blocks,47.10GiB; matches sysfs first17221824/size98776856 512b sectors.
UFS controller live DT base0x04804000,size0x3000. No device partition writes.

WSL lacks HFS+ and KVM. Installed libguestfs-tools, Linux6.8.0-149 image/modules
and modules-extra (about212MB downloads total, no recommended firmware).
mkiosroot.sh IOSROOT_GUESTFS=1 streams tar into appliance HFS+ instead of slow
per-file guestmount rsync; then guestmount for existing link/metadata setup.
Waits guestmount PID exit before fsck to avoid image flush races.
First slow build stopped cleanly, partial kept at
/home/hadirpc/lemon-ios16-root-initial-copy.img (~250MB allocated).
Current build /home/hadirpc/lemon-ios16-root.img16G running, log
/home/hadirpc/lemon-ios16-root-build.log; exec session55691. Must finish and
fsck, then apply sweet-root-tweaks.py before declaring ready.

Optional0013 adds lemonufsprobe=1 register-only CAP/VER/HCE/HCS/DBR/RSR
diagnostic; hook in IOFindBSDRoot works even rd=md0. Default remains off,
lemon driver still returns ENXIO before DMA/SCSI/host writes. Nonlemon unchanged.
Actual diagnostic+hook host ASan/UBSan PASS opt-in0/2/1, no register mutations,
mapping failure. Workflow applies0094 and runs test. Next CI, QEMU without
physical MMIO option, then prepare concrete v7 boot for explicit approval.
This is preparation for storage access; full iOS UI still needs storage driver.
CI44510231343 (66f53f0) now building0013 on macos-15-intel.
OS tar import completed; SystemOS import in progress, image~9.4GiB allocated.
Apparent source sizes: OS7937213671, SystemOS3359797050, AppOS7846405 bytes
(~10.53GiB before HFS allocation/metadata). No need to fill entire16GiB image.
Standalone actual Apple launchd scan: no LSE opcodes in instruction sections;
dyld scan's sole match0x66274 is SHA256 constant0x78a5636f, verified nearby K
constants. This is static inspection only, not proof of runtime compatibility.

### Latest: user-operated resumable downloader ready; NOT started (2026-11-19)

User wants to change VPN server before downloading. Added download-ios.cmd
for double-click on this Windows PC, invoking tools/download-lemon-ios.py.
Uses existing WSL source folder via UNC so complete AppOS/SystemOS/DeviceTree
and manifest are CRC-checked and skipped. Fetches only selected ZIP members
from pinned Apple CDN IPSW, not whole archive. Shows percent/MiB/s/ETA.
Compressed .zip.part cache allows resume even for ZIP_DEFLATED; final files
are extracted and CRC/size verified. Old downloader's decompressed OS .part
cannot supply compressed resume state; first OS run with new script starts
from zero, but subsequent interruptions resume. Existing .part left intact.
Offline stored/deflated half-download resume + output integrity + skip tests
passed (research/test_ios_download.py); help and UNC directory checked.
No new download started, no phone operations. User will run after VPN switch.

### Paused by explicit user STOP during iOS rootfs preparation (2026-11-19)

User requested actual iOS screen next, then explicitly STOP. Download process
and child curl terminated, verified absent. No device writes in this stage;
phone last known running successful v6 test init. Do not resume until asked.
WSL /home/hadirpc/lemon-ios16-source contains BuildManifest, components.json,
complete AppOS/SystemOS/DeviceTree with ZIP CRC checks, partial OS dmg (.part).
Ignored research/ios-firmware.json and fetch_ios_components.py hold exact Apple
CDN URL and resumable extraction. iPhone X 16.7.16/20H392 manifest verified.
apfs-fuse built at /home/hadirpc/lemon-apfs-fuse commit66b86bd525e8cb90f9012543be89b1f092b75cf3
and installed /usr/local/bin/apfs-fuse. Root-owned read-only FUSE mounts remain
at lemon-ios16-source/mount-system and mount-app (host paths only).
Installed cmake/pkg-config/libfuse-dev/libbz2-dev/libattr1-dev/hfsprogs.
Host WSL kernel lacks CONFIG_HFSPLUS_FS; mkiosroot.sh cannot mount target HFS+
as-is. guestfs alternative only simulated, NOT installed (882MB packages).
No root image created, Apple launchd/SpringBoard not yet attempted.

### Latest: PHYSICAL XNU v6 reaches test userspace and stays alive (2026-11-19)

User read on phone: "SWEET CPU: cpu=0 mpidr=0x0 came alive; SGI1 OK",
copyright lines, then repeating "SWEET init: still alive".
This is the first physical full XNU success on lemon: the bundled test init
runs beyond the former initCPU hang and repeatedly resumes after sleep.
It is our small test userspace, not an iOS UI/root filesystem. No physical
PID1 banner was transcribed, but repeating text comes from our test init.
Phone currently running v6; no TWRP return requested, no further device write.
Recovery remains preserved by pre/post-write hash checks. Keep v6 installed
per user preference. Next port milestone: assess real userspace/rootfs and
remaining unimplemented hardware drivers; do not infer those work from init.

### Previous: XNU v6 written and verified (2026-11-19)

User explicitly approved v6. Rechecked staged image and v5/current boot,
recovery/dtbo before writing. Wrote 16977920 bytes ONLY boot, dd conv=fsync
and sync. Read-back image prefix SHA256 matches exactly
7e0846f3385edc533aee0a0ed71d5ba662ba4b650c80439d961136a1e652b323.
Full boot SHA256 0ca20d0bca5a202e3a42f38e7530aa580777f8190978e71368fe4cb1acb0cd93.
Recovery/dtbo retain original hashes. No original restore per user preference.
Reboot completed; physical result recorded above.

### Previous: full XNU v6 built, QEMU PID1 verified, staged pending approval (2026-11-19)

CI44501956040 (af86cea) completed SUCCESS, including actual GIC order test.
Downloaded xnu/out-gic-fixed-kernel/kernel.development.sweet; SHA256SUMS OK.
Kernel SHA256 c3311f0e7a518928af2b24b0e0a06eab66846bf299e51de07f6c4374e735feaa.
Real-shim Cortex-A53 QEMU 55s: PID1 + two still-alive messages, SGI1 verified,
no visible panic. Decoder reports two unknown glyphs in an older overwritten
network-init line; automated clean-decode criterion did not pass. Exact PID1
and liveness messages decoded fully. Output /home/hadirpc/lemon-xnu-gic-fixed-a53.
Phone image uses same loader/known DTB, timer19 and verbose v3 command line.
shim/out/lemon-boot/boot-lemon-gic-fixed-v6.img: 16977920 bytes, SHA256
7e0846f3385edc533aee0a0ed71d5ba662ba4b650c80439d961136a1e652b323.
Verified v2 header, decompressed Image, payload identity, DTB, load ranges,
managed RAM and embedded timer19 (research/verify_v6.py, ignored).
Staged ONLY /tmp/boot-lemon-gic-fixed-v6.img; device SHA matches.
TWRP current boot remains v5 hash6bd4276e...; recovery/dtbo original hashes.
NEXT: specific approval for v6 boot-only write, then dd/fsync readback and reboot.
No automatic original restoration per user. Physical full XNU v6 untested.

### Previous: physical v5 confirms SGI1 + IRQ19; XNU order fix prepared (2026-11-19)

User-read v5: SGI CNT=1; TMR A=0x13; TMR CNT=0x13; TMR IRQ=0x13;
END EN=0x80002; D AFTER=0x12; RESULT="both IRQs delivered".
Hex 0x13 is decimal 19: 19 timer deliveries on INTID19, no IRQ27 fallback.
This confirms ordered affinity setup fixes hardware delivery; leave timer19.
User returned to TWRP. V5 left installed per preference; full boot hash
6bd4276e4bbbe62d6072f159505a6583b1f55fb0a43a984cbc4e4935a879f1fd;
recovery/dtbo still original. No restore or further device write.

Optional XNU patch 0012 initializes distributor ARE_NS before GICR configuration
on lemon only, preserving already-set ARE and disabling group forwarding during
the mode transition. Adds bounded distributor RWP waits and verifies ARE_NS.
Existing tail then enables groups after per-CPU setup. No timer, ASID, RAM or
allocator changes. Non-lemon Sweet path remains unchanged.
tools/test-lemon-xnu-gic.py compiles actual pe_init_fiq plus its helper with
mock DT/sysregs and architectural GICR RAZ/WI behavior; actual probe NS readback
bit0=0 is modeled. Reset states 0/0x10/0x12 and stuck-RWP timeout PASS.
Workflow applies patch0093 and runs this test. Next full CI and real-loader
A53 QEMU, then prepare a concrete new XNU image before another boot-write.
Run 44500809386 remained queued on macos-15 with no assigned runner/steps.
Official runner-images currently identifies macos-15 as arm64 and the standard
macos-15-intel as x64; the Intel macOS15 image still includes Xcode16.4 at the
same path. Switched ONLY runs-on to macos-15-intel to try its separate queue.
Kernel target remains ARM64/SWEET/LEMON_4K and all checks remain enabled.
Reference: https://github.com/actions/runner-images/blob/main/images/macos/macos-15-Readme.md
Intel run 44501956040 (af86cea00b3f90687f4b45bce09cc163a8ef96de)
started successfully; dependency setup and ARMv8 atomics check passed, kernel
build in progress. Superseded ARM run 44500809386 was cancelled. No device write.

### Previous: ordered GIC probe v5 installed (2026-11-19)

User specifically approved replacing boot with v5. Pre-write v4 full hash and
recovery/dtbo matched recorded values; staged image verified. Wrote 315392 bytes
ONLY boot with dd/fsync + sync; read-back prefix SHA256 exactly matches
86cdec55cadb51219b55acea4c275a73bf8dba0742bd99b728e8bc7f53333611.
Recovery/dtbo unchanged. Reboot and obtain SGI CNT, TMR A, TMR CNT, TMR IRQ,
END EN, D AFTER and RESULT (or STOP/FAULT). Leave test boot installed per user
preference. Return to TWRP with buttons after result before subsequent work.

### Latest: v4 shows no enabled IRQs; ordered GIC probe v5 prepared (2026-11-19)

Physical v4 user-read results: SGI CNT=0, TMR CNT=0, OTHER=0, RESULT="IRQ
delivery missing". D CTLR(before setup)=0; D TYPER=0x7904f4; R EN=0;
R PEND=0x08200002; R ACTIVE=0; ICC PMR=0xf0; ICC GRP1=1; TMR CTL=5.
User separately confirmed R GROUP=0, R EN=0 (not PRE EN), PRE PEND=0.
Thus SGI1 becomes pending and CNTV expires, but interrupt forwarding is not
enabled. Cause of zero enable is consistent with an actual ordering bug:
both probe v4 and XNU configure GICR before enabling GICD ARE_NS. GICR SGI/PPI
enable writes are RAZ/WI when affinity routing is off. QEMU masked this case.
Primary architecture source: Arm IHI0069C,
https://documentation-service.arm.com/static/6012f442773bb020e3de7aa5 .
Linux driver reference: android.googlesource.com/kernel/msm/+/866b728388bc6a1d774e8433482a08f11e8245d4/drivers/irqchip/irq-gic-v3.c
(gic_dist_init precedes CPU/redistributor config). No secure-world changes.

User returned to TWRP, v4 still installed by request. Current full boot hash
aef97b71958b53dace14d73b5912d8ef0c7dc64d691c10aeacc639abb2c71781;
recovery/dtbo retain original hashes. No original boot restore performed.
V5 masks distributor group enables while preserving an already-set ARE bit,
enables ARE_NS, verifies it, THEN programs GICR and enables groups. Never
transitions ARE 1->0. New post-setup CTLR/enable prints provide readback.
Phone-only second phase tests IRQ27 only when IRQ19 delivered no timer and
CNTV caused pending bit27 before the timer was disabled; ISR follows chosen ID.
Do not change XNU's timer ID based only on pending state; await physical counts.
tools/test-lemon-gic-order.py executes actual setup against architectural
ARE-off RAZ/WI semantics. Old v4 source FAILS ignored-write assertion; new
code PASSES reset states 0/0x10/0x13. A53 QEMU SGI1=1, timer27=19 PASS;
alternate candidate19->27 path: first phase=0, then timer27=19 PASS.
Phone build and Image/gzip/cpio/DTB/load-range checks PASS. Syntax: 25 Python,
12 shell, 81 base patches PASS. XNU kernel not changed yet.
shim/out/lemon-gic/boot-lemon-gic-probe-v5.img: 315392 bytes, SHA256
86cdec55cadb51219b55acea4c275a73bf8dba0742bd99b728e8bc7f53333611.
Staged ONLY /tmp/boot-lemon-gic-probe-v5.img, device hash verified.
NEXT requires approval for replacing ONLY boot with v5; no automatic restore.

### Previous: standalone GIC probe v4 installed (2026-11-19)

User specifically approved writing v4. Verified staged image and current v3
boot/recovery/dtbo hashes before write. Wrote 315392 bytes ONLY boot with
dd bs=4096 conv=fsync + sync. Read-back prefix hash matches
2a4a408911658dcf8d643f3277f543bc55a49a2122573ea99f6c6f2624c6c267.
Recovery/dtbo remain original. Boot tail still contains v3/original bytes;
header sizes select only the v4 probe. Reboot and collect SGI CNT, TMR CNT,
OTHER, RESULT plus fault/status registers if either interrupt is missing.
Per user preference leave test boot installed, no automatic original restore.
User button return to TWRP is necessary after probe halts.

### Latest: physical v3 reaches CPU0 init; GIC probe v4 prepared (2026-11-19)

User-read final lines: "cpu_start() cpu:0" and
"SWEET CPU: cpu=0 entered initCPU mpidr=0x0 EL1 IRQs=1"; unchanged after a
further 20-30s. No SGI1 OK, CPU initialized, timeout/panic or PID1 reported.
Thus the older kmem[3] line was not the full progress observable with verbose
logging. This narrows attention to CPU start / IRQ delivery; cause unproven.
User returned to TWRP. Per explicit preference v3 remains installed; no restore.
Full current boot hash cf2334b8bb20a49963c7d322037af915b4db2e9c77efe76c9d0080c4bc82708e;
recovery/dtbo remain original 1737005c... / 6fd8b752... .
Live TWRP DT confirms arm,gic-v3, GICD f200000+10000, GICR f300000+100000,
timer interrupts PPIs 1/2/3/0 and frequency 19200000. Virtual PPI3 => INTID19.

Prepared standalone shim/lemon-gic-probe.c; no XNU, storage, PSCI or extra CPUs.
Uses same Group1 NS/SRE/PMR/BPR/EOI setup as XNU, bounded GIC wake/RWP waits,
self SGI1 and 200ms periodic CNTV test. Displays pre/post pending/active/enable,
CPU interface and IRQ counters. Unexpected inherited sources are disabled in
GIC before EOI to prevent a level-triggered interrupt storm in the probe.
MMU stays off. No persistent device state or partition writes by probe code.
Separate --qemu build substitutes virt GIC bases and INTID27 only.
tools/test-lemon-gic.py executes actual vectors/ISR on Cortex-A53: SGI1=1,
timer IRQ27=19, other=0 PASS; raw Image header/size and position independence PASS.
Phone probe package Image/empty cpio/unchanged DTB/load-range checks PASS.
Repository validation: 81 base patches, 24 Python, 12 shell PASS.
shim/out/lemon-gic/boot-lemon-gic-probe-v4.img: 315392 bytes, SHA256
2a4a408911658dcf8d643f3277f543bc55a49a2122573ea99f6c6f2624c6c267.
Staged ONLY at /tmp/boot-lemon-gic-probe-v4.img; device SHA256 verified.
NEXT needs specific approval for writing this new diagnostic to ONLY boot.
Keep v3 installed until approval; do not restore original automatically.

### ACTIVE V3 TEST: v3 installed; user explicitly waived automatic boot restore (2026-11-19)

User explicitly approved writing v3 and said original boot need NOT be restored
between tests to save time. This user instruction overrides older restoration
requirements below. Keep the verified original backup; preserve recovery/dtbo,
userdata and every other partition. Future destructive writes still need the
specific authorization required by AGENTS unless already authorized in session.
Rechecked original boot/recovery/dtbo, staged v3 image and local backup hashes.
Wrote 16977920 bytes ONLY boot with dd/fsync + sync. Read-back prefix SHA256
matches 3f707deafbc2dc15f2bb4adbcfa03a00da5c2bcd17ebca147c5b8986a3816937.
Recovery/dtbo hashes unchanged. Reboot system and get last startup trace lines.
V3 remains installed after the test unless user requests restoration; returning
to TWRP with buttons is still required for USB/ADB and subsequent work.

### Latest: resumed v2 physical test completed; original boot RESTORED (2026-11-19)

User returned and explicitly resumed work; phone already in TWRP, battery 41%.
V2 was left installed during the pause. Prefix hash matches e116b925...;
full boot SHA256 6dd41d973b9aa6aabb0d84038e00a4420fc28fda494ef1dab0268b9b4ae273c0
matches an offline overlay of v2 on the verified original 128 MiB backup.
Recovery/dtbo retain original full hashes. Local original boot and v2 hashes
also reverified. Rebooted the existing v2 without rewriting it. User reports
last visible line "kmem_large_ranges[3] : 0 - 0 (0B)", unchanged after another
30 seconds. Normal console now visibly advances beyond EARLY20 into kmem;
no panic or PID1 reported. Observation is user-read text, not a saved image.
User returned with buttons to TWRP. Re-pushed verified original backup and
restored ALL 134217728 bytes of boot. Full boot hash matches f5ee6f40... and
recovery/dtbo match 1737005c... / 6fd8b752... respectively. Phone left in TWRP.
No userdata/recovery/dtbo writes. V2 is no longer installed.
Prepared v3 diagnostic using built-in startup_debug=1 and -enable_kprintf_spam
with the SAME verified d59ad404... kernel. Only the 608-byte payload command
line slot changed; kernel code, ADT, test init and loader are byte-identical to
v2. No speculative allocator changes or new kernel build needed.
Real-loader A53 QEMU 55s reaches PID1 with THREE alive messages; no visible
panic. Decoder reports 2 unknown glyphs in older log text. A separate read-only
hardware breakpoint at kmem_range_init captures actual verbose startup trace
and KMEM phase/function-pointer lines. Native outputs in WSL:
/home/hadirpc/lemon-startup-trace-a53/ and lemon-startup-trace-markers/.
Image shim/out/lemon-boot/boot-lemon-startup-trace-v3.img: 16977920 bytes,
SHA256 3f707deafbc2dc15f2bb4adbcfa03a00da5c2bcd17ebca147c5b8986a3816937.
Unpacked v3 kernel/DTB exactly match v2; payload differs ONLY in command line;
boot load addresses/sizes unchanged and non-overlapping. Staged ONLY at
/tmp/boot-lemon-startup-trace-v3.img in TWRP; device image SHA256 verified.
NEXT requires specific approval for another temporary write ONLY boot, then
screen capture, user button return to TWRP and full original boot restoration.
Current original boot is restored; do not repeat a new write without approval.

### Previous interrupted v2 physical test (2026-11-08; restored 2026-11-19)

User approved v2 temporary boot replacement and restoration. Pre-write live
boot/recovery/dtbo hashes and local full 134217728-byte boot backup match known
good copies. Wrote 16977920 bytes of console v2 to boot using TWRP dd/fsync.
Read-back prefix SHA256 e116b925c381895868bb901ee5862ae1bb8aa52cb886a72ab47db0c05a40d950
matches image. Recovery/dtbo unchanged. Reboot system next, record screen,
then user returns to TWRP with buttons. Push backup/boot-current.img anew,
verify and restore ALL 134217728 bytes ONLY boot; verify full boot/recovery/dtbo
hashes. No userdata/recovery/dtbo writes. Do not leave v2 installed after test.

### Latest: console v2 built, QEMU verified, physical approval pending (2026-11-08)

CI 42452145524 SUCCESS on 3b0a203, job 128643452833, 8m33s.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/42452145524
Build, RPC, ADT and actual framebuffer-console sanitizer checks passed.
Kernel xnu/out-console-kernel/kernel.development.sweet SHA256 matches artifact:
d59ad404d7760078ed7d5caf8f9d9c89f3bdbd6e9d4ca5ae59ee14edfcfb59ed.
Real-loader A53 QEMU 55s run reaches our PID1 and FOUR alive lines, no visible
panic; decoder has 4 unknown glyphs in older overwritten log rows.
Time-based early capture missed markers (already overwritten); the wrapper's
marker assertion failed, although its PID1 checks passed. A separate read-only
GDB hardware breakpoint at machine_startup captures all FOUR exact console
markers, without changing code/registers/mappings. Both checks now evidenced.
WSL outputs /home/hadirpc/lemon-console-a53/ and lemon-console-markers/.
Local copies research/console-v2/{final.txt,markers.txt,fb.png,regs.txt}.

Packaged image shim/out/lemon-boot/boot-lemon-console-v2.img, 16977920 bytes,
SHA256 e116b925c381895868bb901ee5862ae1bb8aa52cb886a72ab47db0c05a40d950.
Image decompression, exact payload/DTB and nonoverlapping load ranges PASS.
Old b3e70be6 image retained as boot-lemon-xnu-test-v1.img in the same directory.
Phone checked in TWRP: full boot/recovery/dtbo hashes match known good backups.
V2 pushed ONLY to /tmp/boot-lemon-console-v2.img and exact SHA256 verified.
No physical writes or reboot during this phase. Next requires new specific
approval for temporary boot replacement, followed by full original boot restore.
Actual physical effect on the EARLY20 stall is still unverified.

### Previous: console handoff diagnostic prepared (2026-11-08)

Patch 0011 gives fbcon the existing sweet_early_framebuffer() permanent Normal-NC
alias instead of creating a second ml_io_map_wcomb alias. The physical stall's
cause is still unproven; this removes an unnecessary mapping/attribute change.
It validates the lemon FB base/dimensions before reusing that alias and drains
framebuffer stores on newline. arm_init emits direct PE_kputc markers after
handoff, PE_create_console, platform init and CPU PIO mapping, independent of
DEVELOPMENT kprintf spam settings. Original Sweet path remains unchanged.
tools/test-lemon-console.py compiles actual getter/probe/render functions with
mock DT and guarded framebuffer under ASan/UBSan: alias/no extra map, glyph,
newline/wrap, buffer guards and invalid-display rejection PASS on Linux.
Workflow applies 0011 and runs this check. Next full CI and real-loader A53
QEMU, then package a concrete new image before asking for another physical
boot-write approval. Phone remains in TWRP with original boot restored.
CI 42451650642 failed: pexpert/arm/pe_serial.c cannot find arm64/lemon_fb_map.h.
The new cross-component include needs EXPORT_MD_LIST in osfmk/arm64/Makefile;
0011 now exports it alongside sweet_early.h. No device commands this phase.

### Latest: physical XNU reaches EARLY 20; original boot RESTORED (2026-11-08)

User explicitly approved temporary write ONLY boot and restoration after test.
Pre-write live boot/recovery/dtbo and local 134217728-byte boot backup hashes
matched known good copies. Wrote 16977920 bytes of b3e70be6... image to boot
using TWRP dd bs=4096 conv=fsync, then sync. Read-back image-prefix SHA256
exactly matches b3e70be6ecabab6cd48be7aed8ce274483df096efcc9e83c1b5796a3be74998d.
Recovery/dtbo full hashes remained unchanged before reboot. Rebooted system.
User reports "SWEET EARLY 20: kprintf startup complete", unchanged after a
further 20-30 seconds. This is a physical XNU entry/MMU/arm_vm_init/serial-init
milestone. NO physical PID1 or complete kernel boot claimed. No USB/ADB from
test, as expected. Observation is user-read text, not a saved screenshot.
Source places stage20 just before sweet_early_disable and normal serial
console setup. A console handoff/visibility issue is plausible, not confirmed;
absence of further visible text does not prove a CPU hang.
User returned to TWRP with buttons. Re-pushed and verified boot-current.img,
then restored ALL 134217728 bytes to boot using dd bs=4096 conv=fsync + sync.
Full post-restore hashes match known good backups:
boot f5ee6f406dc2a923dae167b9d45287daa0cba3c051484ce6e03536894b6c868f
recovery 1737005c5d9452d3238fcd0a2430956e7232937b35e9df427edc114f0dacd2eb
dtbo 6fd8b752c9a64bc77ccb43a43834b38a2a61e0499c44de01c6d1a349d73ce9a6
Phone left in TWRP. Temporary test boot is no longer installed. No userdata
or other partition writes. Next investigate logging handoff after EARLY20,
preserve early diagnostic output and test changes in QEMU before proposing
another separately approved physical boot replacement.

### Previous: physical test image prepared; boot-write approval pending (2026-11-08)

User asked to prepare the physical test. New lemon-boot.c only runs loader_boot
then halts; it links no UFS, old 16K MMU probes, PSCI/reset or SMP test code.
Loader validates source/destination/segment bounds and requires lemon RAM
0x100000000 + 0x1fe00000, with no loader/initrd overlap. Existing 16K boot_args
alignment is also valid for 4K and stays inside the reserved topOfKernelData.
build/package-lemon-boot.sh produce an experimental Android boot v2 image:
shim/out/lemon-boot/boot-lemon-xnu-test.img, 16977920 bytes, SHA256
b3e70be6ecabab6cd48be7aed8ce274483df096efcc9e83c1b5796a3be74998d.
Kernel is the verified 077246e3... combined kernel; phone ADT is --lemon
without --qemu, one CPU, test init on RAMDisk. Original previously booted DTB
is byte-identical. DTB load address moved from 31 to 48 MiB to avoid overlap
with the 16 MiB-offset payload. Image decompression/header/load-range checks PASS.
QEMU --shim now tests real start.S, FDT/initrd parsing and segment copies,
not just the direct payload entry. A53 55s run prints PID1 and four alive lines.
Evidence: /home/hadirpc/lemon-real-loader-a53/. Decoder has 4 unrelated old
unknown glyphs; exact PID1/alive lines decode completely.
Repository syntax: 81 base patches, 22 Python, 11 shell PASS.

Phone was in TWRP, 31% Charging. All three partition hashes matched backups.
adb reboot bootloader exposed missing Windows driver (PnP code 28). User
manually selected existing signed Google Android Bootloader Interface.
Fastboot reports unlocked=yes. fastboot boot sent the image successfully but
Booting FAILED (remote: 'unknown command'). No partition was written.
fastboot reboot recovery succeeded; ADB recovery is available again.
After return, full boot/recovery/dtbo hashes still match the recorded backups.
Local backup copies' full hashes also match. Image pushed to
/tmp/boot-lemon-xnu-test.img in TWRP and SHA256 verified. Boot size 134217728.
NEXT REQUIRES explicit approval for temporary write ONLY boot, as repo AGENTS
requires confirmation of each destructive step. Then verify image prefix and
unchanged recovery/dtbo before reboot. Test has no USB/ADB; user must return to
TWRP with buttons; restore ALL boot bytes from backup/boot-current.img and
verify full hash f5ee6f406dc2a923dae167b9d45287daa0cba3c051484ce6e03536894b6c868f.
Do not write recovery, dtbo, userdata or other partitions. Current state TWRP.

### Latest: full 4K XNU boots our PID1 on QEMU Cortex-A53 (2026-11-08)

CI 42449737397 SUCCESS, job 128636447719, 7m57s, source commit 280dd5e.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/42449737397
Build, baseline atomic assembly, RPC and ADT checks passed. Kernel in ignored
xnu/out-lemon-combined/kernel.development.sweet; SHA256 matches SHA256SUMS:
077246e379fa23634291be97f699b4f77ccf1c39e9faabf22eac7159298faaa9.
Full QEMU A53 boot, 55 seconds, unmodified combined kernel and normal lemon
QEMU ADT (kryo260, no diagnostic compatibility fallback or GDB overrides):
BSD root md0 -> /sbin/launchd -> our static sweet-init.S prints
"*** SWEET userspace: init running as PID 1 ***" and FOUR "still alive" lines.
This demonstrates 4K VM, CPU0/SGI/timer/scheduler, RAMDisk/mockfs, exec,
user/kernel transitions and console syscalls in QEMU; it is not iOS userland
or proof of operation on physical Redmi 9T. Hardware remains untouched.
Final whole-section disassembly has one apparent LSE opcode at 7b2c3b4,
inside SHA-256 K256 constants (symbol starts 7b2c2d0), not executable code.
The 12 real dependency LSE instructions are gone after Firehose A53 flags.
Framebuffer decoder reports 5 unknown glyphs in older overwritten lines and
returns incomplete_decode; the complete PID1 marker and all four alive lines
decode exactly. Do not describe decoder exit status as a clean automated pass.
WSL evidence: /home/hadirpc/lemon-qemu-combined-a53/{fb.txt,fb.png,regs.txt,
qemu.log,result.json}; copied to ignored research/qemu-combined-a53/.
Local PFZ, actual pmap reservation, 4K/16K constants, ADT/FDT and bootstrap
MMU tests passed. Changes committed/pushed on lemon-bringup without force.
Current milestone complete. Next is physical lemon loader/boot-image review
and hardware-specific bring-up; no phone write/reboot is authorized by this
QEMU milestone. Preserve TWRP, Android and all backups.

### Latest: minimal lemon board preparation (2026-11-08)

CI 42446940840 succeeded (job 128627753961, 8m16s), including RPC/ADT checks.
Kernel SHA256 eb0b9431afcbca75188c3d51ffede625e3fa42ac237dace7dc0651a8cb600f1d,
stored in ignored xnu/out-minimal-kernel/. Link VA now fffffff007004000.
Full-kernel QEMU A53 reaches arm_init, PE_init_platform, CPU bootstrap then
panics on LSE ldadd in lck_grp_reference. Explicit cortex-a53 compiler target
and an assembly check are added; -march alone did not exclude LSE in this build.
A76 diagnostic run passes that point and reaches VM bootstrap (123304 pages),
then kmem_range_init fails to place kmem_ptr_range. Patch 0006 logs claim sizes
and addresses to diagnose this next; it does not bypass the allocator.
Test PID1 is our own tools/sweet-init.S, packaged as a signed static Mach-O
using mkinit.build_code after GNU cross-linking, entirely in the RAM disk.
QEMU output uses /home/hadirpc/lemon-qemu-minimal-{a53,a76} in WSL because
QMP sockets cannot live on /mnt/c. No device commands or writes.
QEMU HMP inspection confirms the zones claim is 0x2000000000 (128 GiB) and
ptr_range_size has wrapped to 0x7ff4604e0000. zalloc.c uses the macOS 128 GiB
zone VA reservation even though lemon now uses the mobile 48 GiB heap window.
Patch 0007 selects the existing mobile 24 GiB zone VA / 8 GiB physical cap.
The physical cap remains further constrained to half sane_size by XNU.
Run 42447975067 passed the ARMv8 baseline atomic assembly check; next push
includes the concrete zone fix and supersedes its diagnostic-only build.
Run 42448044675 failed at two explicit CASA instructions in commpage_asm.s
(lines 276/326). Patch 0008 substitutes a bounded LDAXR/STXR trylock for
lemon; a lost exclusive reservation reports contention, as allowed by these
trylock helper contracts. No loop or general CAS emulation is introduced.
tools/test-lemon-pfz.py executes the actual helper bodies on QEMU Cortex-A53;
empty/two-element FIFO, both held-lock failures and release checks PASS.
Only function prologue/epilogue macros are replaced in this freestanding test.
Run 42448627969 (7daa382, job 128632844836) SUCCESS. Kernel SHA256
6d83ea7904c13bf0222332644c6e9cfb8f7d49c22f6c74dcc2529c83c06fb8d9,
stored in xnu/out-a53-kernel/. QEMU A53 now completes kmem/zone/VM bootstrap,
then panics on CAS in __firehose_buffer_tracepoint_reserve, PC fffffff007a687fc.
LSE scan finds 13 remaining instructions (previous kernel: 873), all still
requiring audit. Firehose is NOT a closed KDK binary: darwin-xnu-build builds
libdispatch/libfirehose_kernel separately with xcodebuild, without XNU CFLAGS.
Workflow now passes an arch=arm64 xcconfig to build that dependency for A53.
QEMU output: /home/hadirpc/lemon-qemu-a53-fixed/. No hardware activity.
A76 run bypassing LSE reveals a separate IOCPU match issue: ADT has kryo260,
but KernelConfigTables matches only kryo470. A temporary diagnostic ADT fallback
to kryo470 unblocks CPU0 processor_start, SGI1 verification and BSD initialization.
Patch 0009 fixes the personality conditionally for lemon, preserving the real
kryo260 ADT identity. Diagnostic fallback ADT stays ignored and is not a release
profile. Output /home/hadirpc/lemon-qemu-cpu-match-test/.
Longer matching-CPU A76 run reaches BSD, then pmap_ttne panics on attempted L2
demotion at fffffff00087e000 (FB PA block 5c600000). The alias spans lowglobals
+2 MiB through +12 MiB, but pmap_virtual_region reserves only the first 8 MiB.
Patch 0010 reserves MAX(existing, ARM_TT_L2_SIZE + LEMON_FB_MAP_BYTES).
Regression executes actual pmap_virtual_region body and checks whole alias
coverage. This is a real permanent VA reservation fix, not a pmap panic bypass.
Run 42449287530 was superseded/cancelled by combined fixes; current build
42449737397 targets commit 280dd5e. A temporary GDB diagnostic on the older
A76 binary returns the corrected 12 MiB region for pmap_virtual_region(2),
with the temporary CPU matching ADT, and reaches BSD root md0 and exec launchd.
This is diagnostic evidence only, not a boot of the final patched kernel.
It then repeatedly faults in copyin at user VA 0x1000004c0; A76 PSTATE has PAN
set while lemon is compiled without PAN support. This may be an A76-only test
artifact; verify on A53 before changing code. Output in WSL
/home/hadirpc/lemon-qemu-reservation-diagnostic/. No PID1 success claimed.
Bootstrap host test now uses the actual mobile final-map VA/root slot (448).

Found macOS CFLAGS still force ARM_LARGE_MEMORY and link at -2 TiB, outside
4K/39-bit bootstrap TTBR1. Optional patch 0005 selects the existing mobile
link addresses and -UARM_LARGE_MEMORY, moves final FB alias relative to
LOW_GLOBAL_BASE_ADDRESS, and blocks unported Sweet UFS/keys/touch/USB/SPMI/RPMh
entry points before MMIO. This is required before a full-kernel QEMU boot.
mkadt --lemon emits one CPU, no UFS, 510 MiB managed RAM + 2 MiB panic region
at 0x100000000..0x120000000, display 0x5c000000/1080x2340, lemon GIC or QEMU GIC.
Saved live FDT confirms this range is RAM and avoids fixed reservations and
all dynamically allocated pools (whose alloc-ranges are below 4 GiB).
QEMU tool --lemon uses matching framebuffer and reads Mach-O symbols directly,
so llvm-nm is no longer required. No native boot image or phone command here.
Next: complete CI, inspect linked VA, then minimal full-kernel QEMU on A53.

### Latest: RPC compatibility fix and full CI verified (2026-11-08)

Pushed commit `b515ae75dfa248dc6c08ee7761fcc8c760b15d6e` without force.
New run `42445948818`:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/42445948818
Run completed SUCCESS, job `128624793329`, in 6m37s. Build and the new
Verify RPC runtime compatibility step both succeeded. Log confirms all
lemon patches 0082-0085 applied and 1109 lines contain -DLEMON_4K.
Kernel downloaded to ignored `xnu/out-rpc-fixed/kernel.development.sweet`:
16278960 bytes, SHA256
`503bf1c2112e63b1b348ba7eddb45fb9745557493499e0e8b353846c37a72a44`.
Hash matches the artifact SHA256SUMS. Full log in ignored research/ci-rpc-fixed/run.log.

Continued Claude's work. Prior successful build confirmed remotely; no local
changes were discarded. Optional patch 0004 sets kernelContent in both manually
constructed RPC paths (incoming IPC and trap), and normalizes it from the
validated Mach payload in OSMetaClassBase::Invoke and IOUserServer::kernelDispatch.
The generated modern iig dispatcher otherwise dereferences null/stale content.
Regression test uses actual entry function bodies and actual OSObject.iig.cpp
from CI 42411427607, with mocked IOKit/Mach parser/TLS and ASan+UBSan.
Unpatched CI source fails with null-member access; patched source passes local,
remote, IPC, trap, instantiate, stale content, and invalid-parser-result cases.
This does not exercise the real kernel Mach parser or prove an iOS boot.
Workflow applies patch 0085 and runs the test after a successful kernel build.
Repository syntax validation passed (81 base patches, 20 Python, 9 shell).
RPC regression milestone complete. Next: adapt lemon RAM/ADT/GIC and isolate
unported Sweet storage/USB/touch drivers before a minimal full-kernel QEMU boot.
Current binary is not a validated Redmi 9T boot image; no phone test proposed.
No device commands, writes or reboot in this work.

### Previous: kernel builds; generated RPC has an unresolved runtime defect

CI run `42411427607` succeeded on commit `6db1c4214c977b99515e20359c540c3f645d676b`.
Job `128520207843` applied lemon patches 0082-0084, compiler commands included
`-DLEMON_4K -march=armv8-a+crypto`, and installed arm64
`kernel.development.sweet` (16,278,960 bytes). GitHub artifacts `xnu-kernel`
and `xnu-buildtree` were uploaded; buildtree downloaded locally under ignored
`research/ci-42411427607/`. This is a compile/link result, not a boot test.
Generated `OSObject.iig.cpp` reads `rpc.kernelContent`, while the old
`iokit/Kernel/IOUserServer.cpp:3212` initializer omits it before dispatching;
thus this path passes a null pointer to generated code, a runtime incompatibility
requiring analysis and fix. No device boot/flash. Sweet board drivers and other
hardware assumptions are also not yet validated for lemon. Next fix/audit the
RPC compatibility and remaining board-specific assumptions before any phone test.

### Previous: IOKit generator compatibility patch prepared

GitHub CLI authenticated as the fork owner. Merged the divergent histories
without force-pushing in `6db1c4214c977b99515e20359c540c3f645d676b`, then
pushed `lemon-bringup`. Push started XNU run `42411427607`:
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/42411427607
It was in progress at handoff; inspect result and generated iig sources. Full
previous job log was accessible: apart from kernelContent failures, observed
matches were skipped optional patches and source lines containing error text;
interleaving can hide individual errors. No phone commands or writes.

User supplied diagnosis from `42407989137`: Xcode 16.4 iig-generated sources
fail because XNU 8796's `IORPC` lacks `kernelContent`. Added optional lemon
patch 0003, mirroring the `#if KERNEL` trailing `IORPCMessage *kernelContent`
field in Apple's current IORPC header; workflow copies it as patch 0084. This
is a compile-compatibility attempt, NOT proof that modern generated RPC code
works correctly at runtime: kernelContent initialization and semantics must
be examined with generated sources before any hardware test. Diagnosis listed
166 distinct matches, including interleaved lines and skipped optional patches;
other compiler errors may remain. Patch `git apply --check` passed against the
local XNU source and repository validation passed (81 base patches, 19 Python,
9 shell). 4K payload test passed but its header-preprocessing portion could not
run: clang is unavailable in this Windows environment. No full XNU build or
new CI run, no device commands. Local/remote histories differ but their trees
matched apart from handoff notes before this change; do not force-push.
Next: authenticate GitHub CLI, safely integrate remote branch, run CI, inspect
remaining errors and generated iig source. No phone or partition changes.

### Previous: diagnosis succeeded; authenticated logs required

First XNU build run `42407194318` failed. Diagnostic run `42407989137`,
job `128509745819`, succeeded and produced artifact `ci-diagnosis` (ID
`13588805052`), but its output and artifact require GitHub authentication.
GitHub CLI is not installed or not on PATH in this environment, and Git
Credential Manager has no available noninteractive GitHub credentials. The
actual compiler error remains unknown; do not guess at a fix or claim a build.
The remote `fork/lemon-bringup` is at `be6156da0db37742da2c4274bde9adcf8653b221`
and has a different history from local `lemon-bringup` (last pre-handoff local
commit `5369aa61cb1a3a667a1a18f5b503112c22f01a34`); preserve both histories,
never force-push. Next: obtain authenticated diagnosis output, investigate the
first concrete compiler error, then reconcile the branches safely before CI.
No device command, flash or reboot performed in this milestone.

### Latest: early 4K framebuffer verified, fork CI setup in progress

Fork access granted by user. Remote branch lemon-bringup created at
`cb3ecc4e959f7c4203f288d11c8052d1ca3edbde` (same tree as local 6b91a59).
First Actions run `42407194318`, build job `128507328097`, in progress.
https://github.com/elakpedro-cyber/ios-sweet/actions/runs/42407194318
Checkout, build-script fetch and dependencies passed. Await actual Build result;
then inspect logs and fix compile failures. No phone changes.

User provided fork https://github.com/elakpedro-cyber/ios-sweet and authorized
GitHub Actions setup. Fork HEAD matches upstream 45263bee51df4a0f55cdf9c649af886399488ddb.
New optional patch 0002-early-framebuffer covers all five 2 MiB FB blocks,
allocates missing L2 tables without replacing RAM mappings, checks pool/collisions,
uses lemon geometry in stage0/early console and final kernel alias.
Increased bootstrap pool to 34 pages for this config only.
QEMU A53/A76 ran the actual mapping macro with MMU enabled, switched code to
high KVA, disabled TTBR0, accessed first/last FB pixels successfully.
Tests also verify collision/capacity rejection, repeated map reuse, all block
descriptors and preserved executable RAM. Extracted actual final-map C logic
passed host checks (types mocked, memory barrier omitted; not full XNU compile).
Next CI: macos-15 / Xcode 16.4, because macos-14 retired on 2026-11-02.
Modern iig compatibility may need a follow-up fix; do not claim kernel built.
No device commands, writes or reboot in this milestone; original boot/TWRP preserved.

### Previous: offline 4K feasibility and first configuration completed

Read `docs/LEMON_4K.md`. Native 4K pmap and PAGE_RATIO=4 already exist in
Apple XNU; 16K logical pages do not require 16K hardware granules.
Prepared OPTIONAL `xnu/ports/lemon/0001-4k-config.patch` after the 81 Sweet
patches. Enables 4K/ARMv8-A/no assumed PAN and mobile user VA limit when
LEMON_4K=1, MACHINE_CONFIG=SWEET. Not wired into workflow; not a full board port.
Added mkpayload --page-size 4096 (2 MiB L2); default Sweet behavior preserved.
Tests passed: synthetic payload + ramdisk + default compatibility and real
XNU header preprocessing for 4K/16K geometry, TCR and user VA ranges.
All 81 upstream patches plus optional config applied in ignored research tree.
Repository validation passed (81 patches, 17 Python, 9 shell), diff check passed.
NO full XNU compilation/link/boot: no macOS SDK/buildtree on this host.
Next: replace Sweet-specific early framebuffer table assumptions with correct
4K L1/L2 allocation, then lemon RAM/ADT/GIC and minimal QEMU kernel build.
Existing Sweet drivers and early physical addresses are NOT safe for lemon.
No device command, flash, or reboot performed in this offline milestone.

### Previous: real CPU test completed; original boot RESTORED

User explicitly approved starting now while charging from PC, in response to
the concrete request for temporary boot-only write, test, and restoration.
Preflight: lemon in TWRP/root; boot=/dev/block/sde49,
recovery=/dev/block/sda9. All three partition hashes still match backups.
Battery 11%; user instructed proceeding now. Recovery must stay untouched.
Test and full original boot staged in recovery /tmp and hashes checked.
Probe written to boot: dd 315392 bytes succeeded, prefix SHA256 matched.
Recovery and dtbo full hashes unchanged. Executed adb reboot; after 8 seconds
neither ADB nor fastboot enumerated, as expected for this halted probe.
User observed blue CPU-test screen: MMFR0 ends in 1122 (leading zeroes),
TGran16 all zeroes. Real EL1 readout therefore indicates no 16K granule on
the boot CPU. User returned to TWRP with hardware keys; ADB confirmed recovery.
Restored the complete 134217728-byte boot-current.img using dd + sync.
Post-restore full SHA256: boot=f5ee6f406dc2a923dae167b9d45287daa0cba3c051484ce6e03536894b6c868f,
recovery=1737005c5d9452d3238fcd0a2430956e7232937b35e9df427edc114f0dacd2eb,
dtbo=6fd8b752c9a64bc77ccb43a43834b38a2a61e0499c44de01c6d1a349d73ce9a6.
All match pre-test backups. Device left in TWRP; no probe remains in boot.
Current Sweet kernel cannot run unchanged on the tested CPU (requires 16K).
Next software task: audit feasibility of a 4K XNU configuration and iOS userland
compatibility. Do not blindly replace __ARM_16K_PG__: loader, early mappings
and pmap must agree. No further hardware test is needed for this milestone.

### Previous update: packaged probe

Boot image `shim/out/lemon-probe/boot-lemon-cpu-probe.img` is now prepared:
315392 bytes, SHA256 `3e3b20d8fcaae8ce542c9f5eba2683231215eba34a9d85e4e66ca0d5c8d25f73`.
Raw Image now SHA256 `350667d2c65e2c3b7f99c6060b59aeff94286aad6833e0162e4b2849b1f3e917`.
QEMU CPU probe tests passed for A53 (TGran16=0) and A76 (TGran16=1);
these are emulator results, NOT phone results. Header/kernel/DTB checks passed.
Repository validation passed: 81 patches, 16 Python, 9 shell scripts.
Current boot/recovery/dtbo backups are complete and hashes match device reads.
Recovery kernel has no kexec/kcore/devmem/kallsyms; modules require signatures.
Device still in TWRP, charging at 11%; no reboot or partition write performed.
Prepared exact test/rollback sequence is in docs/LEMON_BRINGUP.md.
Next: obtain explicit approval for temporary boot-only write and restoration,
let phone charge, then test. User must physically return the halted probe to
TWRP with hardware keys. Never flash recovery. No test result from real hardware yet.

### Previous milestone

This checkout now starts a separate **lemon** port. Current local work takes
precedence over the historical Sweet handoff below. Read
`docs/LEMON_BRINGUP.md` for observed hardware, build command and next steps.
User explicitly requires keeping the installed TWRP: do not replace or flash recovery.
Base upstream: `45263bee51df4a0f55cdf9c649af886399488ddb`.
Live recovery FDT and current boot were pulled into gitignored `dtb/`, `backup/`.
EL0 CPU check ran successfully, but Linux hides the MMFR0 granule fields;
16K support remains UNKNOWN. Do not treat `0xff000000` as raw hardware data.
Bare-metal EL1 CPU probe uses upstream entry/console, lemon splash address
and dimensions, and has no storage driver. Offline ARM64 build passed;
no CI run and no device boot of this probe. Raw Image is not a boot.img.
Final raw Image: 77824 bytes, SHA256
`102c35dbf0628383bf364f93c0444716031ceab434e0582d3df22e9c3ee996a3`.
Repository validation passed (81 patches, 15 Python, 8 shell scripts) after
local LF normalization; probe compiles with -Werror and no undefined symbols.
Temporary EL0 checker was removed from recovery /tmp after the readout.
Next: establish a recoverable boot route, then read hardware MMFR0 before
porting XNU memory mappings. Existing ABL research suggests no fastboot boot.
No flashing, reboot, userdata changes or Apple downloads in this session.
Historical upstream approvals and host paths below DO NOT apply to this user.

## Historical Sweet notes

The original board-specific handoff remains in the upstream repository:
https://github.com/dipa-studio/ios-sweet/blob/45263bee51df4a0f55cdf9c649af886399488ddb/NOTES.md

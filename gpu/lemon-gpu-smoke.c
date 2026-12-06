/* Real userspace IOConnect/map/copyin/IB/fence smoke test. */
#include <IOKit/IOKitLib.h>
#include <IOSurface/IOSurfaceRef.h>
#include <CoreFoundation/CoreFoundation.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include "pixel3/mesa-ios/blue_gpu_uapi.h"
static io_connect_t connection;
static int call(unsigned selector,void *data,size_t size)
{
    size_t returned=size;
    kern_return_t rc=IOConnectCallStructMethod(connection,selector,data,size,data,&returned);
    if(rc || returned!=size) { printf("LEMON GPU SMOKE: selector=%#x rc=%#x bytes=%zu\n",selector,(unsigned)rc,returned);return 1; }
    return 0;
}
static int allocation_lifetime_test(void)
{
    uint32_t live[512];
    for(unsigned i=0;i<512;i++) {
        struct blue_gpu_gem_new bo={4096,BLUE_GPU_BO_WC,0};
        if(call(BLUE_GPU_SEL_GEM_NEW,&bo,sizeof(bo)))return 1;
        live[i]=bo.handle;
    }
    for(unsigned i=0;i<512;i++) {
        struct blue_gpu_gem_close close={live[i],0};
        if(call(BLUE_GPU_SEL_GEM_CLOSE,&close,sizeof(close)))return 1;
    }
    puts("LEMON GPU SMOKE: PASS512 simultaneously live BOs, all closed");
    /* More than the old global256 slots and128MiB, across four connections. */
    for(unsigned round=0;round<4;round++) {
        for(unsigned i=0;i<138;i++) {
            struct blue_gpu_gem_new bo={i<128?4096u:4u*1024*1024,BLUE_GPU_BO_WC,0};
            if(call(BLUE_GPU_SEL_GEM_NEW,&bo,sizeof(bo)))return 1;
            struct blue_gpu_gem_close close={bo.handle,0};
            if(call(BLUE_GPU_SEL_GEM_CLOSE,&close,sizeof(close)))return 1;
        }
        /* Leave a BO open: client close must reclaim it too. */
        struct blue_gpu_gem_new pending={4096,BLUE_GPU_BO_WC,0};
        if(call(BLUE_GPU_SEL_GEM_NEW,&pending,sizeof(pending)))return 1;
        if(IOServiceClose(connection))return 1;
        io_service_t service=IOServiceGetMatchingService(kIOMainPortDefault,IOServiceMatching(BLUE_GPU_SERVICE));
        if(!service)return 1;
        kern_return_t rc=IOServiceOpen(service,mach_task_self(),0,&connection);
        IOObjectRelease(service);if(rc)return 1;
    }
    puts("LEMON GPU SMOKE: PASS552 BO lifetimes, >160MiB cumulatively and four client closes/reopens");
    return 0;
}
int main(void)
{
    setvbuf(stdout,NULL,_IOLBF,0);
    puts("LEMON GPU SMOKE: begin");
    io_service_t service=IOServiceGetMatchingService(kIOMainPortDefault,IOServiceMatching(BLUE_GPU_SERVICE));
    if(!service) return 1;
    kern_return_t rc=IOServiceOpen(service,mach_task_self(),0,&connection);
    IOObjectRelease(service);if(rc) return 1;
    struct blue_gpu_gem_new ib={4096,BLUE_GPU_BO_WC,0},data={4096,BLUE_GPU_BO_WC,0};
    if(call(0x42,&ib,sizeof(ib)) || call(0x42,&data,sizeof(data))) return 1;
    struct blue_gpu_gem_info a={ib.handle,BLUE_GPU_INFO_GET_IOVA,0,0,0},b={data.handle,BLUE_GPU_INFO_GET_IOVA,0,0,0};
    if(call(0x43,&a,sizeof(a)) || call(0x43,&b,sizeof(b))) return 1;
    mach_vm_address_t va=0,vb=0;mach_vm_size_t sa=0,sb=0;
    if(IOConnectMapMemory64(connection,ib.handle,mach_task_self(),&va,&sa,kIOMapAnywhere) ||
       IOConnectMapMemory64(connection,data.handle,mach_task_self(),&vb,&sb,kIOMapAnywhere) || sa<4096 || sb<4096) return 1;
    volatile uint32_t *words=(volatile uint32_t *)(uintptr_t)va,*output=(volatile uint32_t *)(uintptr_t)vb;
    words[0]=0x703d8003;words[1]=(uint32_t)b.value;words[2]=(uint32_t)(b.value>>32);
    struct blue_gpu_submit_bo buffers[2]={{1,ib.handle,0},{2,data.handle,0}};
    struct blue_gpu_submit_cmd command={1,0,0,16,0,0,0};
    struct blue_gpu_submit submit={0};submit.flags=0x10;submit.nr_bos=2;submit.nr_cmds=1;
    submit.bos=(uintptr_t)buffers;submit.cmds=(uintptr_t)&command;
    for(unsigned i=1;i<=80;i++) {
        words[3]=0x61010000+i;
        if(call(0x46,&submit,sizeof(submit)) || output[0]!=words[3] || submit.fence!=i) {
            printf("LEMON GPU SMOKE: fail iteration=%u observed=%#x expected=%#x fence=%u\n",i,output[0],words[3],submit.fence);
            return 1;
        }
    }
    struct blue_gpu_wait_fence wait={0};wait.fence=80;
    if(call(0x47,&wait,sizeof(wait))) return 1;
    CFMutableDictionaryRef properties=CFDictionaryCreateMutable(NULL,0,&kCFTypeDictionaryKeyCallBacks,&kCFTypeDictionaryValueCallBacks);
    const CFStringRef keys[]={kIOSurfaceWidth,kIOSurfaceHeight,kIOSurfaceBytesPerElement,kIOSurfaceBytesPerRow,kIOSurfaceAllocSize,kIOSurfacePixelFormat};
    int32_t values[]={16,16,4,64,4096,0x42475241};
    for(unsigned i=0;i<6;i++) {
        CFNumberRef number=CFNumberCreate(NULL,kCFNumberSInt32Type,&values[i]);
        CFDictionarySetValue(properties,keys[i],number);CFRelease(number);
    }
    IOSurfaceRef surface=IOSurfaceCreate(properties);CFRelease(properties);if(!surface)return 1;
    struct blue_gpu_iosurface shared={0};shared.surface=IOSurfaceGetID(surface);
    if(call(BLUE_GPU_SEL_IOSURFACE,&shared,sizeof(shared)))return 1;
    struct blue_gpu_gem_info sharedVA={shared.handle,BLUE_GPU_INFO_GET_IOVA,0,0,0};
    if(call(0x43,&sharedVA,sizeof(sharedVA)))return 1;
    if(IOSurfaceLock(surface,0,NULL))return 1;
    *(volatile uint32_t *)IOSurfaceGetBaseAddress(surface)=0x11111111;
    IOSurfaceUnlock(surface,0,NULL);
    words[1]=(uint32_t)sharedVA.value;words[2]=(uint32_t)(sharedVA.value>>32);words[3]=0x610ba5e;
    buffers[1].handle=shared.handle;
    if(call(0x46,&submit,sizeof(submit)) || submit.fence!=81)return 1;
    if(IOSurfaceLock(surface,kIOSurfaceLockReadOnly,NULL))return 1;
    uint32_t observed=*(volatile uint32_t *)IOSurfaceGetBaseAddress(surface);
    IOSurfaceUnlock(surface,kIOSurfaceLockReadOnly,NULL);
    if(observed!=0x610ba5e){printf("LEMON GPU SMOKE: IOSurface cache mismatch %#x\n",observed);return 1;}
    struct blue_gpu_gem_close sharedClose={shared.handle,0};if(call(0x09,&sharedClose,sizeof(sharedClose)))return 1;
    CFRelease(surface);
    IOConnectUnmapMemory64(connection,ib.handle,mach_task_self(),va);
    IOConnectUnmapMemory64(connection,data.handle,mach_task_self(),vb);
    struct blue_gpu_gem_close close={ib.handle,0};if(call(0x09,&close,sizeof(close))) return 1;
    close.handle=data.handle;if(call(0x09,&close,sizeof(close))) return 1;
    if(allocation_lifetime_test())return 1;
    IOServiceClose(connection);puts("LEMON GPU SMOKE: PASS80 userspace writes/maps/fences and shared IOSurface GPU write");return 0;
}

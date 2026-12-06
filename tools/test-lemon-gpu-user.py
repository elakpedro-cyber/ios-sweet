"""Exercise actual LemonGPU IOKit request code with host framework/backend doubles."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--xnu',type=Path,required=True)
tree=parser.parse_args().xnu
source=(tree/'iokit/Kernel/arm/LemonGPU.cpp').read_text()
source=re.sub(r'^#include .+\n','',source,flags=re.M)
source=re.sub(r'__asm__ volatile\("dsb sy" ::: "memory"\);','',source)
header=(tree/'iokit/Kernel/arm/blue_gpu_uapi.h').read_text()+(tree/'bsd/dev/lemon_gpu_user.h').read_text()
mock=r'''
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <cstdarg>
#define ARM64_BOARD_CONFIG_SWEET 1
#define LEMON_4K 1
using IOReturn=int;using UInt32=uint32_t;using IOOptionBits=unsigned;
using IOByteCount=uint64_t;using task_t=void*;
static task_t kernel_task=(void*)1;
enum {kIOReturnSuccess=0,kIOReturnBadArgument=1,kIOReturnNotFound=2,kIOReturnNotReady=3,
      kIOReturnUnsupported=4,kIOReturnNoMemory=5,kIOReturnError=6};
enum {kIODirectionInOut=1,kIOMemoryKernelUserShared=2,kIOMapWriteCombineCache=4,kIOMapAnywhere=8,kIOMapDefaultCache=0};
using IOLock=int;
static unsigned held;
static IOLock lock;
static IOLock *IOLockAlloc(){return &lock;}
static void IOLockLock(IOLock *p){assert(p==&lock && !held);held=1;}
static void IOLockUnlock(IOLock *p){assert(p==&lock && held==1);held=0;}
#define bzero(p,n) memset(p,0,n)
#define IOLog printf
#define IONew(t,n) new t[n]
#define IODelete(p,t,n) delete[] p
class OSObject {public:virtual ~OSObject()=default;void retain(){}void release(){}virtual void free(){}};
static std::vector<OSObject*> objects;
template<class T>static T *allocate(){auto *p=new T();objects.push_back(p);return p;}
#define OSTypeAlloc(t) allocate<t>()
#define OSDeclareDefaultStructors(t) public:t()=default;
#define OSDefineMetaClassAndStructors(t,b)
class OSDictionary{};
class IOUserClient;
struct IOExternalMethodDispatch{};
struct IOExternalMethodArguments {
    unsigned scalarInputCount=0,scalarOutputCount=0;
    const void *structureInputDescriptor=nullptr;void *structureOutputDescriptor=nullptr;
    const void *structureInput=nullptr;void *structureOutput=nullptr;
    unsigned structureInputSize=0,structureOutputSize=0;
};
class IOService:public OSObject {
public:
    bool inactive=false;
    virtual bool start(IOService*){return true;}
    virtual IOReturn newUserClient(task_t,void*,UInt32,OSDictionary*,IOUserClient**){return 4;}
    bool init(){return true;}bool attach(IOService*){return true;}void detach(IOService*){}
    void setName(const char*){}void setProperty(const char*,const char*){}
    void setProperty(const char*,bool){}void setProperty(const char*,uint32_t,unsigned){}
    void registerService(){}bool isInactive(){return inactive;}void terminate(){inactive=true;}
    static IOService *getPlatform(){static IOService p;return &p;}
};
class IOMemoryDescriptor:public OSObject {public:virtual uint64_t getLength(){return 4096;}};
class IOUserClient:public IOService {
public:
    virtual bool initWithTask(task_t,void*,UInt32,OSDictionary*){return true;}
    virtual IOReturn clientClose(){return 0;}
    virtual IOReturn clientMemoryForType(UInt32,IOOptionBits*,IOMemoryDescriptor**){return 4;}
    virtual IOReturn externalMethod(uint32_t,IOExternalMethodArguments*,IOExternalMethodDispatch*,OSObject*,void*){return 4;}
};
static bool physicalBad,backendBad,allocFail,prepFail,copyFail,unmapFail;
static unsigned unmaps,completions;
static bool occupied[32768];
static unsigned calls,hardwareSeq;
struct Mapping {uint64_t pa;uint8_t *data;uint32_t iova;};
static std::vector<Mapping> mappings;
class IOBufferMemoryDescriptor:public IOMemoryDescriptor {
    std::vector<uint8_t> bytes;
    uint64_t pa;
public:
    static IOBufferMemoryDescriptor *inTaskWithOptions(task_t task,unsigned options,uint32_t size,unsigned alignment){
        assert(task==kernel_task && options==7 && alignment==4096);
        if(allocFail)return nullptr;
        auto *p=allocate<IOBufferMemoryDescriptor>();p->bytes.resize(size);
        p->pa=0x104000000ull+objects.size()*0x1000000ull;
        return p;
    }
    IOReturn prepare(){return prepFail?6:0;}void complete(){completions++;}
    uint64_t getPhysicalSegment(uint32_t off,IOByteCount *span){
        *span=physicalBad?1:4096;
        mappings.push_back({pa+off,bytes.data()+off,0});return pa+off;
    }
    void *getBytesNoCopy(){return bytes.data();}
    uint64_t getLength(){return bytes.size();}
};
#define OSDynamicCast(t,p) dynamic_cast<t*>(p)
class SweetSurface:public OSObject {
public:
    uint32_t id=1,width=16,height=16,bytesPerRow=64,offset=0,pixelFormat=0x42475241,planeCount=0;
    uint16_t bytesPerElement=4;
    IOMemoryDescriptor *memory=nullptr;
};
static SweetSurface *surface;
static SweetSurface *sweet_surface_copy(uint32_t id){return surface && surface->id==id?surface:nullptr;}
static unsigned cacheSyncs;
static void flush_dcache64(uint64_t pa,unsigned size,bool physical){assert(pa>0x100000000ull && size==4096 && physical);cacheSyncs++;}
static int copyin(uint64_t address,void *out,unsigned size){
    if(copyFail || !address)return 1;
    memcpy(out,(const void*)(uintptr_t)address,size);return 0;
}
static uint32_t *gpuAddress(uint32_t va){
    for(auto &m:mappings)if(m.iova && va>=m.iova && va-m.iova<4096)return (uint32_t*)(m.data+va-m.iova);
    assert(false);return nullptr;
}
extern "C" bool lemon_gpu_stage1_snapshot(uint32_t *out,unsigned n){
    assert(n==16);memset(out,0,64);out[1]=610;out[4]=7;return true;
}
extern "C" bool lemon_gpu_user_init(){return !backendBad;}
extern "C" bool lemon_gpu_user_healthy(){return !backendBad;}
extern "C" bool lemon_gpu_user_map(const uint64_t *pages,unsigned n,bool,uint32_t *out){
    unsigned begin=0,run=0;
    for(unsigned i=0;i<32768;i++) {
        run=occupied[i]?0:run+1;if(run==n) {begin=i+1-n;break;}
    }
    if(run!=n)return false;
    *out=0x40000000+begin*4096;
    for(unsigned i=0;i<n;i++){
        bool found=false;
        for(auto it=mappings.rbegin();it!=mappings.rend();++it)if(it->pa==pages[i] && !it->iova){
            it->iova=*out+4096*i;found=true;break;
        }
        assert(found);occupied[begin+i]=true;
    }
    return !backendBad;
}
extern "C" bool lemon_gpu_user_unmap(uint32_t address,unsigned n){
    unmaps++;
    if(unmapFail || backendBad) {backendBad=true;return false;}
    unsigned start=(address-0x40000000)/4096;
    assert(address>=0x40000000 && start+n<=32768);
    for(unsigned i=0;i<n;i++) { assert(occupied[start+i]);occupied[start+i]=false; }
    for(auto &m:mappings)if(m.iova>=address && m.iova<address+n*4096ull)m.iova=0;
    return true;
}
'''
backend=r'''
extern "C" bool lemon_gpu_user_submit(const lemon_gpu_user_ib *ibs,unsigned count,uint32_t *fence){
    calls++;
    if(backendBad)return false;
    for(unsigned i=0;i<count;i++){
        assert(ibs[i].dwords==4);
        auto *words=gpuAddress(ibs[i].iova);
        assert(words[0]==0x703d8003 && !words[2]);
        *gpuAddress(words[1])=words[3];
    }
    *fence=++hardwareSeq;return true;
}
'''
tests=r'''
static IOReturn invoke(LemonGPUClient *c,uint32_t sel,void *data,unsigned size){
    IOExternalMethodArguments args;args.structureInput=data;args.structureOutput=data;
    args.structureInputSize=args.structureOutputSize=size;
    return c->externalMethod(sel,&args,nullptr,nullptr,nullptr);
}
int main(){
    static_assert(sizeof(blue_gpu_submit)==72,"msm submit ABI");
    static_assert(sizeof(blue_gpu_submit_cmd)==32,"IB ABI");
    static_assert(sizeof(blue_gpu_submit_bo)==16,"BO ABI");
    assert(LemonGPUStart() && userReady && calls==80);
    auto *c=allocate<LemonGPUClient>();assert(c->initWithTask(kernel_task,nullptr,0,nullptr));
    auto *other=allocate<LemonGPUClient>();assert(other->initWithTask(kernel_task,nullptr,0,nullptr));
    blue_gpu_param p={0x10,BLUE_GPU_PARAM_VA_START,0,0,0};
    assert(invoke(c,0x40,&p,sizeof(p))==0 && p.value==0x40000000);
    p.param=BLUE_GPU_PARAM_GMEM_SIZE;assert(invoke(c,0x40,&p,sizeof(p))==0 && p.value==0x21000);
    p.param=999;assert(invoke(c,0x40,&p,sizeof(p))==kIOReturnBadArgument);
    blue_gpu_gem_new ib={4096,BLUE_GPU_BO_WC,0},data={4096,BLUE_GPU_BO_WC,0};
    assert(invoke(c,0x42,&ib,sizeof(ib))==0 && invoke(c,0x42,&data,sizeof(data))==0);
    IOOptionBits options=0;IOMemoryDescriptor *mapped=nullptr;
    assert(c->clientMemoryForType(ib.handle,&options,&mapped)==0 && mapped==c->find(ib.handle)->memory);
    assert(other->clientMemoryForType(ib.handle,&options,&mapped)==kIOReturnNotFound && !mapped);
    uint32_t *words=(uint32_t*)c->find(ib.handle)->memory->getBytesNoCopy();
    words[0]=0x703d8003;words[1]=c->find(data.handle)->iova;words[2]=0;words[3]=0x1234;
    blue_gpu_submit_bo bos[2]={{1,ib.handle,0},{2,data.handle,0}};
    blue_gpu_submit_cmd cmd={1,0,0,16,0,0,0};
    blue_gpu_submit s={};s.flags=0x10;s.nr_bos=2;s.nr_cmds=1;s.bos=(uintptr_t)bos;s.cmds=(uintptr_t)&cmd;
    assert(invoke(c,0x46,&s,sizeof(s))==0 && s.fence==1);
    assert(*(uint32_t*)c->find(data.handle)->memory->getBytesNoCopy()==0x1234);
    unsigned previous=calls;
    cmd.submit_offset=4092;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);cmd.submit_offset=0;
    cmd.nr_relocs=1;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);cmd.nr_relocs=0;
    cmd.relocs_or_iova=0xa5a5a5a5a5a5a5a5ull;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);cmd.relocs_or_iova=0;
    cmd.size=0;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);cmd.size=16;
    cmd.submit_idx=2;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);cmd.submit_idx=0;
    bos[0].handle=255;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);bos[0].handle=ib.handle;
    copyFail=true;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);copyFail=false;
    s.nr_bos=129;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);s.nr_bos=2;
    s.flags|=BLUE_GPU_SUBMIT_SUDO;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);s.flags=0x10;
    assert(calls==previous);
    surface=allocate<SweetSurface>();surface->memory=IOBufferMemoryDescriptor::inTaskWithOptions(kernel_task,7,4096,4096);
    blue_gpu_iosurface imported={};imported.surface=1;imported.handle=BLUE_GPU_IOSURFACE_DESCRIBE;
    assert(invoke(c,0x7e,&imported,sizeof(imported))==0 && imported.size==4096 && imported.row_bytes==64);
    imported.handle=0;assert(invoke(c,0x7e,&imported,sizeof(imported))==0);
    uint32_t importedHandle=imported.handle;
    imported.handle=0;assert(invoke(c,0x7e,&imported,sizeof(imported))==0 && imported.handle==importedHandle);
    words[1]=c->find(importedHandle)->iova;bos[1].handle=importedHandle;
    assert(invoke(c,0x46,&s,sizeof(s))==0 && cacheSyncs==2);
    assert(*(uint32_t*)c->find(importedHandle)->memory->getBytesNoCopy()==0x1234);
    surface->width=UINT32_MAX;imported.handle=0;
    assert(invoke(c,0x7e,&imported,sizeof(imported))==kIOReturnBadArgument);surface->width=16;
    surface->planeCount=1;assert(invoke(c,0x7e,&imported,sizeof(imported))==kIOReturnBadArgument);surface->planeCount=0;
    surface->memory=allocate<IOMemoryDescriptor>();assert(invoke(c,0x7e,&imported,sizeof(imported))==kIOReturnBadArgument);
    imported.surface=999;assert(invoke(c,0x7e,&imported,sizeof(imported))==kIOReturnNotFound);
    bos[1].handle=data.handle;words[1]=c->find(data.handle)->iova;
    blue_gpu_wait_fence wait={};wait.fence=3;assert(invoke(c,0x47,&wait,sizeof(wait))==kIOReturnBadArgument);
    wait.fence=1;assert(invoke(c,0x47,&wait,sizeof(wait))==0);
    blue_gpu_submitqueue q={0,0,0};assert(invoke(c,0x4a,&q,sizeof(q))==0 && q.id==1);
    s.queueid=q.id;assert(invoke(c,0x46,&s,sizeof(s))==0 && s.fence==1);
    assert(invoke(c,0x4b,&q.id,sizeof(q.id))==0);assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);
    s.queueid=0;
    blue_gpu_gem_new bad={0,BLUE_GPU_BO_WC,0};assert(invoke(c,0x42,&bad,sizeof(bad))==kIOReturnBadArgument);
    bad.size=UINT64_MAX;assert(invoke(c,0x42,&bad,sizeof(bad))==kIOReturnBadArgument);
    bad.size=4096;bad.flags=BLUE_GPU_BO_CACHED_COHERENT;assert(invoke(c,0x42,&bad,sizeof(bad))==kIOReturnBadArgument);
    bad.flags=BLUE_GPU_BO_WC;physicalBad=true;assert(invoke(c,0x42,&bad,sizeof(bad))==kIOReturnError);physicalBad=false;
    allocFail=true;assert(invoke(c,0x42,&bad,sizeof(bad))==kIOReturnNoMemory);allocFail=false;
    prepFail=true;assert(invoke(c,0x42,&bad,sizeof(bad))==kIOReturnError);prepFail=false;
    bad.flags|=BLUE_GPU_BO_GPU_READONLY;assert(invoke(c,0x42,&bad,sizeof(bad))==0);
    bos[1].handle=bad.handle;assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);bos[1].handle=data.handle;
    memcpy(c->find(bad.handle)->memory->getBytesNoCopy(),words,16);
    bos[0].handle=bad.handle;bos[0].flags=BLUE_GPU_SUBMIT_BO_READ|BLUE_GPU_SUBMIT_BO_WRITE|BLUE_GPU_SUBMIT_BO_DUMP;
    assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);
    bos[0].flags&=~BLUE_GPU_SUBMIT_BO_WRITE;
    assert(invoke(c,0x46,&s,sizeof(s))==0);
    bos[0].handle=ib.handle;bos[0].flags=BLUE_GPU_SUBMIT_BO_READ;
    blue_gpu_gem_close close={data.handle,0};unsigned retained=residentCount;
    assert(invoke(c,0x09,&close,sizeof(close))==0 && !c->find(data.handle) && residentCount+1==retained);
    assert(c->clientMemoryForType(data.handle,&options,&mapped)==kIOReturnNotFound);
    assert(invoke(c,0x46,&s,sizeof(s))==kIOReturnBadArgument);
    IOExternalMethodArguments args;assert(c->externalMethod(0x42,&args,nullptr,nullptr,nullptr)==kIOReturnBadArgument);
    assert(c->externalMethod(0x7d,&args,nullptr,nullptr,nullptr)==kIOReturnUnsupported);
    args.structureInput=&bad;args.structureOutput=&bad;args.structureInputSize=args.structureOutputSize=sizeof(bad);
    args.structureInputDescriptor=&bad;
    assert(c->externalMethod(0x42,&args,nullptr,nullptr,nullptr)==kIOReturnBadArgument);
    args.structureInputDescriptor=nullptr;args.structureOutputSize--;
    assert(c->externalMethod(0x42,&args,nullptr,nullptr,nullptr)==kIOReturnBadArgument);
    auto oldBytes=residentBytes;residentBytes=LEMON_GPU_USER_SIZE;
    bad.flags=BLUE_GPU_BO_WC;assert(invoke(c,0x42,&bad,sizeof(bad))==kIOReturnNoMemory);residentBytes=oldBytes;
    auto *life=allocate<LemonGPUClient>();assert(life->initWithTask(kernel_task,nullptr,0,nullptr));
    unsigned baseCount=residentCount,baseBytes=residentBytes;
    for(unsigned i=0;i<552;i++) {
        blue_gpu_gem_new fresh={i<512?4096u:4u*1024*1024,BLUE_GPU_BO_WC,0};
        assert(invoke(life,BLUE_GPU_SEL_GEM_NEW,&fresh,sizeof(fresh))==0);
        uint32_t va=life->find(fresh.handle)->iova;auto *oldMemory=life->find(fresh.handle)->memory;
        unsigned completedBefore=completions;
        blue_gpu_gem_close done={fresh.handle,0};
        assert(invoke(life,BLUE_GPU_SEL_GEM_CLOSE,&done,sizeof(done))==0);
        assert(!life->find(fresh.handle) && residentCount==baseCount && residentBytes==baseBytes);
        assert(completions==completedBefore+1);
        blue_gpu_gem_new replacement={fresh.size,BLUE_GPU_BO_WC,0};
        assert(invoke(life,BLUE_GPU_SEL_GEM_NEW,&replacement,sizeof(replacement))==0);
        assert(replacement.handle==fresh.handle && life->find(replacement.handle)->iova==va);
        assert(life->find(replacement.handle)->memory!=oldMemory); /* never recycle mapped CPU backing */
        done.handle=replacement.handle;assert(invoke(life,0x09,&done,sizeof(done))==0);
    }
    uint32_t simultaneous[LEMON_GPU_BO_MAX];unsigned liveCount=0;
    for(;liveCount<LEMON_GPU_BO_MAX;liveCount++) {
        blue_gpu_gem_new small={4096,BLUE_GPU_BO_WC,0};
        int result=invoke(life,0x42,&small,sizeof(small));
        if(result) { assert(result==kIOReturnNoMemory);break; }
        simultaneous[liveCount]=small.handle;
    }
    assert(liveCount>256 && residentCount==LEMON_GPU_BO_MAX);
    blue_gpu_gem_new overflow={4096,BLUE_GPU_BO_WC,0};
    assert(invoke(life,0x42,&overflow,sizeof(overflow))==kIOReturnNoMemory);
    for(unsigned j=0;j<liveCount;j++) { blue_gpu_gem_close done={simultaneous[j],0};assert(invoke(life,0x09,&done,sizeof(done))==0); }
    assert(residentCount==baseCount && residentBytes==baseBytes);
    puts("PASS: >256 simultaneously live BOs, bounded1024 metadata capacity;128MiB cap unchanged");
    blue_gpu_gem_new live={4096,BLUE_GPU_BO_WC,0};assert(invoke(life,0x42,&live,sizeof(live))==0);
    assert(life->clientClose()==0 && residentCount==baseCount && residentBytes==baseBytes);
    assert(life->clientClose()==0); /* idempotent close */
    auto *restarted=allocate<LemonGPUClient>();assert(restarted->initWithTask(kernel_task,nullptr,0,nullptr));
    assert(invoke(restarted,0x42,&live,sizeof(live))==0);
    restarted->free();assert(residentCount==baseCount && residentBytes==baseBytes);
    puts("PASS: >1000 allocations and >256MiB cumulatively, handle/IOVA reuse, client restart/free cleanup");
    auto *quarantine=allocate<LemonGPUClient>();assert(quarantine->initWithTask(kernel_task,nullptr,0,nullptr));
    assert(invoke(quarantine,0x42,&live,sizeof(live))==0);
    unsigned heldCount=residentCount,heldBytes=residentBytes,doneBefore=completions;
    unmapFail=true;assert(quarantine->clientClose()==0);
    assert(residentCount==heldCount && residentBytes==heldBytes && completions==doneBefore);
    unmapFail=false;backendBad=false; /* model reset only; actual core permanently stops */
    backendBad=true;assert(invoke(c,0x40,&p,sizeof(p))==kIOReturnNotReady);backendBad=false;
    assert(c->clientClose()==0);assert(invoke(c,0x40,&p,sizeof(p))==kIOReturnNotReady);
    for(auto *object:objects)delete object;
    puts("PASS: actual LemonGPU request code, selftest80, BO handles/maps/copyin/IB bounds/queue fences/close/fault guards; IOKit+GPU MODEL ONLY");
}
'''
with tempfile.TemporaryDirectory() as temporary:
    root=Path(temporary)
    (root/'test.cpp').write_text(mock+header+backend+source+tests)
    subprocess.run(['c++','-std=c++17','-Wall','-Wextra','-Werror','-fsanitize=address,undefined',str(root/'test.cpp'),'-o',str(root/'test')],check=True)
    subprocess.run([str(root/'test')],check=True)

"""Exercise actual PAS/ELF and fixed A610 draw code; no real SMC/GPU execution."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--xnu',type=Path,required=True)
tree=parser.parse_args().xnu
source=(tree/'bsd/dev/lemon_gpu_stage1.c').read_text()
source=re.sub(r'^#include (?:<[^>]+>|"lemon_gpu_stage1.h")\n','',source,flags=re.M)
header=r'''
#include <stdbool.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
#define ARM64_BOARD_CONFIG_SWEET 1
#define LEMON_4K 1
#define PAGE_MASK 4095u
#define KMA_DATA 1u
#define KMA_ZERO 2u
#define VM_KERN_MEMORY_IOKIT 1u
#define KERN_SUCCESS 0
#define kSuccess 0
#define VM_WIMG_WCOMB 6u
#define ptoa_64(p) ((uint64_t)(p)<<12)
typedef uintptr_t vm_offset_t,vm_size_t;
typedef uint64_t addr64_t;
typedef uint32_t ppnum_t;
typedef void *vm_map_t,*pmap_t,*DTEntry;
extern vm_map_t kernel_map;
extern pmap_t kernel_pmap;
extern int SecureDTLookupEntry(DTEntry,const char*,DTEntry*);
extern int SecureDTGetProperty(DTEntry,const char*,const void**,unsigned*);
extern void delay(int),pmap_set_cache_attributes(ppnum_t,unsigned);
extern unsigned pmap_cache_attributes(ppnum_t);
extern int kmem_alloc_contig(vm_map_t,vm_offset_t*,vm_size_t,vm_offset_t,ppnum_t,ppnum_t,unsigned,unsigned);
extern void kmem_free(vm_map_t,vm_offset_t,vm_size_t);
extern void mock_smc(uint64_t*,uint64_t*,uint64_t*,uint64_t*,uint64_t*,uint64_t*,uint64_t*,uint64_t*);
'''+(tree/'bsd/dev/lemon_gpu_stage1.h').read_text()
mock=re.sub(r'register uint64_t (x\d) __asm__\("x\d"\)',r'uint64_t \1',source)
mock,n=re.subn(r'__asm__ volatile\("smc #0".*?"memory"\);',
              'mock_smc(&x0,&x1,&x2,&x3,&x4,&x5,&x6,&x7);',mock,flags=re.S)
assert n==1
mock,n=re.subn(r'static void\nls_store\(.*?\n}\n','static void ls_store(vm_offset_t,uint32_t);\n',mock,flags=re.S)
assert n==1
mock=re.sub(r'^\s*__asm__ volatile\([^\n]+\);','',mock,flags=re.M)
test=r'''
static unsigned scenario,smcs,allocations,frees,stores,emitted,consumed,submits,blits,invalidates,busy_delays;
static bool initialized,authenticated,normal;
static uint32_t last_call;
static uint64_t physical;
static void *allocation;
static unsigned attrs[2];
static uint8_t metadata[6860],code[2096];
static uint64_t region[2];
static uint32_t image[1024],pixels[4096],fences[4],ring[1024],regs[0xc000];
vm_map_t kernel_map=(void*)1;
pmap_t kernel_pmap=(void*)2;
static void put32(uint8_t *p,unsigned n,uint32_t v) {memcpy(p+n,&v,4);}
int SecureDTLookupEntry(DTEntry parent,const char *name,DTEntry *node) {
    assert(!parent && !strcmp(name,"/lemon-gpu"));*node=(void*)3;return scenario==1?-1:0;
}
int SecureDTGetProperty(DTEntry node,const char *name,const void **out,unsigned *size) {
    assert(node==(void*)3);
    if(!strcmp(name,"zap-metadata")) {*out=metadata;*size=scenario==4?51:sizeof(metadata);}
    else if(!strcmp(name,"zap-code")) {*out=code;*size=sizeof(code);}
    else {assert(!strcmp(name,"zap-region"));*out=region;*size=scenario==3?15:sizeof(region);}
    return 0;
}
int kmem_alloc_contig(vm_map_t map,vm_offset_t *out,vm_size_t size,vm_offset_t mask,
    ppnum_t max,ppnum_t pmask,unsigned flags,unsigned tag) {
    assert(map==kernel_map && size==8192 && mask==4095 && !max && !pmask);
    assert(flags==(KMA_DATA|KMA_ZERO) && tag==VM_KERN_MEMORY_IOKIT);allocations++;
    if(scenario==8) return -1;
    allocation=aligned_alloc(4096,8192);assert(allocation);memset(allocation,0,8192);
    *out=(uintptr_t)allocation;return 0;
}
ppnum_t pmap_find_phys(pmap_t map,addr64_t address) {
    assert(map==kernel_pmap && allocation && address>=(uintptr_t)allocation && address<(uintptr_t)allocation+8192);
    uint64_t off=address-(uintptr_t)allocation;
    if(scenario==9 && off==4096) off+=4096;
    return (ppnum_t)((physical+off)>>12);
}
void kmem_free(vm_map_t map,vm_offset_t address,vm_size_t size) {
    assert(map==kernel_map && address==(uintptr_t)allocation && size==8192 && !initialized);
    free(allocation);allocation=NULL;frees++;
}
void pmap_set_cache_attributes(ppnum_t page,unsigned attr) {
    assert(attr==6 && page>=physical/4096 && page<physical/4096+2);
    attrs[page-physical/4096]=scenario==10?0:attr;
}
unsigned pmap_cache_attributes(ppnum_t page) {return attrs[page-physical/4096];}
void delay(int value) {assert(value==1000);busy_delays++;}
vm_offset_t ml_io_map(vm_offset_t pa,vm_size_t size) {
    assert(initialized && pa==0x55a15000 && size==4096);
    return scenario==14?0:(uintptr_t)image;
}
static void ls_store(vm_offset_t address,uint32_t value) {
    assert(address>=(uintptr_t)image && address<(uintptr_t)(image+1024) && !(address&3));
    if(scenario==15 && address==(uintptr_t)image) value^=1;
    *(uint32_t*)address=value;stores++;
}
void mock_smc(uint64_t *a0,uint64_t *a1,uint64_t *a2,uint64_t *a3,
    uint64_t *a4,uint64_t *a5,uint64_t *a6,uint64_t *a7) {
    smcs++;assert(!*a5 && !*a7);
    uint32_t fn=*a0==1?last_call:(uint32_t)*a0;
    if(*a0==1) assert(*a6==0xa6);
    else {assert(!*a6);last_call=fn;}
    if(scenario==19 || (scenario==17 && smcs==1)) {*a0=1;*a6=0xa6;return;}
    if(scenario==18 && smcs==1) {*a0=(uint64_t)(int64_t)-12;return;}
    assert((fn&0xffff0000u)==0x42000000u);
    unsigned cmd=fn&0xffff;unsigned info=(unsigned)*a1;
    *a0=0;*a1=0;
    if(cmd==0x601) {
        assert(info==1 && *a2==0x02000205 && !*a3 && !*a4);
        if(scenario==6) *a0=(uint64_t)-1;
        else *a1=scenario==7?0:1;
    } else if(cmd==0x201) {
        assert(info==0x82 && *a2==13 && *a3==physical && !*a4 && attrs[0]==6 && attrs[1]==6);
        assert(!memcmp(allocation,metadata,sizeof(metadata)));
        if(scenario==11) *a0=(uint64_t)-1;
        else if(scenario==12) *a1=7;
        else initialized=true;
    } else if(cmd==0x202) {
        assert(initialized && info==3 && *a2==13 && *a3==0x55a15000 && *a4==4096 && !stores);
        if(scenario==13) *a1=1;
    } else if(cmd==0x205) {
        assert(initialized && info==1 && *a2==13 && !*a3 && !*a4 && stores==1024);
        assert(!memcmp(image,code,sizeof(code)));
        for(unsigned i=sizeof(code)/4;i<1024;i++) assert(!image[i]);
        if(scenario==16) *a1=1;
        else authenticated=true;
    } else {
        assert(cmd==0x206 && info==1 && *a2==13 && !*a3 && !*a4 && initialized);
        if(scenario==29) *a1=1;
        else initialized=false;
    }
}
static unsigned parity(uint32_t value) {
    unsigned count=0;for(unsigned i=0;i<32;i++) count+=(value>>i)&1;return !(count&1);
}
static bool emit(uint32_t word) {
    assert(authenticated && emitted<1024);
    if(scenario==20 || (scenario==26 && emitted==40)) return false;
    ring[emitted++]=word;return true;
}
static void blit(void) {
    assert(normal && regs[0x8e07]==0x08000000 && regs[0x9804]==0xf && !regs[0x9805]);
    assert(!regs[0xb600] && !regs[0x8600] && !regs[0xae03] && !regs[0xbe04]);
    assert(regs[0xe19]==4 && regs[0xe0b]==0x100000 && regs[0xe0d]==0x120fff);
    assert(regs[0x8c00]==0xf03080 && regs[0x8400]==0xf03080 && regs[0xacc0]==0xf180);
    assert(regs[0x8c17]==0x430 && regs[0x8c18]==0x2000c000 && !regs[0x8c19] && regs[0x8c1a]==4);
    assert(!regs[0x8c20] && !regs[0x8c21] && !regs[0x8c22] && regs[0x8e04]==0x04100000);
    unsigned x0=regs[0x8405]&0xffff,y0=regs[0x8405]>>16,x1=regs[0x8406]&0xffff,y1=regs[0x8406]>>16;
    assert(x0<=x1 && x1<64 && y0<=y1 && y1<64);
    uint32_t c=regs[0x8c2c]<<16|regs[0x8c2d]<<8|regs[0x8c2e]|regs[0x8c2f]<<24;
    if(scenario!=25) for(unsigned y=y0;y<=y1;y++) for(unsigned x=x0;x<=x1;x++) pixels[y*64+x]=c;
    blits++;
}
static bool submit(const char *label) {
    submits++;
    bool secure=!strcmp(label,"secure-mode");
    assert(secure || !strcmp(label,"offscreen-2D"));
    if((secure && scenario==21) || (!secure && scenario==22)) return false;
    while(consumed<emitted) {
        uint32_t h=ring[consumed++];
        if(h>>28==4) {
            unsigned reg=(h>>8)&0x3ffff,count=h&0x7f;
            assert(normal && count==1 && ((h>>7)&1)==parity(count) && ((h>>27)&1)==parity(reg));
            assert((reg>=0xe00 && reg<=0xe19) || reg==0xc01 || (reg>=0x8000 && reg<=0xbe05));
            assert(consumed<emitted);regs[reg]=ring[consumed++];continue;
        }
        assert(h>>28==7);
        unsigned op=(h>>16)&0x7f,count=h&0x3fff;
        assert(((h>>15)&1)==parity(count) && ((h>>23)&1)==parity(op) && consumed+count<=emitted);
        uint32_t *p=ring+consumed;consumed+=count;
        if(op==0x66) {assert(authenticated && count==1 && !p[0] && !normal);normal=true;}
        else if(op==0x46) {
            assert(normal && (count==1 || count==4));
            if(count==4) {
                assert((p[0]==0x1d || p[0]==0x1c || p[0]==4) && !p[2] && p[1]>=0x2000a100 && p[1]<0x2000a10c && !(p[1]&3));
                fences[(p[1]-0x2000a100)/4]=p[3];
            } else assert(p[0]==0x19 || p[0]==0x18 || p[0]==0x31);
        } else if(op==0x65) assert(normal && count==1 && p[0]==12);
        else if(op==0x26) assert(!count);
        else if(op==0x2c) {assert(count==1 && p[0]==3);blit();}
        else {assert(op==0x3d && count==3 && p[0]==0x2000a10c && !p[1]);fences[3]=p[2];}
    }
    if(!secure) {
        if(scenario==23) fences[1]^=1;
        if(scenario==24) pixels[0]^=1;
    }
    return true;
}
static void invalidate(bool image_page) {assert(submits==2 && (image_page?invalidates==1:invalidates==0));invalidates++;}
static void setup(unsigned mode) {
    free(allocation);allocation=NULL;ls_metadata=0;ls_metadata_pa=0;ls_pas_owned=ls_entered=false;
    scenario=mode;smcs=allocations=frees=stores=emitted=consumed=submits=blits=invalidates=busy_delays=0;
    initialized=authenticated=normal=false;last_call=0;physical=mode==30?1ull<<36:0x103200000ull;
    memset(attrs,0,sizeof(attrs));memset(metadata,0,sizeof(metadata));memset(code,0xa5,sizeof(code));
    memset(image,0,sizeof(image));memset(pixels,0x5a,sizeof(pixels));memset(fences,0,sizeof(fences));
    memset(ring,0,sizeof(ring));memset(regs,0,sizeof(regs));
    put32(metadata,0,0x464c457f);metadata[4]=metadata[5]=metadata[6]=1;
    metadata[16]=2;metadata[18]=164;put32(metadata,28,52);metadata[40]=52;metadata[42]=32;metadata[44]=3;
    put32(metadata,52+16,148);put32(metadata,84+16,6712);put32(metadata,84+24,0x02000000);
    put32(metadata,116,1);put32(metadata,116+12,0x5000);put32(metadata,116+16,2096);
    put32(metadata,116+20,2096);put32(metadata,116+24,0x08000007);
    region[0]=mode==2?0x8681a000:0x55a15000;region[1]=0x2000;
    if(mode==5) metadata[116+24]^=1;
}
int main(void) {
    const struct lemon_gpu_stage1_ops ops={emit,submit,invalidate,pixels,fences,0x2000c000,0x2000a100};
    setup(0);assert(lemon_gpu_stage1_probe(&ops)==7 && blits==2 && invalidates==2 && ls_pas_owned && !frees);
    unsigned before=smcs;assert(lemon_gpu_stage1_probe(&ops)==0 && smcs==before);
    assert(lemon_gpu_stage1_shutdown() && !ls_pas_owned && !frees);
    for(unsigned i=1;i<=30;i++) {
        setup(i);
        if(i==27) {assert(!lemon_gpu_stage1_probe(NULL) && !smcs);continue;}
        if(i==28) continue; /* Duplicate-entry checked above. */
        uint32_t result=lemon_gpu_stage1_probe(&ops);
        if(i==17 || i==18 || i==29) assert(result==7);
        else if(i==20 || i==21) assert(result==1);
        else if(i>=22 && i<=26) assert(result==3);
        else assert(!result);
        if(i<=5) assert(!smcs && !allocations && !emitted);
        if(i<=16 || i==19 || i==30) assert(!emitted && !blits);
        if(i==9 || i==30) assert(frees==1 && !allocation);
        else assert(!frees);
        if(i==19) assert(smcs==64);
        if(i==18) assert(busy_delays==1);
        if(i==23) assert(invalidates==1);
        if(i==24 || i==25) assert(invalidates==2);
        bool owned=ls_pas_owned;unsigned previous=smcs;
        bool stopped=lemon_gpu_stage1_shutdown();
        assert(stopped==(i!=29));
        if(!owned) assert(smcs==previous);
        else assert(smcs==previous+1 && ls_pas_owned==(i==29));
    }
    setup(0);
    puts("PASS: actual stage1 PAS/ELF code, SMC resume/busy/denial bounds, metadata retention, independent PM4/2D pixel+fence model and29 fault/boundary scenarios; MODEL ONLY, no real firmware/GPU authentication tested");
}
'''
with tempfile.TemporaryDirectory() as directory:
    root=Path(directory)
    (root/'full.c').write_text(header+source)
    (root/'test.c').write_text(header+mock+test)
    flags=['-std=c11','-Wall','-Wextra','-Werror']
    subprocess.run(['cc',*flags,'-fsanitize=address,undefined',str(root/'test.c'),'-o',str(root/'test')],check=True)
    subprocess.run([str(root/'test')],check=True)
    cross=shutil.which('aarch64-linux-gnu-gcc')
    if cross:
        subprocess.run([cross,*flags,'-mcpu=cortex-a53','-march=armv8-a+crypto','-mno-outline-atomics',
                        '-c',str(root/'full.c'),'-o',str(root/'stage1.o')],check=True)
        print('PASS: actual stage1 ARMv8.0 compile including real SMCCC fixed-register assembly')

"""Exercise actual user table/ring code with independent4KiB walk and PM4 model."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--xnu',type=Path,required=True)
tree=parser.parse_args().xnu
source=(tree/'bsd/dev/lemon_gpu_cp.c').read_text()
core=source[source.index('/* Shared synchronous address space.'):source.index('bool\nlemon_gpu_stage1_snapshot(uint32_t *out')]
core=re.sub(r'^\s*__asm__ volatile\([^\n]+\);','',core,flags=re.M)
header=(tree/'bsd/dev/lemon_gpu_user.h').read_text()
packet=re.search(r'static unsigned\nlc_parity\(.*?\n}',source,re.S).group()+ '\n'+re.search(r'static uint32_t\nlc_pkt7\(.*?\n}',source,re.S).group()
mock=r'''
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef uintptr_t vm_offset_t,vm_size_t;
typedef uint64_t addr64_t;
typedef uint32_t ppnum_t;
typedef void *pmap_t,*vm_map_t;
#define PAGE_MASK 4095u
#define KMA_DATA 1u
#define KMA_ZERO 2u
#define VM_KERN_MEMORY_IOKIT 1u
#define KERN_SUCCESS 0
#define TRUE 1
#define LC_PT 0x10000u
#define LC_RING 0x9000u
#define LC_TARGET 0xa000u
#define LC_VA 0x20000000u
#define LC_RPTR 0x806u
#define LC_WPTR 0x807u
#define LC_STATUS 0x210u
#define ptoa_64(n) ((uint64_t)(n)<<12)
static vm_map_t kernel_map=(void*)1;
static pmap_t kernel_pmap=(void*)2;
static struct {vm_offset_t memory,gpu;uint64_t pa;uint32_t wptr,stage1;bool kept;} lc;
static void *tables;
static uint32_t buffers[2048],rptr;
static unsigned mode,delays,submitted,wraps,tlbCalls;
static bool healthy,tlbOk;
static const uint64_t tablePA=0x103200000ull,dataPA=0x104000000ull;
static bool lc_live_context(void){return healthy;}
static bool lc_tlb(void){tlbCalls++;return tlbOk;}
static void lc_report(const char *label){(void)label;}
static void delay(int us){assert(us==10);delays++;}
static int kmem_alloc_contig(vm_map_t map,vm_offset_t *out,vm_size_t size,vm_offset_t mask,
    ppnum_t max,ppnum_t pmask,unsigned flags,unsigned tag){
    assert(map==kernel_map && size==LEMON_GPU_USER_TABLE_PAGES*4096 && mask==4095 && !max && !pmask && flags==3 && tag==1);
    if(mode==1)return -1;
    tables=aligned_alloc(4096,size);assert(tables);memset(tables,0,size);*out=(uintptr_t)tables;return 0;
}
static ppnum_t pmap_find_phys(pmap_t map,addr64_t address){
    assert(map==kernel_pmap && address>=(uintptr_t)tables && address<(uintptr_t)tables+LEMON_GPU_USER_TABLE_PAGES*4096);
    uint64_t off=address-(uintptr_t)tables;
    return (ppnum_t)((tablePA+off+(mode==2 && off==4096?4096:0))>>12);
}
static void kmem_free(vm_map_t map,vm_offset_t address,vm_size_t size){
    assert(map==kernel_map && address==(uintptr_t)tables && size==LEMON_GPU_USER_TABLE_PAGES*4096);free(tables);tables=NULL;
}
static void clean_dcache64(addr64_t pa,unsigned size,int physical){
    assert(physical && ((pa==tablePA && size==LEMON_GPU_USER_TABLE_PAGES*4096) || (pa==lc.pa+LC_PT && size==4096) || (pa==lc.pa+LC_RING && size==4096)));
}
static void flush_dcache64(addr64_t pa,unsigned size,int physical){assert(physical && pa==lc.pa+LC_TARGET && size==4096);}
static uint32_t lc_read(vm_offset_t base,unsigned offset){
    assert(base==lc.gpu);
    if(offset==LC_RPTR*4)return rptr;
    assert(offset==LC_STATUS*4);return 1;
}
static void lc_write(vm_offset_t,unsigned,uint32_t);
'''
model=r'''
static uint32_t *walk(uint32_t va,bool write){
    uint64_t *root=(uint64_t*)(lc.memory+LC_PT);
    assert(root[1]==(tablePA|3) && va>=0x40000000u && va<0x48000000u);
    uint64_t *l2=tables;
    unsigned middle=(va>>21)&511;
    assert(l2[middle]==((tablePA+4096*(middle+1))|3));
    uint64_t *l3=(uint64_t*)((uintptr_t)tables+4096*(middle+1));
    uint64_t pte=l3[(va>>12)&511];assert((pte&3)==3);
    if(write)assert(((pte>>6)&3)==1);
    uint64_t pa=(pte&0x000000fffffff000ull)+(va&4095);
    assert(pa>=dataPA && pa<dataPA+sizeof(buffers));
    return (uint32_t*)((uintptr_t)buffers+pa-dataPA);
}
static unsigned parity(uint32_t n){unsigned bits=0;for(;n;n>>=1)bits+=n&1;return !(bits&1);}
static void lc_write(vm_offset_t base,unsigned offset,uint32_t end){
    assert(base==lc.gpu && offset==LC_WPTR*4 && end<1024);submitted++;
    if(mode==4)return;
    unsigned cursor=rptr;
    uint32_t *ring=(uint32_t*)(lc.memory+LC_RING);
    while(cursor!=end){
        uint32_t packet=ring[cursor];cursor=(cursor+1)&1023;
        unsigned count=packet&0x3fff,op=(packet>>16)&0x7f;
        assert((packet>>28)==7 && ((packet>>15)&1)==parity(count) && ((packet>>23)&1)==parity(op));
        assert(count<=4);
        uint32_t words[4]={0};for(unsigned i=0;i<count;i++){words[i]=ring[cursor];cursor=(cursor+1)&1023;}
        if(op==0x3f){
            assert(count==3 && !words[1] && words[2]==4);
            uint32_t *ib=walk(words[0],false);
            assert(ib[0]==0x703d8003 && !ib[2]);*walk(ib[1],true)=ib[3];
        }else if(op==0x46 && count==1){assert(words[0]==0x19 || words[0]==0x18 || words[0]==0x31);
        }else if(op==0x46 || op==0x3d){
            unsigned index=op==0x46?1:0;assert(count==(op==0x46?4:3) && !words[index+1]);
            unsigned target=words[index]-0x20000000;
            assert(target>=0xa120 && target<=0xa12c);
            if(mode!=5)*(uint32_t*)(lc.memory+target)=words[index+2];
        }else assert(op==0x26 && !count);
    }
    if(end<rptr)wraps++;
    rptr=end;
}
static void setup(unsigned failure){
    if(lc.memory)free((void*)lc.memory);
    if(tables)free(tables);
    memset(&lc,0,sizeof(lc));memset(&lu,0,sizeof(lu));tables=NULL;
    lc.memory=(uintptr_t)aligned_alloc(4096,0x13000);assert(lc.memory);memset((void*)lc.memory,0,0x13000);
    lc.gpu=1;lc.pa=0x103100000ull;lc.wptr=rptr=222;lc.stage1=7;lc.kept=true;
    healthy=tlbOk=true;mode=failure;delays=submitted=wraps=0;
}
int main(void){
    setup(0);assert(lemon_gpu_user_init());assert(!lemon_gpu_user_init());
    uint64_t pages[2]={dataPA,dataPA+4096};uint32_t iova=0;
    assert(lemon_gpu_user_map(pages,2,false,&iova) && iova==0x40000000);
    buffers[0]=0x703d8003;buffers[1]=0x40001000;buffers[2]=0;
    struct lemon_gpu_user_ib ib={0x40000000,4};uint32_t fence=0;
    for(unsigned i=1;i<=80;i++){buffers[3]=0x61000000+i;assert(lemon_gpu_user_submit(&ib,1,&fence));assert(fence==i && buffers[1024]==buffers[3]);}
    assert(wraps>=2 && !lu.stopped);
    unsigned before=submitted;ib.iova=0x3ffffffc;assert(!lemon_gpu_user_submit(&ib,1,&fence));ib.iova=0x40001ffc;
    assert(!lemon_gpu_user_submit(&ib,1,&fence));ib.iova=0x40000000;ib.dwords=0;
    assert(!lemon_gpu_user_submit(&ib,1,&fence));ib.dwords=4;
    assert(submitted==before && !lemon_gpu_user_submit(&ib,33,&fence));
    uint64_t many[513];for(unsigned i=0;i<513;i++)many[i]=dataPA;
    assert(lemon_gpu_user_map(many,513,false,&iova) && iova==0x40002000);
    assert(walk(0x40200000,false)==buffers); /* Cross the2MiB L3 boundary. */
    assert(lemon_gpu_user_map(many,1,true,&iova));
    assert((((uint64_t*)((uintptr_t)tables+4096))[515]>>6&3)==3);
    rptr=(lc.wptr+1)&1023;assert(!lemon_gpu_user_map(many,1,false,&iova));rptr=lc.wptr;
    lu.sequence=0xffffffffu;assert(!lemon_gpu_user_submit(&ib,1,&fence));
    pages[0]=dataPA+1;assert(!lemon_gpu_user_map(pages,1,false,&iova));pages[0]=1ull<<36;assert(!lemon_gpu_user_map(pages,1,false,&iova));
    pages[0]=dataPA;assert(!lemon_gpu_user_map(pages,LEMON_GPU_USER_SIZE/4096+1,false,&iova));
    for(unsigned i=0;i<LEMON_GPU_USER_SIZE/4096;i++) ((uint64_t *)(lu.tables+4096))[i]=dataPA|3;
    lu.pages=LEMON_GPU_USER_SIZE/4096;assert(!lemon_gpu_user_map(pages,1,false,&iova));
    setup(0);assert(lemon_gpu_user_init());pages[0]=dataPA;pages[1]=dataPA+4096;
    for(unsigned i=0;i<2048;i++) {
        assert(lemon_gpu_user_map(pages,2,false,&iova) && iova==LEMON_GPU_USER_VA);
        unsigned invalidations=tlbCalls;
        assert(lemon_gpu_user_unmap(iova,2) && tlbCalls==invalidations+1 && lu.pages==0);
        assert(!((uint64_t *)(lu.tables+4096))[0]);
    }
    assert(lemon_gpu_user_map(many,513,false,&iova));
    uint32_t tail;assert(lemon_gpu_user_map(pages,2,false,&tail));
    assert(lemon_gpu_user_unmap(iova,513));
    ib.iova=iova;ib.dwords=4;
    assert(!lemon_gpu_user_submit(&ib,1,&fence)); /* unmapped hole below high water */
    assert(lemon_gpu_user_map(pages,2,true,&iova) && iova==LEMON_GPU_USER_VA);
    assert((((uint64_t *)(lu.tables+4096))[0]>>6&3)==3);
    assert(lemon_gpu_user_unmap(iova,2));
    assert(!lemon_gpu_user_unmap(tail+1,2) && !lu.stopped);
    assert(!lemon_gpu_user_unmap(LEMON_GPU_USER_VA-4096,1));
    assert(!lemon_gpu_user_unmap(tail,LEMON_GPU_USER_SIZE/4096));
    assert(!lemon_gpu_user_unmap(iova,2)); /* double unmap */
    assert(lemon_gpu_user_unmap(tail,2) && !lu.pages);
    assert(lemon_gpu_user_map(pages,2,false,&iova));tlbOk=false;
    assert(!lemon_gpu_user_unmap(iova,2) && lu.stopped);
    tlbOk=true;assert(!lemon_gpu_user_map(pages,2,false,&tail));
    setup(0);assert(lemon_gpu_user_init());
    assert(lemon_gpu_user_map(pages,2,false,&iova));
    uint64_t saved=((uint64_t *)(lu.tables+4096))[0];
    rptr=(lc.wptr+1)&1023;
    assert(!lemon_gpu_user_unmap(iova,2) && lu.stopped);
    assert(((uint64_t *)(lu.tables+4096))[0]==saved); /* no PTE change while busy */
    for(unsigned failure=1;failure<=3;failure++){
        setup(failure);if(failure==3)tlbOk=false;
        assert(!lemon_gpu_user_init());if(failure==2)assert(!tables);if(failure==3)assert(tables && lu.stopped);
    }
    for(unsigned failure=4;failure<=5;failure++){
        setup(0);assert(lemon_gpu_user_init());pages[0]=dataPA;pages[1]=dataPA+4096;
        assert(lemon_gpu_user_map(pages,2,false,&iova));mode=failure;
        assert(!lemon_gpu_user_submit(&ib,1,&fence) && lu.stopped && tables && delays==10000);
        before=submitted;assert(!lemon_gpu_user_submit(&ib,1,&fence) && submitted==before);
    }
    setup(0);assert(lemon_gpu_user_init());tlbOk=false;
    assert(!lemon_gpu_user_map(pages,1,false,&iova) && lu.stopped && lu.pages==1 && tables);
    free((void*)lc.memory);free(tables);
    puts("PASS: actual user table/ring code, independent4KiB walk+PM4 model,80 indirect writes with wrap/fences, bounds, allocation/TLB/timeout/fence failure and retention; MODEL ONLY");
}
'''
with tempfile.TemporaryDirectory() as temporary:
    root=Path(temporary)
    (root/'test.c').write_text(header+mock+packet+core+model)
    subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-fsanitize=address,undefined',str(root/'test.c'),'-o',str(root/'test')],check=True)
    subprocess.run([str(root/'test')],check=True)

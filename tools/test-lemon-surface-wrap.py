"""Exercise actual wrap geometry and pin/quota cleanup with memory-descriptor doubles."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--xnu', type=Path, required=True)
source = (parser.parse_args().xnu / 'iokit/Kernel/arm/SweetSurface.cpp').read_text()
begin = source.index('struct sweet_surface_wrap_request {')
end = source.index('\nIOReturn\nIOSurfaceRootUserClient::wrapClientImage', begin)
helpers = source[begin:end]
assert 'case kSweetSurfaceWrapClientImage:\n\t\treturn wrapClientImage(args);' in source
assert 'memory->complete();' in source and 'if (wrapped || OSDynamicCast' in source

model = r'''
#include <cassert>
#include <cstdint>
#include <climits>
#include <cstddef>
#define SWEET_SURFACE_MAX_ALLOC (256u<<20)
#define SWEET_SURFACE_MAX_DIM 16384
#define SWEET_SURFACE_WIRED_MAX (1536ull<<20)
typedef int IOReturn;
typedef int64_t SInt64;
typedef void *task_t;
enum { kIOReturnSuccess=0, kIOReturnNoMemory=1, kIOReturnVMError=2,
       kIODirectionOut=4, kIODirectionInOut=8, kIOMapDefaultCache=16, kIOMapReadOnly=32 };
static uint64_t sweet_surface_wired;
static SInt64 OSAddAtomic64(SInt64 delta,volatile SInt64 *value)
{ SInt64 before=*value;*value+=delta;return before; }
static unsigned attempts,prepared,live;
static bool allow_rw,allow_ro;
struct IOMemoryDescriptor {
    bool ro;
    static IOMemoryDescriptor *withAddressRange(uint64_t a,uint32_t size,int direction,task_t task) {
        assert(a==0x1007 && size==228 && task==(void *)1);attempts++;
        bool ro=direction==kIODirectionOut;
        assert(ro || direction==kIODirectionInOut);
        live++;return new IOMemoryDescriptor{ro};
    }
    int prepare() { prepared++;return (ro?allow_ro:allow_rw)?0:99; }
    void release() { live--;delete this; }
};
#define OSSafeReleaseNULL(p) do { (p)->release();(p)=nullptr; } while(0)
struct SweetSurface { IOMemoryDescriptor *memory=nullptr;bool wrapped=false;unsigned mapCache=0; };
''' + helpers + r'''
int main()
{
    sweet_surface_wrap_request good={0x1007,17,3,0x42475241,4,80,228};
    assert(sweet_surface_wrap_valid(good));
    auto bad=good;bad.size=227;assert(!sweet_surface_wrap_valid(bad));
    bad=good;bad.bpr=67;assert(!sweet_surface_wrap_valid(bad));
    bad=good;bad.address=UINT64_MAX-100;assert(!sweet_surface_wrap_valid(bad));
    bad=good;bad.address=0;assert(!sweet_surface_wrap_valid(bad));
    bad=good;bad.width=16385;assert(!sweet_surface_wrap_valid(bad));
    bad=good;bad.height=0;assert(!sweet_surface_wrap_valid(bad));
    bad=good;bad.bpe=0;assert(!sweet_surface_wrap_valid(bad));
    bad=good;bad.bpe=65;assert(!sweet_surface_wrap_valid(bad));
    bad=good;bad.bpr=UINT32_MAX;assert(!sweet_surface_wrap_valid(bad));
    bad=good;bad.size=SWEET_SURFACE_MAX_ALLOC+1;assert(!sweet_surface_wrap_valid(bad));
    allow_rw=true;SweetSurface rw;
    assert(!sweet_surface_wrap_range(&rw,0x1007,228,(void *)1));
    assert(rw.wrapped && rw.memory && !(rw.mapCache&kIOMapReadOnly));
    assert(sweet_surface_wired==228 && live==1 && attempts==1);
    rw.memory->release();sweet_surface_wired-=228;
    allow_rw=false;allow_ro=true;SweetSurface ro;attempts=prepared=0;
    assert(!sweet_surface_wrap_range(&ro,0x1007,228,(void *)1));
    assert(ro.wrapped && (ro.mapCache&kIOMapReadOnly));
    assert(attempts==2 && prepared==2 && live==1 && sweet_surface_wired==228);
    ro.memory->release();sweet_surface_wired-=228;
    allow_ro=false;SweetSurface fail;attempts=prepared=0;
    assert(sweet_surface_wrap_range(&fail,0x1007,228,(void *)1)==kIOReturnVMError);
    assert(!fail.wrapped && !fail.memory && !live && !sweet_surface_wired);
    assert(attempts==2 && prepared==2);
    sweet_surface_wired=SWEET_SURFACE_WIRED_MAX-227;attempts=0;
    assert(sweet_surface_wrap_range(&fail,0x1007,228,(void *)1)==kIOReturnNoMemory);
    assert(!attempts && sweet_surface_wired==SWEET_SURFACE_WIRED_MAX-227);
}
'''
with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / 'test.cpp').write_text(model)
    subprocess.run(['c++', '-std=c++14', '-Wall', '-Wextra', '-Werror', '-fsanitize=address,undefined',
                    str(root / 'test.cpp'), '-o', str(root / 'test')], check=True)
    subprocess.run([str(root / 'test')], check=True)
print('PASS: actual wrap bounds/overflow/short final row; RW/RO pinning, failures and quota rollback; host model only')

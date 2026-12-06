"""Exercise the actual freedreno pipe constructor with allocation/map failures."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('mesa', type=Path)
source = (parser.parse_args().mesa / 'src/freedreno/drm/freedreno_pipe.c').read_text()
function = re.search(r'struct fd_pipe \*\nfd_pipe_new2\(.*?\n}', source, re.S).group()
code = r'''
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#define ERROR_MSG(...) do {} while(0)
#define FD_PIPE_MAX 2
#define FD_VERSION_SUBMIT_QUEUES 1
#define FD_GPU_ID 1
#define FD_CHIP_ID 2
#define FD_BO_CACHED_COHERENT 1
#define _FD_BO_NOSYNC 128
#define NO_CACHE 1
#define p_atomic_set(p,v) (*(p)=(v))
enum fd_pipe_id { FD_PIPE_3D=0 };
struct fd_device;
struct fd_pipe;
struct fd_dev_id { uint32_t gpu_id;uint64_t chip_id; };
struct control { uint32_t fence; };
struct fd_bo { unsigned bo_reuse; };
struct fd_pipe_funcs { void (*destroy)(struct fd_pipe *); };
struct fd_device_funcs { struct fd_pipe *(*pipe_new)(struct fd_device *,enum fd_pipe_id,uint32_t); };
struct fd_device { const struct fd_device_funcs *funcs; };
struct fd_pipe {
    struct fd_device *dev;enum fd_pipe_id id;unsigned refcnt,gen;
    struct fd_dev_id dev_id;bool is_64bit;
    struct fd_bo *control_mem;struct control *control;const struct fd_pipe_funcs *funcs;
};
static unsigned failure,destroyed,deleted,mapped;
static struct fd_pipe instance;
static struct fd_bo buffer;
static struct control memory;
static void destroy(struct fd_pipe *p) { assert(p==&instance);destroyed++; }
static const struct fd_pipe_funcs methods={destroy};
static struct fd_pipe *new_pipe(struct fd_device *d,enum fd_pipe_id id,uint32_t prio)
{ (void)d;(void)id;(void)prio;memset(&instance,0,sizeof(instance));instance.funcs=&methods;return &instance; }
static unsigned fd_device_version(struct fd_device *d) { (void)d;return 1; }
static void fd_pipe_get_param(struct fd_pipe *p,unsigned id,uint64_t *v)
{ (void)p;*v=id==FD_GPU_ID?610:0x06010000; }
static bool fd_dev_is_supported(struct fd_dev_id *id) { return id->gpu_id==610; }
static unsigned fd_dev_gen(struct fd_dev_id *id) { (void)id;return 6; }
static bool fd_dev_64b(struct fd_dev_id *id) { (void)id;return true; }
static struct fd_bo *fd_bo_new(struct fd_device *d,unsigned size,unsigned flags,const char *name)
{ (void)d;assert(size==sizeof(memory) && flags==129 && !strcmp(name,"pipe-control"));return failure==1?NULL:&buffer; }
static void *fd_bo_map(struct fd_bo *b) { assert(b==&buffer);mapped++;return failure==2?NULL:&memory; }
static void fd_bo_del(struct fd_bo *b) { assert(b==&buffer);deleted++; }
''' + function + r'''
int main(void)
{
    static const struct fd_device_funcs funcs={new_pipe};struct fd_device dev={&funcs};
    failure=1;assert(!fd_pipe_new2(&dev,FD_PIPE_3D,1));
    assert(destroyed==1 && deleted==0 && mapped==0);
    failure=2;assert(!fd_pipe_new2(&dev,FD_PIPE_3D,1));
    assert(destroyed==2 && deleted==1 && mapped==1);
    failure=0;memory.fence=99;
    assert(fd_pipe_new2(&dev,FD_PIPE_3D,1)==&instance);
    assert(!memory.fence && buffer.bo_reuse==NO_CACHE && mapped==2);
    assert(destroyed==2 && deleted==1);
}
'''
with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / 'test.c').write_text(code)
    subprocess.run(['cc', '-std=c11', '-Wall', '-Wextra', '-Werror', '-fsanitize=address,undefined',
                    str(root / 'test.c'), '-o', str(root / 'test')], check=True)
    subprocess.run([str(root / 'test')], check=True)
print('PASS: actual pipe constructor fails cleanly on NULL BO and map failure; host doubles')

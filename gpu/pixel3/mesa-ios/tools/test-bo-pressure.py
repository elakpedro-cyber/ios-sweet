"""Exercise actual Mesa BO allocation retry and both idle-cache purges."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('mesa', type=Path)
root = parser.parse_args().mesa
bo = (root / 'src/freedreno/drm/freedreno_bo.c').read_text()
device = (root / 'src/freedreno/drm/freedreno_device.c').read_text()
allocate = re.search(r'static struct fd_bo \*\nbo_new\(.*?\n}', bo, re.S).group()
purge = re.search(r'void\nfd_device_purge\(.*?\n}', device, re.S).group()
model = r'''
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stddef.h>
#define FD_BO_HEAP_BLOCK_SIZE 4096
#define _FD_BO_HINTS 0
#define FD_BO_CACHED_COHERENT 8
#define RING_FLAGS 128
#define FD_ALLOC_NONE 0
#define FD_ALLOC_ACTIVE 1
static unsigned calls,cleaned,inserted,logged,mode,locked;
static int table_lock;
struct fd_bo { uint32_t handle,alloc_flags; };
struct fd_bo_cache { unsigned idle; };
struct fd_device;
struct funcs { struct fd_bo *(*bo_new)(struct fd_device *,uint32_t,uint32_t); };
struct fd_device {
    void *default_heap,*ring_heap,*handle_table;
    bool has_cached_coherent;
    struct fd_bo_cache bo_cache,ring_cache;
    const struct funcs *funcs;
};
static struct fd_bo result={42,0};
static struct fd_bo *fd_bo_heap_alloc(void *h,uint32_t size,uint32_t flags)
{ (void)h;(void)size;(void)flags;return NULL; }
static struct fd_bo *fd_bo_cache_alloc(struct fd_bo_cache *c,uint32_t *s,uint32_t flags)
{ (void)c;(void)s;(void)flags;return mode==3?&result:NULL; }
static void simple_mtx_lock(int *p) { assert(p==&table_lock && !locked);locked=1; }
static void simple_mtx_unlock(int *p) { assert(p==&table_lock && locked);locked=0; }
static void _mesa_hash_table_insert(void *table,const uint32_t *key,struct fd_bo *b)
{ (void)table;assert(locked && *key==42 && b==&result);inserted++; }
static void fd_alloc_log(struct fd_bo *b,int from,int to)
{ assert(b==&result && from==0 && to==1);logged++; }
static void fd_bo_cache_cleanup(struct fd_bo_cache *c,long time)
{ assert(!locked && time==0);c->idle=0;cleaned++; }
static struct fd_bo *create(struct fd_device *d,uint32_t size,uint32_t flags)
{ (void)d;assert(size==16384 && flags==0);calls++;return (mode==1 || (mode==2 && calls==1))?NULL:&result; }
''' + purge + allocate + r'''
static void reset(unsigned failure)
{ calls=cleaned=inserted=logged=locked=0;mode=failure; }
int main(void)
{
    static const struct funcs funcs={create};struct fd_device dev={0};dev.funcs=&funcs;
    reset(0);assert(bo_new(&dev,16384,8,&dev.bo_cache)==&result);
    assert(calls==1 && !cleaned && inserted==1 && logged==1);
    reset(2);dev.bo_cache.idle=4;dev.ring_cache.idle=3;
    assert(bo_new(&dev,16384,0,&dev.bo_cache)==&result);
    assert(calls==2 && cleaned==2 && !dev.bo_cache.idle && !dev.ring_cache.idle && inserted==1);
    reset(1);assert(!bo_new(&dev,16384,0,&dev.bo_cache));
    assert(calls==2 && cleaned==2 && !inserted && !logged && !locked);
    reset(3);assert(bo_new(&dev,16384,0,&dev.bo_cache)==&result);
    assert(!calls && !cleaned && !inserted);
}
'''
with tempfile.TemporaryDirectory() as folder:
    out = Path(folder)
    (out / 'test.c').write_text(model)
    subprocess.run(['cc', '-std=c11', '-Wall', '-Wextra', '-Werror', '-fsanitize=address,undefined',
                    str(out / 'test.c'), '-o', str(out / 'test')], check=True)
    subprocess.run([str(out / 'test')], check=True)
print('PASS: actual allocation purges both idle caches outside table lock and retries once; persistent OOM returns NULL')

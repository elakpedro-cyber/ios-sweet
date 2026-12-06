"""Exercise the actual PM6125 reader and debounced HID edges without hardware writes."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--xnu', type=Path, required=True)
args = parser.parse_args()
source = (args.xnu / 'bsd/dev/sweet_keys.c').read_text()
source = re.sub(r'^#include <[^>]+>\n', '', source, flags=re.M)
header = r'''
#include <stdbool.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
#include <assert.h>
#define ARM64_BOARD_CONFIG_SWEET 1
#define LEMON_4K 1
#define NSEC_PER_MSEC 1000000
#define THREAD_UNINT 0
#define THREAD_CONTINUE_NULL NULL
#define KERN_SUCCESS 0
typedef uintptr_t vm_offset_t, vm_size_t;
typedef void *thread_t;
typedef int wait_result_t, kern_return_t;
static unsigned delays, threads, events, mode;
static int event_key[32], event_down[32];
static uint32_t core[0x2000/4], cfg[0x1000/4], obs[0x10000/4];
static void delay(unsigned n) { assert(n==1); delays++; }
static void clock_interval_to_deadline(unsigned n,unsigned unit,uint64_t *out)
{ assert(n==20 && unit==NSEC_PER_MSEC); *out=1; }
static int assert_wait_deadline(void *p,int state,uint64_t time)
{ (void)p; (void)state; (void)time; return 0; }
static void thread_block(void *p) { (void)p; }
static void thread_deallocate(thread_t p) { (void)p; }
static int kernel_thread_start(void (*fn)(void *,int),void *arg,thread_t *out)
{ (void)fn; (void)arg; threads++; *out=(void *)1; return 0; }
static int PE_parse_boot_argn(const char *n,void *v,unsigned size)
{ (void)v; assert(!strcmp(n,"sweetkeys") && size==sizeof(int)); return 0; }
'''

# Syntax-check the complete source including both board profiles and ARM barriers.
syntax_header = header[:header.index('static unsigned')] + r'''
extern void delay(unsigned), clock_interval_to_deadline(unsigned,unsigned,uint64_t *);
extern int assert_wait_deadline(void *,int,uint64_t);
extern void thread_block(void *), thread_deallocate(thread_t);
extern int kernel_thread_start(void (*)(void *,int),void *,thread_t *);
extern int PE_parse_boot_argn(const char *,void *,unsigned);
'''
with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    syntax = root / 'syntax.c'
    for lemon in (True, False):
        syntax.write_text((syntax_header if lemon else syntax_header.replace('#define LEMON_4K 1', '')) + source)
        subprocess.run(['cc', '-std=c11', '-fsyntax-only', '-Wall', '-Wextra', '-Werror', str(syntax)], check=True)

    start = source.index('static uint32_t\nkeys_rd(')
    end = source.index('\n}\n', start) + 3
    reader = r'''
static uint32_t keys_rd(vm_offset_t base,uint32_t off)
{
    if(base==keys_core) { assert(off<sizeof(core)); return core[off/4]; }
    if(base==keys_cnfg) { assert(off<sizeof(cfg)); return cfg[off/4]; }
    assert(base==keys_obs && off<sizeof(obs));
    unsigned lane=off/0x80, reg=off%0x80;
    uint32_t command=obs[lane*0x80/4];
    assert((command & ~0xff0u)==(1u<<27)); /* EXT_READL, BC=0 only */
    unsigned addr=(command>>4)&255;
    if(reg==8) return mode==2?0:mode==1?3:1;
    assert(reg==0x18);
    if(lane==keys_pon_apid) { assert(addr==0x10); return 0; }
    assert(lane==keys_gpio_apid);
    switch(addr) { case 0x10:return 1; case 0x40:return 0;
                  case 0x46:return 0x80; case 5:return 0x10; }
    assert(0); return 0;
}
'''
    model = source[:start] + reader + source[end:]
    model = re.sub(r'^\s*__asm__ volatile\([^\n]*\);', '', model, flags=re.M)
    tests = r'''
vm_offset_t ml_io_map(vm_offset_t pa,vm_size_t size)
{
    switch(pa) {
    case 0x01c40000:assert(size==0x2000);return (uintptr_t)core;
    case 0x01c0a000:assert(size==0x1000);return (uintptr_t)cfg;
    case 0x03e00000:assert(size==0x10000);return (uintptr_t)obs;
    }
    assert(0);return 0;
}
void sweet_hid_key(int key,int down)
{ assert(events<32);event_key[events]=key;event_down[events++]=down; }
int main(void)
{
    core[0]=0x50010000;core[1]=3;
    core[(0x900+4)/4]=0x008<<8;
    core[(0x900+8)/4]=0x0c4<<8;
    sweet_keys_init();
    assert(threads==1 && keys_pon_apid==1 && keys_gpio_apid==2);
    sweet_keys_init();assert(threads==1);
    assert(KEYS_PON_RT==0x0810 && KEYS_GPIO_RT==0xc410);
    keys_report(0,true,1,true);keys_report(0,true,1,true);assert(!events);
    keys_report(1,true,1,true);keys_report(0,true,1,true);assert(!events); /* bounce */
    keys_report(1,true,1,true);keys_report(1,true,1,true);
    assert(events==1 && event_key[0]==0 && event_down[0]==1);
    for(int i=0;i<100;i++) { keys_report(1,true,1,true); }
    assert(events==1);
    keys_report(0,false,1,true);keys_report(0,false,1,true);assert(events==1);
    keys_report(0,true,1,true);assert(events==1);
    keys_report(0,true,1,true);assert(events==2 && !event_down[1]);
    keys_report(2,true,0,true);keys_report(2,true,0,true);
    assert(events==4 && event_key[2]==1 && event_key[3]==2);
    keys_report(0,true,1,true);keys_report(0,true,1,true);assert(events==6);
    uint8_t out=0xa5;
    assert(!keys_read(KEYS_NO_APID,0x810,&out));
    assert(!keys_read(512,0x810,&out));
    assert(!keys_read(keys_pon_apid,0x810,NULL));
    assert(!keys_read(keys_pon_apid,0x85a,&out)); /* no reset registers */
    assert(!keys_read(keys_gpio_apid,0xc110,&out)); /* donor GPIO forbidden */
    mode=1;assert(!keys_read(keys_pon_apid,0x810,&out) && out==0xa5);
    mode=0;assert(keys_read(keys_pon_apid,0x810,&out) && out==0);
    mode=2;out=0xa5;assert(!keys_read(keys_pon_apid,0x810,&out));
    assert(delays==1000 && out==0xa5 && keys_poisoned[keys_pon_apid]);
    obs[keys_pon_apid*0x80/4]=0xdeadbeef;mode=0;
    assert(!keys_read(keys_pon_apid,0x810,&out));
    assert(obs[keys_pon_apid*0x80/4]==0xdeadbeef && delays==1000);
    assert(keys_read(keys_gpio_apid,0xc410,&out) && out==1);
    puts("PASS: PM6125 addresses, read-only commands, timeout quarantine, independent debounced key edges");
}
'''
    (root / 'test.c').write_text(header + model + tests)
    subprocess.run(['cc', '-std=c11', '-Wall', '-Wextra', '-Werror', '-fsanitize=address,undefined',
                    str(root / 'test.c'), '-o', str(root / 'test')], check=True)
    subprocess.run([str(root / 'test')], check=True)

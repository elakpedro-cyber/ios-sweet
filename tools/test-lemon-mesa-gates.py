"""Check actual opt-in exec/policy fragments and per-boot renderer gate."""
from pathlib import Path
import argparse
import re
import subprocess
import tempfile

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--xnu',type=Path,required=True)
tree=parser.parse_args().xnu
repo=Path(__file__).resolve().parents[1]
source=(tree/'bsd/kern/sweet_amfi.c').read_text()
policy=re.search(r'static int\nlemon_mesa_dyld_policy\(.*?\n}',source,re.S).group()
source=(tree/'bsd/kern/kern_exec.c').read_text()
start=source.index('\t/* Explicitly opted-in local renderer;')
environment=source[start:source.index('#endif',start)]
source=(repo/'gpu/pixel3/eagl-ios/src/blueeagl.c').read_text()
gate=re.search(r'static int\nlemon_tests_passed\(.*?\n}',source,re.S).group()
header=r'''
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <errno.h>
#include <fcntl.h>
#include <unistd.h>
#define MAXCOMLEN 16
#ifndef ENOPOLICY
#define ENOPOLICY 103
#endif
#define TRUE 1
#define UIO_SYSSPACE 1
#define CAST_USER_ADDR_T(p) ((uint64_t)(uintptr_t)(p))
typedef uint64_t user_addr_t;
struct proc{int pid;};
static int enabled,ci,exists,deny,putNames;
static const char *process="backboardd";
static uint64_t answer;
static struct{uint64_t input,output;} input;
static int PE_parse_boot_argn(const char *n,void *out,unsigned size){assert(size==4);if(!strcmp(n,"lemonci")){*(int*)out=ci;return ci!=0;}assert(!strcmp(n,"lemonmesa"));*(int*)out=enabled;return exists;}
static int proc_pid(struct proc *p){return p->pid;}
static void proc_name(int pid,char *out,unsigned size){assert(pid==1);snprintf(out,size,"%s",process);}
static int copyin(uint64_t address,void *out,unsigned size){if(deny || address!=(uintptr_t)&input)return EFAULT;memcpy(out,&input,size);return 0;}
static int copyout(const void *src,uint64_t address,unsigned size){if(deny || address!=(uintptr_t)&answer)return EFAULT;memcpy(&answer,src,size);return 0;}
static const char *vnode_getname(void *p){return p;}
static void vnode_putname(const char *name){assert(name==process);putNames++;}
struct image_params{void *ip_vp;unsigned ip_argspace,ip_envc;};
static char saved[128];
static int exec_add_user_string(struct image_params *p,uint64_t address,int space,int ncargs){(void)p;assert(space==1 && ncargs);snprintf(saved,sizeof(saved),"%s",(char*)(uintptr_t)address);return deny?E2BIG:0;}
static int sysctlbyname(const char *name,void *out,size_t *size,void *in,size_t count){assert(!strcmp(name,"kern.bootsessionuuid") && !in && !count);snprintf(out,*size,"boot-A");return deny?1:0;}
'''
test=r'''
static int inject(struct image_params *imgp){int error=0;unsigned new_ptr_size=8;
/* ENVIRONMENT */
bad:return error;
}
int main(void){
    struct proc p={1};input.output=(uintptr_t)&answer;
    assert(lemon_mesa_dyld_policy(&p,90,(uintptr_t)&input)==ENOPOLICY);
    exists=1;enabled=2;assert(lemon_mesa_dyld_policy(&p,90,(uintptr_t)&input)==ENOPOLICY);
    enabled=1;assert(lemon_mesa_dyld_policy(&p,89,(uintptr_t)&input)==ENOPOLICY);
    const char *names[]={"backboardd","eagl-test","gles-triangle","lemon-gpu-smoke"};
    for(unsigned i=0;i<4;i++){process=names[i];answer=0;assert(!lemon_mesa_dyld_policy(&p,90,(uintptr_t)&input) && answer==0x73);}
    process="SpringBoard";assert(lemon_mesa_dyld_policy(&p,90,(uintptr_t)&input)==ENOPOLICY);
    process="backboardd";deny=1;assert(lemon_mesa_dyld_policy(&p,90,(uintptr_t)&input)==EFAULT);deny=0;
    struct image_params image={(void*)process,1024,0};
    assert(!inject(&image) && image.ip_envc==1 && image.ip_argspace==1016 && !strcmp(saved,"DYLD_INSERT_LIBRARIES=/usr/lib/blueeagl.dylib"));
    image.ip_argspace=7;assert(inject(&image)==E2BIG);
    process="SpringBoard";image.ip_vp=(void*)process;image.ip_argspace=1024;image.ip_envc=0;
    assert(!inject(&image) && !image.ip_envc);
    enabled=0;process="backboardd";image.ip_vp=(void*)process;assert(!inject(&image) && !image.ip_envc);
    process="SpringBoard";image.ip_vp=(void*)process;ci=2;
    assert(lemon_mesa_dyld_policy(&p,90,(uintptr_t)&input)==ENOPOLICY);
    assert(!inject(&image) && !image.ip_envc);
    ci=1;assert(!lemon_mesa_dyld_policy(&p,90,(uintptr_t)&input) && answer==0x73);
    assert(!inject(&image) && image.ip_envc==1 && !strcmp(saved,"DYLD_INSERT_LIBRARIES=/usr/lib/lemon-ci-fallback.dylib"));
    process="lemon-ci-test";assert(!lemon_mesa_dyld_policy(&p,90,(uintptr_t)&input));
    process="unrelated";assert(lemon_mesa_dyld_policy(&p,90,(uintptr_t)&input)==ENOPOLICY);
    ci=0;
    unlink(LEMON_READY_FILE);assert(!lemon_tests_passed());
    FILE *f=fopen(LEMON_READY_FILE,"w");assert(f);fputs("boot-OLD\n",f);fclose(f);assert(!lemon_tests_passed());
    f=fopen(LEMON_READY_FILE,"w");assert(f);fputs("boot-A\n",f);fclose(f);assert(lemon_tests_passed());
    deny=1;assert(!lemon_tests_passed());unlink(LEMON_READY_FILE);
    puts("PASS: actual named-process dyld policy, bounded opt-in exec environment, same-boot marker gate; no runtime dyld/Mesa test");
}
'''
with tempfile.TemporaryDirectory() as temporary:
    root=Path(temporary)
    program=header+'\n#define LEMON_READY_FILE "'+str(root/'ready')+'"\n'+policy+gate+test.replace('/* ENVIRONMENT */',environment)
    (root/'test.c').write_text(program)
    subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-fsanitize=address,undefined',str(root/'test.c'),'-o',str(root/'test')],check=True)
    subprocess.run([str(root/'test')],check=True)


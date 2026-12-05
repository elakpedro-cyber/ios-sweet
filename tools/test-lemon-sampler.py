"""Exercise the actual sampler's selection and bounded schedule."""
import argparse
from pathlib import Path
import subprocess
import tempfile

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--xnu',type=Path,required=True)
tree=parser.parse_args().xnu
source=(tree/'bsd/dev/sweet_sample.c').read_text()
body=source[source.index('static char sweet_sample_names'):source.index('\nvoid\nsweet_sample_start')]
header=r'''
#include <assert.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>
#ifndef __unused
#define __unused __attribute__((unused))
#endif
#define PZERO 0
#define PROC_ALLPROCLIST 1
#define PROC_NOWAITTRANS 4
#define PROC_RETURNED 0
#define TASK_NULL NULL
typedef int wait_result_t;
struct proc { char p_comm[17]; int pid; };
typedef struct proc *proc_t;
typedef void *task_t;
static int hz=100,cycles,samples,ticks,references;
static const char *names="lemon-gpu-check,lemon-gpu-smoke";
static struct proc processes[]={{"lemon-gpu-check",1},{"lemon-gpu-smoke",2},{"unrelated",3}};
#define strlcpy sampler_strlcpy
static size_t sampler_strlcpy(char *out,const char *in,size_t size){size_t n=strlen(in);snprintf(out,size,"%s",in);return n;}
static int PE_parse_boot_argn(const char *n,void *out,unsigned size){assert(!strcmp(n,"sweetsample"));if(!names)return 0;strlcpy(out,names,size);return 1;}
static int proc_pid(proc_t p){return p->pid;}
static task_t proc_task(proc_t p){return p;}
static void proc_lock(proc_t p){assert(p);}
static void proc_unlock(proc_t p){assert(p);}
static void task_reference(task_t task){assert(task);references++;}
static void task_deallocate(task_t task){assert(task && references>0);references--;}
static int tsleep(void *channel,int priority,const char *label,int timeout){assert(channel && !priority && !strcmp(label,"sweetsmp"));ticks+=timeout;return 0;}
static void sweet_sample_task(const char *name,int pid,task_t task){assert(references==1 && (pid==1 || pid==2) && task==&processes[pid-1] && !strcmp(name,processes[pid-1].p_comm));samples++;}
static void proc_iterate(unsigned flags,int (*callback)(proc_t,void*),void *arg,int (*filter)(proc_t,void*),void *filterarg){
    assert(flags==(PROC_ALLPROCLIST|PROC_NOWAITTRANS) && filter);cycles++;
    for(unsigned i=0;i<3;i++)if(filter(&processes[i],filterarg))callback(&processes[i],arg);
}
'''
test=r'''
int main(void){
    sweet_sample_thread(NULL,0);
    assert(cycles==6 && samples==12 && ticks==(45+6*30)*hz && !references);
    assert(!sweet_sample_wanted("lemon-gpu") && !sweet_sample_wanted("unrelated"));
    names="-";cycles=samples=ticks=0;sweet_sample_thread(NULL,0);
    assert(!cycles && !samples && !ticks);
    names=NULL;sweet_sample_thread(NULL,0);
    assert(sweet_sample_wanted("SpringBoard") && sweet_sample_wanted("backboardd"));
    puts("PASS: targeted prefilter, no global transition waits, bounded samples, disabled/default modes");
}
'''
with tempfile.TemporaryDirectory() as directory:
    root=Path(directory)
    (root/'test.c').write_text(header+body+test)
    subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-fsanitize=address,undefined',str(root/'test.c'),'-o',str(root/'test')],check=True)
    subprocess.run([str(root/'test')],check=True)

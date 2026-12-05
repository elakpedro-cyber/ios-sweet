"""Check the actual opt-in lifecycle trace gate and its kernel hook placement."""
import argparse
from pathlib import Path
import subprocess
import tempfile

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--xnu',type=Path,required=True)
tree=parser.parse_args().xnu
header=(tree/'bsd/sys/lemon_gpu_trace.h').read_text()
exec_source=(tree/'bsd/kern/kern_exec.c').read_text()
spawn=exec_source[exec_source.index('int\nposix_spawn(proc_t ap,'):exec_source.index('\n/*\n * proc_exec_switch_task')]
for stage in ('enter','fork-begin','fork-end','child-ready','activate-begin','activate-end','signature-begin','signature-end','return'):
    assert spawn.count('LEMON_SPAWN_TRACE("'+stage+'",')==1,stage
assert spawn.index('LEMON_SPAWN_TRACE("fork-begin"') < spawn.index('error = fork1(') < spawn.index('LEMON_SPAWN_TRACE("fork-end"')
assert spawn.index('LEMON_SPAWN_TRACE("activate-begin"') < spawn.index('error = exec_activate_image(') < spawn.index('LEMON_SPAWN_TRACE("activate-end"')
exit_source=(tree/'bsd/kern/kern_exit.c').read_text()
assert 'LEMON EXIT:' in exit_source and 'exit_reason->osr_namespace' in exit_source and 'exit_reason->osr_code' in exit_source
prefix=r'''
#include <assert.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>
struct proc { char p_comm[17]; };
typedef struct proc *proc_t;
static int enabled,present;
static int PE_parse_boot_argn(const char *name,void *out,unsigned size) {
    assert(!strcmp(name,"lemongputrace") && size==sizeof(int));
    *(int *)out=enabled;return present;
}
'''
main=r'''
int main(void) {
    struct proc p={"lemon-gpu-check"};
    assert(!lemon_gpu_trace_wanted(&p));
    present=1;assert(!lemon_gpu_trace_wanted(&p));
    enabled=2;assert(!lemon_gpu_trace_wanted(&p));
    enabled=1;assert(lemon_gpu_trace_wanted(&p));
    assert(!lemon_gpu_trace_wanted(NULL));
    const char *names[]={"lemon-gpu-smoke","gles-triangle","eagl-test","lemon-ci-test"};
    for(unsigned i=0;i<4;i++){snprintf(p.p_comm,sizeof(p.p_comm),"%s",names[i]);assert(lemon_gpu_trace_wanted(&p));}
    snprintf(p.p_comm,sizeof(p.p_comm),"%s","launchd");assert(!lemon_gpu_trace_wanted(&p));
    snprintf(p.p_comm,sizeof(p.p_comm),"%s","lemon-gpu");assert(!lemon_gpu_trace_wanted(&p));
    int lemon_caller=80,lemon_child=196;bool lemon_trace=false;
    int evaluated=0;LEMON_SPAWN_TRACE("disabled",++evaluated);assert(!evaluated);
    lemon_trace=true;LEMON_SPAWN_TRACE("enabled",0);
    puts("PASS: explicit opt-in, exact names, disabled no-op and kernel lifecycle hooks");
}
'''
with tempfile.TemporaryDirectory() as directory:
    root=Path(directory);source=root/'test.c';binary=root/'test'
    source.write_text(prefix+header+main)
    subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-fsanitize=address,undefined',
        '-DARM64_BOARD_CONFIG_SWEET','-DLEMON_4K',str(source),'-o',str(binary)],check=True)
    subprocess.run([str(binary)],check=True)
    source.write_text('#include <stdio.h>\n'+header+'int main(void){LEMON_SPAWN_TRACE("off",undeclared_argument);return 0;}\n')
    subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror',str(source),'-o',str(binary)],check=True)
    subprocess.run([str(binary)],check=True)
    print('PASS: non-Lemon build has no trace dependencies')

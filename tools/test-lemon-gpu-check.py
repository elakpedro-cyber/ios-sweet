"""Exercise the runner's actual process-control code without a GPU."""
from pathlib import Path
import subprocess
import sys
import tempfile

repo = Path(__file__).resolve().parents[1]
source = (repo / 'gpu/lemon-gpu-check.c').read_text()
functions = source[source.index('static void logmsg('):source.index('int main(void)')]
headers = '''#define _DARWIN_C_SOURCE 1
#define _POSIX_C_SOURCE 200809L
#include <sys/wait.h>
#include <assert.h>
#include <spawn.h>
#include <signal.h>
#include <stdio.h>
#include <string.h>
#include <stdarg.h>
#include <errno.h>
#include <unistd.h>
#include <stdint.h>
#include <stdbool.h>
#include <time.h>
#ifdef __APPLE__
#include <sys/event.h>
#else
#include <poll.h>
#endif
extern char **environ;
static int restart_mode,restart_signals;
#define TARGET_PID 42424242
static int proc_listpids(uint32_t type,uint32_t info,void *buffer,int bytes){
    assert(type==1 && !info && bytes>=(int)(4*sizeof(int)));
    if(restart_mode==4){errno=EPERM;return -1;}
    if(restart_mode==5)return bytes;
    if(restart_mode==6)return 5;
    int ids[]={1,(int)getpid(),TARGET_PID,TARGET_PID+1};
    memcpy(buffer,ids,sizeof(ids));return sizeof(ids);
}
static int proc_name(int pid,void *buffer,uint32_t bytes){
    return snprintf(buffer,bytes,"%s",restart_mode==1?"other":
        (pid==TARGET_PID || restart_mode==2)?"backboardd":"other");
}
static int proc_pidpath(int pid,void *buffer,uint32_t bytes){
    (void)pid;return snprintf(buffer,bytes,"%s",restart_mode==3?"/usr/bin/other":"/usr/libexec/backboardd");
}
static int test_kill(pid_t pid,int signal){
    if(pid==TARGET_PID){assert(signal==SIGTERM);if(restart_mode==7){errno=EPERM;return -1;}restart_signals++;return 0;}
    return kill(pid,signal);
}
#define kill test_kill
static uint32_t dirty_flags;
static int dirty_get_error,dirty_set_error,dirty_calls;
static bool dirty_ignore_set;
static int proc_get_dirty(pid_t pid,uint32_t *flags) {assert(pid==getpid());*flags=dirty_flags;return dirty_get_error;}
static int proc_set_dirty(pid_t pid,bool dirty) {
    assert(pid==getpid());dirty_calls++;
    if(dirty_set_error)return dirty_set_error;
    if(!dirty_ignore_set){if(dirty)dirty_flags|=4;else dirty_flags&=~4u;}
    return 0;
}
static unsigned log_flushes;
static int counted_fsync(int fd) {log_flushes++;return fsync(fd);}
#define fsync counted_fsync
'''
main = r'''
int main(void) {
    dirty_flags=3;assert(hold_active()==0 && active_held && dirty_flags==7);
    release_active();assert(!active_held && dirty_flags==3 && dirty_calls==2);
    dirty_flags=7;dirty_calls=0;assert(hold_active()==0 && !active_held);
    release_active();assert(!dirty_calls && dirty_flags==7);
    dirty_flags=0;assert(hold_active()==0 && !active_held && !dirty_calls);
    dirty_get_error=EPERM;assert(hold_active()==EPERM);dirty_get_error=0;
    dirty_flags=3;dirty_set_error=EBUSY;assert(hold_active()==EBUSY && !active_held);
    dirty_set_error=EALREADY;dirty_flags=3;assert(hold_active()==EBUSY && !active_held);
    dirty_set_error=0;dirty_ignore_set=true;assert(hold_active()==EBUSY && active_held);
    release_active();dirty_ignore_set=false;
    puts("PASS: own idle-exit assertion, state readback, preserved prior state and API errors");
    assert(restart_backboardd()==0 && restart_signals==1);
    for(restart_mode=1;restart_mode<=7;restart_mode++)assert(restart_backboardd()==1 && restart_signals==1);
    puts("PASS: restart only the unique matching daemon, preserve others, reject failures");
    errno=EAGAIN;logmsg("LEMON GPU CHECK: logger errno preservation test\n");
    if(errno!=EAGAIN || log_flushes!=0)return 1;
    flushlog();if(errno!=EAGAIN || log_flushes!=1)return 1;
    char *ok[]={"/bin/sh","-c","echo CHILD_REACHED; exit 0",NULL};
    char *bad[]={"/bin/sh","-c","exit 7",NULL};
    char *sig[]={"/bin/sh","-c","kill -TERM $$",NULL};
    char *missing[]={"/does-not-exist-lemon-test",NULL};
    char *timeout[]={"/bin/sleep","10",NULL};
    if(run(ok,3)!=0 || run(bad,3)!=1 || run(sig,3)!=1 ||
       run(missing,3)!=1 || run(timeout,1)!=1)return 1;
    for(unsigned i=0;i<24;i++)if(run(ok,3)!=0)return 1;
    if(log_flushes!=59)return 1; /* One explicit flush + two per each of29 stages. */
    logmsg("PASS: disk flushes only at stage boundaries\n");
    while(waitpid(-1,NULL,WNOHANG)>0){}
    logmsg("PASS: success/nonzero/signal/spawn failure/timeout paths\n");
    return 0;
}
'''
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    (root / 'test.c').write_text(headers + functions + main)
    subprocess.run(['cc', '-std=c11', '-Wall', '-Wextra', '-Werror',
                    '-fsanitize=address,undefined', str(root / 'test.c'),
                    '-o', str(root / 'test')], check=True)
    result = subprocess.run([str(root / 'test')], capture_output=True, text=True,
                            check=True, timeout=30)
    print(result.stdout, end='')
    assert 'status=0x700' in result.stdout and 'status=0xf' in result.stdout
    assert 'timed out; sending SIGKILL' in result.stdout
    assert result.stdout.count('CHILD_REACHED') == 25
    assert 'resumed pid=' not in result.stdout
    if sys.platform == 'darwin':
        print('PASS: native Darwin ordinary spawn, fast exits and actual child status')

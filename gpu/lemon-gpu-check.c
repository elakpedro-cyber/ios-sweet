/* Run staged checks once; only then permit the renderer shim in this boot. */
#include <sys/sysctl.h>
#include <sys/wait.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <signal.h>
#include <spawn.h>
#include <errno.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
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
/* XNU libproc ABI, exported by libsystem_kernel on the target iOS build.
 * These functions return an errno value directly, not -1. */
extern int proc_get_dirty(pid_t pid,uint32_t *flags);
extern int proc_set_dirty(pid_t pid,bool dirty);
extern int proc_listpids(uint32_t type,uint32_t typeinfo,void *buffer,int bytes);
extern int proc_name(int pid,void *buffer,uint32_t bytes);
extern int proc_pidpath(int pid,void *buffer,uint32_t bytes);
#define READY "/private/var/run/lemon-gpu-ready"
static void logmsg(const char *format,...)
{
    int saved_errno=errno;
    char buffer[512];va_list args;
    va_start(args,format);int length=vsnprintf(buffer,sizeof(buffer),format,args);va_end(args);
    if(length<=0){errno=saved_errno;return;}
    size_t count=(size_t)length<sizeof(buffer)?(size_t)length:sizeof(buffer)-1;
    size_t at=0;
    while(at<count) {
        ssize_t written=write(STDOUT_FILENO,buffer+at,count-at);
        if(written<0 && errno==EINTR)continue;
        if(written<=0)break;
        at+=(size_t)written;
    }
    errno=saved_errno;
}
static void flushlog(void)
{
    int saved_errno=errno;
    (void)fsync(STDOUT_FILENO);
    errno=saved_errno;
}
static bool active_held;
static uint32_t active_flags;
static int hold_active(void)
{
    int error=proc_get_dirty(getpid(),&active_flags);
    if(error)return error;
    /* Only idle-exit-enabled, clean processes need our own assertion. */
    if(!(active_flags&0x2u) || (active_flags&0x4u))return 0;
    error=proc_set_dirty(getpid(),true);
    if(error && error!=EALREADY)return error;
    active_held=error==0;
    error=proc_get_dirty(getpid(),&active_flags);
    if(error)return error;
    return active_flags&0x4u?0:EBUSY;
}
static void release_active(void)
{
    if(active_held) {
        (void)proc_set_dirty(getpid(),false);
        active_held=false;
    }
}
static int run_stage(char *const args[],unsigned seconds)
{
    pid_t pid=-1;int status=0;
    struct timespec started,now;
    if(clock_gettime(CLOCK_MONOTONIC,&started)) {
        logmsg("LEMON GPU CHECK: monotonic clock failed errno=%d\n",errno);return 1;
    }
    int error=posix_spawn(&pid,args[0],NULL,NULL,args,environ);
    logmsg("LEMON GPU CHECK: spawn returned rc=%d pid=%d timeout=%us\n",error,pid,seconds);
    if(error){logmsg("LEMON GPU CHECK: spawn failed %d\n",error);return 1;}
    if(pid<=0){logmsg("LEMON GPU CHECK: invalid child PID\n");return 1;}
#ifdef __APPLE__
    int queue=kqueue();
    struct kevent change,event;
    EV_SET(&change,(uintptr_t)pid,EVFILT_PROC,EV_ADD|EV_ENABLE|EV_ONESHOT,NOTE_EXIT,0,NULL);
    if(queue<0) {
        logmsg("LEMON GPU CHECK: exit watcher failed errno=%d\n",errno);
        kill(pid,SIGKILL);return 1;
    }
    if(kevent(queue,&change,1,NULL,0,NULL)<0 && errno!=ESRCH) {
        logmsg("LEMON GPU CHECK: exit watcher failed errno=%d\n",errno);
        close(queue);kill(pid,SIGKILL);return 1;
    }
    /* ESRCH is possible if an unsuspended child has already exited.
     * waitpid below is authoritative, including when no event was installed. */
#endif
    for(;;) {
        pid_t result=waitpid(pid,&status,WNOHANG);
        if(result==pid) {
#ifdef __APPLE__
            close(queue);
#endif
            logmsg("LEMON GPU CHECK: pid=%d finished status=%#x\n",pid,status);
            return !WIFEXITED(status) || WEXITSTATUS(status)!=0;
        }
        if(result<0 && errno!=EINTR) {
            logmsg("LEMON GPU CHECK: pid=%d waitpid failed errno=%d\n",pid,errno);
#ifdef __APPLE__
            close(queue);
#endif
            return 1;
        }
        if(clock_gettime(CLOCK_MONOTONIC,&now)) {
            logmsg("LEMON GPU CHECK: monotonic clock failed errno=%d\n",errno);break;
        }
        time_t elapsed=now.tv_sec-started.tv_sec;
        if(elapsed>=(time_t)seconds)break;
#ifdef __APPLE__
        struct timespec interval={1,0};
        int ready=kevent(queue,NULL,0,&event,1,&interval);
        if(ready<0 && errno==EINTR)continue;
        if(ready<0 || (ready && (event.flags&EV_ERROR))) {
            logmsg("LEMON GPU CHECK: exit event failed errno=%d\n",errno);break;
        }
#else
        (void)poll(NULL,0,100);
#endif
    }
#ifdef __APPLE__
    close(queue);
#endif
    logmsg("LEMON GPU CHECK: pid=%d timed out; sending SIGKILL\n",pid);
    kill(pid,SIGKILL);
    /* A stuck kernel teardown must not turn a bounded test into an endless wait. */
    return 1;
}
/* Keep disk barriers outside child supervision, including all error returns. */
static int run(char *const args[],unsigned seconds)
{
    logmsg("LEMON GPU CHECK: stage begin %s\n",args[0]);
    flushlog();
    int failed=run_stage(args,seconds);
    flushlog();
    return failed;
}
static int restart_backboardd(void)
{
    int pids[2048],found=0;pid_t target=-1;
    int bytes=proc_listpids(1,0,pids,sizeof(pids)); /* PROC_ALL_PIDS */
    if(bytes<=0 || bytes>=(int)sizeof(pids) || bytes%(int)sizeof(pids[0])) {
        logmsg("LEMON GPU CHECK: process enumeration failed bytes=%d errno=%d\n",bytes,errno);return 1;
    }
    for(int i=0;i<bytes/(int)sizeof(pids[0]);i++) {
        if(pids[i]<=1 || pids[i]==getpid())continue;
        char name[32]={0},path[4096]={0};
        if(proc_name(pids[i],name,sizeof(name))<=0 || strcmp(name,"backboardd"))continue;
        if(proc_pidpath(pids[i],path,sizeof(path))<=0 || strcmp(path,"/usr/libexec/backboardd"))continue;
        target=pids[i];found++;
    }
    if(found!=1) {
        logmsg("LEMON GPU CHECK: expected one backboardd, found=%d; restart refused\n",found);return 1;
    }
    /* launchd's existing KeepAlive job starts the replacement with our marker. */
    if(kill(target,SIGTERM)) {
        logmsg("LEMON GPU CHECK: restart signal pid=%d failed errno=%d\n",target,errno);return 1;
    }
    logmsg("LEMON GPU CHECK: restart requested for backboardd pid=%d\n",target);
    return 0;
}
int main(void)
{
    int active_error=hold_active();
    if(atexit(release_active)){release_active();return 1;}
    int log=open("/private/var/mobile/lemon-gpu-check.log",O_WRONLY|O_CREAT|O_TRUNC|O_APPEND,0644);
    if(log<0)return 1;
    dup2(log,1);dup2(log,2);close(log);
    if(atexit(flushlog))return 1;
    logmsg("LEMON GPU CHECK: controller start pid=%d\n",getpid());
    logmsg("LEMON GPU CHECK: idle-exit guard rc=%d held=%d flags=%#x\n",active_error,active_held,active_flags);
    if(active_error)return 1;
    unlink(READY);
    char arguments[4096]={0},session[128]={0};size_t size=sizeof(arguments)-1;
    if(sysctlbyname("kern.bootargs",arguments,&size,NULL,0)) {
        logmsg("LEMON GPU CHECK: bootargs failed errno=%d\n",errno);return 1;
    }
    int enabled=0,ci=0;
    for(char *p=arguments;*p;) {
        size_t n=strcspn(p," ");if(n==11 && !memcmp(p,"lemonmesa=1",11)) enabled=1;
        if(n==9 && !memcmp(p,"lemonci=1",9))ci=1;
        p+=n;if(*p)p++;
    }
    if(!enabled){logmsg("LEMON GPU CHECK: disabled by bootargs\n");return 0;}
    size=sizeof(session)-1;if(sysctlbyname("kern.bootsessionuuid",session,&size,NULL,0) || !session[0]) {
        logmsg("LEMON GPU CHECK: boot session failed errno=%d\n",errno);return 1;
    }
    mkdir("/private/var/run",0755);
    logmsg("LEMON GPU CHECK: boot %s\n",session);
    unsetenv("GLES_TRIANGLE_NO_PIXELS");unsetenv("EAGL_TEST_NO_PIXELS");unsetenv("BLUEEAGL_FORCE");
    setenv("FD_MESA_DEBUG","noubwc,sysmem",1);setenv("BLUEDRM_DEBUG","1",1);
    char *smoke[]={"/usr/local/bin/lemon-gpu-smoke",NULL};
    char *triangle[]={"/usr/local/bin/gles-triangle",NULL};
    char *surface[]={"/usr/local/bin/eagl-test","both",NULL};
    int gpu_failed=run(smoke,120) || run(triangle,180) || run(surface,180);
    if(ci) {
        char *style[]={"/usr/local/bin/lemon-ci-test",NULL};
        logmsg("LEMON GPU CHECK: independent UI styling check\n");
        int failed=run(style,30);
        logmsg("LEMON GPU CHECK: UI styling check %s\n",failed?"FAIL":"PASS");
    }
    if(gpu_failed) {
        logmsg("LEMON GPU CHECK: FAIL; renderer remains software\n");return 1;
    }
    const char *temporary=READY ".tmp";
    int marker=open(temporary,O_WRONLY|O_CREAT|O_TRUNC,0644);
    if(marker<0)return 1;
    size_t length=strlen(session);session[length++]='\n';
    int failed=write(marker,session,length)!=(ssize_t)length;
    if(fsync(marker))failed=1;
    if(close(marker))failed=1;
    if(failed || rename(temporary,READY)){unlink(temporary);return 1;}
    logmsg("LEMON GPU CHECK: PASS Mesa pixels + IOSurface; enabling renderer for this boot\n");
    return restart_backboardd();
}

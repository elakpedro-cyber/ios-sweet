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
#include <time.h>
#ifdef __APPLE__
#include <sys/event.h>
#else
#include <poll.h>
#endif
extern char **environ;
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
    (void)fsync(STDOUT_FILENO);
    errno=saved_errno;
}
static int run(char *const args[],unsigned seconds)
{
    pid_t pid=-1;int status=0;
    struct timespec started,now;
    logmsg("LEMON GPU CHECK: stage begin %s\n",args[0]);
    if(clock_gettime(CLOCK_MONOTONIC,&started)) {
        logmsg("LEMON GPU CHECK: monotonic clock failed errno=%d\n",errno);return 1;
    }
    posix_spawnattr_t attributes;
    int error=posix_spawnattr_init(&attributes);
    if(error){logmsg("LEMON GPU CHECK: spawnattr init failed %d\n",error);return 1;}
#ifdef __APPLE__
    /* Return to the supervisor before the test can execute or exit. */
    error=posix_spawnattr_setflags(&attributes,POSIX_SPAWN_START_SUSPENDED);
#endif
    if(error){posix_spawnattr_destroy(&attributes);logmsg("LEMON GPU CHECK: spawnattr flags failed %d\n",error);return 1;}
    logmsg("LEMON GPU CHECK: running %s\n",args[0]);
    error=posix_spawn(&pid,args[0],NULL,&attributes,args,environ);
    logmsg("LEMON GPU CHECK: spawn returned rc=%d pid=%d\n",error,pid);
    posix_spawnattr_destroy(&attributes);
    if(error){logmsg("LEMON GPU CHECK: spawn failed %d\n",error);return 1;}
    if(pid<=0){logmsg("LEMON GPU CHECK: invalid child PID\n");return 1;}
    logmsg("LEMON GPU CHECK: spawned pid=%d timeout=%us\n",pid,seconds);
#ifdef __APPLE__
    int queue=kqueue();
    struct kevent change,event;
    EV_SET(&change,(uintptr_t)pid,EVFILT_PROC,EV_ADD|EV_ENABLE|EV_ONESHOT,NOTE_EXIT,0,NULL);
    if(queue<0 || kevent(queue,&change,1,NULL,0,NULL)<0) {
        logmsg("LEMON GPU CHECK: exit watcher failed errno=%d\n",errno);
        if(queue>=0)close(queue);
        kill(pid,SIGKILL);return 1;
    }
    if(kill(pid,SIGCONT)) {
        logmsg("LEMON GPU CHECK: resume pid=%d failed errno=%d\n",pid,errno);
        close(queue);kill(pid,SIGKILL);return 1;
    }
    logmsg("LEMON GPU CHECK: resumed pid=%d\n",pid);
#endif
    logmsg("LEMON GPU CHECK: entering wait pid=%d\n",pid);
    unsigned next_log=0;
#ifdef __APPLE__
    int exited=0;
#endif
    for(;;) {
        if(clock_gettime(CLOCK_MONOTONIC,&now)) {
            logmsg("LEMON GPU CHECK: monotonic clock failed errno=%d\n",errno);break;
        }
        time_t elapsed=now.tv_sec-started.tv_sec;
        if(elapsed>=(time_t)seconds)break;
        if(elapsed>=(time_t)next_log) {
            logmsg("LEMON GPU CHECK: waiting pid=%d elapsed=%lds\n",pid,(long)elapsed);
            next_log=(unsigned)elapsed+15;
        }
#ifdef __APPLE__
        struct timespec interval={1,0};
        int ready=kevent(queue,NULL,0,&event,1,&interval);
        if(ready<0 && errno==EINTR)continue;
        if(ready<0 || (ready && (event.flags&EV_ERROR))) {
            logmsg("LEMON GPU CHECK: exit event failed errno=%d\n",errno);break;
        }
        if(ready && event.filter==EVFILT_PROC && event.ident==(uintptr_t)pid && (event.fflags&NOTE_EXIT)) {
            logmsg("LEMON GPU CHECK: exit event pid=%d\n",pid);exited=1;
        }
        if(!exited)continue;
#else
        (void)poll(NULL,0,100);
#endif
        logmsg("LEMON GPU CHECK: reaping pid=%d\n",pid);
        pid_t result=waitpid(pid,&status,WNOHANG);
        logmsg("LEMON GPU CHECK: reap result=%d status=%#x\n",result,status);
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
    }
#ifdef __APPLE__
    close(queue);
#endif
    logmsg("LEMON GPU CHECK: pid=%d timed out; sending SIGKILL\n",pid);
    kill(pid,SIGKILL);
    /* A stuck kernel teardown must not turn a bounded test into an endless wait. */
    return 1;
}
int main(void)
{
    int log=open("/private/var/mobile/lemon-gpu-check.log",O_WRONLY|O_CREAT|O_TRUNC|O_APPEND,0644);
    if(log<0)return 1;
    dup2(log,1);dup2(log,2);close(log);
    logmsg("LEMON GPU CHECK: controller start pid=%d\n",getpid());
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
    char *restart[]={"/bin/launchctl","kill","SIGTERM","system/com.apple.backboardd",NULL};
    return run(restart,15);
}

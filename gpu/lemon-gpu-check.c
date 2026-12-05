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
extern char **environ;
#define READY "/private/var/run/lemon-gpu-ready"
static void logmsg(const char *format,...)
{
    char buffer[512];va_list args;
    va_start(args,format);int length=vsnprintf(buffer,sizeof(buffer),format,args);va_end(args);
    if(length<=0)return;
    size_t count=(size_t)length<sizeof(buffer)?(size_t)length:sizeof(buffer)-1;
    size_t at=0;
    while(at<count) {
        ssize_t written=write(STDOUT_FILENO,buffer+at,count-at);
        if(written<0 && errno==EINTR)continue;
        if(written<=0)break;
        at+=(size_t)written;
    }
}
static int run(char *const args[],unsigned seconds)
{
    pid_t pid=-1;int status=0;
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
    if(kill(pid,SIGCONT)) {
        logmsg("LEMON GPU CHECK: resume pid=%d failed errno=%d\n",pid,errno);
        kill(pid,SIGKILL);waitpid(pid,&status,WNOHANG);return 1;
    }
    logmsg("LEMON GPU CHECK: resumed pid=%d\n",pid);
#endif
    for(unsigned i=0;i<seconds;i++) {
        pid_t result=waitpid(pid,&status,WNOHANG);
        if(result==pid) {
            logmsg("LEMON GPU CHECK: pid=%d finished status=%#x poll=%u\n",pid,status,i);
            return !WIFEXITED(status) || WEXITSTATUS(status)!=0;
        }
        if(result<0 && errno!=EINTR) {
            logmsg("LEMON GPU CHECK: pid=%d waitpid failed errno=%d\n",pid,errno);
            return 1;
        }
        if(i && i%15==0) logmsg("LEMON GPU CHECK: waiting pid=%d poll=%u\n",pid,i);
        sleep(1);
    }
    logmsg("LEMON GPU CHECK: pid=%d timed out; sending SIGKILL\n",pid);
    kill(pid,SIGKILL);
    /* A stuck kernel teardown must not turn a bounded test into an endless wait. */
    pid_t result=waitpid(pid,&status,WNOHANG);
    logmsg("LEMON GPU CHECK: timeout reap pid=%d result=%d status=%#x\n",pid,result,status);
    return 1;
}
int main(void)
{
    char arguments[4096]={0},session[128]={0};size_t size=sizeof(arguments)-1;
    if(sysctlbyname("kern.bootargs",arguments,&size,NULL,0)) return 1;
    int enabled=0;
    for(char *p=arguments;*p;) {
        size_t n=strcspn(p," ");if(n==11 && !memcmp(p,"lemonmesa=1",11)) enabled=1;
        p+=n;if(*p)p++;
    }
    if(!enabled)return 0;
    size=sizeof(session)-1;if(sysctlbyname("kern.bootsessionuuid",session,&size,NULL,0) || !session[0])return 1;
    int log=open("/private/var/mobile/lemon-gpu-check.log",O_WRONLY|O_CREAT|O_TRUNC|O_APPEND,0644);
    if(log<0)return 1;
    dup2(log,1);dup2(log,2);close(log);
    mkdir("/private/var/run",0755);
    unlink(READY);logmsg("LEMON GPU CHECK: boot %s\n",session);
    unsetenv("GLES_TRIANGLE_NO_PIXELS");unsetenv("EAGL_TEST_NO_PIXELS");unsetenv("BLUEEAGL_FORCE");
    setenv("FD_MESA_DEBUG","noubwc,sysmem",1);setenv("BLUEDRM_DEBUG","1",1);
    char *smoke[]={"/usr/local/bin/lemon-gpu-smoke",NULL};
    char *triangle[]={"/usr/local/bin/gles-triangle",NULL};
    char *surface[]={"/usr/local/bin/eagl-test","both",NULL};
    if(run(smoke,120) || run(triangle,180) || run(surface,180)) {
        logmsg("LEMON GPU CHECK: FAIL; renderer remains software\n");return 1;
    }
    const char *temporary=READY ".tmp";
    FILE *f=fopen(temporary,"w");if(!f)return 1;
    if(fprintf(f,"%s\n",session)<0 || fflush(f) || fsync(fileno(f))) { fclose(f);unlink(temporary);return 1; }
    if(fclose(f) || rename(temporary,READY))return 1;
    logmsg("LEMON GPU CHECK: PASS Mesa pixels + IOSurface; enabling renderer for this boot\n");
    char *restart[]={"/bin/launchctl","kill","SIGTERM","system/com.apple.backboardd",NULL};
    return run(restart,15);
}

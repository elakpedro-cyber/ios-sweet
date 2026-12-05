/* Run staged checks once; only then permit the renderer shim in this boot. */
#include <sys/sysctl.h>
#include <sys/wait.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <signal.h>
#include <spawn.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
extern char **environ;
#define READY "/private/var/run/lemon-gpu-ready"
static int run(char *const args[],unsigned seconds)
{
    pid_t pid;int status=0;
    printf("LEMON GPU CHECK: running %s\n",args[0]);
    int error=posix_spawn(&pid,args[0],NULL,NULL,args,environ);
    if(error){printf("LEMON GPU CHECK: spawn failed %d\n",error);return 1;}
    for(unsigned i=0;i<seconds;i++) {
        pid_t result=waitpid(pid,&status,WNOHANG);
        if(result==pid) return !WIFEXITED(status) || WEXITSTATUS(status)!=0;
        if(result<0) return 1;
        sleep(1);
    }
    kill(pid,SIGKILL);waitpid(pid,&status,0);return 1;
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
    int log=open("/private/var/mobile/lemon-gpu-check.log",O_WRONLY|O_CREAT|O_TRUNC,0644);
    if(log<0)return 1;
    dup2(log,1);dup2(log,2);close(log);setvbuf(stdout,NULL,_IOLBF,0);
    mkdir("/private/var/run",0755);
    unlink(READY);printf("LEMON GPU CHECK: boot %s\n",session);
    unsetenv("GLES_TRIANGLE_NO_PIXELS");unsetenv("EAGL_TEST_NO_PIXELS");unsetenv("BLUEEAGL_FORCE");
    setenv("FD_MESA_DEBUG","noubwc,sysmem",1);setenv("BLUEDRM_DEBUG","1",1);
    char *smoke[]={"/usr/local/bin/lemon-gpu-smoke",NULL};
    char *triangle[]={"/usr/local/bin/gles-triangle",NULL};
    char *surface[]={"/usr/local/bin/eagl-test","both",NULL};
    if(run(smoke,120) || run(triangle,180) || run(surface,180)) {
        puts("LEMON GPU CHECK: FAIL; renderer remains software");return 1;
    }
    const char *temporary=READY ".tmp";
    FILE *f=fopen(temporary,"w");if(!f)return 1;
    if(fprintf(f,"%s\n",session)<0 || fflush(f) || fsync(fileno(f))) { fclose(f);unlink(temporary);return 1; }
    if(fclose(f) || rename(temporary,READY))return 1;
    puts("LEMON GPU CHECK: PASS Mesa pixels + IOSurface; enabling renderer for this boot");
    char *restart[]={"/bin/launchctl","kill","SIGTERM","system/com.apple.backboardd",NULL};
    return run(restart,15);
}

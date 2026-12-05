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
#include <spawn.h>
#include <signal.h>
#include <stdio.h>
#include <stdarg.h>
#include <errno.h>
#include <unistd.h>
#include <stdint.h>
#include <time.h>
#ifdef __APPLE__
#include <sys/event.h>
#else
#include <poll.h>
#endif
extern char **environ;
'''
main = r'''
int main(void) {
    errno=EAGAIN;logmsg("LEMON GPU CHECK: logger errno preservation test\n");
    if(errno!=EAGAIN)return 1;
    char *ok[]={"/bin/sh","-c","echo CHILD_REACHED; exit 0",NULL};
    char *bad[]={"/bin/sh","-c","exit 7",NULL};
    char *sig[]={"/bin/sh","-c","kill -TERM $$",NULL};
    char *missing[]={"/does-not-exist-lemon-test",NULL};
    char *timeout[]={"/bin/sleep","10",NULL};
    if(run(ok,3)!=0 || run(bad,3)!=1 || run(sig,3)!=1 ||
       run(missing,3)!=1 || run(timeout,1)!=1)return 1;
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
    if sys.platform == 'darwin':
        # The child cannot print until the parent has received and logged its PID.
        assert result.stdout.index('spawned pid=') < result.stdout.index('CHILD_REACHED')
        assert result.stdout.count('resumed pid=') == 4
        assert result.stdout.count('exit event pid=') == 3
        print('PASS: native Darwin suspended-child spawn and SIGCONT path')

"""Exercise the shim's actual current-context ownership code with real pthreads.
GL and Objective-C objects are doubles; this does not prove phone rendering.
"""
from pathlib import Path
import subprocess
import tempfile

repo=Path(__file__).resolve().parents[1]
source=(repo/'gpu/pixel3/eagl-ios/src/eagl.c').read_text(encoding='utf-8')
body=source[source.index('static pthread_key_t current_owner_key;'):source.index('/* LEMON CURRENT END */')]
# Replace only the Objective-C dispatch boundary with correctly typed doubles.
body=body.replace('((id (*)(id, SEL))objc_msgSend)', 'fake_retain')
body=body.replace('((void (*)(id, SEL))objc_msgSend)', 'fake_release')
headers=r"""
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <pthread.h>
#include <errno.h>
typedef struct object *id;
typedef const char *SEL;
typedef bool BOOL;
#define YES true
#define NO false
#define nil NULL
struct object {int refs;};
struct eagl {void *gl;id object;};
struct eagl_private {id self,sharegroup;uint64_t api;uint32_t flags,pad;struct eagl e;};
static struct object a={1},b={1},foreign={1};
static struct eagl_private pa={.self=&a,.e={&a,&a}},pb={.self=&b,.e={&b,&b}};
static __thread struct eagl *current;
static __thread void *tls30,*bound;
static void *bind_failure;
static int fail_tls,fail_owner,fail_create,delegated;
static struct eagl *context_of(id object){return object==&a?&pa.e:object==&b?&pb.e:NULL;}
static int hakios_gl_make_current(void *gl){if(bind_failure && gl==bind_failure)return 0;bound=gl;return 1;}
static SEL sel_registerName(const char *s){return s;}
static id fake_retain(id object,SEL selector){assert(object && !strcmp(selector,"retain"));object->refs++;return object;}
static void fake_release(id object,SEL selector){assert(object && !strcmp(selector,"release") && object->refs>1);object->refs--;}
static void *get_specific(pthread_key_t key){return key==30?tls30:pthread_getspecific(key);}
static int set_specific(pthread_key_t key,const void *value){
    if(key==30){if(fail_tls)return EINVAL;tls30=(void *)value;return 0;}
    if(fail_owner)return EAGAIN;
    return pthread_setspecific(key,value);
}
static int create_key(pthread_key_t *key,void (*destroy)(void *)){
    if(fail_create)return EAGAIN;
    int rc=pthread_key_create(key,destroy);assert(rc || *key!=30);return rc;
}
#define pthread_getspecific get_specific
#define pthread_setspecific set_specific
#define pthread_key_create create_key
"""
tests=r"""
static BOOL original(id class,SEL selector,id object){(void)class;(void)selector;delegated++;tls30=object;return YES;}
static BOOL set(id object){return my_setCurrentContext(nil,"setCurrentContext:",object);}
static void *worker(void *object){assert(set((id)object));assert(current==context_of((id)object));assert(tls30==private_for(current));return NULL;}
int main(int argc,char **argv){
    (void)argv;original_set_current=original;
    if(argc>1){fail_create=1;assert(!set(&a) && a.refs==1 && !tls30);puts("PASS: key allocation failure leaves context unchanged");return 0;}
    assert(set(&a) && a.refs==2 && current==&pa.e && tls30==&pa && bound==&a);
    assert(set(&a) && a.refs==2);
    bind_failure=&b;assert(!set(&b) && a.refs==2 && b.refs==1 && tls30==&pa && bound==&a);bind_failure=NULL;
    fail_tls=1;assert(!set(&b) && a.refs==2 && b.refs==1 && tls30==&pa && bound==&a);fail_tls=0;
    fail_owner=1;assert(!set(&b) && a.refs==2 && b.refs==1 && tls30==&pa && bound==&a);fail_owner=0;
    assert(!set(&foreign) && !delegated && tls30==&pa);
    assert(set(&b) && a.refs==1 && b.refs==2 && tls30==&pb && bound==&b);
    assert(set(nil) && a.refs==1 && b.refs==1 && !tls30 && !current && !bound);
    assert(set(&foreign) && delegated==1 && tls30==&foreign);
    assert(!set(&a) && tls30==&foreign && a.refs==1);
    assert(set(nil) && delegated==2 && !tls30);
    pthread_t one,two;assert(!pthread_create(&one,NULL,worker,&a));assert(!pthread_create(&two,NULL,worker,&b));
    assert(!pthread_join(one,NULL) && !pthread_join(two,NULL));
    assert(a.refs==1 && b.refs==1 && !tls30 && !current && !bound);
    puts("PASS: real thread-local switching, nil, ownership, thread-exit cleanup and failure rollback");
}
"""
with tempfile.TemporaryDirectory() as directory:
    root=Path(directory);src=root/'test.c';binary=root/'test'
    src.write_text(headers+body+tests)
    subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-fsanitize=address,undefined','-pthread',str(src),'-o',str(binary)],check=True)
    subprocess.run([str(binary)],check=True,timeout=15)
    subprocess.run([str(binary),'key-failure'],check=True,timeout=15)

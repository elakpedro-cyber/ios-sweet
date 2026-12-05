/* Temporary CoreImage CPU path for SpringBoard's null OpenGL context. */
#import <Foundation/Foundation.h>
#import <CoreImage/CoreImage.h>
#import <objc/runtime.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/sysctl.h>
#include <unistd.h>

static id (*original_init)(id,SEL,NSDictionary *);
static int report=-1;

static id cpu_init(id object,SEL selector,NSDictionary *options)
{
    NSMutableDictionary *copy=options?[options mutableCopy]:[[NSMutableDictionary alloc] init];
    if(!copy)return nil;
    [copy setObject:@YES forKey:kCIContextUseSoftwareRenderer];
    id result=original_init(object,selector,copy);
    [copy release];
    if(report>=0)dprintf(report,"LEMON CI: CPU context %s\n",result?"created":"failed");
    return result;
}

__attribute__((constructor)) static void install(void)
{
    const char *name=getprogname();
    if(!name || (strcmp(name,"SpringBoard") && strcmp(name,"lemon-ci-test")))return;
    if(!strcmp(name,"SpringBoard")) {
        report=open("/private/var/mobile/lemon-ci-springboard.log",O_WRONLY|O_CREAT|O_APPEND,0644);
    } else report=dup(STDOUT_FILENO);
    char session[128]={0};size_t length=sizeof(session)-1;
    (void)sysctlbyname("kern.bootsessionuuid",session,&length,NULL,0);
    if(report>=0)dprintf(report,"LEMON CI: install pid=%d boot=%s\n",getpid(),session);
    Method method=class_getInstanceMethod([CIContext class],@selector(initWithOptions:));
    if(!method)return;
    original_init=(id (*)(id,SEL,NSDictionary *))method_getImplementation(method);
    if(!original_init)return;
    method_setImplementation(method,(IMP)cpu_init);
    if(report>=0)dprintf(report,"LEMON CI: initWithOptions CPU override installed\n");
}

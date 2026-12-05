/* Temporary bypass for SpringBoard's crashing CoreImage image-styling path.
 * Keep the v46 filename/boot flag so this update needs no new kernel. */
#import <Foundation/Foundation.h>
#import <objc/runtime.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static id base_image(id object,SEL selector,id presets,id tint,id traits)
{
    (void)selector;(void)presets;(void)tint;(void)traits;
    return object;
}

__attribute__((constructor)) static void install(void)
{
    const char *name=getprogname();
    if(!name || (strcmp(name,"SpringBoard") && strcmp(name,"lemon-ci-test")))return;
    Class image=objc_getClass("UIImage");
    SEL selector=sel_registerName("_imageWithStylePresets:tintColor:traitCollection:");
    Method method=image?class_getInstanceMethod(image,selector):NULL;
    int valid=method && method_getNumberOfArguments(method)==5;
    char type[8]={0};
    if(valid){method_getReturnType(method,type,sizeof(type));valid=type[0]=='@';}
    for(unsigned i=2;valid && i<5;i++) {
        method_getArgumentType(method,i,type,sizeof(type));valid=type[0]=='@';
    }
    if(valid)method_setImplementation(method,(IMP)base_image);
    int report=!strcmp(name,"SpringBoard")?
        open("/private/var/mobile/lemon-ci-springboard.log",O_WRONLY|O_CREAT|O_APPEND,0644):dup(STDOUT_FILENO);
    if(report>=0) {
        dprintf(report,"LEMON UI: pid=%d base-image style bypass %s\n",getpid(),valid?"installed":"unsupported ABI");
        (void)fsync(report);close(report);
    }
}

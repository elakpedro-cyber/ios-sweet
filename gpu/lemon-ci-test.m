/* Real pixel test for the temporary CoreImage CPU override. */
#import <Foundation/Foundation.h>
#import <CoreImage/CoreImage.h>
#import <CoreGraphics/CoreGraphics.h>
#import <objc/runtime.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>

int main(int argc,char **argv)
{
    @autoreleasepool {
        setvbuf(stdout,NULL,_IONBF,0);
        Method method=class_getInstanceMethod([CIContext class],@selector(initWithOptions:));
        if(!method)return 1;
        IMP before=method_getImplementation(method);
        const char *path=argc==2?argv[1]:"/usr/lib/lemon-ci-fallback.dylib";
        if(!dlopen(path,RTLD_NOW|RTLD_LOCAL)) {
            printf("LEMON CI TEST: load failed: %s\n",dlerror());return 1;
        }
        if(method_getImplementation(method)==before) {
            puts("LEMON CI TEST: CPU override was not installed");return 1;
        }
        // The override must handle both default and explicitly GPU-requesting callers.
        NSArray *cases=@[[NSNull null],@{kCIContextUseSoftwareRenderer:@NO}];
        for(id options in cases) {
            CIContext *context=[[CIContext alloc] initWithOptions:options==[NSNull null]?nil:options];
            if(!context){puts("LEMON CI TEST: no CPU context");return 1;}
            CIImage *image=[CIImage imageWithColor:[CIColor colorWithRed:1 green:0 blue:0 alpha:1]];
            CGColorSpaceRef space=CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
            if(!space){[context release];return 1;}
            uint8_t pixels[16*16*4]={0};
            [context render:image toBitmap:pixels rowBytes:64 bounds:CGRectMake(0,0,16,16)
                      format:kCIFormatBGRA8 colorSpace:space];
            CGColorSpaceRelease(space);[context release];
            for(unsigned i=0;i<16*16;i++) {
                if(pixels[4*i] || pixels[4*i+1] || pixels[4*i+2]!=255 || pixels[4*i+3]!=255) {
                    printf("LEMON CI TEST: bad pixel=%u BGRA=%u,%u,%u,%u\n",i,
                        pixels[4*i],pixels[4*i+1],pixels[4*i+2],pixels[4*i+3]);return 1;
                }
            }
        }
        puts("LEMON CI TEST: PASS CPU pixels for default and GPU-requested contexts");
        return 0;
    }
}

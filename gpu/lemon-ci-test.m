/* Check the temporary styling bypass without substituting for GPU pixel tests. */
#import <Foundation/Foundation.h>
#import <CoreGraphics/CoreGraphics.h>
#import <objc/runtime.h>
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <unistd.h>

#ifdef LEMON_UI_HOST_TEST
@interface UIImage : NSObject {
    CGImageRef image;
}
+ (instancetype)imageWithCGImage:(CGImageRef)value;
- (CGImageRef)CGImage;
@end
@implementation UIImage
+ (instancetype)imageWithCGImage:(CGImageRef)value {
    UIImage *object=[[[self alloc] init] autorelease];object->image=CGImageRetain(value);return object;
}
- (CGImageRef)CGImage { return image; }
- (void)dealloc { CGImageRelease(image);[super dealloc]; }
- (id)_imageWithStylePresets:(id)presets tintColor:(id)tint traitCollection:(id)traits {
    (void)presets;(void)tint;(void)traits;
    [NSException raise:@"StylingWasNotBypassed" format:@"original styling method called"];return nil;
}
@end
#else
#import <UIKit/UIKit.h>
#endif

@interface UIImage (LemonStyleTest)
- (id)_imageWithStylePresets:(id)presets tintColor:(id)tint traitCollection:(id)traits;
@end

int main(int argc,char **argv)
{
    @autoreleasepool {
        setvbuf(stdout,NULL,_IONBF,0);
        Method method=class_getInstanceMethod([UIImage class],@selector(_imageWithStylePresets:tintColor:traitCollection:));
        if(!method)return 1;
        IMP before=method_getImplementation(method);
        const char *path=argc==2?argv[1]:"/usr/lib/lemon-ci-fallback.dylib";
        if(!dlopen(path,RTLD_NOW|RTLD_LOCAL)){printf("LEMON UI TEST: load failed: %s\n",dlerror());return 1;}
        if(method_getImplementation(method)==before){puts("LEMON UI TEST: bypass not installed");return 1;}
        CGColorSpaceRef space=CGColorSpaceCreateWithName(kCGColorSpaceSRGB);
        if(!space)return 1;
        uint8_t input[16*16*4];
        for(unsigned i=0;i<16*16;i++){input[4*i]=255;input[4*i+1]=0;input[4*i+2]=0;input[4*i+3]=255;}
        CGContextRef context=CGBitmapContextCreate(input,16,16,8,64,space,(CGBitmapInfo)kCGImageAlphaPremultipliedLast|kCGBitmapByteOrder32Big);
        if(!context){CGColorSpaceRelease(space);return 1;}
        CGImageRef pixels=CGBitmapContextCreateImage(context);CGContextRelease(context);
        if(!pixels){CGColorSpaceRelease(space);return 1;}
        UIImage *base=[UIImage imageWithCGImage:pixels];
        if(!base){CGImageRelease(pixels);CGColorSpaceRelease(space);return 1;}
        UIImage *result=[base _imageWithStylePresets:nil tintColor:nil traitCollection:nil];
        UIImage *styled=[base _imageWithStylePresets:@[@"test"] tintColor:nil traitCollection:nil];
        int failed=result!=base || styled!=base || [result CGImage]!=[base CGImage];
        uint8_t output[16*16*4]={0};
        context=CGBitmapContextCreate(output,16,16,8,64,space,(CGBitmapInfo)kCGImageAlphaPremultipliedFirst|kCGBitmapByteOrder32Little);
        if(!context)failed=1;
        else {
            if(!failed)CGContextDrawImage(context,CGRectMake(0,0,16,16),[result CGImage]);
            CGContextRelease(context);
            for(unsigned i=0;i<16*16;i++)if(output[4*i] || output[4*i+1] || output[4*i+2]!=255 || output[4*i+3]!=255)failed=1;
        }
        CGImageRelease(pixels);CGColorSpaceRelease(space);
        puts(failed?"LEMON UI TEST: FAIL source image/pixels":"LEMON UI TEST: PASS styling bypass preserves source image and pixels");
        (void)fsync(STDOUT_FILENO);return failed;
    }
}

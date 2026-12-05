"""Verify plain arm64/iOS16 Mach-O bounds and every4KiB SHA256 code slot."""
import argparse
import hashlib
from pathlib import Path
import struct

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('files',nargs='+',type=Path)
args=parser.parse_args()
for path in args.files:
    data=path.read_bytes()
    magic,cpu,subtype,kind,commands,total=struct.unpack_from('<6I',data)
    assert (magic,cpu,subtype)==(0xfeedfacf,0x100000c,0),path
    at=32;signature=None;platform=False;libraries=[]
    for _ in range(commands):
        command,size=struct.unpack_from('<II',data,at)
        assert size>=8 and at+size<=32+total<=len(data),path
        if command==0x19:
            va,span,offset,length=struct.unpack_from('<4Q',data,at+24)
            assert not(va&4095) and not(span&4095) and length<=span and offset+length<=len(data),path
        elif command in (0xc,0x80000018,0x8000001f,0x80000023):
            name,=struct.unpack_from('<I',data,at+8)
            assert 24<=name<size,path
            libraries.append(data[at+name:at+size].split(b'\0')[0].decode())
        elif command==0x32:
            target,minimum=struct.unpack_from('<II',data,at+8)
            assert target==2 and minimum==0x100000,path
            platform=True
        elif command==0x1d:
            offset,length=struct.unpack_from('<II',data,at+8)
            assert offset+length<=len(data),path
            signature=(offset,length)
        at+=size
    assert platform and signature,path
    if path.name=='lemon-gpu-check':
        assert libraries==['/usr/lib/libSystem.B.dylib'],(path,'supervisor must not load graphics frameworks before its idle-exit guard',libraries)
    offset,length=signature
    magic,span,count=struct.unpack_from('>3I',data,offset)
    assert magic==0xfade0cc0 and span<=length and count<32,path
    directories=0
    for i in range(count):
        slot,relative=struct.unpack_from('>II',data,offset+12+8*i)
        start=offset+relative
        tag,size=struct.unpack_from('>II',data,start)
        if tag!=0xfade0c02:continue
        directories+=1
        assert start+size<=offset+span,path
        hashes,identifier,special,slots,limit=struct.unpack_from('>5I',data,start+16)
        hashsize,hashtype,_,pages=struct.unpack_from('4B',data,start+36)
        assert (hashsize,hashtype,pages)==(32,2,12) and limit==offset,path
        assert slots==(limit+4095)//4096 and hashes+32*slots<=size,path
        for page in range(slots):
            expected=data[start+hashes+32*page:start+hashes+32*(page+1)]
            assert hashlib.sha256(data[4096*page:min(limit,4096*(page+1))]).digest()==expected,(path,page)
    assert directories,path
    print('PASS:',path.name,'plain arm64/iOS16,4KiB SHA256 slots, segment/file bounds')

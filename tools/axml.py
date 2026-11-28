import struct,sys
d=open(sys.argv[1],'rb').read()
def u16(o):return struct.unpack_from('<H',d,o)[0]
def u32(o):return struct.unpack_from('<I',d,o)[0]
pos=8;strings=[];depth=0
while pos<len(d):
    t=u16(pos);hs=u16(pos+2);sz=u32(pos+4)
    if t==1:
        n=u32(pos+8);flags=u32(pos+16);ss=u32(pos+20);utf8=flags&0x100
        for i in range(n):
            so=pos+ss+u32(pos+hs+i*4)
            if utf8:
                l=d[so];so+=2 if l&0x80 else 1
                l2=d[so]; 
                if l2&0x80: l2=((l2&0x7f)<<8)|d[so+1];so+=2
                else: so+=1
                strings.append(d[so:so+l2].decode('utf8','replace'))
            else:
                l=u16(so);strings.append(d[so+2:so+2+l*2].decode('utf16','replace'))
    elif t==0x102:
        name=strings[u32(pos+20)];ac=u16(pos+28);a=[]
        for i in range(ac):
            o=pos+36+i*20;nm=strings[u32(o+4)];raw=u32(o+8);typ=d[o+15];val=u32(o+16)
            v=strings[raw] if raw!=0xffffffff else (hex(val) if typ!=0x10 else val)
            if typ==0x12: v=bool(val)
            a.append(f'{nm}={v}')
        print('  '*depth+'<'+name+' '+' '.join(a));depth+=1
    elif t==0x103: depth-=1
    pos+=sz

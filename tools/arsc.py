import struct,sys
d=open(sys.argv[1],'rb').read(); want=sys.argv[2]
u16=lambda o:struct.unpack_from('<H',d,o)[0]; u32=lambda o:struct.unpack_from('<I',d,o)[0]
def pool(p):
    hs=u16(p+2);n=u32(p+8);fl=u32(p+16);ss=u32(p+20);out=[]
    for i in range(n):
        so=p+ss+u32(p+hs+i*4)
        if fl&0x100:
            l=d[so];so+=2 if l&0x80 else 1
            l2=d[so]
            if l2&0x80:l2=((l2&0x7f)<<8)|d[so+1];so+=2
            else:so+=1
            out.append(d[so:so+l2].decode('utf8','replace'))
        else:
            l=u16(so);out.append(d[so+2:so+2+l*2].decode('utf16'))
    return out
gs=pool(12)
pk=12+u32(12+4)
pid=u32(pk+8);ts=u32(pk+268);ks=u32(pk+276);hs=u16(pk+2)
types=pool(pk+ts);keys=pool(pk+ks)
p=pk+hs
while p<pk+u32(pk+4):
    t=u16(p);sz=u32(p+4)
    if t==0x201:
        tid=d[p+8];n=u32(p+12);start=u32(p+16);h=u16(p+2)
        cfgsz=u32(p+20); 
        for i in range(n):
            off=u32(p+h+i*4)
            if off==0xffffffff:continue
            e=p+start+off;key=keys[u32(e+4)]
            if key==want:
                vt=d[e+8+3];vd=u32(e+8+4)
                print(types[tid-1],hex((pid<<24)|(tid<<16)|i),gs[vd] if vt==3 else hex(vd))
    p+=sz

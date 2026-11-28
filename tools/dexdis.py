import struct,sys
d=open(sys.argv[1],'rb').read();cls=sys.argv[2]
u16=lambda o:struct.unpack_from('<H',d,o)[0];u32=lambda o:struct.unpack_from('<I',d,o)[0]
def uleb(o):
    r=0;s=0
    while True:
        b=d[o];o+=1;r|=(b&0x7f)<<s;s+=7
        if b<0x80:return r,o
h={k:u32(0x38+i*4) for i,k in enumerate(['str_n','str_o','type_n','type_o','proto_n','proto_o','field_n','field_o','meth_n','meth_o','cls_n','cls_o'])}
def S(i):
    o=u32(h['str_o']+i*4);_,o=uleb(o);e=d.index(b'\0',o);return d[o:e].decode('utf8','replace')
T=lambda i:S(u32(h['type_o']+i*4))
def F(i):o=h['field_o']+i*8;return f"{T(u16(o))}->{S(u32(o+4))}:{T(u16(o+2))}"
def M(i):
    o=h['meth_o']+i*8;p=h['proto_o']+u16(o+2)*12
    pl=u32(p+8);ps=''
    if pl:ps=''.join(T(u16(pl+4+2*k)) for k in range(u32(pl)))
    return f"{T(u16(o))}->{S(u32(o+4))}({ps}){T(u32(p+4))}"
# opcode sizes (units) and ref kinds
SZ={};REF={}
fmt1=[0x00,0x01,0x04,0x07,0x0a,0x0b,0x0c,0x0d,0x0e,0x0f,0x10,0x11,0x12,0x1d,0x1e,0x21,0x27,0x28]+list(range(0x7b,0x90))+list(range(0xb0,0xd0))
for o in range(256):SZ[o]=2
for o in fmt1:SZ[o]=1
for o in [0x03,0x06,0x09,0x14,0x17,0x1b,0x24,0x25,0x26,0x2a,0x2b,0x2c]+list(range(0x6e,0x73))+list(range(0x74,0x79)):SZ[o]=3
SZ[0x18]=5
for o in [0x1a]:REF[o]='s'
SZ[0x1b]=3;REF[0x1b]='s'
for o in [0x1c,0x1f,0x20,0x22,0x23,0x24,0x25]:REF[o]='t'
for o in list(range(0x52,0x6e)):REF[o]='f'
for o in list(range(0x6e,0x73))+list(range(0x74,0x79)):REF[o]='m'
NAMES={0x1a:'const-string',0x22:'new-instance',0x1f:'check-cast',0x20:'instance-of',0x23:'new-array',0x6e:'invoke-virtual',0x6f:'invoke-super',0x70:'invoke-direct',0x71:'invoke-static',0x72:'invoke-interface',0x74:'invoke-virtual/range',0x76:'invoke-direct/range',0x77:'invoke-static/range',0x78:'invoke-interface/range',0x0c:'move-result-object',0x0a:'move-result',0x11:'return-object',0x0e:'return-void',0x38:'if-eqz',0x39:'if-nez',0x28:'goto',0x12:'const/4',0x13:'const/16',0x14:'const',0x15:'const/high16',0x07:'move-object',0x08:'move-object/from16',0x0d:'move-exception',0x27:'throw',0x0f:'return',0x21:'array-length',0x4d:'aput-object',0x46:'aget-object',0x5b:'iput-object',0x54:'iget-object',0x62:'sget-object',0x69:'sput-object',0x60:'sget',0x35:'if-ge',0x34:'if-lt',0x32:'if-eq',0x33:'if-ne',0xd8:'add-int/lit8',0x29:'goto/16',0x2b:'packed-switch',0x2c:'sparse-switch',0x3d:'if-lez',0x3c:'if-gtz',0x3a:'if-ltz',0x3b:'if-gez',0x01:'move',0x0b:'move-result-wide',0x16:'const-wide/16'}
for i in range(h['cls_n']):
    c=h['cls_o']+i*32
    if T(u32(c))!=cls:continue
    cd=u32(c+24);o=cd
    sf,o=uleb(o);inf,o=uleb(o);dm,o=uleb(o);vm,o=uleb(o)
    for _ in range(sf+inf):_,o=uleb(o);_,o=uleb(o)
    for grp in (dm,vm):
        mi=0
        for _ in range(grp):
            dlt,o=uleb(o);mi+=dlt;af,o=uleb(o);co,o=uleb(o)
            print('\n=== ',M(mi),'flags',hex(af))
            if not co:continue
            regs=u16(co);ins=u16(co+2);n=u32(co+12);p=co+16;end=p+n*2
            print('regs',regs,'ins',ins)
            while p<end:
                op=d[p];a=d[p+1]
                if op==0 and a in(1,2,3):
                    if a==1:sz=4+u16(p+2)*2
                    elif a==2:sz=2+u16(p+2)*4
                    else:sz=4+(u16(p+2)*u32(p+4)+1)//2
                    print(f'  {(p-co-16)//2:04x}: payload');p+=sz*2;continue
                s=SZ[op];extra=''
                r=REF.get(op)
                if r:
                    idx=u16(p+2) if op!=0x1b else u32(p+2)
                    extra={'s':lambda:repr(S(idx)),'t':lambda:T(idx),'f':lambda:F(idx),'m':lambda:M(idx)}[r]()
                print(f'  {(p-co-16)//2:04x}: {NAMES.get(op,hex(op))} {d[p:p+s*2].hex()} {extra}')
                p+=s*2

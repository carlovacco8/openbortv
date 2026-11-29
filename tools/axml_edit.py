import struct,sys
src,dst=sys.argv[1],sys.argv[2]
VERSION_NAME=sys.argv[3]; VERSION_CODE=int(sys.argv[4]); TARGET_SDK=int(sys.argv[5])
d=open(src,'rb').read()
u16=lambda o:struct.unpack_from('<H',d,o)[0]; u32=lambda o:struct.unpack_from('<I',d,o)[0]
NONE=0xffffffff
# parse
pos=8;strings=[];resmap=[];nodes=[];utf8=False
while pos<len(d):
    t=u16(pos);hs=u16(pos+2);sz=u32(pos+4)
    if t==1:
        n=u32(pos+8);fl=u32(pos+16);ss=u32(pos+20);utf8=bool(fl&0x100)
        assert u32(pos+12)==0
        for i in range(n):
            so=pos+ss+u32(pos+hs+i*4)
            if utf8:
                l=d[so];so+=2 if l&0x80 else 1
                l2=d[so]
                if l2&0x80:l2=((l2&0x7f)<<8)|d[so+1];so+=2
                else:so+=1
                strings.append(d[so:so+l2].decode('utf8'))
            else:
                l=u16(so);strings.append(d[so+2:so+2+l*2].decode('utf16'))
    elif t==0x180:
        resmap=[u32(pos+8+4*i) for i in range((sz-8)//4)]
    else:
        line=u32(pos+8);cm=u32(pos+12)
        if t in(0x100,0x101):nodes.append([t,line,cm,u32(pos+16),u32(pos+20)])
        elif t==0x103:nodes.append([t,line,cm,u32(pos+16),u32(pos+20)])
        elif t==0x102:
            ns,name=u32(pos+16),u32(pos+20);ast=u16(pos+24);asz=u16(pos+26);ac=u16(pos+28)
            idi,cli,sti=u16(pos+30),u16(pos+32),u16(pos+34);attrs=[]
            for i in range(ac):
                o=pos+16+ast+i*asz
                attrs.append([u32(o),u32(o+4),u32(o+8),u16(o+12),d[o+14],d[o+15],u32(o+16)])
            nodes.append([t,line,cm,ns,name,attrs,idi,cli,sti])
        else: raise Exception(hex(t))
    pos+=sz
# helpers
def shift(idx,at):
    return idx+1 if idx!=NONE and idx>=at else idx
def insert_string(s,at):
    strings.insert(at,s)
    for nd in nodes:
        if nd[0] in(0x100,0x101,0x103):
            nd[3]=shift(nd[3],at);nd[4]=shift(nd[4],at);nd[2]=shift(nd[2],at)
        elif nd[0]==0x102:
            nd[2]=shift(nd[2],at);nd[3]=shift(nd[3],at);nd[4]=shift(nd[4],at)
            for a in nd[5]:
                a[0]=shift(a[0],at);a[1]=shift(a[1],at);a[2]=shift(a[2],at)
                if a[5]==3:a[6]=shift(a[6],at)
def sidx(s):return strings.index(s)
strings[strings.index('org.openbor.engine.LauncherActivity')]='org.openbor.engine.FolderLauncher'
strings[strings.index('org.openbor.engine.GameActivity')]='org.openbor.engine.TvGameActivity'
strings[strings.index('1.0.0')]=VERSION_NAME
# 1) add 'banner' attr name in resource-mapped region
BANNER=0x0101031f
at=len(resmap);insert_string('banner',at);resmap.append(BANNER)
# 2) leanback category string at end
strings.append('android.intent.category.LEANBACK_LAUNCHER');LB=len(strings)-1
ANS=sidx('http://schemas.android.com/apk/res/android')
NAME=sidx('name');CAT=sidx('category')
# name attr resource id must be mapped
assert resmap[NAME]==0x01010003
# 3) banner on <application>
for nd in nodes:
    if nd[0]==0x102 and strings[nd[4]]=='application':
        a=[ANS,at,NONE,8,0,1,0x7f060060]  # TYPE_REFERENCE
        lst=nd[5];i=0
        while i<len(lst) and lst[i][1]<len(resmap) and resmap[lst[i][1]]<BANNER:i+=1
        lst.insert(i,a)
        for k in(6,7,8):
            if nd[k] and nd[k]>i: nd[k]+=1
# 4) category after LAUNCHER category inside LauncherActivity intent-filter
out=[];done=False
for j,nd in enumerate(nodes):
    out.append(nd)
    if not done and nd[0]==0x103 and strings[nd[4]]=='category':
        prev=nodes[j-1]
        if prev[0]==0x102 and strings[prev[5][0][2]]=='android.intent.category.LAUNCHER':
            out.append([0x102,prev[1],NONE,NONE,CAT,[[ANS,NAME,LB,8,0,3,LB]],0,0,0])
            out.append([0x103,prev[1],NONE,NONE,CAT]);done=True
assert done;nodes=out
# version / targetSdk / READ_EXTERNAL_STORAGE
strings.append('android.permission.READ_EXTERNAL_STORAGE');RP=len(strings)-1
UP=sidx('uses-permission')
out=[];added=False
for nd in nodes:
    if nd[0]==0x102:
        for a in nd[5]:
            an=strings[a[1]]
            if strings[nd[4]]=='manifest' and an=='versionCode': a[6]=VERSION_CODE
            if strings[nd[4]]=='uses-sdk' and an=='targetSdkVersion': a[6]=TARGET_SDK
    out.append(nd)
    if not added and nd[0]==0x103 and strings[nd[4]]=='uses-permission':
        out.append([0x102,nd[1],NONE,NONE,UP,[[ANS,NAME,RP,8,0,3,RP]],0,0,0])
        out.append([0x103,nd[1],NONE,NONE,UP]);added=True
nodes=out
# serialize
def strpool():
    offs=[];data=b''
    for s in strings:
        offs.append(len(data))
        if utf8:
            b=s.encode('utf8');
            def ln(x):return bytes([x]) if x<0x80 else bytes([0x80|(x>>8),x&0xff])
            data+=ln(len(s))+ln(len(b))+b+b'\0'
        else:
            data+=struct.pack('<H',len(s))+s.encode('utf-16le')+b'\0\0'
    while len(data)%4:data+=b'\0'
    hs=28;ss=hs+4*len(strings)
    body=b''.join(struct.pack('<I',o) for o in offs)+data
    return struct.pack('<HHIIIIII',1,hs,hs+len(body),len(strings),0,0x100 if utf8 else 0,ss,0)+body
o=strpool()
o+=struct.pack('<HHI',0x180,8,8+4*len(resmap))+b''.join(struct.pack('<I',r) for r in resmap)
for nd in nodes:
    t=nd[0]
    if t in(0x100,0x101,0x103):o+=struct.pack('<HHIIIII',t,16,24,nd[1],nd[2],nd[3],nd[4])
    else:
        ab=b''.join(struct.pack('<IIIHBBI',*a) for a in nd[5])
        o+=struct.pack('<HHIIIIIHHHHHH',t,16,36+len(ab),nd[1],nd[2],nd[3],nd[4],20,20,len(nd[5]),nd[6],nd[7],nd[8])+ab
o=struct.pack('<HHI',3,8,8+len(o))+o
open(dst,'wb').write(o)

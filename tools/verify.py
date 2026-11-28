import struct,hashlib,sys,zipfile
from cryptography.hazmat.primitives import serialization,hashes
from cryptography.hazmat.primitives.asymmetric import padding
d=open(sys.argv[1],'rb').read()
eocd=d.rfind(b'PK\x05\x06');cd=struct.unpack_from('<I',d,eocd+16)[0]
assert d[cd-16:cd]==b'APK Sig Block 42'
sz=struct.unpack_from('<Q',d,cd-24)[0];bs=cd-sz-8
assert struct.unpack_from('<Q',d,bs)[0]==sz
p=bs+8;v2=None
while p<cd-24:
    l=struct.unpack_from('<Q',d,p)[0];i=struct.unpack_from('<I',d,p+8)[0]
    if i==0x7109871a:v2=d[p+12:p+8+l]
    p+=8+l
def rd(b,o):l=struct.unpack_from('<I',b,o)[0];return b[o+4:o+4+l],o+4+l
signers,_=rd(v2,0);signer,_=rd(signers,0)
signed,o=rd(signer,0);sigs,o=rd(signer,o);pub,o=rd(signer,o)
sig1,_=rd(sigs,0);alg=struct.unpack_from('<I',sig1,0)[0];sig,_=rd(sig1,4)
k=serialization.load_der_public_key(pub);k.verify(sig,signed,padding.PKCS1v15(),hashes.SHA256())
dgs,_=rd(signed,0);dg1,_=rd(dgs,0);dgv,_=rd(dg1,4)
E=bytearray(d[eocd:]);struct.pack_into('<I',E,16,bs)
cs=[]
for s in (d[:bs],d[cd:eocd],bytes(E)):
    cs+=[s[i:i+1048576] for i in range(0,len(s),1048576)]
top=hashlib.sha256(b'\x5a'+struct.pack('<I',len(cs))+b''.join(hashlib.sha256(b'\xa5'+struct.pack('<I',len(c))+c).digest() for c in cs)).digest()
print('signature ok, digest match:',top==dgv)
z=zipfile.ZipFile(sys.argv[1])
for zi in z.infolist():
    if zi.compress_type==0:
        nl,el=struct.unpack_from('<HH',d,zi.header_offset+26);off=zi.header_offset+30+nl+el
        if zi.filename=='resources.arsc' or off%4: print(zi.filename,'offset',off,'mod4',off%4)

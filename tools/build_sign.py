import zipfile,struct,hashlib,sys,datetime
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import rsa,padding
src,out=sys.argv[1],sys.argv[2]
repl={'AndroidManifest.xml':open('Manifest_new.xml','rb').read(),
 'lib/arm64-v8a/libopenbor.so':open('lib/arm64-v8a/libopenbor.so','rb').read(),
 'lib/armeabi-v7a/libopenbor.so':open('lib/armeabi-v7a/libopenbor.so','rb').read(),
 'res/drawable-mdpi-v4/notify_panel_notification_icon_bg.png':open('banner_mdpi.png','rb').read(),
 'res/drawable-hdpi-v4/notify_panel_notification_icon_bg.png':open('banner_hdpi.png','rb').read(),
 'res/drawable-xhdpi-v4/notify_panel_notification_icon_bg.png':open('banner_xhdpi.png','rb').read()}
zin=zipfile.ZipFile(src);tmp=out+'.unsigned'
zo=zipfile.ZipFile(tmp,'w')
for zi in zin.infolist():
    n=zi.filename
    if n.startswith('META-INF/') and n.split('/')[-1].split('.')[-1] in('SF','RSA','MF','DSA','EC'):continue
    data=repl.get(n,zin.read(n))
    ni=zipfile.ZipInfo(n,date_time=(1981,1,1,1,1,0));ni.compress_type=zi.compress_type
    if ni.compress_type==zipfile.ZIP_STORED:
        off=zo.fp.tell()+30+len(n.encode())
        al=4096 if n.endswith('.so') else 4
        ni.extra=b'\0'*((-off)%al)
    zo.writestr(ni,data)
ni=zipfile.ZipInfo('classes5.dex',date_time=(1981,1,1,1,1,0));ni.compress_type=zipfile.ZIP_DEFLATED
zo.writestr(ni,open('classes5.dex','rb').read())
zo.close()
apk=open(tmp,'rb').read()
eocd=apk.rfind(b'PK\x05\x06');cd_off=struct.unpack_from('<I',apk,eocd+16)[0]
A=apk[:cd_off];C=apk[cd_off:eocd];E=bytearray(apk[eocd:])
def chunks(b):
    return [b[i:i+1048576] for i in range(0,len(b),1048576)]
def digest(sections):
    cs=[c for s in sections for c in chunks(s)]
    return hashlib.sha256(b'\x5a'+struct.pack('<I',len(cs))+b''.join(hashlib.sha256(b'\xa5'+struct.pack('<I',len(c))+c).digest() for c in cs)).digest()
E2=bytearray(E);struct.pack_into('<I',E2,16,cd_off)
dg=digest([A,C,bytes(E2)])
key=serialization.load_pem_private_key(open('openbor_tv_key.pem','rb').read(),None)
cert=x509.load_der_x509_certificate(open('openbor_tv_cert.der','rb').read())
lp=lambda b:struct.pack('<I',len(b))+b
ALG=0x0103
signed=lp(lp(struct.pack('<I',ALG)+lp(dg)))+lp(lp(cert.public_bytes(serialization.Encoding.DER)))+lp(b'')
sig=key.sign(signed,padding.PKCS1v15(),hashes.SHA256())
pub=key.public_key().public_bytes(serialization.Encoding.DER,serialization.PublicFormat.SubjectPublicKeyInfo)
signer=lp(signed)+lp(lp(struct.pack('<I',ALG)+lp(sig)))+lp(pub)
v2=lp(lp(signer))
pair=struct.pack('<Q',4+len(v2))+struct.pack('<I',0x7109871a)+v2
sz=len(pair)+8+16
block=struct.pack('<Q',sz)+pair+struct.pack('<Q',sz)+b'APK Sig Block 42'
struct.pack_into('<I',E,16,cd_off+len(block))
open(out,'wb').write(A+block+C+bytes(E))

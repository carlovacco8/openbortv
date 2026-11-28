import sys
sys.path.insert(0, '/home/claude/scripts')
from dexgen import *

C = 'Lorg/openbor/engine/FolderLauncher;'
ACT = 'Landroid/app/Activity;'
STR = 'Ljava/lang/String;'; FILE = 'Ljava/io/File;'; URI = 'Landroid/net/Uri;'
INTENT = 'Landroid/content/Intent;'; CTX = 'Landroid/content/Context;'
SB = 'Ljava/lang/StringBuilder;'; CS = 'Ljava/lang/CharSequence;'
BLD = 'Landroid/app/AlertDialog$Builder;'; OCL = 'Landroid/content/DialogInterface$OnClickListener;'
DI = 'Landroid/content/DialogInterface;'; TOAST = 'Landroid/widget/Toast;'
CR = 'Landroid/content/ContentResolver;'; CUR = 'Landroid/database/Cursor;'
DC = 'Landroid/provider/DocumentsContract;'; RUN = 'Ljava/lang/Runnable;'
IS = 'Ljava/io/InputStream;'; OS = 'Ljava/io/OutputStream;'; FOS = 'Ljava/io/FileOutputStream;'
M = Method; F = Field

f_mode = F(C, 'mode', 'I'); f_tree = F(C, 'tree', URI); f_result = F(C, 'result', STR)

m_init = M(C, '<init>', 'V', [])
m_actinit = M(ACT, '<init>', 'V', [])
m_onCreate = M(C, 'onCreate', 'V', ['Landroid/os/Bundle;'])
m_superOnCreate = M(ACT, 'onCreate', 'V', ['Landroid/os/Bundle;'])
m_paksDir = M(C, 'paksDir', FILE, [])
m_showMenu = M(C, 'showMenu', 'V', [])
m_onClick = M(C, 'onClick', 'V', [DI, 'I'])
m_openTree = M(C, 'openTree', 'V', [])
m_onAR = M(C, 'onActivityResult', 'V', ['I', 'I', INTENT])
m_superAR = M(ACT, 'onActivityResult', 'V', ['I', 'I', INTENT])
m_run = M(C, 'run', 'V', [])

getExt = M(C, 'getExternalFilesDir', FILE, [STR])
fileInit = M(FILE, '<init>', 'V', [FILE, STR])
mkdirs = M(FILE, 'mkdirs', 'Z', [])
flist = M(FILE, 'list', '[' + STR, [])
fexists = M(FILE, 'exists', 'Z', [])
fdelete = M(FILE, 'delete', 'Z', [])
sbInit = M(SB, '<init>', 'V', [])
sbApp = M(SB, 'append', SB, [STR])
sbAppI = M(SB, 'append', SB, ['I'])
sbStr = M(SB, 'toString', STR, [])
bInit = M(BLD, '<init>', 'V', [CTX])
bTitle = M(BLD, 'setTitle', BLD, [CS])
bMsg = M(BLD, 'setMessage', BLD, [CS])
bPos = M(BLD, 'setPositiveButton', BLD, [CS, OCL])
bNeg = M(BLD, 'setNegativeButton', BLD, [CS, OCL])
bNeu = M(BLD, 'setNeutralButton', BLD, [CS, OCL])
bCanc = M(BLD, 'setCancelable', BLD, ['Z'])
bShow = M(BLD, 'show', 'Landroid/app/AlertDialog;', [])
intInitCls = M(INTENT, '<init>', 'V', [CTX, 'Ljava/lang/Class;'])
intInitStr = M(INTENT, '<init>', 'V', [STR])
intGetData = M(INTENT, 'getData', URI, [])
startAct = M(C, 'startActivity', 'V', [INTENT])
startActRes = M(C, 'startActivityForResult', 'V', [INTENT, 'I'])
finish = M(C, 'finish', 'V', [])
toastMake = M(TOAST, 'makeText', TOAST, [CTX, CS, 'I'])
toastShow = M(TOAST, 'show', 'V', [])
threadInit = M('Ljava/lang/Thread;', '<init>', 'V', [RUN])
threadStart = M('Ljava/lang/Thread;', 'start', 'V', [])
getCR = M(C, 'getContentResolver', CR, [])
treeId = M(DC, 'getTreeDocumentId', STR, [URI])
childUri = M(DC, 'buildChildDocumentsUriUsingTree', URI, [URI, STR])
docUri = M(DC, 'buildDocumentUriUsingTree', URI, [URI, STR])
query = M(CR, 'query', CUR, [URI, '[' + STR, STR, '[' + STR, STR])
openIn = M(CR, 'openInputStream', IS, [URI])
curNext = M(CUR, 'moveToNext', 'Z', [])
curGet = M(CUR, 'getString', STR, ['I'])
curClose = M(CUR, 'close', 'V', [])
lower = M(STR, 'toLowerCase', STR, [])
endsWith = M(STR, 'endsWith', 'Z', [STR])
fosInit = M(FOS, '<init>', 'V', [FILE])
isRead = M(IS, 'read', 'I', ['[B'])
isClose = M(IS, 'close', 'V', [])
osWrite = M(OS, 'write', 'V', ['[B', 'I', 'I'])
osClose = M(OS, 'close', 'V', [])
thrStr = M('Ljava/lang/Throwable;', 'toString', STR, [])
runUi = M(C, 'runOnUiThread', 'V', [RUN])

def toast(c, ctx, msgreg, tmp):
    c.const4(tmp, 1)
    c.invoke('static', [ctx, msgreg, tmp], toastMake); c.move_result_object(msgreg)
    c.invoke('virtual', [msgreg], toastShow)

# <init>
c_init = Code(1, 1); c_init.invoke('direct', [0], m_actinit); c_init.return_void()

# onCreate(Bundle)  regs: p0=v0 p1=v1
c_oc = Code(2, 2)
c_oc.invoke('super', [0, 1], m_superOnCreate)
c_oc.invoke('virtual', [0], m_showMenu)
c_oc.return_void()

# paksDir  v0..v2, p0=v3
c = Code(4, 1); P = 3
c.const4(0, 0); c.invoke('virtual', [P, 0], getExt); c.move_result_object(0)
c.new_instance(1, FILE); c.const_string(2, 'Paks'); c.invoke('direct', [1, 0, 2], fileInit)
c.invoke('virtual', [1], mkdirs)
c.return_object(1)
c_paks = c

# showMenu  v0..v6, p0=v7
c = Code(8, 1); P = 7
c.invoke('virtual', [P], m_paksDir); c.move_result_object(0)
c.invoke('virtual', [0], flist); c.move_result_object(1)
c.new_instance(2, SB); c.invoke('direct', [2], sbInit)
c.const_string(3, 'Pak nella cartella del gioco:\n'); c.invoke('virtual', [2, 3], sbApp)
c.if_z('eqz', 1, 'nolist')
c.array_length(4, 1); c.const4(5, 0)
c.L('loop'); c.if_2('ge', 5, 4, 'nolist')
c.aget_object(3, 1, 5); c.invoke('virtual', [2, 3], sbApp)
c.const_string(3, '\n'); c.invoke('virtual', [2, 3], sbApp)
c.add_lit8(5, 5, 1); c.goto('loop')
c.L('nolist')
c.const_string(3, '\nGIOCA: avvia OpenBOR (con piu pak scegli dal menu del gioco).\nSCEGLI CARTELLA: copia qui tutti i .pak di una cartella.')
c.invoke('virtual', [2, 3], sbApp)
c.new_instance(6, BLD); c.invoke('direct', [6, P], bInit)
c.const_string(3, 'OpenBOR'); c.invoke('virtual', [6, 3], bTitle)
c.invoke('virtual', [2], sbStr); c.move_result_object(3); c.invoke('virtual', [6, 3], bMsg)
c.const_string(3, 'Gioca'); c.invoke('virtual', [6, 3, P], bPos)
c.const_string(3, 'Scegli cartella'); c.invoke('virtual', [6, 3, P], bNeg)
c.const_string(3, 'Esci'); c.invoke('virtual', [6, 3, P], bNeu)
c.const4(3, 0); c.invoke('virtual', [6, 3], bCanc)
c.invoke('virtual', [6], bShow)
c.return_void()
c_menu = c

# onClick(DialogInterface, int)  v0,v1, p0=v2 p1=v3 p2=v4
c = Code(5, 3); P = 2
c.const4(0, -1); c.if_2('ne', 4, 0, 'notplay')
c.new_instance(0, INTENT); c.const_class(1, 'Lorg/openbor/engine/GameActivity;')
c.invoke('direct', [0, P, 1], intInitCls)
c.invoke('virtual', [P, 0], startAct); c.invoke('virtual', [P], finish); c.return_void()
c.L('notplay'); c.const4(0, -2); c.if_2('ne', 4, 0, 'exit')
c.invoke('virtual', [P], m_openTree); c.return_void()
c.L('exit'); c.invoke('virtual', [P], finish); c.return_void()
c_click = c

# openTree  v0,v1,v2 p0=v3
c = Code(4, 1); P = 3
c.L('ts')
c.new_instance(0, INTENT); c.const_string(1, 'android.intent.action.OPEN_DOCUMENT_TREE')
c.invoke('direct', [0, 1], intInitStr)
c.const16(1, 42); c.invoke('virtual', [P, 0, 1], startActRes)
c.L('te'); c.return_void()
c.L('h')
c.const_string(0, 'Selettore cartelle non disponibile su questo dispositivo')
toast(c, P, 0, 1)
c.invoke('virtual', [P], m_showMenu); c.return_void()
c.try_catch_all('ts', 'te', 'h')
c_tree = c

# onActivityResult(I,I,Intent)  v0,v1 p0=v2 p1=v3 p2=v4 p3=v5
c = Code(6, 4); P = 2
c.invoke('super', [P, 3, 4, 5], m_superAR)
c.const4(0, -1); c.if_2('ne', 4, 0, 'cancel')
c.if_z('eqz', 5, 'cancel')
c.invoke('virtual', [5], intGetData); c.move_result_object(0)
c.if_z('eqz', 0, 'cancel')
c.iput_object(0, P, f_tree)
c.const4(0, 1); c.iput(0, P, f_mode)
c.const_string(0, 'Copia dei pak in corso, attendi...'); toast(c, P, 0, 1)
c.new_instance(0, 'Ljava/lang/Thread;'); c.invoke('direct', [0, P], threadInit)
c.invoke('virtual', [0], threadStart); c.return_void()
c.L('cancel'); c.invoke('virtual', [P], m_showMenu); c.return_void()
c_ar = c

# run  v0..v12, p0=v13
c = Code(14, 1); P = 13
c.iget(0, P, f_mode); c.const4(1, 1); c.if_2('eq', 0, 1, 'copy')
c.iget_object(0, P, f_result); toast(c, P, 0, 1)
c.invoke('virtual', [P], m_showMenu); c.return_void()
c.L('copy')
c.const4(0, 2); c.iput(0, P, f_mode)
c.const4(8, 0); c.const4(12, 0)
c.L('ts')
c.invoke('virtual', [P], m_paksDir); c.move_result_object(7)
c.iget_object(11, P, f_tree)
c.invoke('static', [11], treeId); c.move_result_object(0)
c.invoke('static', [11, 0], childUri); c.move_result_object(2)
c.invoke('virtual', [P], getCR); c.move_result_object(10)
c.move_object(1, 10)
c.const4(0, 2); c.new_array(3, 0, '[' + STR)
c.const4(0, 0); c.const_string(4, 'document_id'); c.aput_object(4, 3, 0)
c.const4(0, 1); c.const_string(4, '_display_name'); c.aput_object(4, 3, 0)
c.const4(4, 0); c.const4(5, 0); c.const4(6, 0)
c.invoke_range('virtual', 1, 6, query); c.move_result_object(9)
c.if_z('eqz', 9, 'done')
c.L('loop')
c.invoke('interface', [9], curNext); c.move_result(0)
c.if_z('eqz', 0, 'closecur')
c.const4(0, 1); c.invoke('interface', [9, 0], curGet); c.move_result_object(1)
c.if_z('eqz', 1, 'loop')
c.invoke('virtual', [1], lower); c.move_result_object(0)
c.const_string(2, '.pak'); c.invoke('virtual', [0, 2], endsWith); c.move_result(0)
c.if_z('eqz', 0, 'loop')
c.new_instance(2, FILE); c.invoke('direct', [2, 7, 1], fileInit)
c.invoke('virtual', [2], fexists); c.move_result(0)
c.if_z('nez', 0, 'loop')
c.move_object(12, 2)
c.const4(0, 0); c.invoke('interface', [9, 0], curGet); c.move_result_object(0)
c.invoke('static', [11, 0], docUri); c.move_result_object(3)
c.invoke('virtual', [10, 3], openIn); c.move_result_object(3)
c.new_instance(4, FOS); c.invoke('direct', [4, 2], fosInit)
c.const32(0, 0x10000); c.new_array(5, 0, '[B')
c.L('cp')
c.invoke('virtual', [3, 5], isRead); c.move_result(6)
c.if_z('lez', 6, 'cpdone')
c.const4(0, 0); c.invoke('virtual', [4, 5, 0, 6], osWrite)
c.goto('cp')
c.L('cpdone')
c.invoke('virtual', [3], isClose); c.invoke('virtual', [4], osClose)
c.const4(12, 0)
c.add_lit8(8, 8, 1)
c.goto('loop')
c.L('closecur')
c.invoke('interface', [9], curClose)
c.L('done')
c.new_instance(0, SB); c.invoke('direct', [0], sbInit)
c.const_string(1, 'Pak copiati: '); c.invoke('virtual', [0, 1], sbApp)
c.invoke('virtual', [0, 8], sbAppI)
c.invoke('virtual', [0], sbStr); c.move_result_object(0)
c.iput_object(0, P, f_result)
c.L('te')
c.L('post')
c.invoke('virtual', [P, P], runUi); c.return_void()
c.L('h')
c.move_exception(0)
c.if_z('eqz', 12, 'nodel'); c.invoke('virtual', [12], fdelete)
c.L('nodel')
c.new_instance(1, SB); c.invoke('direct', [1], sbInit)
c.const_string(2, 'Errore durante la copia: '); c.invoke('virtual', [1, 2], sbApp)
c.invoke('virtual', [0], thrStr); c.move_result_object(0)
c.invoke('virtual', [1, 0], sbApp)
c.invoke('virtual', [1], sbStr); c.move_result_object(1)
c.iput_object(1, P, f_result)
c.goto('post')
c.try_catch_all('ts', 'te', 'h')
c_run = c

dx = Dex()
dx.addclass(C, ACT, [OCL, RUN],
            [(f_mode, 2), (f_tree, 2), (f_result, 2)],
            [(m_init, 0x10001, c_init)],
            [(m_onCreate, 0x4, c_oc), (m_paksDir, 1, c_paks), (m_showMenu, 1, c_menu), (m_onClick, 1, c_click),
             (m_openTree, 1, c_tree), (m_onAR, 0x4, c_ar), (m_run, 1, c_run)])
open(sys.argv[1], 'wb').write(dx.build())
print('ok')

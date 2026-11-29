import sys
sys.path.insert(0, '/home/claude/scripts')
from dexgen import *

C = 'Lorg/openbor/engine/FolderLauncher;'
ACT = 'Landroid/app/Activity;'
STR = 'Ljava/lang/String;'; FILE = 'Ljava/io/File;'
INTENT = 'Landroid/content/Intent;'; CTX = 'Landroid/content/Context;'
SB = 'Ljava/lang/StringBuilder;'; CS = 'Ljava/lang/CharSequence;'
BLD = 'Landroid/app/AlertDialog$Builder;'; OCL = 'Landroid/content/DialogInterface$OnClickListener;'
DI = 'Landroid/content/DialogInterface;'; TOAST = 'Landroid/widget/Toast;'
RUN = 'Ljava/lang/Runnable;'
IS = 'Ljava/io/InputStream;'; OS = 'Ljava/io/OutputStream;'
FIS = 'Ljava/io/FileInputStream;'; FOS = 'Ljava/io/FileOutputStream;'
PERM = 'android.permission.READ_EXTERNAL_STORAGE'
M = Method; F = Field

PD = 'Landroid/app/ProgressDialog;'
f_prog = F(C, 'prog', PD)
f_mode = F(C, 'mode', 'I'); f_result = F(C, 'result', STR); f_cur = F(C, 'cur', FILE)
sdkInt = F('Landroid/os/Build$VERSION;', 'SDK_INT', 'I')

m_init = M(C, '<init>', 'V', [])
m_actinit = M(ACT, '<init>', 'V', [])
m_onCreate = M(C, 'onCreate', 'V', ['Landroid/os/Bundle;'])
m_superOnCreate = M(ACT, 'onCreate', 'V', ['Landroid/os/Bundle;'])
m_paksDir = M(C, 'paksDir', FILE, [])
m_showMenu = M(C, 'showMenu', 'V', [])
m_onClick = M(C, 'onClick', 'V', [DI, 'I'])
m_startScan = M(C, 'startScan', 'V', [])
m_onPerm = M(C, 'onRequestPermissionsResult', 'V', ['I', '[' + STR, '[I'])
m_run = M(C, 'run', 'V', [])
m_scanRoot = M(C, 'scanRoot', 'I', [FILE, FILE])
m_scanDir = M(C, 'scanTree', 'I', [FILE, FILE, 'I'])
fisDir = M(FILE, 'isDirectory', 'Z', [])
strEq = M(STR, 'equals', 'Z', ['Ljava/lang/Object;'])
startsWith = M(STR, 'startsWith', 'Z', [STR])
m_copy = M(C, 'copyFile', 'V', [FILE, FILE])

getExt = M(C, 'getExternalFilesDir', FILE, [STR])
fileInit = M(FILE, '<init>', 'V', [FILE, STR])
fileInitS = M(FILE, '<init>', 'V', [STR])
mkdirs = M(FILE, 'mkdirs', 'Z', [])
flist = M(FILE, 'list', '[' + STR, [])
flistFiles = M(FILE, 'listFiles', '[' + FILE, [])
fexists = M(FILE, 'exists', 'Z', [])
fisFile = M(FILE, 'isFile', 'Z', [])
fname = M(FILE, 'getName', STR, [])
fdelete = M(FILE, 'delete', 'Z', [])
sbInit = M(SB, '<init>', 'V', [])
sbApp = M(SB, 'append', SB, [STR])
sbAppI = M(SB, 'append', SB, ['I'])
sbStr = M(SB, 'toString', STR, [])
bInit = M(BLD, '<init>', 'V', [CTX, 'I'])
bTitle = M(BLD, 'setTitle', BLD, [CS])
bMsg = M(BLD, 'setMessage', BLD, [CS])
bPos = M(BLD, 'setPositiveButton', BLD, [CS, OCL])
bNeg = M(BLD, 'setNegativeButton', BLD, [CS, OCL])
bNeu = M(BLD, 'setNeutralButton', BLD, [CS, OCL])
bCanc = M(BLD, 'setCancelable', BLD, ['Z'])
bShow = M(BLD, 'show', 'Landroid/app/AlertDialog;', [])
intInitCls = M(INTENT, '<init>', 'V', [CTX, 'Ljava/lang/Class;'])
startAct = M(C, 'startActivity', 'V', [INTENT])
finish = M(C, 'finish', 'V', [])
toastMake = M(TOAST, 'makeText', TOAST, [CTX, CS, 'I'])
toastShow = M(TOAST, 'show', 'V', [])
threadInit = M('Ljava/lang/Thread;', '<init>', 'V', [RUN])
threadStart = M('Ljava/lang/Thread;', 'start', 'V', [])
checkPerm = M(C, 'checkSelfPermission', 'I', [STR])
reqPerm = M(C, 'requestPermissions', 'V', ['[' + STR, 'I'])
extStorage = M('Landroid/os/Environment;', 'getExternalStorageDirectory', FILE, [])
lower = M(STR, 'toLowerCase', STR, [])
endsWith = M(STR, 'endsWith', 'Z', [STR])
fisInit = M(FIS, '<init>', 'V', [FILE])
fosInit = M(FOS, '<init>', 'V', [FILE])
isRead = M(IS, 'read', 'I', ['[B'])
isClose = M(IS, 'close', 'V', [])
osWrite = M(OS, 'write', 'V', ['[B', 'I', 'I'])
osClose = M(OS, 'close', 'V', [])
thrStr = M('Ljava/lang/Throwable;', 'toString', STR, [])
runUi = M(C, 'runOnUiThread', 'V', [RUN])
UEH = 'Ljava/lang/Thread$UncaughtExceptionHandler;'
THR = 'Ljava/lang/Throwable;'
setDefH = M('Ljava/lang/Thread;', 'setDefaultUncaughtExceptionHandler', 'V', [UEH])
m_uncaught = M(C, 'uncaughtException', 'V', ['Ljava/lang/Thread;', THR])
m_readCrash = M(C, 'readCrash', STR, [])
m_crashFile = M(C, 'crashFile', FILE, [])
stackStr = M('Landroid/util/Log;', 'getStackTraceString', STR, [THR])
getBytes = M(STR, 'getBytes', '[B', [])
strInitB = M(STR, '<init>', 'V', ['[B', 'I', 'I'])
osWrite1 = M(OS, 'write', 'V', ['[B'])
myPid = M('Landroid/os/Process;', 'myPid', 'I', [])
killProc = M('Landroid/os/Process;', 'killProcess', 'V', ['I'])
isFinishing = M(C, 'isFinishing', 'Z', [])
TG = 'Lorg/openbor/engine/TvGameActivity;'; GA = 'Lorg/openbor/engine/GameActivity;'
SDL = 'Lorg/libsdl/app/SDLActivity;'; KE = 'Landroid/view/KeyEvent;'; ME = 'Landroid/view/MotionEvent;'
f_names = F(C, 'names', '[' + STR)
m_libDir = M(C, 'libDir', FILE, [])
m_moveAll = M(C, 'moveAll', 'V', [FILE, FILE])
m_play = M(C, 'play', 'V', ['I'])
renameTo = M(FILE, 'renameTo', 'Z', [FILE])
arrSort = M('Ljava/util/Arrays;', 'sort', 'V', ['[Ljava/lang/Object;'])
bItems = M(BLD, 'setItems', BLD, ['[' + CS, OCL])
pdInit = M(PD, '<init>', 'V', [CTX, 'I'])
pdTitle = M(PD, 'setTitle', 'V', [CS])
pdMsg = M(PD, 'setMessage', 'V', [CS])
pdCanc = M(PD, 'setCancelable', 'V', ['Z'])
pdShow = M(PD, 'show', 'V', [])
pdDismiss = M(PD, 'dismiss', 'V', [])

def toast(c, ctx, msgreg, tmp):
    c.const4(tmp, 1)
    c.invoke('static', [ctx, msgreg, tmp], toastMake); c.move_result_object(msgreg)
    c.invoke('virtual', [msgreg], toastShow)

def add_int(c, a, b, cc): c.raw([0x90 | a << 8, b | cc << 8])
def ret(c, a): c.op11x(0x0f, a)
def aget(c, a, arr, idx): c.raw([0x44 | a << 8, arr | idx << 8])
def sget(c, a, f): c.raw([0x60 | a << 8, 0], ref=('f', f))

# <init>
c_init = Code(1, 1); c_init.invoke('direct', [0], m_actinit); c_init.return_void()

# onCreate
c_oc = Code(4, 2)
c_oc.invoke('super', [2, 3], m_superOnCreate)
c_oc.invoke('static', [2], setDefH)
c_oc.invoke('virtual', [2], m_readCrash); c_oc.move_result_object(0)
c_oc.if_z('eqz', 0, 'scan')
c_oc.new_instance(1, BLD); c_oc.const4(3, 4); c_oc.invoke('direct', [1, 2, 3], bInit)
c_oc.const_string(3, "Errore dell'ultima volta (fai una foto e mandala)"); c_oc.invoke('virtual', [1, 3], bTitle)
c_oc.invoke('virtual', [1, 0], bMsg)
c_oc.const_string(3, 'Continua'); c_oc.invoke('virtual', [1, 3, 2], bPos)
c_oc.const4(3, 0); c_oc.invoke('virtual', [1, 3], bCanc)
c_oc.invoke('virtual', [1], bShow); c_oc.return_void()
c_oc.L('scan')
c_oc.invoke('virtual', [2], m_startScan)
c_oc.return_void()

# paksDir
c = Code(4, 1); P = 3
c.const4(0, 0); c.invoke('virtual', [P, 0], getExt); c.move_result_object(0)
c.new_instance(1, FILE); c.const_string(2, 'Paks'); c.invoke('direct', [1, 0, 2], fileInit)
c.invoke('virtual', [1], mkdirs)
c.return_object(1)
c_paks = c

# libDir
c = Code(4, 1); P = 3
c.const4(0, 0); c.invoke('virtual', [P, 0], getExt); c.move_result_object(0)
c.new_instance(1, FILE); c.const_string(2, 'Library'); c.invoke('direct', [1, 0, 2], fileInit)
c.invoke('virtual', [1], mkdirs)
c.return_object(1)
c_lib = c

# moveAll(File from, File to)  v0..v5, p0=v6 p1=v7 p2=v8
c = Code(9, 3)
c.invoke('virtual', [7], flistFiles); c.move_result_object(0)
c.if_z('eqz', 0, 'ret')
c.array_length(1, 0); c.const4(2, 0)
c.L('l'); c.if_2('ge', 2, 1, 'ret')
c.aget_object(3, 0, 2)
c.invoke('virtual', [3], fname); c.move_result_object(4)
c.new_instance(5, FILE); c.invoke('direct', [5, 8, 4], fileInit)
c.invoke('virtual', [3, 5], renameTo)
c.add_lit8(2, 2, 1); c.goto('l')
c.L('ret'); c.return_void()
c_move = c

# play(int idx)  v0..v4, p0=v5 p1=v6
c = Code(7, 2); P = 5
c.iget_object(0, P, f_names); c.if_z('eqz', 0, 'ret')
c.aget_object(0, 0, 6)
c.invoke('virtual', [P], m_libDir); c.move_result_object(1)
c.invoke('virtual', [P], m_paksDir); c.move_result_object(2)
c.invoke('virtual', [P, 2, 1], m_moveAll)
c.new_instance(3, FILE); c.invoke('direct', [3, 1, 0], fileInit)
c.new_instance(4, FILE); c.invoke('direct', [4, 2, 0], fileInit)
c.invoke('virtual', [3, 4], renameTo)
c.new_instance(3, INTENT); c.const_class(4, TG)
c.invoke('direct', [3, P, 4], intInitCls)
c.invoke('virtual', [P, 3], startAct); c.invoke('virtual', [P], finish)
c.L('ret'); c.return_void()
c_play = c

# showMenu  v0..v8, p0=v9
c = Code(10, 1); P = 9
c.invoke('virtual', [P], isFinishing); c.move_result(0)
c.if_z('eqz', 0, 'alive'); c.return_void(); c.L('alive')
c.invoke('virtual', [P], m_paksDir); c.move_result_object(0)
c.invoke('virtual', [P], m_libDir); c.move_result_object(1)
c.invoke('virtual', [P, 0, 1], m_moveAll)
c.invoke('virtual', [1], flist); c.move_result_object(2)
c.if_z('eqz', 2, 'nosort'); c.invoke('static', [2], arrSort); c.L('nosort')
c.iput_object(2, P, f_names)
c.iget_object(3, P, f_result); c.if_z('eqz', 3, 'nores')
toast(c, P, 3, 4)
c.const4(3, 0); c.iput_object(3, P, f_result)
c.L('nores')
c.new_instance(5, BLD); c.const4(3, 4); c.invoke('direct', [5, P, 3], bInit)
c.const_string(3, 'OpenBOR - scegli il gioco'); c.invoke('virtual', [5, 3], bTitle)
c.if_z('eqz', 2, 'empty')
c.array_length(3, 2); c.if_z('eqz', 3, 'empty')
c.invoke('virtual', [5, 2, P], bItems)
c.goto('btn')
c.L('empty')
c.const_string(3, 'Nessun pak trovato.\n\nCopia i file .pak in qualsiasi cartella della memoria interna o di una chiavetta USB, poi premi Cerca di nuovo.')
c.invoke('virtual', [5, 3], bMsg)
c.L('btn')
c.const_string(3, 'Cerca di nuovo'); c.invoke('virtual', [5, 3, P], bNeg)
c.const_string(3, 'Esci'); c.invoke('virtual', [5, 3, P], bNeu)
c.const4(3, 0); c.invoke('virtual', [5, 3], bCanc)
c.L('sts'); c.invoke('virtual', [5], bShow); c.L('ste')
c.return_void()
c.L('sh'); c.return_void()
c.try_catch_all('sts', 'ste', 'sh')
c_menu = c

# crashFile  v0,v1,v2 p0=v3
c = Code(4, 1); P = 3
c.const4(0, 0); c.invoke('virtual', [P, 0], getExt); c.move_result_object(0)
c.new_instance(1, FILE); c.const_string(2, 'crash.txt'); c.invoke('direct', [1, 0, 2], fileInit)
c.return_object(1)
c_cfile = c

# readCrash -> String or null   v0..v4 p0=v5
c = Code(6, 1); P = 5
c.L('ts')
c.invoke('virtual', [P], m_crashFile); c.move_result_object(0)
c.invoke('virtual', [0], fexists); c.move_result(1)
c.if_z('eqz', 1, 'none')
c.new_instance(1, FIS); c.invoke('direct', [1, 0], fisInit)
c.const16(2, 3000); c.new_array(2, 2, '[B')
c.invoke('virtual', [1, 2], isRead); c.move_result(3)
c.invoke('virtual', [1], isClose)
c.invoke('virtual', [0], fdelete)
c.if_z('lez', 3, 'none')
c.new_instance(1, STR); c.const4(4, 0); c.invoke('direct', [1, 2, 4, 3], strInitB)
c.L('te')
c.return_object(1)
c.L('none'); c.const4(1, 0); c.return_object(1)
c.L('h'); c.const4(1, 0); c.return_object(1)
c.try_catch_all('ts', 'te', 'h')
c_rcrash = c

# uncaughtException(Thread, Throwable)  v0..v2 p0=v3 p1=v4 p2=v5
c = Code(6, 3); P = 3
c.L('ts')
c.invoke('static', [5], stackStr); c.move_result_object(0)
c.invoke('virtual', [P], m_crashFile); c.move_result_object(1)
c.new_instance(2, FOS); c.invoke('direct', [2, 1], fosInit)
c.invoke('virtual', [0], getBytes); c.move_result_object(0)
c.invoke('virtual', [2, 0], osWrite1)
c.invoke('virtual', [2], osClose)
c.L('te')
c.L('kill')
c.invoke('static', [], myPid); c.move_result(0)
c.invoke('static', [0], killProc)
c.return_void()
c.L('h'); c.goto('kill')
c.try_catch_all('ts', 'te', 'h')
c_unc = c

# onClick(DialogInterface, int)  v0,v1, p0=v2 p1=v3 p2=v4
c = Code(5, 3); P = 2
c.if_z('ltz', 4, 'btn')
c.invoke('virtual', [P, 4], m_play); c.return_void()
c.L('btn'); c.const4(0, -3); c.if_2('eq', 4, 0, 'exit')
c.invoke('virtual', [P], m_startScan); c.return_void()
c.L('exit'); c.invoke('virtual', [P], finish); c.return_void()
c_click = c

# startScan  v0..v2, p0=v3
c = Code(4, 1); P = 3
sget(c, 0, sdkInt); c.const16(1, 23); c.if_2('lt', 0, 1, 'go')
c.const_string(0, PERM); c.invoke('virtual', [P, 0], checkPerm); c.move_result(1)
c.if_z('eqz', 1, 'go')
c.const4(1, 1); c.new_array(2, 1, '[' + STR)
c.const4(1, 0); c.aput_object(0, 2, 1)
c.const16(1, 7); c.invoke('virtual', [P, 2, 1], reqPerm)
c.return_void()
c.L('go')
c.invoke('virtual', [P], m_paksDir); c.move_result_object(0)
c.invoke('virtual', [P], m_libDir); c.move_result_object(1)
c.invoke('virtual', [P, 0, 1], m_moveAll)
c.const4(0, 0); c.iput(0, P, f_mode)
c.new_instance(0, PD); c.const4(1, 4); c.invoke('direct', [0, P, 1], pdInit)
c.const_string(1, 'OpenBOR'); c.invoke('virtual', [0, 1], pdTitle)
c.const_string(1, 'Ricerca e copia dei pak in corso...\nCon pak grandi o tanti pak puo richiedere qualche minuto: non chiudere.')
c.invoke('virtual', [0, 1], pdMsg)
c.const4(1, 0); c.invoke('virtual', [0, 1], pdCanc)
c.invoke('virtual', [0], pdShow)
c.iput_object(0, P, f_prog)
c.new_instance(0, 'Ljava/lang/Thread;'); c.invoke('direct', [0, P], threadInit)
c.invoke('virtual', [0], threadStart)
c.return_void()
c_scan = c

# onRequestPermissionsResult(I,[String,[I)  v0,v1, p0=v2 p1=v3 p2=v4 p3=v5
c = Code(6, 4); P = 2
c.if_z('eqz', 5, 'denied')
c.array_length(0, 5); c.if_z('eqz', 0, 'denied')
c.const4(0, 0); aget(c, 1, 5, 0)
c.if_z('nez', 1, 'denied')
c.invoke('virtual', [P], m_startScan); c.return_void()
c.L('denied')
c.const_string(0, 'Permesso negato: senza accesso alla memoria non posso cercare i pak. Puoi attivarlo in Impostazioni > App > OpenBOR > Autorizzazioni.')
c.iput_object(0, P, f_result)
c.invoke('virtual', [P], m_showMenu); c.return_void()
c_perm = c

# run  v0..v8, p0=v9
c = Code(10, 1); P = 9
c.iget(0, P, f_mode); c.if_z('eqz', 0, 'scan')
c.iget_object(0, P, f_prog); c.if_z('eqz', 0, 'nopd')
c.L('pts'); c.invoke('virtual', [0], pdDismiss); c.L('pte')
c.L('nopd'); c.const4(0, 0); c.iput_object(0, P, f_prog)
c.invoke('virtual', [P], m_showMenu); c.return_void()
c.L('ph'); c.goto('nopd')
c.L('scan')
c.const4(0, 1); c.iput(0, P, f_mode)
c.const4(8, 0)
c.L('ts')
c.invoke('virtual', [P], m_libDir); c.move_result_object(7)
c.invoke('static', [], extStorage); c.move_result_object(0)
c.const4(5, 6); c.invoke('virtual', [P, 0, 7, 5], m_scanDir); c.move_result(0)
add_int(c, 8, 8, 0)
c.new_instance(1, FILE); c.const_string(0, '/storage'); c.invoke('direct', [1, 0], fileInitS)
c.invoke('virtual', [1], flistFiles); c.move_result_object(2)
c.if_z('eqz', 2, 'done')
c.array_length(3, 2); c.const4(4, 0)
c.L('l'); c.if_2('ge', 4, 3, 'done')
c.aget_object(0, 2, 4)
c.const4(5, 6); c.invoke('virtual', [P, 0, 7, 5], m_scanDir); c.move_result(0)
add_int(c, 8, 8, 0)
c.add_lit8(4, 4, 1); c.goto('l')
c.L('done')
c.new_instance(0, SB); c.invoke('direct', [0], sbInit)
c.const_string(1, 'Pak nuovi trovati e copiati: '); c.invoke('virtual', [0, 1], sbApp)
c.invoke('virtual', [0, 8], sbAppI)
c.invoke('virtual', [0], sbStr); c.move_result_object(0)
c.iput_object(0, P, f_result)
c.L('te')
c.L('post')
c.invoke('virtual', [P, P], runUi); c.return_void()
c.L('h')
c.move_exception(0)
c.iget_object(1, P, f_cur)
c.if_z('eqz', 1, 'nodel'); c.invoke('virtual', [1], fdelete)
c.L('nodel')
c.new_instance(1, SB); c.invoke('direct', [1], sbInit)
c.const_string(2, 'Errore durante la copia: '); c.invoke('virtual', [1, 2], sbApp)
c.invoke('virtual', [0], thrStr); c.move_result_object(0)
c.invoke('virtual', [1, 0], sbApp)
c.invoke('virtual', [1], sbStr); c.move_result_object(1)
c.iput_object(1, P, f_result)
c.goto('post')
c.try_catch_all('pts', 'pte', 'ph')
c.try_catch_all('ts', 'te', 'h')
c_run = c

# scanRoot(File r, File dest)I  v0..v3, p0=v4 p1=v5 p2=v6
c = Code(7, 3); P = 4
c.invoke('virtual', [P, 5, 6], m_scanDir); c.move_result(0)
for sub in ['OpenBOR', 'OpenBOR/Paks', 'Download', 'Download/OpenBOR', 'Paks']:
    c.new_instance(1, FILE); c.const_string(2, sub); c.invoke('direct', [1, 5, 2], fileInit)
    c.invoke('virtual', [P, 1, 6], m_scanDir); c.move_result(3)
    add_int(c, 0, 0, 3)
ret(c, 0)
c_root = c

# scanTree(File dir, File dest, int depth)I  v0..v7, p0=v8 p1=v9 p2=v10 p3=v11
c = Code(12, 4); P = 8
c.const4(0, 0)
c.invoke('virtual', [9], flistFiles); c.move_result_object(1)
c.if_z('eqz', 1, 'ret')
c.array_length(2, 1); c.const4(3, 0)
c.L('l'); c.if_2('ge', 3, 2, 'ret')
c.aget_object(4, 1, 3)
c.invoke('virtual', [4], fisDir); c.move_result(5)
c.if_z('eqz', 5, 'file')
c.if_z('lez', 11, 'next')
c.invoke('virtual', [4], fname); c.move_result_object(5)
c.const_string(6, 'Android'); c.invoke('virtual', [5, 6], strEq); c.move_result(6)
c.if_z('nez', 6, 'next')
c.const_string(6, '.'); c.invoke('virtual', [5, 6], startsWith); c.move_result(6)
c.if_z('nez', 6, 'next')
c.add_lit8(6, 11, -1)
c.invoke('virtual', [P, 4, 10, 6], m_scanDir); c.move_result(6)
add_int(c, 0, 0, 6)
c.goto('next')
c.L('file')
c.invoke('virtual', [4], fname); c.move_result_object(5)
c.invoke('virtual', [5], lower); c.move_result_object(6)
c.const_string(7, '.pak'); c.invoke('virtual', [6, 7], endsWith); c.move_result(6)
c.if_z('eqz', 6, 'next')
c.new_instance(6, FILE); c.invoke('direct', [6, 10, 5], fileInit)
c.invoke('virtual', [6], fexists); c.move_result(7)
c.if_z('nez', 7, 'next')
c.iput_object(6, P, f_cur)
c.invoke('virtual', [P, 4, 6], m_copy)
c.const4(7, 0); c.iput_object(7, P, f_cur)
c.add_lit8(0, 0, 1)
c.L('next'); c.add_lit8(3, 3, 1); c.goto('l')
c.L('ret'); ret(c, 0)
c_dir = c

# copyFile(File src, File dst)  v0..v4, p0=v5 p1=v6 p2=v7
c = Code(8, 3)
c.new_instance(0, FIS); c.invoke('direct', [0, 6], fisInit)
c.new_instance(1, FOS); c.invoke('direct', [1, 7], fosInit)
c.const32(2, 0x10000); c.new_array(2, 2, '[B')
c.L('l')
c.invoke('virtual', [0, 2], isRead); c.move_result(3)
c.if_z('lez', 3, 'd')
c.const4(4, 0); c.invoke('virtual', [1, 2, 4, 3], osWrite)
c.goto('l')
c.L('d')
c.invoke('virtual', [0], isClose); c.invoke('virtual', [1], osClose)
c.return_void()
c_copy = c

# ===== TvGameActivity =====
f_st = F(TG, 'st', '[I')
f_km = F(TG, 'km', 'I'); f_ku = F(TG, 'ku', 'I'); f_kl = F(TG, 'kl', 'I'); f_ks = F(TG, 'ks', 'I'); f_mn = F(TG, 'mn', 'I'); f_ms = F(TG, 'ms', 'I')
kSrc = M(KE, 'getSource', 'I', [])
t_init = M(TG, '<init>', 'V', []); ga_init = M(GA, '<init>', 'V', [])
t_map = M(TG, 'mapKey', 'I', ['I'])
t_dke = M(TG, 'dispatchKeyEvent', 'Z', [KE]); ga_dke = M(GA, 'dispatchKeyEvent', 'Z', [KE])
t_dgm = M(TG, 'dispatchGenericMotionEvent', 'Z', [ME]); ga_dgm = M(GA, 'dispatchGenericMotionEvent', 'Z', [ME])
t_dir = M(TG, 'dir', 'V', ['I', 'I', 'I'])
keyDown = M(SDL, 'onNativeKeyDown', 'V', ['I']); keyUp = M(SDL, 'onNativeKeyUp', 'V', ['I'])
kCode = M(KE, 'getKeyCode', 'I', []); kAct = M(KE, 'getAction', 'I', []); kRep = M(KE, 'getRepeatCount', 'I', [])
mSrc = M(ME, 'getSource', 'I', []); mAct = M(ME, 'getAction', 'I', []); mAxis = M(ME, 'getAxisValue', 'F', ['I'])

c = Code(1, 1); c.invoke('direct', [0], ga_init); c.return_void(); ct_init = c

# mapKey(int)  v0,v1 p0=v2 p1=v3
c = Code(4, 2)
pairs = [(19,19),(20,20),(21,21),(22,22),(23,66),(96,29),(97,32),(99,34),(100,47),(102,54),(103,52),(104,54),(105,52),(108,66),(109,111),(4,111)]
for i,(k,m) in enumerate(pairs):
    c.const16(0, k); c.if_2('ne', 3, 0, 'n%d' % i); c.const16(0, m); ret(c, 0); c.L('n%d' % i)
c.const4(0, -1); ret(c, 0)
ct_map = c

# dispatchKeyEvent(KeyEvent)  v0..v3 p0=v4 p1=v5
c = Code(6, 2)
c.invoke('virtual', [5], kCode); c.move_result(1)
c.invoke('virtual', [4, 1], t_map); c.move_result(0)
c.if_z('gez', 0, 'mapped')
c.iput(1, 4, f_kl); c.invoke('virtual', [5], kSrc); c.move_result(1); c.iput(1, 4, f_ks)
c.iget(1, 4, f_ku); c.add_lit8(1, 1, 1); c.iput(1, 4, f_ku)
c.goto('sup')
c.L('mapped')
c.iget(1, 4, f_km); c.add_lit8(1, 1, 1); c.iput(1, 4, f_km)
c.invoke('virtual', [5], kAct); c.move_result(1)
c.if_z('nez', 1, 'up')
c.invoke('virtual', [5], kRep); c.move_result(1)
c.if_z('nez', 1, 'done')
c.invoke('static', [0], keyDown); c.goto('done')
c.L('up'); c.const4(2, 1); c.if_2('ne', 1, 2, 'done')
c.invoke('static', [0], keyUp)
c.L('done'); c.const4(0, 1); ret(c, 0)
c.L('sup'); c.invoke('super', [4, 5], ga_dke); c.move_result(0); ret(c, 0)
ct_dke = c

def cmpl(c, a, b, cc): c.raw([0x2d | a << 8, b | cc << 8])
def cmpg(c, a, b, cc): c.raw([0x2e | a << 8, b | cc << 8])
def and_int(c, a, b, cc): c.raw([0x95 | a << 8, b | cc << 8])

# dispatchGenericMotionEvent(MotionEvent)  v0..v6 p0=v7 p1=v8
c = Code(9, 2); P = 7
c.invoke('virtual', [8], mSrc); c.move_result(0)
c.iput(0, P, f_ms)
c.iget(1, P, f_mn); c.add_lit8(1, 1, 1); c.iput(1, P, f_mn)
c.const32(1, 0x01000010); and_int(c, 0, 0, 1); c.if_2('ne', 0, 1, 'sup')
c.invoke('virtual', [8], mAct); c.move_result(0)
c.const4(1, 2); c.if_2('ne', 0, 1, 'sup')
c.const16(0, 15); c.invoke('virtual', [8, 0], mAxis); c.move_result(0)
c.const4(1, 0); cmpl(c, 1, 0, 1); c.if_z('nez', 1, 'hx')
c.const4(0, 0); c.invoke('virtual', [8, 0], mAxis); c.move_result(0)
c.L('hx')
c.const16(1, 16); c.invoke('virtual', [8, 1], mAxis); c.move_result(1)
c.const4(2, 0); cmpl(c, 2, 1, 2); c.if_z('nez', 2, 'hy')
c.const4(1, 1); c.invoke('virtual', [8, 1], mAxis); c.move_result(1)
c.L('hy')
c.const32(2, 0xbf000000); c.const32(3, 0x3f000000)
# left: x < -0.5
cmpg(c, 4, 0, 2); c.const4(5, 0); c.if_z('gez', 4, 'a'); c.const4(5, 1); c.L('a')
c.const4(4, 0); c.const16(6, 21); c.invoke('virtual', [P, 4, 5, 6], t_dir)
# right: x > 0.5
cmpl(c, 4, 0, 3); c.const4(5, 0); c.if_z('lez', 4, 'b'); c.const4(5, 1); c.L('b')
c.const4(4, 1); c.const16(6, 22); c.invoke('virtual', [P, 4, 5, 6], t_dir)
# up: y < -0.5
cmpg(c, 4, 1, 2); c.const4(5, 0); c.if_z('gez', 4, 'c'); c.const4(5, 1); c.L('c')
c.const4(4, 2); c.const16(6, 19); c.invoke('virtual', [P, 4, 5, 6], t_dir)
# down: y > 0.5
cmpl(c, 4, 1, 3); c.const4(5, 0); c.if_z('lez', 4, 'd'); c.const4(5, 1); c.L('d')
c.const4(4, 3); c.const16(6, 20); c.invoke('virtual', [P, 4, 5, 6], t_dir)
c.const4(0, 1); ret(c, 0)
c.L('sup'); c.invoke('super', [P, 8], ga_dgm); c.move_result(0); ret(c, 0)
ct_dgm = c

# dir(idx, on, key)  v0,v1 p0=v2 p1=v3 p2=v4 p3=v5
c = Code(6, 4)
c.iget_object(0, 2, f_st); c.if_z('nez', 0, 'ok')
c.const4(0, 4); c.new_array(0, 0, '[I'); c.iput_object(0, 2, f_st)
c.L('ok')
aget(c, 1, 0, 3); c.if_2('eq', 1, 4, 'ret')
c.raw([0x4b | 4 << 8, 0 | 3 << 8])
c.if_z('eqz', 4, 'up')
c.invoke('static', [5], keyDown); c.return_void()
c.L('up'); c.invoke('static', [5], keyUp)
c.L('ret'); c.return_void()
ct_dir = c


TV = 'Landroid/widget/TextView;'; VIEW = 'Landroid/view/View;'
f_tv = F(C, 'tv', TV)
tvInit = M(TV, '<init>', 'V', [CTX]); tvColor = M(TV, 'setTextColor', 'V', ['I'])
tvBg = M(TV, 'setBackgroundColor', 'V', ['I']); tvSize = M(TV, 'setTextSize', 'V', ['F'])
tvPad = M(TV, 'setPadding', 'V', ['I', 'I', 'I', 'I']); tvText = M(TV, 'setText', 'V', [CS])
setCV = M(C, 'setContentView', 'V', [VIEW])
m_setStatus = M(C, 'setStatus', 'V', [STR]); m_showReady = M(C, 'showReady', 'V', [])
m_readLog = M(C, 'readLog', STR, []); m_launch = M(C, 'launch', 'V', [STR])
putExtra = M(INTENT, 'putExtra', INTENT, [STR, STR])
m_readKeys = M(C, 'readKeys', STR, [])
m_dke = M(C, 'dispatchKeyEvent', 'Z', [KE]); act_dke = M(ACT, 'dispatchKeyEvent', 'Z', [KE])
isAvail = M(IS, 'available', 'I', []); isSkip = M(IS, 'skip', 'J', ['J'])

# onCreate  v0..v2 p0=v3 p1=v4
c = Code(5, 2); P = 3
c.invoke('super', [P, 4], m_superOnCreate)
c.invoke('static', [P], setDefH)
c.new_instance(0, TV); c.invoke('direct', [0, P], tvInit); c.iput_object(0, P, f_tv)
c.const4(1, -1); c.invoke('virtual', [0, 1], tvColor)
c.const32(1, 0xff000000); c.invoke('virtual', [0, 1], tvBg)
c.const32(1, 0x41400000); c.invoke('virtual', [0, 1], tvSize)
c.const16(1, 48); c.invoke('virtual', [0, 1, 1, 1, 1], tvPad)
c.invoke('virtual', [P, 0], setCV)
c.invoke('virtual', [P], m_startScan); c.return_void()
n_oc = c

# setStatus(String)  v0 p0=v1 p1=v2
c = Code(3, 2)
c.iget_object(0, 1, f_tv); c.if_z('eqz', 0, 'r'); c.invoke('virtual', [0, 2], tvText); c.L('r'); c.return_void()
n_set = c

# startScan  v0..v2 p0=v3
c = Code(4, 1); P = 3
sget(c, 0, sdkInt); c.const16(1, 23); c.if_2('lt', 0, 1, 'go')
c.const_string(0, PERM); c.invoke('virtual', [P, 0], checkPerm); c.move_result(1)
c.if_z('eqz', 1, 'go')
c.const_string(0, 'Concedi il permesso di accesso alla memoria per trovare i pak.'); c.invoke('virtual', [P, 0], m_setStatus)
c.const4(1, 1); c.new_array(2, 1, '[' + STR)
c.const_string(0, PERM); c.const4(1, 0); c.aput_object(0, 2, 1)
c.const16(1, 7); c.invoke('virtual', [P, 2, 1], reqPerm)
c.return_void()
c.L('go')
c.invoke('virtual', [P], m_paksDir); c.move_result_object(0)
c.invoke('virtual', [P], m_libDir); c.move_result_object(1)
c.invoke('virtual', [P, 1, 0], m_moveAll)
c.const_string(0, 'OpenBOR TV\n\nRicerca e copia dei pak in corso...\nCon pak grandi o tanti pak puo richiedere qualche minuto: non chiudere.')
c.invoke('virtual', [P, 0], m_setStatus)
c.const4(0, 0); c.iput(0, P, f_mode)
c.new_instance(0, 'Ljava/lang/Thread;'); c.invoke('direct', [0, P], threadInit)
c.invoke('virtual', [0], threadStart)
c.return_void()
n_scan = c

# onRequestPermissionsResult  v0,v1 p0=v2 p1=v3 p2=v4 p3=v5
c = Code(6, 4); P = 2
c.if_z('eqz', 5, 'denied')
c.array_length(0, 5); c.if_z('eqz', 0, 'denied')
c.const4(0, 0); aget(c, 1, 5, 0)
c.if_z('nez', 1, 'denied')
c.invoke('virtual', [P], m_startScan); c.return_void()
c.L('denied')
c.const_string(0, 'Permesso negato: non posso cercare i pak. Attivalo in Impostazioni > App > OpenBOR > Autorizzazioni.')
c.iput_object(0, P, f_result)
c.invoke('virtual', [P], m_showReady); c.return_void()
n_perm = c

# run  v0..v8 p0=v9
c = Code(10, 1); P = 9
c.iget(0, P, f_mode); c.if_z('eqz', 0, 'scan')
c.invoke('virtual', [P], m_showReady); c.return_void()
c.L('scan')
c.const4(0, 1); c.iput(0, P, f_mode)
c.const4(8, 0)
c.L('ts')
c.invoke('virtual', [P], m_paksDir); c.move_result_object(7)
c.invoke('static', [], extStorage); c.move_result_object(0)
c.const4(5, 6); c.invoke('virtual', [P, 0, 7, 5], m_scanDir); c.move_result(0)
add_int(c, 8, 8, 0)
c.new_instance(1, FILE); c.const_string(0, '/storage'); c.invoke('direct', [1, 0], fileInitS)
c.invoke('virtual', [1], flistFiles); c.move_result_object(2)
c.if_z('eqz', 2, 'done')
c.array_length(3, 2); c.const4(4, 0)
c.L('l'); c.if_2('ge', 4, 3, 'done')
c.aget_object(0, 2, 4)
c.const4(5, 6); c.invoke('virtual', [P, 0, 7, 5], m_scanDir); c.move_result(0)
add_int(c, 8, 8, 0)
c.add_lit8(4, 4, 1); c.goto('l')
c.L('done')
c.new_instance(0, SB); c.invoke('direct', [0], sbInit)
c.const_string(1, 'Pak nuovi copiati in questa ricerca: '); c.invoke('virtual', [0, 1], sbApp)
c.invoke('virtual', [0, 8], sbAppI)
c.invoke('virtual', [0], sbStr); c.move_result_object(0)
c.iput_object(0, P, f_result)
c.L('te')
c.L('post')
c.invoke('virtual', [P, P], runUi); c.return_void()
c.L('h')
c.move_exception(0)
c.iget_object(1, P, f_cur)
c.if_z('eqz', 1, 'nodel'); c.invoke('virtual', [1], fdelete)
c.L('nodel')
c.new_instance(1, SB); c.invoke('direct', [1], sbInit)
c.const_string(2, 'Errore durante la copia: '); c.invoke('virtual', [1, 2], sbApp)
c.invoke('virtual', [0], thrStr); c.move_result_object(0)
c.invoke('virtual', [1, 0], sbApp)
c.invoke('virtual', [1], sbStr); c.move_result_object(1)
c.iput_object(1, P, f_result)
c.goto('post')
c.try_catch_all('ts', 'te', 'h')
n_run = c

# showReady  v0..v6 p0=v7
c = Code(8, 1); P = 7
c.const4(0, 2); c.iput(0, P, f_mode)
c.new_instance(1, SB); c.invoke('direct', [1], sbInit)
def app(s):
    c.const_string(0, s); c.invoke('virtual', [1, 0], sbApp)
app('OpenBOR TV\n\nPak nella cartella del gioco: ')
c.invoke('virtual', [P], m_paksDir); c.move_result_object(2)
c.invoke('virtual', [2], flist); c.move_result_object(3)
c.const4(4, 0); c.if_z('eqz', 3, 'cnt'); c.array_length(4, 3); c.L('cnt')
c.invoke('virtual', [1, 4], sbAppI)
app('\n')
c.iget_object(2, P, f_result); c.if_z('eqz', 2, 'nr')
c.invoke('virtual', [1, 2], sbApp); app('\n')
c.L('nr')
app('\nPER AVVIARE OPENBOR:\n  A o START = grafica normale (OpenGL ES 2)\n  X = grafica alternativa 1 (OpenGL ES 1)\n  Y = grafica alternativa 2 (software)\n  Indietro = esci\nSe il gioco ha lo schermo nero, prova X o Y. Nel menu di OpenBOR scegli il gioco con la croce e A o Start.\n')
c.invoke('virtual', [P], m_readCrash); c.move_result_object(2)
c.if_z('eqz', 2, 'nc')
app("\nERRORE DELL'APP (fai una foto e mandala):\n"); c.invoke('virtual', [1, 2], sbApp)
c.L('nc')
c.invoke('virtual', [P], m_readKeys); c.move_result_object(2)
c.if_z('eqz', 2, 'nk')
app('\n'); c.invoke('virtual', [1, 2], sbApp); app('\n')
c.L('nk')
c.invoke('virtual', [P], m_readLog); c.move_result_object(2)
c.if_z('eqz', 2, 'nl')
app("\nUltime righe del log di OpenBOR (senza avvisi ripetuti) - fai una foto:\n"); c.invoke('virtual', [1, 2], sbApp)
c.L('nl')
c.invoke('virtual', [1], sbStr); c.move_result_object(2)
c.invoke('virtual', [P, 2], m_setStatus)
c.return_void()
n_ready = c

# readKeys -> String|null  v0..v5 p0=v6
c = Code(7, 1); P = 6
c.L('ts')
c.const4(0, 0); c.invoke('virtual', [P, 0], getExt); c.move_result_object(0)
c.new_instance(1, FILE); c.const_string(2, 'Logs/keys.txt'); c.invoke('direct', [1, 0, 2], fileInit)
c.invoke('virtual', [1], fexists); c.move_result(2)
c.if_z('eqz', 2, 'none')
c.new_instance(2, FIS); c.invoke('direct', [2, 1], fisInit)
c.const16(3, 600); c.new_array(3, 3, '[B')
c.invoke('virtual', [2, 3], isRead); c.move_result(4)
c.invoke('virtual', [2], isClose)
c.if_z('lez', 4, 'none')
c.new_instance(0, STR); c.const4(5, 0); c.invoke('direct', [0, 3, 5, 4], strInitB)
c.L('te')
c.return_object(0)
c.L('none'); c.const4(0, 0); c.return_object(0)
c.L('h'); c.const4(0, 0); c.return_object(0)
c.try_catch_all('ts', 'te', 'h')
n_keys = c

# readLog -> filtered important lines   v0..v10 p0=v11
isRead3 = M(IS, 'read', 'I', ['[B', 'I', 'I'])
split = M(STR, 'split', '[' + STR, [STR]); contains = M(STR, 'contains', 'Z', [CS])
sbLen = M(SB, 'length', 'I', []); substr = M(STR, 'substring', STR, ['I'])
c = Code(12, 1); P = 11
c.L('ts')
c.const4(0, 0); c.invoke('virtual', [P, 0], getExt); c.move_result_object(0)
c.new_instance(1, FILE); c.const_string(2, 'Logs/OpenBorLog.txt'); c.invoke('direct', [1, 0, 2], fileInit)
c.invoke('virtual', [1], fexists); c.move_result(2)
c.if_z('eqz', 2, 'none')
c.new_instance(2, FIS); c.invoke('direct', [2, 1], fisInit)
c.invoke('virtual', [2], isAvail); c.move_result(3)
c.const32(4, 400000); c.if_2('le', 3, 4, 'szok'); c.op12x(0x01, 3, 4); c.L('szok')
c.new_array(4, 3, '[B')
c.const4(5, 0)
c.L('rl'); c.if_2('ge', 5, 3, 'rd')
c.raw([0x91 | 6 << 8, 3 | 5 << 8])
c.invoke('virtual', [2, 4, 5, 6], isRead3); c.move_result(6)
c.if_z('lez', 6, 'rd')
add_int(c, 5, 5, 6); c.goto('rl')
c.L('rd')
c.invoke('virtual', [2], isClose)
c.new_instance(6, STR); c.const4(7, 0); c.invoke('direct', [6, 4, 7, 5], strInitB)
c.const_string(7, '\n'); c.invoke('virtual', [6, 7], split); c.move_result_object(6)
c.new_instance(7, SB); c.invoke('direct', [7], sbInit)
c.array_length(8, 6); c.const4(9, 0)
c.L('l'); c.if_2('ge', 9, 8, 'end')
c.aget_object(10, 6, 9)
c.invoke('virtual', [10], lower); c.move_result_object(1)
for kw in ['jumpframe', 'unload', 'release ', 'cache']:
    c.const_string(0, kw); c.invoke('virtual', [1, 0], contains); c.move_result(0)
    c.if_z('nez', 0, 'next')
c.invoke('virtual', [1], M(STR, 'length', 'I', [])); c.move_result(0)
c.const4(2, 2); c.if_2('lt', 0, 2, 'next')
c.L('match')
c.invoke('virtual', [7, 10], sbApp); c.const_string(0, '\n'); c.invoke('virtual', [7, 0], sbApp)
c.L('next'); c.add_lit8(9, 9, 1); c.goto('l')
c.L('end')
c.invoke('virtual', [7], sbLen); c.move_result(8)
c.invoke('virtual', [7], sbStr); c.move_result_object(0)
c.const16(9, 2600); c.if_2('le', 8, 9, 'short')
c.raw([0x91 | 9 << 8, 8 | 9 << 8])
c.invoke('virtual', [0, 9], substr); c.move_result_object(0)
c.L('short')
c.L('te')
c.return_object(0)
c.L('none'); c.const4(0, 0); c.return_object(0)
c.L('h'); c.const4(0, 0); c.return_object(0)
c.try_catch_all('ts', 'te', 'h')
n_log = c

# dispatchKeyEvent(KeyEvent)  v0,v1,v2 p0=v3 p1=v4
c = Code(5, 2); P = 3
c.iget(0, P, f_mode); c.const4(1, 2); c.if_2('ne', 0, 1, 'sup')
c.invoke('virtual', [4], kAct); c.move_result(0)
c.const4(1, 1); c.if_2('ne', 0, 1, 'eat')
c.invoke('virtual', [4], kCode); c.move_result(0)
c.const4(1, 4); c.if_2('ne', 0, 1, 'nb')
c.invoke('virtual', [P], finish); c.goto('eat')
c.L('nb'); c.const16(1, 99); c.if_2('ne', 0, 1, 'ny')
c.const_string(2, 'opengles'); c.invoke('virtual', [P, 2], m_launch); c.goto('eat')
c.L('ny'); c.const16(1, 100); c.if_2('ne', 0, 1, 'nd')
c.const_string(2, 'software'); c.invoke('virtual', [P, 2], m_launch); c.goto('eat')
c.L('nd'); c.const4(2, 0); c.invoke('virtual', [P, 2], m_launch)
c.L('eat'); c.const4(0, 1); ret(c, 0)
c.L('sup'); c.invoke('super', [P, 4], act_dke); c.move_result(0); ret(c, 0)
n_dke = c

# launch(String renderer)  v0,v1 p0=v2 p1=v3
c = Code(4, 2); P = 2
c.const4(0, 3); c.iput(0, P, f_mode)
c.new_instance(0, INTENT); c.const_class(1, TG)
c.invoke('direct', [0, P, 1], intInitCls)
c.if_z('eqz', 3, 'nor')
c.const_string(1, 'r'); c.invoke('virtual', [0, 1, 3], putExtra)
c.L('nor')
c.invoke('virtual', [P, 0], startAct); c.invoke('virtual', [P], finish); c.return_void()
n_launch = c

# TvGameActivity.onCreate(Bundle)  v0,v1 p0=v2 p1=v3
t_oc = M(TG, 'onCreate', 'V', ['Landroid/os/Bundle;']); ga_oc = M(GA, 'onCreate', 'V', ['Landroid/os/Bundle;'])
getIntent = M(TG, 'getIntent', INTENT, []); getSE = M(INTENT, 'getStringExtra', STR, [STR])
setenv = M(SDL, 'nativeSetenv', 'V', [STR, STR])
c = Code(4, 2)
c.invoke('super', [2, 3], ga_oc)
c.L('ts')
c.invoke('virtual', [2], getIntent); c.move_result_object(0)
c.if_z('eqz', 0, 'r')
c.const_string(1, 'r'); c.invoke('virtual', [0, 1], getSE); c.move_result_object(0)
c.if_z('eqz', 0, 'r')
c.const_string(1, 'SDL_RENDER_DRIVER'); c.invoke('static', [1, 0], setenv)
c.L('te')
c.L('r'); c.return_void()
c.L('h'); c.return_void()
c.try_catch_all('ts', 'te', 'h')
ct_oc = c

t_onPause = M(TG, 'onPause', 'V', []); ga_onPause = M(GA, 'onPause', 'V', [])
tgExt = M(TG, 'getExternalFilesDir', FILE, [STR])
# onPause  v0..v4 p0=v5
c = Code(6, 1); P = 5
c.invoke('super', [P], ga_onPause)
c.L('ts')
c.new_instance(1, SB); c.invoke('direct', [1], sbInit)
for label, fld in [('Joypad: tasti convertiti ', f_km), (', tasti non convertiti ', f_ku), (' (ultimo codice ', f_kl), (', sorgente ', f_ks), ('), movimenti levetta/croce ', f_mn), (' (sorgente ', f_ms)]:
    c.const_string(0, label); c.invoke('virtual', [1, 0], sbApp)
    c.iget(0, P, fld); c.invoke('virtual', [1, 0], sbAppI)
c.const_string(0, ')'); c.invoke('virtual', [1, 0], sbApp)
c.invoke('virtual', [1], sbStr); c.move_result_object(1)
c.const4(0, 0); c.invoke('virtual', [P, 0], tgExt); c.move_result_object(0)
c.new_instance(2, FILE); c.const_string(3, 'Logs/keys.txt'); c.invoke('direct', [2, 0, 3], fileInit)
c.new_instance(3, FOS); c.invoke('direct', [3, 2], fosInit)
c.invoke('virtual', [1], getBytes); c.move_result_object(1)
c.invoke('virtual', [3, 1], osWrite1); c.invoke('virtual', [3], osClose)
c.L('te')
c.L('r'); c.return_void()
c.L('h'); c.return_void()
c.try_catch_all('ts', 'te', 'h')
ct_pause = c

dx = Dex()
dx.addclass(C, ACT, [RUN, UEH],
            [(f_mode, 2), (f_result, 2), (f_cur, 2), (f_tv, 2)],
            [(m_init, 0x10001, c_init)],
            [(m_onCreate, 0x4, n_oc), (m_paksDir, 1, c_paks), (m_libDir, 1, c_lib), (m_moveAll, 1, c_move),
             (m_crashFile, 1, c_cfile), (m_readCrash, 1, c_rcrash), (m_uncaught, 1, c_unc),
             (m_startScan, 1, n_scan), (m_onPerm, 1, n_perm), (m_run, 1, n_run), (m_scanDir, 1, c_dir), (m_copy, 1, c_copy),
             (m_setStatus, 1, n_set), (m_showReady, 1, n_ready), (m_readLog, 1, n_log), (m_readKeys, 1, n_keys), (m_dke, 1, n_dke), (m_launch, 1, n_launch)])
dx.addclass(TG, GA, [], [(f_st, 2), (f_km, 2), (f_ku, 2), (f_kl, 2), (f_ks, 2), (f_mn, 2), (f_ms, 2)], [(t_init, 0x10001, ct_init)],
            [(t_oc, 0x4, ct_oc), (t_onPause, 0x4, ct_pause), (t_map, 1, ct_map), (t_dke, 1, ct_dke), (t_dgm, 1, ct_dgm), (t_dir, 1, ct_dir)])
open(sys.argv[1], 'wb').write(dx.build())
print('ok')

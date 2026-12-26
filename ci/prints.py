import subprocess, time, re
PKG = 'com.example.etanolougasolina'
def adb(*a):
    return subprocess.run(['adb'] + list(a), check=True, capture_output=True).stdout
def centro(i):
    for t in range(20):
        adb('shell', 'uiautomator', 'dump', '/sdcard/ui.xml')
        x = adb('shell', 'cat', '/sdcard/ui.xml').decode()
        m = re.search(r'resource-id="' + PKG + ':id/' + i + r'"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', x)
        if m:
            a, b, c, d = map(int, m.groups())
            return str((a + c) // 2), str((b + d) // 2)
        time.sleep(3)
    raise SystemExit('nao achei ' + i)
def toca(i):
    adb('shell', 'input', 'tap', *centro(i))
    time.sleep(1)
def escreve(i, texto):
    toca(i)
    adb('shell', 'input', 'keyevent', '123', '67', '67', '67', '67', '67', '67')
    if texto:
        adb('shell', 'input', 'text', texto)
    if b'mInputShown=true' in adb('shell', 'dumpsys', 'input_method'):
        adb('shell', 'input', 'keyevent', '4')
    time.sleep(1)
def foto(n):
    open('prints/%d.png' % n, 'wb').write(adb('exec-out', 'screencap', '-p'))
def calcula(n):
    p = centro('botaoCalcular')
    time.sleep(4)
    adb('shell', 'input', 'tap', *p)
    time.sleep(0.8)
    foto(n)
adb('install', '-r', 'app/build/outputs/apk/debug/app-debug.apk')
adb('shell', 'settings', 'put', 'secure', 'show_ime_with_hard_keyboard', '0')
adb('shell', 'am', 'start', '-W', '-n', PKG + '/.MainActivity')
time.sleep(8)
centro('botaoCalcular')
foto(1)
toca('checkTanque')
escreve('editEtanol', '3.99')
escreve('editGasolina', '5.99')
calcula(2)
escreve('editGasolina', '5.00')
calcula(3)
escreve('editEtanol', '')
calcula(4)

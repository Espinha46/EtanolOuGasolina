import subprocess, time, re, os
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
def pausa(s=2.5):
    time.sleep(s)
legendas = []
def legenda(texto):
    legendas.append((time.time() - inicio, texto))

adb('install', '-r', 'app/build/outputs/apk/debug/app-debug.apk')
adb('shell', 'settings', 'put', 'secure', 'show_ime_with_hard_keyboard', '0')
adb('shell', 'am', 'start', '-W', '-n', PKG + '/.MainActivity')
time.sleep(8)
centro('botaoCalcular')

gravacao = subprocess.Popen(['adb', 'shell', 'screenrecord', '--size', '720x1280', '/sdcard/demo.mp4'])
time.sleep(1)
inicio = time.time()

legenda('Etanol ou Gasolina\nO app mostra qual compensa abastecer')
pausa(6)
legenda('Spinner: escolha o tipo de veiculo')
toca('spinnerVeiculo'); pausa()
x = adb('shell', 'uiautomator', 'dump', '/sdcard/ui.xml') and adb('shell', 'cat', '/sdcard/ui.xml').decode()
m = re.search(r'text="Sedan \(55 L\)"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', x)
if not m:
    raise SystemExit('nao achei o item Sedan')
a, b, c, d = map(int, m.groups())
adb('shell', 'input', 'tap', str((a + c) // 2), str((b + d) // 2)); pausa()
legenda('CheckBox: calcular tanque cheio e economia')
toca('checkTanque'); pausa()
legenda('EditText: preco do etanol e da gasolina')
escreve('editEtanol', '3.99'); escreve('editGasolina', '5.99'); pausa()
legenda('Botao Calcular: mostra o resultado (TextView)\ne um aviso (Toast)')
toca('botaoCalcular'); pausa(5)
legenda('Gasolina mais barata: o resultado muda')
escreve('editGasolina', '5.00'); toca('botaoCalcular'); pausa(5)
legenda('RadioButton: trocar para a regra dos 75%')
toca('radio75'); pausa(); toca('botaoCalcular'); pausa(5)
legenda('ListView: historico dos calculos')
pausa(5)
legenda('Sem os dois precos, o app avisa')
escreve('editEtanol', ''); toca('botaoCalcular'); pausa(5)
fim = time.time() - inicio

adb('shell', 'pkill', '-INT', 'screenrecord')
gravacao.wait(timeout=60)
time.sleep(3)
os.makedirs('video', exist_ok=True)
adb('pull', '/sdcard/demo.mp4', 'bruto.mp4')

filtros = ['fps=30', 'tpad=stop_mode=clone:stop_duration=30', 'pad=720:1440:0:0:color=black']
for i, (t, texto) in enumerate(legendas):
    ate = legendas[i + 1][0] if i + 1 < len(legendas) else fim
    for j, linha in enumerate(texto.split('\n')):
        arq = 'legenda_%d_%d.txt' % (i, j)
        open(arq, 'w').write(linha)
        filtros.append("drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:textfile=%s:expansion=none:fontcolor=white:fontsize=30:x=(w-text_w)/2:y=%d:enable='between(t,%.2f,%.2f)'" % (arq, 1320 + 44 * j, t, ate))
subprocess.run(['ffmpeg', '-y', '-i', 'bruto.mp4', '-vf', ','.join(filtros), '-t', '%.2f' % fim,
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '28', '-pix_fmt', 'yuv420p',
                '-movflags', '+faststart', 'video/etanol-ou-gasolina.mp4'], check=True)

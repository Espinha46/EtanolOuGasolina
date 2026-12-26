from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, Image, PageBreak, XPreformatted, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from xml.sax.saxutils import escape
S = getSampleStyleSheet()
code = S['Code']
code.fontSize = 7.2
code.leading = 9
code.leftIndent = 0
def P(t): return Paragraph(t, S['BodyText'])
def H(t): return Paragraph(t, S['Heading2'])
f = [Paragraph('Etanol ou Gasolina: calculadora de abastecimento', S['Title']),
     H('Pra que serve'),
     P('O app responde a dúvida do posto: com o preço de hoje, compensa mais etanol ou gasolina? Ele divide o preço do etanol pelo da gasolina e compara com o limite escolhido (70% ou 75%). Se ficar até o limite, indica etanol.'),
     H('O botão'),
     P('O botão <b>Calcular</b> tem um OnClickListener que chama o método calcular(). Esse método lê os campos, faz a conta, mostra o resultado e grava no histórico.'),
     H('Elementos usados')]
linhas = [['Grupo', 'Elemento', 'Uso no app'], ['1', 'EditText', 'Preços do etanol e da gasolina'], ['1', 'TextView', 'Mostra o resultado'], ['1', 'Toast', 'Avisa preço faltando e cálculo salvo'], ['2', 'RadioButton', 'Limite de 70% ou 75%'], ['2', 'CheckBox', 'Liga o cálculo de tanque cheio e economia'], ['3', 'Spinner', 'Escolhe o veículo (tamanho do tanque)'], ['3', 'ListView', 'Histórico dos cálculos']]
f.append(Table(linhas, colWidths=[45, 90, 300], style=[('GRID', (0, 0), (-1, -1), .5, colors.grey), ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey)]))
f += [H('O que falta pra uma versão final'),
      P('O histórico fica só na memória e some quando o app fecha. O próximo passo seria salvar no aparelho. Os tamanhos de tanque são aproximados e fixos.'),
      PageBreak(), H('Telas do app'),
      P('Capturas do app rodando no emulador Android pelo GitHub Actions. Os preços são valores de exemplo.')]
def tela(n, t):
    return [Image('prints/%d.png' % n, width=170, height=170 * 1920 / 1080), P(t)]
f.append(Table([[tela(1, '1. Tela inicial'), tela(2, '2. Etanol compensa (R$ 3,99 e R$ 5,99)')],
                [tela(3, '3. Gasolina compensa e histórico'), tela(4, '4. Aviso de preço faltando')]],
               colWidths=[230, 230], style=[('VALIGN', (0, 0), (-1, -1), 'TOP')]))
base = 'app/src/main/'
for n, p in [('MainActivity.java', 'java/com/example/etanolougasolina/MainActivity.java'), ('activity_main.xml', 'res/layout/activity_main.xml'), ('strings.xml', 'res/values/strings.xml')]:
    f += [PageBreak(), H(n), XPreformatted(escape(open(base + p, encoding='utf-8').read()), code)]
SimpleDocTemplate('Etanol ou Gasolina.pdf', pagesize=A4, title='Etanol ou Gasolina').build(f)

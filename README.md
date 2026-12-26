# Etanol ou Gasolina

App Android que responde a dúvida do posto: com o preço de hoje, o que compensa abastecer?

<p>
  <img src="prints/1.png" width="200" alt="Tela inicial">
  <img src="prints/2.png" width="200" alt="Resultado com etanol">
  <img src="prints/3.png" width="200" alt="Resultado com gasolina e histórico">
  <img src="prints/4.png" width="200" alt="Aviso de preço faltando">
</p>

## O que ele faz

- Compara o preço do etanol com o da gasolina usando o corte de 70% ou 75%
- Calcula o tanque cheio e a economia, conforme o veículo escolhido
- Guarda um histórico dos cálculos enquanto o app está aberto
- Avisa quando falta um preço, sem quebrar

## Tecnologias

Java, XML e Android SDK (minSdk 21). O GitHub Actions compila o projeto, roda o app num emulador e tira os prints.

## Como rodar

Clone o repositório, abra no Android Studio, espere o Gradle sincronizar e clique em Run.

## Próximos passos

- Salvar o histórico no aparelho
- Deixar o usuário informar o tamanho do tanque

Projeto feito no curso Introdução ao Desenvolvimento de Aplicativos Android (Coursera).

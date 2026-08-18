n1 = int(input('Digite um numero:'))
n2 = int(input('Digite um numero:'))

operacao=str(input('escolha a operacao (simbolo/extenso):'))


mais = '+'
menos = '-'
multiplicacao = '*'
divisao = '/'

if operacao == '+' or operacao == 'mais':
    print (n1+n2)
elif operacao == '-' or operacao == 'menos' :
    print (n1-n2)
elif operacao== '*' or operacao == 'multiplicacao':
    print (n1*n2)
elif operacao == '/' or operacao == 'divisao':
    print (n1/n2)
else:
    print ('invalido')
    
    #lembre primeiro faca uma variavel e indentifique com int(numeros inteiros), float(numeros decimais
    #ou srt(texto). Indentifique mais variaveis como as operacoes e dps use == caso queira uma escolha
    #certa, nao use if if if, use if elif elif...
    
    #or serve para querer uma ou mais escolha neste caso maaas da para usar junto com (<)menor que ou (>)
    #maior que, na teoria quando UMA condicao for true (verdadeira) so da erro quando quando as duas 
    #sao falsas
n1 = float(input('Dgite a nota 1:'))
n2 = float(input('Dgite a nota 2:'))
n3 = float(input('Dgite a nota 3:'))

m = ((n1 + n2 + n3)/3)

if n1 < 0 or n1 > 10 or n2 < 0 or n2 > 10 or n3 < 0 or n3 > 10:
    print('Nota inválida') #chat corrigiu, limitanto e especifiacando ate que numero as notas devem ir
else:
    m = (n1 + n2 + n3) / 3
    
    if m >= 7:
        print(f'a media é {m:.2f}\n'
          'APROVADO !!!')
    elif m >= 5 and m < 7:
        print(f'a medida é {m:.2f}\n'
            'RECUPERACAO')
    else: # senao atingir as especificacoes de cima faca a de baixo
        print(f'A média é {m:.2f}\n'
              'REPROVADO')
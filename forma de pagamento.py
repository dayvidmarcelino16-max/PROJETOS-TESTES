v = float(input('Valor a pagar:'))
f1 = str(input('Forma de pagamento:')).lower().strip()

if f1 == 'dinheiro' or f1 == 'pix':
    des1 = v * 0.10
    print(f'com o desconto de {des1}R$ o valor total fica {v - des1} R$')
elif f1 == 'cartao':
 des2 = v * 0.05
 print(f'com o desconto de {des2}R$ o valor total fica {v- des2} R$')
else:
    print('Forma de pagamento inválida')


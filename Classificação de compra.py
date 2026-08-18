v = float(input('Valor da compra:'))
c = input('cliente possui cartão da loja? (sim/não)').lower().strip()

if c == 'nao' or c == 'não':
    if v <= 100:
        des0 = v * 0.05
        print(f'com o desconto de {des0} R$ o valor total fica {v - des0} R$')
    elif v >= 100.01 and v <= 500:
        des1 = v * 0.10
        print(f'com o desconto de {des1} R$ o valor total fica {v - des1} R$')
    elif v >= 500:
        des2 = v * 0.15
        print(f'com o desconto de {des2} R$ o valor total fica {v - des2} R$')
elif c == 'sim':
    if v <= 100:
            des3 = v * 0.10
            print(f'com o desconto de {des3} R$ o valor total fica {v - des3} R$')
    elif v >= 100.01 and v <= 500:
            des4 = v * 0.15
            print(f'com o desconto de {des4} R$ o valor total fica {v - des4} R$')
    elif v >= 500:
            des5 = v * 0.20
            print(f'com o desconto de {des5} R$ o valor total fica {v - des5} R$')
else:
    print('Resposta invalida')
    
# chat sugeriu ficar reutilizando a variavel desconto e a simplificacao nos elif v >= 100.01 and v <= 500: para 
# elif v <= 500 
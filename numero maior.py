n1 = int(input('Digite um numero:'))
n2 = int(input('Digite um numero:'))
n3 = int(input('Digite um numero:'))

if n1 == n2 and n2 == n3:
    print('Tres numeros iguais')
elif n1 == n2 and n1 != n3:
    print(f'{n1} e {n2} sao iguais')
elif n1 == n3 and n1 != n2:
    print(f'{n1} e {n3} sao iguais')
elif n2 == n3 and n2 != n1:
    print(f'{n2} e {n3} sao iguais')
elif n1 > n3 and n1 > n2 :
    print(f'o maior numero é {n1} ')
elif n2 > n3 and n2 > n1:
    print(f'o maior numero é {n2} ')
elif n3 > n2 and n3 > n1:
    print(f'o maior numero é {n3} ')
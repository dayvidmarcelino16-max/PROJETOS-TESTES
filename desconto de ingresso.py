ida = int(input('Qual a sua idade?'))
es = str(input('Voce é estudante?')).lower().strip()

if ida < 12 and es == 'sim':
    print(f'{ida} anos paga 10 reais')
elif ida < 12 and es == 'nao':
    print(f'uma pessoa de {ida} anos paga 15 reais')
elif ida >= 12 and ida <= 59 and es == 'sim' :
    print(f'um estudante de {ida} anos paga 25 reais')
elif ida >= 12 and ida <= 59 and es == 'nao':
    print(f'uma pessoa de {ida} anos paga 30 reais')
elif ida >= 60 and es == 'sim':
    print(f'um estudante de {ida} anos paga 15 reais')
elif ida >= 60 and es == 'nao':
    print(f'uma pessoa de {ida} anos paga 20 reais')
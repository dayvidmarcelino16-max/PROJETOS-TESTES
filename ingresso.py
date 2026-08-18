idade = int(input('Qual a sua idade ?'))
r = str(input('Tem responsavel para acompanhar acima de 18 anos ?')).lower().strip()

if  idade >= 18 :
    print('Pode entrar')
    
elif idade < 18 and  r =='sim': #and 'Sim' and 'SIM':
    print('Pode entrar')
else :
    print('Nao pode entrar')
    
#essa forma final foi o jeito que o GPT me sugeriu para nao ficar definindo sim, e por conta propria adicionei o strip
#para tirar os espacos do usuario 
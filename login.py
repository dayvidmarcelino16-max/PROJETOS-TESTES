#   Crie um programa que simule um login, utilizanto usuario admin e senha 1234
u = str(input('USUARIO:')).lower().strip()
s = str(input('SENHA:')).lower().strip()

if u == 'admin' and s == '1234':
    print('Login realizado com sucesso!')
elif u != 'admin' and s == '1234':
    print('Usuário não encontrado')
elif s != '1234'and u == 'admin':
    print('Senha incorreta')
elif u != 'admin' and s != '1234':
    print('Usuario e senha invalidos!')
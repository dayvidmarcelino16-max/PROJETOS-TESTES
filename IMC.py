peso = int(input('Qual seu peso em kilos :'))
altura = float(input('Qual sua altura :'))

imc =float (peso/(altura*altura))
print ('Seu ICM é de', imc)

if imc < 18.50:
    print ('Abaixo do peso')
elif imc <= 25.00:
    print ('Peso normal')
elif imc <= 30.00:
    print ('Sobrepeso')
elif imc <= 35.00 :
    print ('Obesidade Grau I')
elif imc <= 40.00 :
    print ('Obesidade Grau II')
else: 
    print('Obesidade Grau III')
    
    #para facilitar: em if else em questao numerica use o numero maior da comparacao ex:35 e use a regra
    # <= (menor que e igual que) 
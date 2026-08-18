v = int(input('digite um valor:'))
    
n100 = v // 100
va1 = v % 100
print(f'Cabe {n100} nota(s) de 100 dentro de {v} reais')

n50 = va1 // 50
va2 = va1 % 50
print(f'Cabe {n50} nota(s) de 50 dentro de {v} reais')

n20 = va2 // 20
va3 = va2 % 20
print(f'Cabe {n20} nota(s) de 20 dentro de {v} reais')

n10 = va3 // 10
va4 = va3 % 10
print(f'Cabe {n10} nota(s) de 10 dentro de {v} reais')

n5 = va4 // 5 
va5 = va4 % 5 
print(f'Cabe {n5} notas(s) de 5 dentro de {v} reais')

n2 = va5 // 2 
va6 = va5 % 2 
print(f'Cabe {n2} nota(s) de 2 dentro de {v} reais')

n1 = va6 // 1
va7 = va6 % 1 
print(f'Cabe {n1} notas(s) de 1 dentro de {v} reais') 

#basicamente o GPT me ajudou a comecar e qual metodo usar, primeiramente tinha usando o valor do usuario para o resto da divisao
#'%' assim continuando a conta de forma errada
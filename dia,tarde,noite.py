hora = (float(input('Qual a hora? (escreva no formato 00.00)')))

if hora >= 05.00 and hora <= 12.00 :
  print('Bom dia')
elif hora >= 12.01 and hora <= 06.59 :
    print('Boa tarde')
elif hora >= 07.00 and hora <= 23.59 :
    print('Boa noite')
elif hora >= 00.00 and hora <= 04.59 :
    print('Madrugada vai dormir!!')
else :
    print('Horario invalido')
   
    
clima = (str(input('Como esta o clima? (sol, chuva ou nublado)'))).lower().strip()

if clima == 'sol' :
    print('Pode ir na paz')
elif clima == 'chuva' :
    print('Vamos querer ir de blusa , calca e guarda chuva ou de carro ne')
elif clima == 'nublado' :
    print('Uma blusa cai bem')
else :
    print('Clima invalido')
   
   
if not clima  :
    print(f'agora é {hora} horas')
else :
    print(f'agora é {hora} horas e {clima}') 
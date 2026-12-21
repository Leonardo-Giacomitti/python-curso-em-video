#Desenvolva um programa que pergunte a distância de uma viagem em Km. Calcule o preço da passagem, cobrando R$0,50 por Km para viagens de até 200Km e R$0,45 parta viagens mais longas.
distancia = float(input('Digite a kilometragem da sua viagem:'))
if distancia <= 200:
    n1 = distancia * 0.50
    print('O valor da sua viagem é R${:.2F}'.format(n1))
else:
    n2 = distancia * 0.45
    print('O valor da sua viagem é R${:.2F}'.format(n2))


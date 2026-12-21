#Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar 80Km/h, mostre uma mensagem dizendo que ele foi multado. A multa vai custar R$7,00 por cada Km acima do limite.
policia = int(input('Qual foi a velocidade do motorista?'))
if policia <= 80:
    print('O motorista está dentro do limite, não haverá multa!')
else:
    print('O motorista passou do limite! O valor da multa é R${},00'.format((policia - 80)*7))
    

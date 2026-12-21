#Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado.Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.
dias = int(input('Quantos dias ficou com o carro alugado:'))
km = float(input('Quantos Km foi rodado com o carro:'))
caldia = (dias * 60)
calKm = (km * 0.15)
total = (caldia + calKm)
print('O total a pagar é: R${:.2f}'.format(total))

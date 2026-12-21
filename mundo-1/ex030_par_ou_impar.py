#Crie um programa que leia um número inteiro e mostre na tela se ele é PAR ou ÍMPAR

num = int(input('Digite um número:'))
rest = num % 2
if rest == 0:
    print('O numero informado {} é par!'.format(num))
else:
    print('O número informado {} é ímpar'.format(num))


#Crie um programa que leia um número Real qualquel pelo teclado e mostre na tela a sua porção inteira.
from math import trunc
num = float(input('Digite um número real:'))
print('O número real digitado é {}, a sua porção inteira é {}'.format(num, trunc(num)))

#Faça um programa que leia três números e mostre qual é o maior e qual é o menor.

v1 = int(input('Digite um valor:'))
v2 = int(input('Digite outro valor:'))
v3 = int(input('Digite outro valor:'))
menor = v1
if v2 < v1 and v2 < v3:
    menor = v2
if v3 < v1 and v3 < v2:
    menor = v3
maior = v1
if v2 > v1 and v2 > v3:
    maior = v2
if v3 > v1 and v3 > v2:
    maior = v3

print('O maior valor é {}'.format(maior))
print('O menor valor é {}'.format(menor))







# Faça um programa que leia o comprimento do cateto oposto e cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa
'''import math
oposto = float(input('Comprimento do cateto oposto:'))
adjacente = float(input('Comprimento do cateto adjacente:'))
hipotenusa = math.sqrt((oposto**2)+(adjacente**2))
print('O valor da hipotenusa é {}'.format(math.ceil(hipotenusa)))'''

import math
co = float(input('Comprimento do cateto oposto:'))
ad = float(input('Comprimento do cateto adjacente:'))
hi = math.hypot(co, ad)
print('O valor da hipotenusa é {}'.format(math.ceil(hi)))



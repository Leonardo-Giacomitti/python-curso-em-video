#Crie um programa que leia o nome completo de uma pessoa e mostre:
#– O nome com todas as letras maiúsculas e minúsculas.
#– Quantas letras ao todo (sem considerar espaços).
#– Quantas letras tem o primeiro nome.

nome = str(input('Digite seu nome:')).strip()
dividido = nome.split()
print('O seu nome em maiúsculas é {}'.format(nome.upper()))
print('O seu nome em minúsculas é {}'.format(nome.lower()))
print('O seu nome possui {} letras!'.format(len(nome) - nome.count(' ')))
print('O seu primeiro nome é {} e possui {} letras'.format(dividido[0], len(dividido[0])))

 
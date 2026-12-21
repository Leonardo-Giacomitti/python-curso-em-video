#Escreva um programa que faça o computador “pensar” em um número inteiro entre 0 e 5 e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador. O programa deverá escrever na tela se o usuário venceu ou perdeu.
import random
compt = random.randint(0,5)
usu = int(input('Escolha de um número de 0 a 5 e digo se você venceu ou perdeu para mim:'))

if usu == compt:
    print('VOCÊ VENCEU DE MIM, PARABÉNS')
else:
    print('GANHEI KKKKKK, meu número escolhido foi {}.'.format(compt))




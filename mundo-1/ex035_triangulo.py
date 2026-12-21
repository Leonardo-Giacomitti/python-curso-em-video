#Desenvolva um programa que leia o comprimento de três retas e diga ao usuário se elas podem ou não formar um triângulo.
reta1 = int(input('Digite o comprimento da reta 1:'))
reta2 = int(input('Digite o comprimento da reta 2:'))
reta3 = int(input('Digite o comprimento da reta 3:'))
if reta1 < (reta2 + reta3) and reta2 < (reta1 + reta3) and reta3 < (reta1 + reta2):
    print('Os valores formaram um triângulo!')
else:
    print('\033[4;30;41mOs valores não formam um triângulo\033[m')

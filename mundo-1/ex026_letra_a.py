#Faça um programa que leia uma frase pelo teclado e mostre quantas vezes aparece a letra “A”, em que posição ela aparece a primeira vez e em que posição ela aparece a última vez.
frase = str(input('Digite um Texto:')).strip().upper().strip()
print(len(frase))
print('A letra (a) aparece {} vezes'.format(frase.count('A')))
print('A primeira letra A aparece na {} posição'.format(frase.find('A')+1))
print('A ultiam letra A aparece na {} posição'.format(frase.rfind('A')+1))

#O mesmo professor do desafio anterior quer sortear a ordem de apresentaçãode trabalhos dos alunos. Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada
import random
n1 = str(input('Qual o nome do aluno? '))
n2 = str(input('Qual o nome do aluno? '))
n3 = str(input('Qual o nome do aluno? '))
n4 = str(input('Qual o nome do aluno? '))
lista = [n1,n2,n3,n4]
random.shuffle(lista)
print('A sequencia de apresentações é {}'.format(lista))


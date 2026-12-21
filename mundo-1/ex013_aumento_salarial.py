#Faça um algoritmo que leia o salario de um funcionário e mostre seu novo salário, com 15% de aumento.
salario = float(input('Digite o seu sálario:R$'))
aumento = (salario *(15/100))
salariofinal = (salario + aumento)
print('O seu novo sálario com um aumento de 15% é R${:.2f}'.format(salariofinal))


#Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento. Para salários superiores a R$1250,00, calcule um aumento de 10%. Para os inferiores ou iguais, o aumento é de 15%.

salário = float(input('Digite o sálario do funcionario:'))
if salário > 1250.00:
    print('O aumento de salário será de 10% e passará a ser {:.2F}.'.format((salário * (1 + 0.10))))
else:
    salário <= 1250.00
    print('O aumento de salário será de 15% e passará a ser R${:.2F}.'.format((salário * (1 + 0.15))))
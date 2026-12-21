#Crie um progrma que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos doláres ela pode comprar. Considere US$1,00 = R$3,27
money = float(input('Digite quanto dinheiro você tem na carteira: R$'))
print('Com R${} você pode comprar US${:.2f}'.format(money,(money/3.27)))

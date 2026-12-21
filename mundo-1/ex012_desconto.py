#faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.
preco = float(input('Digite o preço do produto:R$'))
desc = (preco * 0.05)
precofinal = (preco - desc)
print('Com o desconto de 5% o preço final do produto é R${:.2f}'.format(precofinal))




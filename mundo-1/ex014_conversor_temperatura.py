#Escreva um programa que converta uma temperatura digitada em °C e convertida em °F.
cel = float(input('Digite a temperatura em graus celsius:'))
far = (cel * 1.8) + 32
print('A temperatura {}°C em Fahrenheit é {}°F'.format(cel,far))

#Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.
m = float(input('Digite um valor em metros:'))
km = m / 1000
hm = m / 100
dam = m / 10
dm = m * 10 
cm = m * 100
mm = m * 1000
print('O valor em metros é {:.0f}m que são {}km, {:.0f}hm, {:.0f}dam, {:.0f}dm, {:.0f}cm, {:.0f}mm'.format(m,km,hm,dam,dm,cm,mm))


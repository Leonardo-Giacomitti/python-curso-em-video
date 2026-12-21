import math
an = float(input('Digite um ângulo:'))
sen = math.sin(math.radians(an))
cos = math.cos(math.radians(an))
tan = math.tan(math.radians(an))
print('O angulo digitado é {}, o seu seno é {:.2F}, o cosseno é {:.2F} e a tangente é {:.2F}'.format(an,sen,cos,tan))


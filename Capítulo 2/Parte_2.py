import math

#4

distancia = float(input('Qual a distância da viagem? '))

if distancia <= 200:
    preco = distancia * 0.5
else:
    preco = distancia * 0.45

print('O preço da passagem é de: R$', preco)

#5

valor = int(input('Qual o número escolhido entre 1000 e 9999? '))

while valor < 1000 or valor > 9999:
    valor = int(input('Valor inválido, digite um valor entre 1000 e 9999: '))

unidade = valor % 10
dezena = (valor // 10) % 10
centena = (valor // 100) % 10
milhar = valor // 1000

print('Unidade: ', unidade)
print('Dezena: ', dezena)
print('Centena: ', centena)
print('Milhar: ', milhar)

#6

decimal = float(input('Qual o número decimal escolhido? '))

print('Raiz quadrada: ', math.sqrt(decimal))
print('Função teto: ', math.ceil(decimal))
print('Função chão: ', math.floor(decimal))
print('Parte inteira: ', math.trunc(decimal))


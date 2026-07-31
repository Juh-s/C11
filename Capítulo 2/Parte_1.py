#1

nome = input('Qual seu nome? ')
sobrenome = nome.split()

print(nome.upper())
print(nome.lower())
print(len(nome) - nome.count(' '))

print(nome.replace(sobrenome[len(sobrenome)-1], 'do Inatel'))

#2

numero = int(input('Número escolhido: '))
comeco = int(input('Começo do intervalo escolhido: '))
fim = int(input('Fim do intervalo escolhido: '))


for multiplica in range (comeco, fim + 1):
    resultado = numero * multiplica
    print(numero, ' * ', multiplica, ' = ', resultado)

#3

sexo = input('Qual o seu sexo? ')

while sexo != 'M' and sexo != 'F':
    sexo = input('Resposta inválida, digite novamente: ')
if sexo == 'M':
    print('Você é um homem')
if sexo == 'F':
    print('Você é uma mulher')


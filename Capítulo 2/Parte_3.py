#7

palavra = input('Digite a palavra: ').lower()

for letra in palavra:
    print(letra.upper())
    
vogais = palavra.count('a') + palavra.count('e') + palavra.count('i') + palavra.count('o') + palavra.count('u')

print('A palavra tem', vogais, 'vogais')

if 'a' in palavra:
    print("A letra 'A' está presente na palavra")
else:
    print("A letra 'A' não está presente na palavra")

#8

numero1 = float(input('Digite o número 1: '))
numero2 = float(input('Digite o número 2: '))

print('Adição:', numero1 + numero2)
print('Subtração:', numero1 - numero2)
print('Multiplicação:', numero1 * numero2)
print('Divisão:', numero1 / numero2)
print('Resto da divisão:', numero1 % numero2)
print('Potência:', numero1 ** numero2)

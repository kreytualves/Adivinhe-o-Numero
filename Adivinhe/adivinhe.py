from random import randint

computador = randint(0, 5)

numero = int(input('Escolha um número entre 0 e 5 e tente adivinhar: '))

if numero == computador:
    print('\nParabéns você acertouu!!')
else:
    print('\nVocê perdeu!! HAHAHAHA')
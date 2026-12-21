from bcb import sgs
from functions import matematica, utilities

montante = utilities.ler_valor("Valor montante: ")

capital = utilities.ler_valor("Valor capital: ")

taxa = utilities.ler_valor("Valor taxa: ")

tempo = utilities.ler_valor("Quantidade meses: ")

print(montante)

matematica.juros_sobre_juros(montante=montante, capital=capital, taxa=taxa, tempo=tempo)
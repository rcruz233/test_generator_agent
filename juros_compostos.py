import math


def calcular_juros_compostos(capital_inicial: float, taxa: float, tempo: int) -> float:
    """Calcula o juros compostos sobre um montante inicial
    capital_inicial: valor inicial aplicado
    taxa: taxa de juros por período (em decimal, ex: 5% = 0.05)
    tempo: valor númerico representando dias, meses ou anos
    """
    montante = capital_inicial * (1 + taxa) ** tempo
    return montante


def tempo_necessario(capital_inicial: float, taxa: float, montante_desejado: float) -> float:
    """Calcula quanto tempo leva para chegar ao montante desejado baseado em um capital inicial e uma taxa"""
    return math.log(montante_desejado / capital_inicial) / math.log(1 + taxa)


print(calcular_juros_compostos(1000, 0.12, 20))
print(tempo_necessario(1000, 0.12, 200000))

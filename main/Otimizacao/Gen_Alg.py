import random
import numpy as np
import pandas as pd


dataset = '../dataset/distancia_norte_nordeste_by_jardel.csv'
df = pd.read_csv(dataset, index_col=0)
cidades = list(df.index)
m = np.nan_to_num(df.values.astype(float))
dist = m + m.T

inic = cidades.index("Aracaju")
OUTRAS = [i for i in range(len(cidades)) if i != inic]


def fitness(rota):
    percurso = [inic] + rota + [inic]
    total = 0
    for a, b in zip(percurso, percurso[1:]):
        total += dist[a][b]
    return total


def gerar_individuo():
    rota = OUTRAS[:]
    random.shuffle(rota)
    return rota


def crossover(pai1, pai2):
    tam = len(pai1)
    ini, fim = sorted(random.sample(range(tam), 2))

    filho = [None] * tam
    filho[ini:fim+1] = pai1[ini:fim+1]

    resto = [c for c in pai2[fim+1:] + pai2[:fim+1] if c not in filho]

    pos = (fim + 1) % tam
    for c in resto:
        filho[pos] = c
        pos = (pos + 1) % tam

    return filho


def mutacao(rota, taxa=0.2):
    if random.random() < taxa:
        i, j = random.sample(range(len(rota)), 2)
        rota[i], rota[j] = rota[j], rota[i]
    return rota


POPULACAO = 100
GERACOES = 1000

populacao = [gerar_individuo() for _ in range(POPULACAO)]

for g in range(GERACOES):

    populacao.sort(key=fitness)

    #2 melhores vao direto
    nova_pop = populacao[:2]

    while len(nova_pop) < POPULACAO:
        pai1 = random.choice(populacao[:POPULACAO // 2])
        pai2 = random.choice(populacao[:POPULACAO // 2])

        filho = crossover(pai1, pai2)
        nova_pop.append(mutacao(filho))

    populacao = nova_pop

melhor = min(populacao, key=fitness)

print("Melhor rota:", " -> ".join(cidades[i] for i in [inic] + melhor + [inic]))
print("Distancia:", fitness(melhor), "km")
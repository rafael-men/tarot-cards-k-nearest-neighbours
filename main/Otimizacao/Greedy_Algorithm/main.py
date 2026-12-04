import numpy as np 
import pandas as pd 

dataset = '../../dataset/distancia_norte_nordeste_by_jardel.csv'
dataframe = pd.read_csv(dataset, index_col=0)
cidade = list(dataframe.index)
a = np.nan_to_num(dataframe.values.astype(float))
distancia = a + a.T
b = len(cidade)

def custo(route):
   return sum(distancia[route[i], route[(i+1) % b]] for i in range(b))


def vizinho_prox(orig):
   falta = set(range(b)) - {orig}
   route = [orig]
   while falta:
      prox = min(falta,key=lambda c: distancia[route[-1],c])
      route.append(prox)
      falta.remove(prox)
   return route

#partindo de aracaju
route = vizinho_prox(cidade.index("Aracaju"))


print("->".join(cidade[i] for i in route), "->", cidade[route[0]], custo(route), "km")
melhor = min((vizinho_prox(s) for s in range(b)), key=custo)
print("Melhor:", custo(melhor), "km")
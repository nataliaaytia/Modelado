import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("experiment-table.csv", skiprows=6)
print(len(df))   # si hay muchísimas más de 480 filas, está guardando todos los ticks

# Quedarse solo con el último paso de cada corrida (estado final del incendio)
df = df.loc[df.groupby("[run number]")["[step]"].idxmax()]
print(len(df))   # ahora deben ser 480 (16 probabilidades x 30 repeticiones)
res = (df.groupby("probabilidad_propagacion")
         .agg(quemado=("porcentaje_quemado", "mean"),
              prob_cruce=("cruzo_bosque", "mean"))
         .reset_index())
print(res)

plt.figure(figsize=(7, 5))
plt.plot(res["probabilidad_propagacion"], res["quemado"], "o-", label="% del bosque quemado")
plt.plot(res["probabilidad_propagacion"], res["prob_cruce"] * 100, "s--", label="% de corridas que llegan al borde")
plt.xlabel("probabilidad_propagacion (%)")
plt.ylabel("%")
plt.title("Incendio forestal: transición de percolación")
plt.legend(); plt.grid(alpha=0.3)
plt.savefig("grafica_umbral.png", dpi=150)
plt.show()

# ---------------- RESPUESTAS ----------------
# 1) Umbral crítico: la transición ocurre entre 46% y 48% de probabilidad de
#    propagación (la probabilidad de que el fuego llegue al borde pasa de 0.30 a
#    0.73 y el bosque quemado de 8.9% a 29.9%), cerca del valor teórico de 50%
#    para una cuadrícula de 4 vecinos. Por debajo de ese valor el fuego se apaga
#    antes de atravesar el bosque; por encima, forma un camino continuo de
#    patches quemados de lado a lado. Para que el fuego atraviese casi todo el
#    bosque (llega al borde en >= 90% de las corridas y quema > 74%) hace falta
#    una probabilidad mayor, de ~56% a 60%.
#
# 2) Cortafuegos: serían filas (o columnas) de patches de otro color, por ejemplo
#    gris, que se fijan en el setup. La regla de propagación no cambia, porque el
#    fuego solo se transmite a patches verdes. Una fila completa de borde a borde
#    detiene el fuego, porque solo se propaga en 4 direcciones (no en diagonal);
#    una fila con huecos lo canaliza por ellos. Al quitar conexiones, el umbral
#    efectivo sube y el porcentaje de bosque quemado baja.

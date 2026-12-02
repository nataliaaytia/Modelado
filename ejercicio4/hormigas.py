import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("hormigas-table.csv", skiprows=6)

# Por seguridad, quedarse con el último paso de cada corrida (una fila por corrida)
df = df.loc[df.groupby("[run number]")["[step]"].idxmax()]
print(len(df))   # deben ser 180 (6 tasas x 30 réplicas)

# Media y desviación estándar de las 30 réplicas por tasa de evaporación
res = df.groupby("tasa_evaporacion").agg(
    comida_media=("comida_recolectada", "mean"),
    comida_std=("comida_recolectada", "std"),
    pctA_media=("pct_viajes_A", "mean"),
    pctA_std=("pct_viajes_A", "std"),
    pctB_media=("pct_viajes_B", "mean"),
).reset_index()
print(res.round(2))

# Gráfica 1: evaporación vs comida recolectada, con barras de error
plt.figure(figsize=(7, 5))
plt.errorbar(res["tasa_evaporacion"], res["comida_media"], yerr=res["comida_std"],
             fmt="o-", capsize=4, color="tab:green")
plt.xlabel("tasa_evaporacion")
plt.ylabel("comida_recolectada promedio (1000 ticks)")
plt.title("Hormigas: efecto de la evaporación en la recolección")
plt.grid(alpha=0.3)
plt.savefig("grafica1_comida.png", dpi=150)
plt.show()

# Gráfica 2: barras agrupadas, % de viajes a la fuente A (cercana) vs B (lejana)
x = np.arange(len(res))
ancho = 0.38
plt.figure(figsize=(8, 5))
plt.bar(x - ancho / 2, res["pctA_media"], ancho, label="Fuente A (cercana)", color="tab:cyan")
plt.bar(x + ancho / 2, res["pctB_media"], ancho, label="Fuente B (lejana)", color="tab:orange")
plt.xticks(x, res["tasa_evaporacion"])
plt.xlabel("tasa_evaporacion")
plt.ylabel("% de viajes")
plt.title("Explotación de cada fuente según la evaporación")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.savefig("grafica2_fuentes.png", dpi=150)
plt.show()

# ---------------- RESPUESTAS ----------------
# 1) Evaporación óptima: la recolección se maximiza en tasa_evaporacion = 0.05
#    (~729 de comida, desv. ~63). Con 0.01 el promedio es parecido (~701) pero la
#    desviación es mucho mayor (~194), así que el óptimo está entre 0.01 y 0.05, y
#    0.05 es el más estable. Con 0.01 el rastro casi no se evapora: se acumula por
#    todas partes y se pierde el contraste entre un camino bueno y uno malo; las
#    hormigas pueden quedar atrapadas en rastros viejos, y el resultado depende de
#    qué camino se refuerce primero (de ahí la gran variabilidad). Con 0.50 el
#    rastro desaparece en pocos ticks, antes de que otras hormigas lo sigan: casi
#    no hay reclutamiento, la colonia explora casi al azar y recolecta menos de la
#    mitad (~277).
#
# 2) Emergencia del camino más corto: ninguna hormiga conoce las coordenadas de las
#    fuentes; solo reaccionan a la feromona que dejan las demás (estigmergia, o
#    comunicación indirecta a través del entorno). La fuente A está más cerca, así
#    que los viajes de ida y vuelta son más cortos: se completan más viajes por
#    unidad de tiempo, se deposita más feromona en ese camino y se refuerza más
#    antes de evaporarse. Esa retroalimentación positiva atrae más hormigas hacia A
#    y el camino corto se impone sin control central. La fuente A recibe entre 64%
#    y 76% de los viajes (máximo en 0.20, ~76%). Parte de la ventaja viene
#    simplemente de la cercanía (con 0.50, donde casi no hay feromona, A sigue
#    recibiendo ~68%) y la feromona agrega el resto.

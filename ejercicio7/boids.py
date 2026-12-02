import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("boids-table.csv", skiprows=6)

# Una fila por corrida: el estado final (último paso)
df = df.loc[df.groupby("[run number]")["[step]"].idxmax()]
print(len(df))   # deben ser 180 (6 pesos x 30 réplicas)

# Media y desviación estándar por peso_alineacion
res = df.groupby("peso_alineacion").agg(
    pol_media=("polarizacion", "mean"),
    pol_std=("polarizacion", "std"),
    vec_media=("vecinos_promedio", "mean"),
    vec_std=("vecinos_promedio", "std"),
).reset_index()
print(res.round(3))

# Gráfica 1: transición orden-desorden
plt.figure(figsize=(7, 5))
plt.errorbar(res["peso_alineacion"], res["pol_media"], yerr=res["pol_std"],
             fmt="o-", capsize=4, color="tab:blue")
plt.axhline(0.85, color="gray", linestyle="--", label="Umbral 0.85")
plt.xlabel("peso_alineacion")
plt.ylabel("polarizacion promedio (500 ticks)")
plt.title("Boids: transición de desorden a bandada sincronizada")
plt.legend(); plt.grid(alpha=0.3)
plt.savefig("grafica1_polarizacion.png", dpi=150)
plt.show()

# Gráfica 2: agrupamiento
plt.figure(figsize=(7, 5))
plt.errorbar(res["peso_alineacion"], res["vec_media"], yerr=res["vec_std"],
             fmt="s-", capsize=4, color="tab:orange")
plt.xlabel("peso_alineacion")
plt.ylabel("vecinos_promedio")
plt.title("Boids: agrupamiento según el peso de alineación")
plt.grid(alpha=0.3)
plt.savefig("grafica2_vecinos.png", dpi=150)
plt.show()

# Primer valor de peso_alineacion con polarización media > 0.85 (para la pregunta 1)
sync = res[res["pol_media"] > 0.85]
if len(sync):
    print("Bandada sincronizada desde peso_alineacion =", sync["peso_alineacion"].min())
else:
    print("Ningún peso supera polarización 0.85")

# ---------------- RESPUESTAS ----------------
# 1) Transición de fase: de los valores evaluados, solo peso_alineacion = 2.5
#    supera polarizacion > 0.85 (0.894). Con 1.5 la polarización es 0.771;
#    interpolando entre 1.5 y 2.5, el umbral de 0.85 se cruza cerca de
#    peso_alineacion ≈ 2.1. La transición de desorden a orden es gradual: sin
#    alineación la polarización es ~0.11 (nivel de desorden), el mayor salto
#    ocurre entre 0.3 y 0.6 (de 0.24 a 0.51), y luego crece más despacio. La
#    desviación entre réplicas es muy grande en la zona intermedia (±0.27 en 0.6
#    y 1.0): en algunas corridas se forma una bandada única y en otras el grupo
#    se fragmenta en varias bandadas que van en direcciones distintas.
#
# 2) Tensión entre reglas: con peso_cohesion = 3, peso_separacion = 3 y
#    peso_alineacion = 0, XX (describe el patrón observado en NetLogo: por
#    ejemplo, un grupo que gira alrededor de su centro, o una nube que se
#    desplaza sin rumbo común). Sin alineación no hay nada que sincronice los
#    rumbos: la cohesión acerca a los agentes y la separación los aleja, pero
#    ninguna regla los hace apuntar al mismo lado. En las métricas se refleja así:
#    polarizacion = XX (cercana a 0, porque los rumbos se cancelan al promediar el
#    vector) y vecinos_promedio = XX (valor observado). Hay orden espacial, pero
#    no direccional. Como referencia, con los pesos del barrido (cohesión 1,
#    separación 1.5) y alineación 0, la polarización es 0.11 y los vecinos
#    promedio solo 5.2.
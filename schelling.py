import pandas as pd
import matplotlib.pyplot as plt

# BehaviorSpace en formato Table trae 6 líneas de encabezado
df = pd.read_csv("schelling-table.csv", skiprows=6)

# Nombres más cómodos para trabajar
df = df.rename(columns={
    "umbral_similitud": "umbral",
    "%_similitud_real": "similitud_real",
    "%_felices": "felices",
})

# Media y desviación estándar de las 30 réplicas por umbral
res = df.groupby("umbral").agg(
    sim_media=("similitud_real", "mean"),
    sim_std=("similitud_real", "std"),
    ticks_media=("ticks", "mean"),
    ticks_std=("ticks", "std"),
).reset_index()
print(res)

# Gráfica 1: umbral vs similitud real, con barras de error y la recta y = x
plt.figure(figsize=(7, 5))
plt.errorbar(res["umbral"], res["sim_media"], yerr=res["sim_std"],
             fmt="o-", capsize=4, label="Similitud real (media ± desv.)")
plt.plot([0, 100], [0, 100], "k--", label="y = x (similitud deseada)")
plt.xlabel("umbral_similitud (%)")
plt.ylabel("%_similitud_real promedio")
plt.title("Schelling: preferencia individual vs. segregación real")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("grafica1_similitud.png", dpi=150)
plt.show()

# Gráfica 2: umbral vs ticks de convergencia
plt.figure(figsize=(7, 5))
plt.errorbar(res["umbral"], res["ticks_media"], yerr=res["ticks_std"],
             fmt="s-", capsize=4, color="tab:red")
plt.axhline(500, color="gray", linestyle=":", label="Límite (500 ticks)")
plt.xlabel("umbral_similitud (%)")
plt.ylabel("Ticks de convergencia promedio")
plt.title("Schelling: tiempo hasta que todos están satisfechos")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("grafica2_ticks.png", dpi=150)
plt.show()

# ---------------- RESPUESTAS ----------------
# 1) Con umbral 30%: la similitud real promedio es ~XX% (completa con tu tabla).
#    Difiere tanto de la tolerancia individual porque es un efecto emergente: cada
#    vez que un agente insatisfecho se muda, deja a los que se quedan en un vecindario
#    un poco más homogéneo y refuerza el grupo al que llega. Ese ajuste se acumula
#    (retroalimentación positiva) y produce segregación macroscópica mucho mayor
#    que la preferencia micro de cada agente.
# 2) El sistema colapsa a partir de umbral ~XX% (míralo en la gráfica 2: donde los
#    ticks se disparan o llegan a 500). Con solo 20% de celdas vacías y una
#    exigencia muy alta, casi nadie encuentra un lugar que lo satisfaga y las
#    mudanzas continúan sin llegar al equilibrio.
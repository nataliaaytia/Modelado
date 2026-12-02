import pandas as pd
import matplotlib.pyplot as plt

# BehaviorSpace en formato Table trae 6 líneas de encabezado
df = pd.read_csv("trafico-table.csv", skiprows=6)
df = df.rename(columns={"[run number]": "corrida", "[step]": "tick"})

# Descartar los primeros 100 ticks (calentamiento): el sistema aún no está en régimen
df = df[df["tick"] > 100]

# Un valor por corrida: promedio de los ticks 101 a 300 (más estable que un solo tick)
por_corrida = (df.groupby(["p_frenado", "num_coches", "corrida"], as_index=False)
                 [["velocidad_promedio", "flujo_vehicular"]].mean())
por_corrida["densidad"] = por_corrida["num_coches"] / 100   # 100 celdas

# Media y desviación estándar entre las 30 réplicas
res = (por_corrida.groupby(["p_frenado", "densidad"])
       .agg(vel_media=("velocidad_promedio", "mean"),
            vel_std=("velocidad_promedio", "std"),
            flujo_media=("flujo_vehicular", "mean"),
            flujo_std=("flujo_vehicular", "std"))
       .reset_index())
print(res.round(3))

colores = {0.0: "tab:blue", 0.3: "tab:red"}

# Gráfica 1: densidad vs velocidad promedio
plt.figure(figsize=(7, 5))
for p, g in res.groupby("p_frenado"):
    plt.errorbar(g["densidad"], g["vel_media"], yerr=g["vel_std"], fmt="o-",
                 capsize=3, color=colores[p], label=f"p_frenado = {p}")
plt.xlabel("Densidad (coches/celda)")
plt.ylabel("Velocidad promedio")
plt.title("Diagrama fundamental: densidad vs velocidad")
plt.legend(); plt.grid(alpha=0.3)
plt.savefig("grafica1_velocidad.png", dpi=150)
plt.show()

# Gráfica 2: densidad vs flujo (con barras de error para ver la variabilidad)
plt.figure(figsize=(7, 5))
for p, g in res.groupby("p_frenado"):
    plt.errorbar(g["densidad"], g["flujo_media"], yerr=g["flujo_std"], fmt="s-",
                 capsize=3, color=colores[p], label=f"p_frenado = {p}")
plt.xlabel("Densidad (coches/celda)")
plt.ylabel("Flujo vehicular promedio")
plt.title("Diagrama fundamental: densidad vs flujo")
plt.legend(); plt.grid(alpha=0.3)
plt.savefig("grafica2_flujo.png", dpi=150)
plt.show()

# Flujo máximo y densidad donde ocurre, por escenario (para las preguntas)
for p, g in res.groupby("p_frenado"):
    fila = g.loc[g["flujo_media"].idxmax()]
    print(f"p_frenado={p}: flujo máx={fila['flujo_media']:.3f} en densidad={fila['densidad']:.1f}")

# ---------------- RESPUESTAS ----------------
# 1) Capacidad crítica: con p_frenado = 0.0 el flujo máximo (0.80) se alcanza en
#    densidad = 0.2 (el punto más cercano a la densidad crítica teórica
#    1/(vmax+1) = 1/6 ≈ 0.167). A la izquierda el tráfico es libre y el flujo
#    crece con la densidad (flujo = densidad * vmax); a la derecha los coches
#    están tan juntos que frenan por distancia, la velocidad cae y el flujo
#    disminuye: es la congestión. Con p_frenado = 0.3 el máximo (0.464) se da en
#    densidad = 0.1, el primer punto del barrido, así que el pico real está en
#    0.1 o a su izquierda.
#
# 2) Impacto humano: la aleatoriedad reduce la capacidad máxima de la vía de 0.80
#    a 0.46 (aprox. 42% menos) y adelanta el colapso a densidades menores. Un
#    frenado aleatorio obliga a frenar al coche de atrás, y esa perturbación se
#    propaga hacia atrás como un atasco fantasma sin causa externa. En cuanto a
#    la variabilidad, con p = 0.0 la desviación entre réplicas es 0 (sistema
#    determinista), mientras que con p = 0.3 aparece variabilidad (hasta 0.075
#    en velocidad y 0.015 en flujo), máxima cerca de densidad 0.2, porque cada
#    réplica forma atascos distintos. Es pequeña porque cada corrida se promedió
#    sobre los ticks 101 a 300.


from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Valorile specifice temei
X = 15
Y = 5

# Identificam locatia fisierului data.csv
csv_path = Path(__file__).resolve().parent / "data.csv"

# Citim datele din fisierul CSV
df = pd.read_csv(csv_path)

# Verificam daca fisierul contine coloanele necesare
required_columns = ["Durata", "Puls", "MaxPuls", "Calorii"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Lipseste coloana necesara: {column}")


# --------------------------------------------------
# GRAFICUL 1: Toate valorile pentru toate coloanele
# --------------------------------------------------

fig1, axes1 = plt.subplots(4, 1, figsize=(10, 14))

for ax, column in zip(axes1, required_columns):
    ax.plot(df.index + 1, df[column])
    ax.set_title(f"Toate valorile - {column}", pad=8)
    ax.set_xlabel("Numarul inregistrarii")
    ax.set_ylabel(column)
    ax.grid(True)

fig1.suptitle("Toate valorile din fisierul CSV", fontsize=14)

fig1.subplots_adjust(
    top=0.93,
    hspace=0.75
)


# --------------------------------------------------
# GRAFICUL 2: Primele X valori pentru 3 coloane
# --------------------------------------------------

first_values = df[["Durata", "Puls", "Calorii"]].head(X)

fig2, axes2 = plt.subplots(3, 1, figsize=(10, 9))

for ax, column in zip(axes2, ["Durata", "Puls", "Calorii"]):
    ax.plot(first_values.index + 1, first_values[column], marker="o")
    ax.set_title(f"Primele {X} valori - {column}")
    ax.set_xlabel("Numarul inregistrarii")
    ax.set_ylabel(column)
    ax.grid(True)

fig2.suptitle(f"Primele {X} inregistrari")
fig2.tight_layout()


# --------------------------------------------------
# GRAFICUL 3: Ultimele Y valori pentru Durata si Puls
# --------------------------------------------------

last_values = df[["Durata", "Puls"]].tail(Y)

plt.figure(figsize=(10, 6))

plt.plot(
    last_values.index + 1,
    last_values["Durata"],
    color="orange",
    marker="+",
    label="Durata"
)

plt.plot(
    last_values.index + 1,
    last_values["Puls"],
    color="green",
    marker="+",
    label="Puls"
)

plt.title(f"Ultimele {Y} valori pentru Durata si Puls")
plt.xlabel("Numarul inregistrarii")
plt.ylabel("Valoare")
plt.legend()
plt.grid(True)
plt.tight_layout()


# Afisam toate graficele
plt.show()

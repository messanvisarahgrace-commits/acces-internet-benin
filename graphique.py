import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("internet_long.csv")
pays = ["Benin", "Ghana", "Nigeria", "Togo", "Burkina Faso"]
df = df[df["pays"].isin(pays) & (df["annee"] >= 2000) & (df["annee"] <= 2024)]

plt.figure(figsize=(10, 6))
for p in pays:
    d = df[df["pays"] == p]
    plt.plot(d["annee"], d["valeur"], marker="o", markersize=3,
             linewidth=3 if p == "Benin" else 1.5, label=p)

plt.title("Utilisateurs d'Internet (% de la population), 2000-2024")
plt.xlabel("Année")
plt.ylabel("% de la population")
plt.grid(alpha=0.3)
plt.legend()
plt.figtext(0.01, 0.01,
            "Source : ITU via Banque mondiale, traitement Our World in Data (2026)",
            fontsize=8, color="gray")
plt.tight_layout(rect=[0, 0.03, 1, 1])
plt.savefig("graphique_benin.png", dpi=200)
plt.show()
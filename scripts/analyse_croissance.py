import pandas as pd
import matplotlib.pyplot as plt

# Charger les données
data = pd.read_csv("data/raw/croissance.csv")

# Afficher les données
print("Les données :")
print(data)

# Statistiques descriptives
print("\nStatistiques descriptives :")
print(data.describe())

# Calcul de la moyenne
print("\nMoyenne :")
print(data.mean(numeric_only=True))

# Graphique taille et poids
plt.scatter(data["taille"], data["poids"])
plt.xlabel("Taille (cm)")
plt.ylabel("Poids (kg)")
plt.title("Relation entre la taille et le poids")
plt.savefig("graphique_croissance.png")
plt.show()
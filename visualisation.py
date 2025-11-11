
import matplotlib.pyplot as plt

def afficher_graphique_ratios(ratios):
    """Affiche un graphique simple en barres avec les ratios"""
    plt.figure(figsize=(8,4))
    plt.bar(ratios.keys(), ratios.values())
    plt.title("Ratios Financiers")
    plt.ylabel("Valeur")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

import pandas as pd

def charger_donnees_excel(chemin_fichier):
    """Charge un fichier Excel dans un DataFrame pandas"""
    try:
        df = pd.read_excel(chemin_fichier)
        return df
    except Exception as e:
        print("Erreur lors du chargement :", e)
        return None

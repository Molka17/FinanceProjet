
def ratio_liquidite_generale(actif_courant, passif_courant):
    return round(actif_courant / passif_courant, 2)

def ratio_autonomie_financiere(capitaux_propres, total_passif):
    return round(capitaux_propres / total_passif, 2)

def ratio_endettement(dettes_totales, capitaux_propres):
    return round(dettes_totales / capitaux_propres, 2)

def marge_nette(resultat_net, chiffre_affaires):
    return round(resultat_net / chiffre_affaires, 2)

def rentabilite_financiere(resultat_net, capitaux_propres):
    return round(resultat_net / capitaux_propres, 2)

def calculer_tous_ratios(df):
    """Calcule les ratios principaux à partir du DataFrame de l’entreprise"""
    ratios = {
        "Liquidité générale": ratio_liquidite_generale(df["Actif courant"][0], df["Passif courant"][0]),
        "Autonomie financière": ratio_autonomie_financiere(df["Capitaux propres"][0], df["Total passif"][0]),
        "Endettement": ratio_endettement(df["Dettes totales"][0], df["Capitaux propres"][0]),
        "Marge nette": marge_nette(df["Résultat net"][0], df["Chiffre d'affaires"][0]),
        "Rentabilité financière": rentabilite_financiere(df["Résultat net"][0], df["Capitaux propres"][0])
    }
    return ratios

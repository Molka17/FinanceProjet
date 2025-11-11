import tkinter as tk
from tkinter import filedialog, messagebox
from utils import charger_donnees_excel
from analyse_financiere import calculer_tous_ratios
from visualisation import afficher_graphique_ratios

def charger_fichier():
    fichier = filedialog.askopenfilename(
        title="Choisir un fichier Excel",
        filetypes=[("Fichiers Excel", "*.xlsx *.xls")]
    )
    if fichier:
        df = charger_donnees_excel(fichier)
        if df is not None:
            try:
                ratios = calculer_tous_ratios(df)
                afficher_resultats(ratios)
                afficher_graphique_ratios(ratios)
            except Exception as e:
                messagebox.showerror("Erreur de calcul", f"Vérifie les noms de colonnes :\n{e}")
        else:
            messagebox.showerror("Erreur", "Impossible de charger le fichier.")

def afficher_resultats(ratios):
    text_box.delete(1.0, tk.END)
    text_box.insert(tk.END, "Analyse financière de l’entreprise :\n\n")
    for nom, valeur in ratios.items():
        text_box.insert(tk.END, f"{nom} : {valeur}\n")

# === Interface Tkinter ===
fenetre = tk.Tk()
fenetre.title("Outil d'Analyse Financière - Projet M2")

label_intro = tk.Label(fenetre, text="Sélectionnez un fichier Excel d’entreprise :", font=("Arial", 12))
label_intro.pack(pady=10)

btn_charger = tk.Button(fenetre, text="Charger un fichier", command=charger_fichier)
btn_charger.pack(pady=5)

text_box = tk.Text(fenetre, height=10, width=50)
text_box.pack(padx=10, pady=10)

label_footer = tk.Label(fenetre, text="Projet M2 - Analyse Financière en Python", font=("Arial", 8))
label_footer.pack(pady=5)

fenetre.mainloop()

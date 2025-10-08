import zipfile
import os
import pandas as pd
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

def choisir_zip():
    path = filedialog.askopenfilename(
        title="Choisir le fichier ZIP du Data Lake",
        filetypes=[("Fichiers ZIP", "*.zip")]
    )
    if path:
        path_var.set(path)

def extraire_zip():
    zip_path = path_var.get()
    if not zip_path or not os.path.exists(zip_path):
        messagebox.showerror("Erreur", "Veuillez sélectionner un fichier ZIP valide.")
        return None

    extract_dir = os.path.join(os.path.dirname(zip_path), "data_lake_extracted")
    os.makedirs(extract_dir, exist_ok=True)

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)

    # Sauvegarde du chemin d'extraction global
    global extracted_dir
    extracted_dir = extract_dir

    # Génère l'arborescence mais la cache au départ
    generer_arborescence()
    toggle_arborescence(afficher=True)

    return extract_dir

def generer_arborescence():
    arbo = []
    for root, dirs, files in os.walk(extracted_dir):
        niveau = root.replace(extracted_dir, "").count(os.sep)
        indent = "    " * niveau
        arbo.append(f"{indent}📁 {os.path.basename(root)}")
        for f in files:
            arbo.append(f"{indent}    📄 {f}")
    arborescence_var.set("\n".join(arbo) if arbo else "Aucun contenu trouvé.")

def toggle_arborescence(afficher=None):
    global arbo_visible
    if afficher is not None:
        arbo_visible = afficher
    else:
        arbo_visible = not arbo_visible

    if arbo_visible:
        arbo_frame.pack(fill=tk.X, pady=5)
        btn_toggle_arbo.config(text="Masquer l’arborescence")
    else:
        arbo_frame.forget()
        btn_toggle_arbo.config(text="Afficher l’arborescence")

def trouver_csvs(dossier):
    fichiers = []
    for root, dirs, files in os.walk(dossier):
        for f in files:
            if f.endswith(".csv"):
                fichiers.append(os.path.join(root, f))
    return fichiers

def charger_liste_csv():
    if not extracted_dir:
        messagebox.showwarning("Extraction manquante", "Veuillez d'abord décompresser le fichier ZIP.")
        return
    fichiers = trouver_csvs(extracted_dir)
    if fichiers:
        combo['values'] = fichiers
        combo.set(fichiers[0])
    else:
        messagebox.showinfo("Aucun CSV", "Aucun fichier CSV trouvé.")

def afficher_csv():
    selected_file = combo.get()
    if not selected_file:
        messagebox.showwarning("Aucun fichier", "Veuillez sélectionner un fichier CSV.")
        return

    choix = var_nb_lignes.get()
    try:
        df = pd.read_csv(selected_file)

        if choix == "10 premières lignes":
            contenu = df.head(10)
        elif choix == "20 premières lignes":
            contenu = df.head(20)
        else:
            contenu = df

        text.delete("1.0", tk.END)
        text.insert(tk.END, contenu.to_string(index=False))

    except Exception as e:
        messagebox.showerror("Erreur de lecture", str(e))

# === Interface graphique ===
root = tk.Tk()
root.title("Explorateur du Data Lake")

frame = ttk.Frame(root, padding=20)
frame.pack(fill=tk.BOTH, expand=True)

# Étape 1 : sélection du ZIP
ttk.Label(frame, text="📁 Sélection du fichier ZIP du Data Lake :").pack(anchor=tk.W)
path_var = tk.StringVar()
ttk.Entry(frame, textvariable=path_var, width=70).pack(pady=5)
ttk.Button(frame, text="Parcourir", command=choisir_zip).pack()

# Étape 2 : décompression + arborescence
ttk.Button(frame, text="Décompresser & afficher l’arborescence", command=extraire_zip).pack(pady=10)

btn_toggle_arbo = ttk.Button(frame, text="Afficher l’arborescence", command=toggle_arborescence)
btn_toggle_arbo.pack(pady=2)

arbo_frame = ttk.Frame(frame)
arborescence_var = tk.StringVar()
ttk.Label(arbo_frame, textvariable=arborescence_var, background="white", relief="solid", padding=10, justify=tk.LEFT).pack(fill=tk.X)

# Étape 3 : liste déroulante des fichiers CSV
ttk.Button(frame, text="Lister les fichiers CSV", command=charger_liste_csv).pack(pady=10)

combo = ttk.Combobox(frame, width=100)
combo.pack()

ttk.Label(frame, text="Nombre de lignes à afficher :").pack(pady=5)
var_nb_lignes = tk.StringVar(value="10 premières lignes")
ttk.Combobox(frame, textvariable=var_nb_lignes, values=["10 premières lignes", "20 premières lignes", "Toutes les lignes"]).pack()

ttk.Button(frame, text="Afficher avec Pandas", command=afficher_csv).pack(pady=10)

text = tk.Text(frame, wrap="none", height=20)
text.pack(fill=tk.BOTH, expand=True)

# Variables globales
extracted_dir = ""
arbo_visible = False

root.mainloop()

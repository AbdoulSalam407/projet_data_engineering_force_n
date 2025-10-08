import csv
import random
from faker import Faker
import numpy as np
from tqdm import tqdm

# Initialisation
fake = Faker()
random.seed(42)
np.random.seed(42)

# Configuration
NOMBRE_ENTREES = 50000
FICHIER_SORTIE = 'massive_products.csv'
CHUNK_SIZE = 10000  # Pour gérer la mémoire avec de gros fichiers

# Données de référence optimisées
MARQUES = ["Asus", "Acer", "Lenovo", "Dell", "HP", "MSI", "Toshiba", "Apple", "Prestigio", 
           "Hewlett Packard", "Samsung", "LG", "Microsoft", "Razer", "Huawei"]
CATEGORIES = {
    'entree_gamme': {'prix_min': 200, 'prix_max': 500, 'processeurs': ["Celeron", "Pentium"], 'ram': [4], 'stockage': ["32GB", "128GB"]},
    'milieu_gamme': {'prix_min': 500, 'prix_max': 1000, 'processeurs': ["Core i3", "Core i5"], 'ram': [8], 'stockage': ["256GB", "512GB"]},
    'haut_gamme': {'prix_min': 1000, 'prix_max': 3000, 'processeurs': ["Core i7", "Core i9", "Ryzen"], 'ram': [16, 32], 'stockage': ["512GB", "1TB"]}
}

# Fonction pour générer des données optimisées
def generer_produit():
    # Sélection aléatoire mais pondérée de la catégorie
    categorie = np.random.choice(
        ['entree_gamme', 'milieu_gamme', 'haut_gamme'],
        p=[0.6, 0.3, 0.1]  # 60% entrée gamme, 30% milieu, 10% haut de gamme
    )
    config = CATEGORIES[categorie]
    
    marque = random.choice(MARQUES)
    modele = fake.bothify(text='???-####').upper()
    produit_complet = f"{marque} {modele}"
    
    # Génération des caractéristiques techniques
    taille_ecran = f"{random.choice([11.6, 13.3, 14, 15.6, 17.3])}\""
    processeur = f"{random.choice(config['processeurs'])} {fake.bothify(text='####?#')}"
    ram = f"{random.choice(config['ram'])}GB"
    stockage = random.choice(config['stockage'])
    
    # Prix avec distribution normale autour du milieu de la fourchette
    prix_moyen = (config['prix_min'] + config['prix_max']) / 2
    prix = np.random.normal(prix_moyen, (config['prix_max'] - config['prix_min']) / 4)
    prix = max(config['prix_min'], min(config['prix_max'], round(prix, 2)))
    
    # Description détaillée
    description = f"{produit_complet}, {taille_ecran}, {processeur}, {ram}, {stockage}"
    
    # Ajouts spécifiques
    if categorie == 'haut_gamme':
        description += f", {random.choice(['GeForce RTX', 'Radeon RX'])} {fake.bothify(text='####')}"
        if random.random() > 0.7:
            description += f", {random.choice(['4K', 'OLED', 'Touchscreen'])}"
    
    # Troncature du nom pour 30% des produits
    nom_affichage = produit_complet
    if random.random() < 0.3 and len(produit_complet) > 15:
        nom_affichage = produit_complet[:12] + "..."
    
    return [nom_affichage, f"${prix:.2f}", description]

# Génération des données avec gestion de la mémoire
with open(FICHIER_SORTIE, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Produit', 'Prix', 'Description'])
    
    for _ in tqdm(range(NOMBRE_ENTREES // CHUNK_SIZE)):
        chunk = [generer_produit() for _ in range(CHUNK_SIZE)]
        writer.writerows(chunk)

print(f"\nFichier '{FICHIER_SORTIE}' avec {NOMBRE_ENTREES} entrées généré avec succès.")
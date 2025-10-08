# On importe les bibliothèques nécessaires :
# Installe les dépendances
#  pip install requests beautifulsoup4
# - requests : pour envoyer des requêtes HTTP
# - BeautifulSoup : pour parser le HTML
# - csv : pour écrire les données dans un fichier CSV
import requests
from bs4 import BeautifulSoup
import csv

# URL de la page à scraper (ici une liste de laptops sur le site webscraper.io)
url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"

# Envoie de la requête GET à l’URL
response = requests.get(url)

# Parsing du contenu HTML de la page avec BeautifulSoup
soup = BeautifulSoup(response.content, "html.parser")

# Sélection de tous les éléments contenant les produits (balises ayant la classe .thumbnail)
products = soup.select(".thumbnail")

# Création d’un fichier CSV pour stocker les données
with open("produits.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # Écriture de l’en-tête du fichier CSV
    writer.writerow(["Produit", "Prix", "Description"])

    # Parcours de chaque produit trouvé sur la page
    for product in products:
        # Extraction du titre du produit
        title = product.select_one(".title").get_text(strip=True)
        # Extraction du prix
        price = product.select_one(".price").get_text(strip=True)
        # Extraction de la description
        description = product.select_one(".description").get_text(strip=True)

        # Écriture des données du produit dans le fichier CSV
        writer.writerow([title, price, description])

# Message de confirmation une fois le fichier généré
print("Les données ont été enregistrées dans produits.csv")

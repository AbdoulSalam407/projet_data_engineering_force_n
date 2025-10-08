Projet Lakehouse - Analyse du Trafic Web

Objectif
Mettre en place une architecture Lakehouse complète pour stocker, transformer, analyser et visualiser des données de trafic Web.
---
## Architecture

1. **Data Lake (HDFS)** :
   - Contient les fichiers de données brutes et transformées
   - Arborescence : `/data_lake/processed/`
2. **ETL (Python)** :
   - Extraction via WebHDFS
   - Transformation avec pandas
   - Chargement dans DuckDB (Data Warehouse local)
3. **Data Warehouse (DuckDB)** :
   - Fichier `warehouse.db`
   - Contient un modèle en étoile :
     - Table de faits 
     - Tables de dimensions 
## ETL Script
Fichier : `etl_dynamic.py`  
## Schéma du DW (modèle en étoile)
SQL disponible dans : `create_lakehouse_schema.sql`
---
## Fichiers du livrable
Fichier SQL le warehouse /  Création du modèle DW : donnees_enrichies_schema.sql
Fichier Warehouse(Entrepôt) / Base DuckDB avec les données : warehouse.db
Fichier script ETL : etl_dynamic.py
Fichier python pour explorer le data lake : EXPLORES_data_lake.py
Fichier stocker dans le warehouse : export_donnees_enrichies.csv 

-README.txt` : Ce fichier

## Réalisé par
[Mariama Diallo]
Projet Data Engineering - Analyse du trafic Web

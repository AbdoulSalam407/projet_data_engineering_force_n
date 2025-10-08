import pandas as pd
import duckdb
import requests
from io import StringIO
import os
from urllib.parse import urlparse

# --- CONFIGURATION DE L'URL ---
hdfs_url = "http://localhost:9870/webhdfs/v1/data_lake/processed/donnees_enrichies.csv?op=OPEN"

# --- DÉDUCTION DU NOM DE FICHIER ---
parsed_url = urlparse(hdfs_url)
path = parsed_url.path
file_name = os.path.basename(path).split(".")[0]
table_name = file_name.lower().replace("-", "_").replace(" ", "_")

# --- CHEMIN VERS LA BASE ---
script_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(script_dir, "warehouse.db")
if os.path.exists(db_path):
    os.remove(db_path)

# --- EXTRACTION ---
try:
    response = requests.get(hdfs_url)
    response.raise_for_status()
    df = pd.read_csv(StringIO(response.text))
    print(f"✅ Données extraites depuis HDFS : {file_name}")
except Exception as e:
    print("❌ Erreur de chargement :", e)
    exit(1)

# --- GÉNÉRATION DU SCHÉMA DYNAMIQUE ---
print(f"🛠️ Création dynamique de la table : {table_name}")
def infer_sql_type(dtype):
    if pd.api.types.is_integer_dtype(dtype):
        return "INTEGER"
    elif pd.api.types.is_float_dtype(dtype):
        return "FLOAT"
    elif pd.api.types.is_datetime64_any_dtype(dtype):
        return "TIMESTAMP"
    else:
        return "TEXT"

# les noms de colonnes sont échappés pour éviter les conflits SQL
columns_sql = ",\n    ".join(
    f'"{col}" {infer_sql_type(dtype)}'
    for col, dtype in zip(df.columns, df.dtypes)
)

create_table_sql = f"""
DROP TABLE IF EXISTS {table_name};
CREATE TABLE {table_name} (
    {columns_sql}
);
"""

# Sauvegarde dans un fichier .sql
sql_file_path = os.path.join(script_dir, f"{table_name}_schema.sql")
with open(sql_file_path, "w", encoding="utf-8") as f:
    f.write(create_table_sql.strip())
print(f"📄 Schéma SQL sauvegardé dans : {sql_file_path}")

# --- INSERTION DES DONNÉES ---
con = duckdb.connect(db_path)
con.execute(create_table_sql)
con.register("df", df)
con.execute(f"INSERT INTO {table_name} SELECT * FROM df")
con.close()
print(f"✅ Table '{table_name}' insérée avec succès dans 'warehouse.db'")
DROP TABLE IF EXISTS donnees_enrichies;
CREATE TABLE donnees_enrichies (
    "Nom du produit" TEXT,
    "Prix (USD)" FLOAT,
    "Taille écran (pouces)" FLOAT,
    "RAM (Go)" FLOAT,
    "Disque dur (Go)" FLOAT,
    "Marque" TEXT,
    "Prix par pouce" FLOAT,
    "Ratio RAM/Prix" FLOAT
);
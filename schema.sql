-- Schema database gestione spese personali
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS categorie (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nome TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS spese (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  importo REAL NOT NULL CHECK (importo > 0),
  data TEXT NOT NULL,
  descrizione TEXT NOT NULL,
  categoria_id INTEGER NOT NULL REFERENCES categorie(id)
);
CREATE TABLE IF NOT EXISTS budget (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  mese TEXT NOT NULL,
  categoria_id INTEGER NOT NULL REFERENCES categorie(id),
  importo REAL NOT NULL CHECK (importo >= 0),
  UNIQUE (mese, categoria_id)
);
INSERT OR IGNORE INTO categorie(nome) VALUES ('Alimentari'),('Trasporti'),('Casa'),('Salute'),('Svago');
INSERT OR IGNORE INTO budget(mese,categoria_id,importo) VALUES ('2026-12',1,300),('2026-12',2,120),('2026-12',3,500);
INSERT INTO spese(importo,data,descrizione,categoria_id) SELECT 45.50,'2026-12-03','Supermercato',1 WHERE NOT EXISTS(SELECT 1 FROM spese WHERE descrizione='Supermercato');
INSERT INTO spese(importo,data,descrizione,categoria_id) SELECT 30,'2026-12-05','Carburante',2 WHERE NOT EXISTS(SELECT 1 FROM spese WHERE descrizione='Carburante');
INSERT INTO spese(importo,data,descrizione,categoria_id) SELECT 120,'2026-12-10','Bolletta luce',3 WHERE NOT EXISTS(SELECT 1 FROM spese WHERE descrizione='Bolletta luce');

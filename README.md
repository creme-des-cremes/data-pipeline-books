# Data Pipeline – Web Scraping de Livres

## 📌 Objectif du projet

Ce projet est un **pipeline ETL (Extract – Transform – Load)** permettant de récupérer automatiquement des données de livres depuis un site web, de les nettoyer et de les stocker dans une base de données SQLite ou CSV pour une utilisation ultérieure.
L’objectif est de démontrer la structuration, l’automatisation et la gestion de flux de données.

---

## 📂 Structure du dépôt

```
data-pipeline-books/
├── extract.py       # Extraction des données depuis le site
├── transform.py     # Nettoyage et transformation des données
├── load.py          # Stockage dans SQLite
├── main.py          # Script principal pour exécuter le pipeline complet
├── requirements.txt # Bibliothèques Python nécessaires
├── README.md        # Ce fichier
└── data/            # Contient les fichiers CSV et la base SQLite
```

---

## ⚙️ Prérequis

* Python 3.x installé
* Linux (WSL ou terminal Linux sous Windows recommandé)
* Bibliothèques Python installées :

```bash
pip install -r requirements.txt
```

---

## 🛠️ Installation et exécution

1. Cloner le dépôt :

```bash
git clone https://github.com/Ndeye1000/data-pipeline-books.git
cd data-pipeline-books
```

2. Installer les dépendances :

```bash
pip install -r requirements.txt
```

3. Lancer le pipeline complet :

```bash
python3 main.py
```

4. Résultats :

* `data/raw_books.csv` → Données brutes extraites
* `data/clean_books.csv` → Données nettoyées et transformées
* `data/books.db` → Base SQLite avec la table `books`

---

## 🔹 Fonctionnement ETL

1. **Extract** : récupération des données depuis le site `books.toscrape.com`
2. **Transform** : nettoyage et transformation des données avec Pandas (prix converti en float, gestion des disponibilités, ajout de colonnes)
3. **Load** : stockage des données nettoyées dans un CSV et une base SQLite

---

## 🚀 Améliorations possibles

* Ajouter un scheduler pour exécuter le pipeline automatiquement (cron / Task Scheduler)
* Utiliser une vraie base MySQL ou PostgreSQL pour gérer de plus gros volumes
* Ajouter des fonctionnalités d’analyse ou visualisation des données
* Récupérer plusieurs pages ou catégories de livres

---

## 💡 Notes

Ce projet montre ma capacité à construire un **pipeline de données automatisé**, pratique essentielle pour un rôle en **Data Engineering**, et sert de preuve concrète de mes compétences en **Python, ETL et gestion de données**.



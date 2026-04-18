# Mobile Money Fraud Detection System

## 📋 Description

Un système complet de **détection et d'analyse de fraude** pour les services de mobile money. Ce projet démontre une architecture complète allant de la gestion des données avec MySQL à l'analyse avancée en Python, incluant la visualisation des patterns de fraude.

Le système génère automatiquement des données de transactions réalistes, simule des activités frauduleuses et fournit des analyses visuelles pour identifier les comportements suspects.

## 🎯 Objectifs

- Créer une base de données robuste pour les services de mobile money
- Générer des données de transaction réalistes avec patterns de fraude simulés
- Analyser les transactions pour identifier les comportements suspects
- Visualiser la répartition des transactions normales vs frauduleuses
- Fournir une base pour des modèles de machine learning avancés

## 🏗️ Architecture

### Base de Données (MySQL)

```
mobile_money_db
├── users          # Utilisateurs avec informations géographiques
├── accounts       # Comptes avec soldes
└── transactions   # Transactions avec détails (montant, localisation, type)
```

**Schéma relationnel:**
- `users` → `accounts` (1:1)
- `accounts` → `transactions` (1:N)

### Structure de Données

#### Users
- `id`: Identifiant unique
- `name`: Nom de l'utilisateur
- `country`: Pays d'origine
- `created_at`: Date de création

#### Accounts
- `id`: Identifiant du compte
- `user_id`: Référence à l'utilisateur
- `balance`: Solde du compte

#### Transactions
- `id`: Identifiant de la transaction
- `account_id`: Référence au compte
- `amount`: Montant de la transaction
- `type`: Type de transaction
- `location`: Localisation de la transaction
- `created_at`: Horodatage

## 🔧 Prérequis

- **Python 3.8+**
- **MySQL / MariaDB**
- **Dépendances Python:**
  ```
  mysql-connector-python
  faker
  pandas
  matplotlib
  ```

## 📦 Installation

### 1. Configuration de la Base de Données

```bash
# Importer le schéma SQL
mysql -u root -p < mobile_money_db.sql

# Ou via phpMyAdmin
# Importer le fichier mobile_money_db.sql
```

### 2. Installation des Dépendances Python

```bash
pip install mysql-connector-python faker pandas matplotlib
```

### 3. Configuration de la Connexion

Modifiez les paramètres de connexion dans `analysis.py`:

```python
conn = mysql.connector.connect(
    host="localhost",      # Serveur MySQL
    user="root",          # Utilisateur MySQL
    password="",          # Mot de passe
    database="mobile_money_db"
)
```

## 🚀 Utilisation

### Exécuter l'analyse

```bash
python analysis.py
```

### Processus d'Exécution

1. **Génération des données:**
   - Création de 50 utilisateurs fictifs
   - Génération de 50 comptes avec soldes aléatoires
   - Simulation de 500 transactions

2. **Détection de fraude:**
   - 90% de transactions normales (montant: 10-200, localisation: RDC)
   - 10% de transactions suspectes (montant: 1000-5000, localisation: internationale)

3. **Analyse statistique:**
   - Affichage des premières transactions
   - Statistiques descriptives des montants

4. **Visualisation:**
   - Graphique comparatif transactions normales vs suspectes

## 📊 Résultats

Le script génère:

- **Console Output:**
  - Aperçu des premières transactions (DataFrame head)
  - Statistiques descriptives (count, mean, std, min, max)

- **Graphique:**
  - Histogramme comparatif montrant le nombre de transactions normales vs suspectes
  - Seuil de détection: transactions > 1000 = suspectes

## 🔍 Critères de Fraude

Le système utilise une approche probabiliste simple:

| Critère | Critique | Valeur |
|---------|----------|--------|
| **Montant** | Fraude suspectée | > 1000 |
| **Montant** | Comportement normal | 10-200 |
| **Localisation** | Normale | RDC |
| **Localisation** | Suspecte | Internationale |
| **Probabilité** | Fraude | 10% des transactions |

## 📈 Améliorations Futures

- [ ] Modèle de Machine Learning (Random Forest, XGBoost)
- [ ] Dashboard interactif (Streamlit, Plotly)
- [ ] Alertes en temps réel
- [ ] Analyse comportementale avancée
- [ ] Integration avec des APIs externes
- [ ] Tests unitaires complets
- [ ] Pipeline de validation des données
- [ ] Export des rapports en PDF

## 🔒 Sécurité

- Utiliser des variables d'environnement pour les identifiants MySQL
- Ne jamais commiter les credentials
- Valider et sanitizer toutes les entrées
- Chiffrer les données sensibles en base

**Exemple sécurisé:**

```python
import os
from dotenv import load_dotenv

load_dotenv()
conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
```

## 📝 Structure du Projet

```
projet mySQL python/
├── README.md                 # Cette documentation
├── analysis.py              # Script principal d'analyse
├── mobile_money_db.sql      # Schéma de base de données
└── .env                     # Variables d'environnement (à créer)
```

## 💡 Exemple de Sortie

```
       id  account_id  amount type location           created_at
0       1          42     150.00 transfer        DRC  2026-04-18 15:30:45
1       2          15    2500.00 transfer  Tanzania  2026-04-18 15:30:46
2       3          28     85.50  transfer        DRC  2026-04-18 15:30:47
...

count     500.000000
mean      500.500000
std       900.234567
min       10.000000
25%       150.000000
50%       400.000000
75%       1200.000000
max       5000.000000
```

## 🤝 Contribution

Les contributions sont bienvenues! Pour contribuer:

1. Fork le repository
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 👤 Auteur

Développé comme système de démonstration pour la détection de fraude dans les services financiers mobiles.

## 📧 Support

Pour toute question ou problème, veuillez ouvrir une issue dans le repository ou contacter l'administrateur du projet.

---

**Dernière mise à jour:** 18 Avril 2026

**Version:** 1.0.0

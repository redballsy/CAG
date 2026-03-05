# CAG - Classification Automatique des métiers

## 📋 Description
Projet de classification automatique des professions utilisant des techniques de NLP et de machine learning pour la codification selon les nomenclatures ISCO, CITP, ou NAF.

## 🚀 Fonctionnalités
- Classification automatique des intitulés de poste
- Plusieurs stratégies de classification (CAG_ROBUSTE, RAG, etc.)
- Analyse de similarité sémantique
- Support de multiples formats de données (Excel, CSV)

## 📁 Structure du projet
CAG/
├── src/ # Code source principal
│ ├── strategies/ # Différentes stratégies de classification
│ ├── config/ # Fichiers de configuration
│ ├── utils/ # Utilitaires
│ └── evaluation/ # Scripts d'évaluation
├── data/ # Données d'entrée/sortie
├── .gitignore # Fichiers ignorés par Git
├── LICENSE # Licence du projet
├── README.md # Documentation
├── pyproject.toml # Configuration du projet
├── chargeur.py # Script de chargement des données
├── test_complet.py # Tests complets
└── test_mistral.py # Tests avec Mistral

## ⚙️ Installation

### Prérequis
- Python 3.12+
- pip (gestionnaire de paquets Python)

### Étapes
```bash
# Cloner le repository
git clone https://github.com/redballsy/CAG.git
cd CAG

# Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Sur Windows: .venv\Scripts\activate

# Installer les dépendances
pip install -e .
python src/
CAG_ROBUSTE.py

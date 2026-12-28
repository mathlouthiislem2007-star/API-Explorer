# API-Explorer

Application Python pour rechercher et explorer des APIs à travers une interface graphique.
## Membres de l'équipe

- Membre 1 : islem mathlouthi
- Membre 2 : malek ziraoui

## 1. Présentation du projet

API Explorer est une application développée en Python permettant de découvrir et d'explorer des APIs publiques.

L'application récupère les données depuis APIs.guru, les sauvegarde dans un fichier JSON et permet à l'utilisateur de consulter, rechercher et ajouter des APIs.

## 2. Objectifs du projet

- Récupérer des données depuis une API publique.
- Afficher les APIs disponibles.
- Rechercher une API par son nom ou son fournisseur.
- Consulter les détails d'une API.
- Ajouter une API manuellement.
- Actualiser la liste des APIs.
- Sauvegarder et charger les données avec JSON.
- Gérer les erreurs de connexion et de sauvegarde.

## 3. Technologies utilisées

- Python
- Tkinter
- Requests
- JSON
- Git et GitHub
- Visual Studio Code

**API utilisée :** https://api.apis.guru/v2/list.json

## 4. Organisation des fichiers et répartition du travail

### Membre 1 — API et gestion des données

Responsable des fichiers :

- `api_client.py` : connexion à l'API APIs.guru et récupération des données.
- `data_manager.py` : sauvegarde et chargement des données dans le fichier JSON.
- Gestion des erreurs liées à la connexion et aux fichiers.

### Membre 2 — Interface graphique et intégration

Responsable des fichiers :

- `interface.py` : création de l'interface graphique avec Tkinter, recherche, affichage des détails, ajout et actualisation des APIs.
- `main.py` : lancement de l'application et liaison entre les différents modules.

### Travail réalisé en commun

- Tests et vérification du fonctionnement.
- Intégration des différents fichiers.
- Documentation du projet.
- Gestion du dépôt GitHub.

## 5. Fonctionnalités principales

- Affichage des APIs.
- Recherche par nom ou fournisseur.
- Consultation des informations détaillées.
- Ajout manuel d'une API.
- Actualisation des données depuis Internet.
- Ouverture de la documentation d'une API.
- Sauvegarde des données dans un fichier JSON.

## 6. Structure du projet

```text
API-Explorer/
│
├── main.py
├── api_client.py
├── data_manager.py
├── interface.py
│
├── data/
│   └── apis.json
│
├── requirements.txt
└── README.md
```

## 7. Installation et lancement

1. Installer Python.
2. Installer les dépendances indiquées dans `requirements.txt`.
3. Ouvrir le dossier du projet dans Visual Studio Code.
4. Lancer le fichier `main.py`.

## 8. Gestion des erreurs

L'application prévoit la gestion de plusieurs situations :

- Problème de connexion Internet.
- Délai de réponse dépassé.
- Données reçues invalides.
- Erreur de lecture ou de sauvegarde du fichier JSON.
- Recherche sans résultat.

## 9. Conclusion

Ce projet nous a permis de mettre en pratique nos connaissances en programmation Python, en utilisation des APIs, en manipulation des fichiers JSON et en développement d'interfaces graphiques.

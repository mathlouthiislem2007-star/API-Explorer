# Journal de bord — API-Explorer

## 1. Présentation du projet

Notre projet consiste à développer une application Python appelée **API-Explorer**. Elle permet de rechercher, consulter et explorer des APIs à partir du catalogue APIs.guru.

L'application possède une interface graphique réalisée avec Tkinter et permet également de sauvegarder les données dans un fichier JSON.

## 2. Organisation du travail

Le travail a été réparti entre les deux membres de l'équipe :

- **Membre 1 : islem mathlouthi **
  - `api_client.py` : récupération des données depuis l'API et gestion des erreurs.
  - `data_manager.py` : sauvegarde et chargement des données JSON.

- **Membre 2 : malek ziraoui **
  - `interface.py` : création de l'interface graphique et des fonctionnalités.
  - `main.py` : lancement de l'application et intégration des différents modules.

Les deux membres ont participé aux tests et à l'intégration du projet.

## 3. Étapes de réalisation

1. Création du dépôt GitHub et organisation des fichiers du projet.
2. Développement du module de récupération des APIs.
3. Création du module de sauvegarde et de lecture des données JSON.
4. Développement de l'interface graphique avec Tkinter.
5. Intégration des modules dans le programme principal.
6. Tests des fonctionnalités et correction des erreurs.
7. Rédaction du fichier README.md.

## 4. Difficultés rencontrées et solutions

- **Problème d'installation de Requests :** le module n'était pas reconnu par l'interpréteur Python sélectionné. La solution a été de configurer un environnement virtuel et d'installer les dépendances.
- **Erreur lors de la récupération des données :** une erreur dans le parcours des données JSON a été corrigée en adaptant la boucle de traitement.
- **Intégration des fichiers :** nous avons vérifié les imports et les appels entre les différents modules afin d'assurer le bon fonctionnement de l'application.

## 5. Résultat final

Nous avons réalisé une application graphique fonctionnelle qui permet de consulter les APIs, rechercher une API, afficher ses informations, ajouter une API et actualiser les données.

Les données sont enregistrées dans un fichier JSON afin de pouvoir être rechargées.

## 6. Bilan

Ce projet nous a permis de pratiquer Python, de découvrir l'utilisation d'une API, de manipuler des fichiers JSON, de créer une interface graphique et de travailler en équipe avec Git et GitHub.
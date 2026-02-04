# Projet Django – Site Web Simple

## Description
Ce projet est une application web développée avec Django.
Il comporte trois pages principales :
- Accueil
- À propos
- Contact

Le projet met en œuvre le système de templates Django, l’héritage de templates,
la gestion des fichiers statiques (CSS, images) et la navigation entre pages.

---

## Étapes suivies

1. Installation de Python et création d’un environnement virtuel
2. Installation de Django via pip
3. Création du projet Django
4. Création d’une application Django
5. Mise en place des vues (views.py)
6. Configuration des routes (urls.py)
7. Création d’un template de base (`base.html`)
8. Héritage des templates pour les pages :
   - accueil.html
   - a_propos.html
   - contact.html
9. Ajout du menu de navigation commun
10. Configuration des fichiers statiques (CSS et images)
11. Tests via le serveur de développement Django

---

## Difficultés rencontrées

- Compréhension du lien entre URL, vue et template
- Erreur 404 due à l’absence de route pour la page d’accueil (`/`)
- Erreur liée à l’utilisation de `{% static %}` sans `{% load static %}`
- Problème de duplication du block `{% block title %}`
- Organisation correcte des fichiers statiques et des templates

Ces difficultés ont été résolues en consultant la documentation Django
et en corrigeant la structure du projet.

---

## Fonctionnalités implémentées

- Page d’accueil avec message de bienvenue
- Page À propos avec texte descriptif et image
- Page Contact avec formulaire statique
- Menu de navigation présent sur toutes les pages
- Héritage de templates avec `base.html`
- Utilisation de fichiers CSS via le système static de Django

---

## Lancement du projet

1. Cloner le dépôt GitHub
2. Créer et activer l’environnement virtuel
3. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
4. lancer le serveur : 
    ```bash
    python manage.py runserver
5. Ouvrir le navigateur à l'adresse http://127.0.0.1:8000/


# Mazeflip
[![Icons](https://readme-icons.com/api/icons?i=python%2Cnumpy)](https://readme-icons.com)

Projet pour faire un labyrinthe gravitationnel en groupe de 4 personnes lors d'un projet académique.

## À propos

Un jeu de labyrinthe oø le joueur doit trouver la sortie plus vite qu’un ennemi. Le joueur (soumis à la gravité) peut se déplacer et le labyrinthe peut aussi être tourné. Les deux parties clef du projet résident donc dans l’implémentation d’un générateur de labyrinthes et d’un moteur physique créé avec l’aide de la librairie [pygame](https://www.pygame.org/docs/).

## Table des matières

- 🪧 [À propos](#à-propos)
- 📦 [Prérequis](#prérequis)
- 🚀 [Installation](#installation)
- 🛠️ [Utilisation](#utilisation)
- 🤝 [Contribution](#contribution)
- 🏗️ [Construit avec](#construit-avec)
- 📚 [Documentation](#documentation)
- 🏷️ [Gestion des versions](#gestion-des-versions)

## Prérequis

- Python 3.14
    - numpy 2.5.5
    - pip (dernière version)
    - pygame-ce 2.5.8

## Installation

Veuillez d'abord télécharger et installer **Python 3.14** dans votre ordinateur: https://www.python.org/downloads/release/python-31411/.

Ensuite, cloner le dossier GitHub dans votre ordinateur. Pour cela, 2 solutions.

1. Télécharger le projet en fichier zip: https://github.com/MathieuROCANCOURT/mazeflip/archive/refs/heads/main.zip
<br>Puis le dézipper dans votre ordinateur et aller dans le dossier du projet. Faite un clic droit et cliquer sur "Ouvrir un Terminal".
2. Utiliser les commandes Git. Pour cela, ouvrez votre terminal avec lequel vous pouvez la commande. <br>Si vous ne l'avez pas installé, je vous invite à suivre ce lien: https://git-scm.com/install/.
<br> Ensuite, exécuter cette ligne de commande:
    ```bash
    git clone https://github.com/MathieuROCANCOURT/mazeflip.git
    cd mazeflip
    ```

Création d'un environnement virtuel pour installer les packages dans un dossier
```bash
python -m venv .venv
```
Puis pour l'activer:<br>
![](https://img.icons8.com/?size=24&id=17KMxiQaWhwG&format=png&color=000000) Windows:
```bash
source ./.venv/Script/activate
```
![](https://img.icons8.com/?size=24&id=fG5Tnj4ARIoI&format=png&color=000000) Linux:
```bash
source ./.venv/bin/activate
```

Installation des packages:
```bash
python -m pip install --upgrade pip
pip install -r ./requirements.txt
```

Exécution du programme:
```bash
cd src
python ./mazeflip.py
```

## Utilisation

### Rapport, diagramme de classe et captures d'écran de la 1ᵉʳᵉ version du jeu

Pour voir la documentation de la 1ᵉʳᵉ version du jeu dans le dossier docs en suivant le lien: [GitHub:main-branch:/docs](https://github.com/MathieuROCANCOURT/mazeflip/tree/main/docs).

### Structure du projet.

```bash
│   .gitignore
│   Dockerfile
│   README.md
│   requirements.txt
├───docs
│   │   diagramme.drawio
│   │   diagramme_labyrinthe.png
│   │   diagramme_labyrinthe.xml
│   │   Diagramme_labyrinthe_finale
│   │   Diagramme_labyrinthe_finale.png
│   │   presentation.odp
│   │   rapport.pdf
│   │   rapport.tex
│   │   
│   └───capture_decrans
│           fin_du_jeu.png
│           game_over.png
│           labyrinthe_avec_le_perso_et_lennemi.png
│           menu.png
│           reussite_dun_niveau.png
│           tourner_labyrinthe_droite.png
│           tourner_labyrinthe_gauche.png
│           
└───src
    │   mazeflip.py # Lance le programme principal
    │   
    ├───classes
    │   │   camera.py   # Gestion de la caméra en suivant le personnage
    │   │   grille.py   # Création de la grille
    │   │   ia.py       # Gestion IA collision, résolution du labyrinthe et parcours du chemin.
    │   │   joueur.py   # Gestion collision et commande du joueur dans le jeu
    │   │   main.py     # Boucle du programme
    │   │   settings.py # Paramètre du jeu
    │   │   solveur.py  # Résolution de la grille
    │   │   sprites.py  # Affichage des murs et de la sortie
    │           
    └───data # Polices et images pour le jeu
    │    ├───fonts
    │    │      RobotoCondensed-Bold.ttf
    │    │      slkscr.ttf
    │    │      slkscrb.ttf
    │    │      slkscre.ttf
    │    │      slkscreb.ttf
    │    │       
    │    └───pictures
    │           back.jpg
    │           logo.png
    │           logo.xcf
    │           portal.png
    │           spritesheet.png
    │           spritesheet.xcf
    │           spritesheet0.png
    │           spritesheet2.xcf
    │           spritesheet3.png
    │           spritesheet3.xcf
    │           wall.png
            
```

### Éxecution de certaines classes

Certaines classes peuvent être éxecuter qui sont: solveur.py, ia.py et grille.py. Pour cela, exécuter cette commande:
```bash
python <chemin_du_fichier><nom_du_fichier>
```

## Contribution

Avant de coder, veuillez créer une branche en local et nommer le en fonction ce que vous faites.
Pour la fonctionnalité:
```bash
git checkout feat-<feature>
```
Pour fixer un problème:
```bash
git checkout fix-<fix>
```

Veuillez décrire ce que vous faites de façon succincte et claire.

Lors des commits, veuillez respecter la [Gestion des versions](#gestion-des-versions). Les messages de commits en français sont acceptés.

## Construit avec

### Langages & Frameworks

Toutes les informations nécessaires sont dans le dossier docs du projet.

### Outils

#### CI

Pas de CI dans ce projet pour le moment.

#### Déploiement

Un fichier Dockerfile existe à la racine du projet. Cependant, ce fichier n'a pas encore été testé.

## Documentation

Pygame: https://www.pygame.org/docs/index.html

## Gestion des versions

Afin de maintenir un cycle de publication claire et de favoriser la rétrocompatibilité, la dénomination des versions suit la spécification décrite par la [Gestion sémantique de version](https://www.conventionalcommits.org/en/v1.0.0/).

<!--Les versions disponibles ainsi que les journaux décrivant les changements apportés sont disponibles depuis [la page des Releases][mettre le lien ici].-->

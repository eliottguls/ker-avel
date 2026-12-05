# Page unique

Source : `page.html` (le marqueur `<!--carte-->` reçoit la carte de Bretagne).
Générer `index.html` à la racine :

    python3 outils/une-page/build.py outils/carte-bretagne.json outils/une-page/page.html index.html

Les zones `class="afournir"` (hachurées) attendent les infos de la maison.
L'ancien accueil des trois pistes est dans `pistes.html`.

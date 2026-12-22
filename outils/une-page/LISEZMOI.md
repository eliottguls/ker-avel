# Page unique

Source : `page.html` (le marqueur `<!--carte-->` reçoit la carte de Bretagne).
Générer `index.html` à la racine :

    python3 outils/une-page/build.py outils/carte-bretagne.json outils/une-page/page.html index.html

Les zones `class="afournir"` attendent les infos de la maison : `build.py` les retire de la page en ligne.
Une fois une zone remplie, retirer la classe pour la publier.
L'annonce des boutons de réservation est en une ligne (`AIRBNB` dans `build.py`).
Une photo `.webp` posée à côté du `.jpg` du même nom est utilisée à sa place dans la page.
L'ancien accueil des trois pistes est dans `pistes.html`.

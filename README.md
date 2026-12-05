# Première Académie

Les cours de première, remis en ordre et expliqués simplement : une **brique** par grand thème (algèbre, fonctions, statistiques et probabilités, géométrie…), une **leçon** par chapitre du cahier.

## Ouvrir sur l'ordinateur

1. Récupérer le dossier : `git clone https://github.com/edelcros/PremiereAcademy.git` (ou bouton « Code → Download ZIP » sur GitHub, puis dézipper).
2. Double-cliquer sur `index.html` : le site s'ouvre dans le navigateur, sans connexion.

Mises à jour : `git pull` dans le dossier (ou retélécharger le ZIP), puis rafraîchir la page.

## Contenu

```
index.html          Accueil : les briques et l'état de chaque leçon
maths/              Une page par leçon
src/                Sources des leçons (à modifier) + styles
build.py            Régénère index.html et maths/*.html : python3 build.py
```

Ajouter une leçon : écrire `src/maths/<slug>.html`, l'ajouter dans la bonne brique de `MATIERES` dans `build.py`, lancer `python3 build.py`.

Couleurs et mise en page reprises d'ExploitAcademy. Programme suivi : mathématiques intégrées à l'enseignement scientifique, 1re générale (BO n° 14 du 2 avril 2026).

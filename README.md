# Accès à Internet au Bénin (1990-2024)

## Description

- **Projet :** Analyse de l'évolution de l'accès à Internet dans le monde et au Bénin (1990-2024), avec Python et SQL
- **Réalisé par :** Sarah-grâce k. MESSANVI

## 1. Introduction

Ce projet étudie la part de la population utilisant Internet de 1990 à 2024 pour situer le Bénin face à ses voisins.

- **Le sujet :** l'accès à Internet et son lien avec le développement.
- **La question de départ :** comment l'accès à Internet a-t-il évolué depuis 1990, et où se situe le Bénin ?

## 2. Données et méthode

Les données viennent de l'ITU via la Banque mondiale, traitées par Our World in Data (mise à jour de janvier 2026).

- **Outils :** Python (pandas) pour la conversion, MySQL (XAMPP, phpMyAdmin) pour l'analyse.
- **Étapes :** téléchargement du CSV, transformation des colonnes d'années en lignes, import dans la table `internet`.

| Colonne | Contenu |
| --- | --- |
| pays | Nom du pays |
| code\_pays | Code à 3 lettres |
| annee | Année (1990-2024) |
| valeur | % de la population utilisant Internet |

## 3. Analyse : les 5 requêtes

Les cinq requêtes sont dans requetes.sql. Voici le but de chacune et son résultat clé.

| N° | But | Résultat clé à commenter |
| --- | --- | --- |
| 1 | Évolution du Bénin (2010-2024) | 3,13 % en 2010, 22,12 % en 2020, 33,98 % en 2024 |
| 2 | Top 10 des pays en 2024 | Émirats arabes unis, Bahreïn, Arabie saoudite à 100 % |
| 3 | Plus forte progression 2000-2024 | Arabie saoudite +97,8 points, Bahreïn +93,8 |
| 4 | Bénin face à ses voisins en 2024 | Ghana 72,18 %, Nigeria 41,21 %, Togo 39,48 %, Bénin 33,98 %, Burkina Faso 28,25 % |
| 5 | Moyenne par année | 8,73 % en 2000, 34,30 % en 2010, 64,07 % en 2020, 72,56 % en 2024 |

Exemple (requête 4) :

```sql
SELECT pays, valeur FROM internet
WHERE annee = 2024
  AND pays IN ('Benin','Nigeria','Togo','Ghana','Burkina Faso')
ORDER BY valeur DESC;
```

## 4. Visualisation

Le graphique graphique\_benin.png compare le Bénin à ses voisins entre 2000 et 2024 : le Bénin progresse mais reste sous le Ghana, le Nigeria et le Togo.
![Graphique](graphique_benin.png)
> *Figure 1 : Part de la population utilisant Internet, Bénin et pays voisins, 2000-2024. Source : ITU via Banque mondiale, traitement Our World in Data (2026).*

## 5. Limites de l'analyse

- La moyenne est une moyenne simple des pays, non pondérée par la population.
- Le nombre de pays renseignés varie selon les années.
- Les données 2025 sont partielles, donc l'analyse s'arrête à 2024.

## 6. Conclusion

Cette analyse montre que l'accès à Internet a fortement progressé dans le monde depuis 1990, avec une moyenne de 72,56 % en 2024. Le Bénin a suivi cette tendance, surtout après 2010, mais il reste en retard sur le Ghana, le Nigeria et le Togo, et nettement sous la moyenne mondiale. Les pays du Golfe montrent qu'une progression très rapide est possible en vingt-quatre ans.

## Structure du dépôt

- `README.md` : ce document
- `convertir.py` : télécharge et transforme les données
- `requetes.sql` : création de la table et les 5 requêtes
- `graphique.py` : génère le graphique
- `graphique_benin.png` : le graphique

## Utilisation

1. `pip install pandas matplotlib`
2. `python convertir.py`
3. Importer `internet_long.csv` dans la table `internet` (MySQL), puis exécuter `requetes.sql`
4. `python graphique.py`

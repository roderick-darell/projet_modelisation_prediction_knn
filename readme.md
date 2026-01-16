# Projet “Prédiction autour des champignons”  
**Détection automatique : comestible (e) vs vénéneux (p)**

> *“All fungi are edible. Some fungi are only edible once.”* — Terry Pratchett

## Introduction

L’objectif final du projet est de construire un pipeline complet de **préparation de données** puis de **prédiction** : à partir d’une base **d’entraînement** et d’une base **de test**, on cherche à :

1. **Nettoyer** la base (supprimer/traiter les données peu exploitables, réduire le bruit, éviter les variables non pertinentes),
2. **Analyser** les relations entre caractéristiques et classe,
3. **Produire un programme Python** capable de prédire, à partir des caractéristiques d’un champignon, sa nature **comestible (e)** ou **vénéneuse (p)** avec un **taux de précision élevé** et une logique explicable.

Deux jeux de données sont utilisés :
- `tp_mushrooms_dataset_150.csv` (150 champignons “artisanaux”, annotés par un mycologue)
- `tp_mushrooms_dataset_5000.csv` (5000 champignons, extrait d’un guide de référence nord-américain)

Un fichier d’évaluation `tp_mushrooms_eval_etu.csv` (10 champignons) est ensuite classifié.

---

# 1ʳᵉ PARTIE — Nettoyage & analyse via Orange (workflow de data mining)

> **Note** : la 1ʳᵉ partie du projet se fait **sans programmation** dans Orange.

## 1.1. Import des données et contrôle qualité

### 1.1.1 Chargement
- Import des deux CSV dans Orange (widgets de type *CSV File Import*).
- Vérification que la variable cible est bien **`edible`** (valeurs `e` / `p`).

📌 **Image à insérer** (workflow Orange – import des 2 CSV)

```md
![Import CSV dans Orange](images/orange_import.png)
```

### 1.1.2 Répartition des classes (diagnostic de biais)

Sur le jeu **150** :
- **77 vénéneux** (51,33%)
- **73 comestibles** (48,67%)

Sur le jeu **5000** :
- **2420 vénéneux** (48,40%)
- **2580 comestibles** (51,60%)

✅ Interprétation : les classes sont **globalement équilibrées**, ce qui limite le risque d’un modèle “faussement bon” (ex. prédire toujours la classe majoritaire).

📌 **Image à insérer** (barplot / donut edible vs poisonous)

```md
![Distribution des classes](images/distribution_classes.png)
```

---

## 1.2. Visualisations pertinentes et premières règles “métier”

### 1.2.1 Caractéristiques fortement liées au statut

D’après les visualisations Orange, les variables suivantes ressortent comme **fortement associées** à `edible` :
- **odor** (odeur)
- **spore-print-color** (couleur de l’empreinte sporale)

Exemples de règles empiriques déduites des graphiques (interprétation probabiliste, pas des lois absolues) :
- Odeurs `none`, `anise`, `almond` → davantage de chances d’être **comestible**
- Odeurs `pungent`, `spicy`, `creosote` → davantage de chances d’être **vénéneux**
- Empreinte sporale `black`, `brown`, `orange` → plutôt **comestible**
- Empreinte sporale `chocolate` → plutôt **vénéneux**

📌 **Image à insérer** (mosaic plot / stacked bars odor vs edible)

```md
![Lien odor ↔ edible](images/odor_vs_edible.png)
```

📌 **Image à insérer** (spore-print-color vs edible)

```md
![Lien spore-print-color ↔ edible](images/spore_vs_edible.png)
```

### 1.2.2 Caractéristiques potentiellement peu informatives

Certaines variables semblent **faiblement discriminantes** (répartition proche entre `e` et `p`) :
- `stalk-shape`
- `veil-type`

🧠 Hypothèse : retirer ces variables peut **améliorer** la performance en réduisant le bruit et/ou la dimension (et donc les confusions de voisinage en KNN).

📌 **Image à insérer** (visualisation montrant l’indépendance)

```md
![Variables peu discriminantes](images/weak_features.png)
```

---

## 1.3. Modèle de prédiction choisi : K plus proches voisins (k-NN)

### 1.3.1 Principe (rappel)

Le k-NN classe un nouvel exemple en cherchant les **k** observations d’entraînement les **plus proches** (au sens d’une distance), puis en décidant via :
- **vote majoritaire** (classe la plus fréquente parmi les k voisins),
- ou **vote pondéré** (les voisins proches “pèsent” plus que les lointains).

Dans Orange, plusieurs configurations ont été comparées :
- `K=1`
- `K=5` majorité
- `K=10` majorité
- `K=5` majorité pondérée
- `K=10` majorité pondérée

---

## 1.4. Évaluation expérimentale (Orange)

### 1.4.1 Protocole expérimental

- **66%** des champignons pour l’apprentissage
- **34%** pour le test

> Remarque méthodo : idéalement, on utilise une **validation croisée** (ex. k-fold) pour stabiliser les métriques. Orange permet ce type d’évaluation via *Test & Score*.

### 1.4.2 Résultats sur 5000 champignons

| Paramètre | K=1 | K=5 majorité | K=10 majorité | K=5 pondéré | K=10 pondéré |
|---|---:|---:|---:|---:|---:|
| **Accuracy (moy.)** | 1.00 | 1.00 | 0.998 | 1.00 | 1.00 |
| **Sensibilité (moy.)** | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| **Confiance (moy.)** | 1.00 | 1.00 | 0.997 | 1.00 | 0.999 |

✅ Conclusion : **K=1** est retenu car il donne la meilleure sensibilité et des scores parfaits sur ce dataset.

📌 **Image à insérer** (capture Orange “Test & Score”)

```md
![Test & Score – dataset 5000](images/test_score_5000.png)
```

### 1.4.3 Résultats sur 150 champignons

| Paramètre | K=1 | K=5 majorité | K=10 majorité | K=5 pondéré | K=10 pondéré |
|---|---:|---:|---:|---:|---:|
| **Accuracy (moy.)** | 0.959 | 0.935 | 0.941 | 0.941 | 0.937 |
| **Sensibilité (moy.)** | 0.981 | 0.958 | 0.931 | 0.958 | 0.938 |
| **Confiance (moy.)** | 0.941 | 0.919 | 0.953 | 0.929 | 0.938 |

✅ Conclusion : encore une fois, **K=1** est privilégié car la **sensibilité** est la meilleure.

> Enrichissement : la **sensibilité** est critique si l’on se positionne comme “détecteur de vénéneux” : on préfère minimiser les faux négatifs (classer un vénéneux comme comestible), même si cela coûte quelques faux positifs.

📌 **Image à insérer** (capture Orange “Test & Score” – 150)

```md
![Test & Score – dataset 150](images/test_score_150.png)
```

---

## 1.5. Amélioration : retrait de variables peu déterminantes

Suite à l’hypothèse (suppression de `stalk-shape` et `veil-type`), une nouvelle évaluation montre des performances **légèrement améliorées** sur le dataset 150 et globalement toujours excellentes sur 5000.

📌 **Image à insérer** (Select Columns montrant variables ignorées)

```md
![Suppression de stalk-shape et veil-type](images/select_columns_ignore.png)
```

---

## 1.6. “Fricassée de champignons” : classification des 10 inconnus

Technique : application du modèle k-NN **K=1** (celui qui maximise la sensibilité) pour prédire les 10 champignons du fichier d’évaluation.

Résultats (Orange, K=1) :
- C1 : **p**
- C2 : **p**
- C3 : **e**
- C4 : **e**
- C5 : **p**
- C6 : **p**
- C7 : **e**
- C8 : **p**
- C9 : **p**
- C10 : **e**

📌 **Image à insérer** (widget Predictions Orange)

```md
![Prédictions des 10 champignons](images/predictions_eval.png)
```

---

# 2ᵉ PARTIE — Implémentation Python (nettoyage + k-NN + prédiction)

## 2.1 Objectif de la partie Python

> **Remarque importante** : le **fichier Python implémentant l’algorithme k-NN est fourni en annexe** du présent rendu. Cette partie décrit sa logique, sa structure et ses choix algorithmiques, sans détailler ligne par ligne le code source.

Reproduire de manière **programmée** ce qui a été validé sous Orange :
- ingestion des CSV (train/test + fichier des 10 champignons),
- nettoyage/normalisation minimale (gestion des valeurs inconnues, sélection de variables),
- implémentation k-NN **vote majoritaire** et **vote pondéré**,
- génération d’un résultat final clair pour l’utilisateur.

Le rapport “Rendu data 2” précise que le programme final compare les deux stratégies (majoritaire + pondérée) et :
- si elles renvoient le même résultat → statut **unanime**,
- sinon → renvoie **les deux** et laisse un choix à l’utilisateur.

---

## 2.2 Nettoyage et préparation des données (approche robuste)

### 2.2.1 Points de nettoyage recommandés

1. **Valeurs manquantes / inconnues** : une valeur `?` peut apparaître.
   - option A : remplacer `?` par une catégorie “unknown”
   - option B : imputer par la modalité la plus fréquente (par colonne)
2. **Sélection de variables** : ignorer `stalk-shape` et `veil-type` si l’objectif est de maximiser la performance observée.
3. **Séparation X / y** : `y = edible`, `X = autres colonnes`.
4. **Encodage** : les attributs sont catégoriels (lettres). Pour un k-NN “maison”, on peut éviter l’encodage numérique en utilisant une distance adaptée.

---

## 2.3 Conception de l’algorithme k-NN (explication claire et pro)

### 2.3.1 Représentation et distance

Les variables étant catégorielles, une distance simple, efficace et cohérente est :

**Distance de Hamming (catégorielle)** : nombre de caractéristiques différentes entre deux champignons.
- même valeur → coût 0
- valeur différente → coût 1

La distance totale est la somme sur toutes les colonnes.

### 2.3.2 Étapes de k-NN

Pour un champignon inconnu `x` :
1. Calculer sa distance à tous les champignons d’entraînement
2. Trier par distance croissante
3. Garder les **k plus proches**
4. Décider la classe :
   - **vote majoritaire**
   - **vote pondéré** : poids `w = 1 / (distance + ε)`

---

## 2.4 Architecture fonctionnelle attendue

Le code s’articule autour de fonctions :
- `compare_champignons` (comparaison pour tri, via `functools`)
- `plus_proches_voisins`
- `vote_majoritaire`
- `vote_pondere`
- `knn` (orchestrateur)

### 2.4.1 Pseudocode professionnel

```python
def plus_proches_voisins(x, X_train, y_train, k):
    distances = []
    for xi, yi in zip(X_train, y_train):
        d = distance_categorielle(x, xi)
        distances.append((yi, d))
    distances.sort(key=lambda t: t[1])
    return distances[:k]

def vote_majoritaire(voisins):
    return classe_la_plus_frequente([c for c, _ in voisins])

def vote_pondere(voisins, eps=1e-9):
    scores = {"e": 0.0, "p": 0.0}
    for c, d in voisins:
        scores[c] += 1.0 / (d + eps)
    return argmax(scores)

def knn(x, X_train, y_train, k=1):
    voisins = plus_proches_voisins(x, X_train, y_train, k)
    maj = vote_majoritaire(voisins)
    pond = vote_pondere(voisins)
    if maj == pond:
        return {"statut": maj, "confiance": "unanime"}
    return {"statut_majoritaire": maj, "statut_pondere": pond, "confiance": "partagee"}
```

📌 **Image à insérer** (schéma du flux Python)

```md
![Schéma k-NN Python](images/schema_knn_python.png)
```

---

## 2.5 Exécution attendue et livrables

### 2.5.1 Entrées
- `tp_mushrooms_dataset_5000.csv` (entraînement principal conseillé)
- éventuellement `tp_mushrooms_dataset_150.csv` (comparaison)
- `tp_mushrooms_eval_etu.csv` (10 champignons à classer)

### 2.5.2 Sorties
- Affichage console clair (ou CSV) :
  - id du champignon
  - prédiction (e/p)
  - type de vote (unanime vs partagé)
- Optionnel : sauvegarde `predictions_eval.csv`

📌 **Image à insérer** (exemple de sortie)

```md
![Sortie du programme](images/sortie_programme.png)
```

---

# Conclusion générale

- Les analyses Orange montrent une séparation très nette sur le dataset 5000, avec des scores quasi parfaits et une préférence logique pour **K=1** quand on privilégie la **sensibilité**.
- Des variables comme **`odor`** et **`spore-print-color`** sont particulièrement informatives, tandis que **`stalk-shape`** et **`veil-type`** peuvent être retirées pour améliorer légèrement les performances.
- L’implémentation Python reprend le même raisonnement : calcul de distances, sélection des k voisins, vote majoritaire/pondéré, puis décision finale (unanime ou non).

---

## Participants
- Tchinde Singhe Roderick Darell
- Amakabre Moise Guezere


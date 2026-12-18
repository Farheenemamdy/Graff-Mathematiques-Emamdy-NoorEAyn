# Algorithme de Bellman-Ford

Troisième livrable (théorie des graphes) - Noor-E-Ayn Emamdy, IETCPS Charleroi.

Calcule les plus courts chemins depuis un nœud source vers tous les autres nœuds d'un graphe
orienté et pondéré. Les poids négatifs sont acceptés et les cycles de poids négatif sont détectés.

## Utilisation

```
python main.py graphes/exemple_enonce.txt
python main.py graphes/exemple_enonce.txt --source B
python -m unittest -v        # lance les tests
```

Python 3.8 ou plus récent, aucune bibliothèque externe (seulement la bibliothèque standard).

## Format du fichier d'entrée

Une arête par ligne : `noeud_depart noeud_arrivee poids`, séparés par des espaces ou des tabulations.
Les nœuds sont des mots ou des nombres. Le poids est un nombre entier ou décimal, positif ou négatif
(la virgule décimale est acceptée). Les lignes vides et les lignes commençant par `#` sont ignorées.

```
A B 4
A C 2
B C -3
B D 2
C D 3
D B 1
```

## Exemples d'exécution

Sortie de `python main.py graphes/exemple_enonce.txt` :

```
Plus courts chemins depuis le nœud A :
Vers B : distance = 4, chemin : A → B
Vers C : distance = 1, chemin : A → B → C
Vers D : distance = 4, chemin : A → B → C → D
```

Avec un cycle négatif (`graphes/cycle_negatif.txt`) :

```
Plus courts chemins depuis le nœud A :
ALERTE : un cycle de poids négatif est accessible depuis A.
```

Nœud inatteignable (`graphes/inatteignable.txt`) : `Vers D : inatteignable depuis A`.
Graphe vide, fichier inexistant, ligne mal formée ou source inconnue : message d'erreur clair, sans plantage.

## Organisation du code

| Fichier | Rôle |
|---|---|
| `graphe.py` | Lecture et validation du fichier (`lire_graphe`, `analyser_lignes`) |
| `bellman_ford.py` | L'algorithme (`bellman_ford`, `reconstruire_chemin`) |
| `affichage.py` | Mise en forme du résultat (`formater_resultat`) |
| `main.py` | Ligne de commande |
| `test_bellman_ford.py` | Tests automatiques |
| `graphes/` | 7 graphes d'exemple, avec et sans cycle négatif (voir ci-dessous) |

## Fichiers de test (`graphes/`)

| Fichier | Ce qu'il illustre |
|---|---|
| `exemple_enonce.txt` | Le graphe de l'énoncé (poids négatif, sans cycle négatif) |
| `cours.txt` | Graphe du cours, poids positifs |
| `cycle_negatif.txt` | Cycle de poids négatif : l'alerte s'affiche |
| `inatteignable.txt` | Nœuds non atteignables depuis la source |
| `villes_decimaux.txt` | Nœuds en lettres et poids décimaux |
| `entiers_tabulations.txt` | Nœuds numériques, séparés par des tabulations |
| `vide.txt` | Graphe vide |

Les 23 tests automatiques (`python -m unittest -v`) couvrent la lecture du fichier (erreurs comprises),
l'exactitude de l'algorithme et le format d'affichage.

## Complexité

Avec V nœuds et E arcs : V − 1 passages, chacun parcourant les E arcs, soit **O(V × E)** en temps,
et O(V + E) en mémoire. Le passage supplémentaire de contrôle (détection d'un cycle négatif) ne change
pas la complexité.

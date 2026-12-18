"""Algorithme de Bellman-Ford : plus courts chemins depuis une source.

Fonctionne avec des poids négatifs et détecte les cycles de poids négatif.
Complexité en temps : O(V × E), avec V nœuds et E arcs.
"""

from collections import namedtuple

INFINI = float("inf")

# Regroupe tout ce que l'algorithme calcule, avec des champs nommés.
Resultat = namedtuple(
    "Resultat",
    ["source", "distance", "predecesseur", "cycle_negatif"],
)


def bellman_ford(noeuds, arcs, source):
    """Calcule la distance minimale de `source` vers tous les nœuds.

    Args:
        noeuds: liste de tous les nœuds du graphe.
        arcs: liste de tuples (depart, arrivee, poids).
        source: nœud de départ (doit appartenir à `noeuds`).

    Returns:
        Un Resultat dont les champs sont :
          - source        : le nœud de départ ;
          - distance      : dict nœud -> distance minimale (INFINI si inatteignable) ;
          - predecesseur  : dict nœud -> nœud précédent sur le meilleur chemin
                            (None pour la source et les nœuds inatteignables) ;
          - cycle_negatif : True si un cycle de poids négatif est accessible
                            depuis la source (les distances ne sont alors pas fiables).
    """
    # Étape 1 : initialisation. Seule la source est connue (distance 0).
    distance = {noeud: INFINI for noeud in noeuds}
    predecesseur = {noeud: None for noeud in noeuds}
    distance[source] = 0

    # Étape 2 : relaxation. Un plus court chemin contient au plus V - 1 arcs,
    # donc V - 1 passages sur l'ensemble des arcs suffisent.
    for _ in range(len(noeuds) - 1):
        for depart, arrivee, poids in arcs:
            # Un arc dont le départ n'est pas encore atteint ne peut rien améliorer.
            if distance[depart] == INFINI:
                continue
            candidat = distance[depart] + poids
            if candidat < distance[arrivee]:
                distance[arrivee] = candidat
                predecesseur[arrivee] = depart

    # Étape 3 : détection des cycles négatifs. Après V - 1 passages, aucune
    # distance ne devrait pouvoir baisser encore ; si c'est le cas, un cycle
    # de poids négatif est accessible.
    cycle_negatif = False
    for depart, arrivee, poids in arcs:
        if distance[depart] != INFINI and distance[depart] + poids < distance[arrivee]:
            cycle_negatif = True

    return Resultat(source, distance, predecesseur, cycle_negatif)


def reconstruire_chemin(predecesseur, source, cible):
    """Reconstruit le chemin de `source` à `cible` à partir des prédécesseurs.

    Args:
        predecesseur: dict nœud -> nœud précédent (champ du Resultat).
        source: nœud de départ.
        cible: nœud d'arrivée.

    Returns:
        La liste des nœuds de la source à la cible, ou None s'il n'y a pas de chemin.
        À n'utiliser que lorsqu'il n'y a pas de cycle négatif.
    """
    # On part de la cible et on remonte de prédécesseur en prédécesseur...
    chemin = [cible]
    while chemin[-1] != source:
        precedent = predecesseur[chemin[-1]]
        if precedent is None:
            return None  # on n'arrive jamais à la source : pas de chemin
        chemin.append(precedent)
    # ... puis on inverse la liste pour l'avoir dans le sens source -> cible.
    chemin.reverse()
    return chemin

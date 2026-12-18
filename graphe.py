"""Lecture et validation d'un graphe orienté et pondéré depuis un fichier texte.

Format du fichier : une arête par ligne, « noeud_depart noeud_arrivee poids »,
séparés par des espaces ou des tabulations. Les nœuds sont des mots ou des
nombres ; le poids est un nombre (entier ou décimal, positif ou négatif).
Les lignes vides et celles qui commencent par « # » sont ignorées.
"""

import math


class ErreurGraphe(Exception):
    """Erreur de lecture : fichier introuvable, illisible ou mal formé."""


def lire_graphe(chemin):
    """Lit le fichier `chemin` et renvoie le graphe sous la forme (noeuds, arcs).

    Args:
        chemin: chemin du fichier texte qui décrit le graphe.

    Returns:
        Un tuple (noeuds, arcs) où `noeuds` est la liste des nœuds dans l'ordre
        d'apparition et `arcs` la liste des tuples (depart, arrivee, poids).

    Raises:
        ErreurGraphe: si le fichier est introuvable, illisible ou mal formé.
    """
    try:
        # « utf-8-sig » ignore la marque BOM que certains éditeurs ajoutent
        # au début du fichier (elle fausserait le nom du premier nœud).
        with open(chemin, encoding="utf-8-sig") as fichier:
            lignes = fichier.readlines()
    except OSError as erreur:
        raise ErreurGraphe(
            f"Impossible de lire le fichier '{chemin}' : {erreur.strerror}"
        ) from erreur
    except UnicodeDecodeError as erreur:
        raise ErreurGraphe(
            f"Le fichier '{chemin}' n'est pas un fichier texte valide (UTF-8)."
        ) from erreur
    return analyser_lignes(lignes)


def analyser_lignes(lignes):
    """Transforme des lignes de texte en liste de nœuds et liste d'arcs.

    Args:
        lignes: liste de chaînes, une par ligne du fichier.

    Returns:
        Un tuple (noeuds, arcs), comme `lire_graphe`.

    Raises:
        ErreurGraphe: si une ligne n'a pas 3 éléments ou si un poids n'est
            pas un nombre fini.
    """
    noeuds = []
    noeuds_vus = set()  # même contenu que `noeuds`, mais test d'appartenance rapide
    arcs = []

    for numero, ligne in enumerate(lignes, start=1):
        ligne = ligne.strip()
        # Les lignes vides et les commentaires n'apportent aucune arête.
        if ligne == "" or ligne.startswith("#"):
            continue

        # split() sépare sur n'importe quelle suite d'espaces ou de tabulations.
        morceaux = ligne.split()
        if len(morceaux) != 3:
            raise ErreurGraphe(
                f"Ligne {numero} : 3 éléments attendus "
                f"(départ arrivée poids), {len(morceaux)} trouvé(s)."
            )
        depart, arrivee, texte_poids = morceaux

        # Validation du poids : on accepte la virgule décimale (« 1,5 »)
        # et on refuse tout ce qui n'est pas un nombre fini (« abc », « inf », « nan »).
        try:
            poids = float(texte_poids.replace(",", "."))
        except ValueError:
            poids = math.nan
        if not math.isfinite(poids):
            raise ErreurGraphe(
                f"Ligne {numero} : le poids '{texte_poids}' n'est pas un nombre valide."
            )

        # Chaque nœud est enregistré une seule fois, dans l'ordre d'apparition.
        for noeud in (depart, arrivee):
            if noeud not in noeuds_vus:
                noeuds_vus.add(noeud)
                noeuds.append(noeud)
        arcs.append((depart, arrivee, poids))

    return noeuds, arcs

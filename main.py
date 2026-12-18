"""Programme principal.

Utilisation :
    python main.py fichier_graphe.txt [--source NOEUD]

Lit un graphe orienté et pondéré, calcule les plus courts chemins depuis la
source avec l'algorithme de Bellman-Ford, puis affiche le résultat.

Auteure : Noor-E-Ayn Emamdy - IETCPS Charleroi - Troisième livrable (théorie des graphes)
"""

import argparse
import sys

from affichage import formater_resultat
from bellman_ford import bellman_ford
from graphe import ErreurGraphe, lire_graphe


def lire_arguments():
    """Lit les arguments de la ligne de commande (fichier, et source facultative)."""
    parseur = argparse.ArgumentParser(
        description="Plus courts chemins (Bellman-Ford) dans un graphe orienté et pondéré."
    )
    parseur.add_argument("fichier", help="chemin du fichier texte décrivant le graphe")
    parseur.add_argument(
        "--source", help="nœud de départ (par défaut : le premier nœud du fichier)"
    )
    return parseur.parse_args()


def main():
    """Enchaîne lecture, calcul et affichage.

    Returns:
        0 si tout s'est bien passé (y compris pour un graphe vide),
        1 en cas d'erreur (fichier illisible ou mal formé, source inconnue).
    """
    arguments = lire_arguments()

    # 1. Lecture et validation du fichier.
    try:
        noeuds, arcs = lire_graphe(arguments.fichier)
    except ErreurGraphe as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        return 1

    # Cas particulier : graphe vide, rien à calculer.
    if not noeuds:
        print("Le graphe est vide : il n'y a rien à calculer.")
        return 0

    # 2. Choix de la source : celle demandée, sinon le premier nœud du fichier.
    source = arguments.source if arguments.source is not None else noeuds[0]
    if source not in noeuds:
        print(f"Erreur : le nœud source '{source}' n'existe pas dans le graphe.", file=sys.stderr)
        return 1

    # 3. Calcul puis affichage.
    resultat = bellman_ford(noeuds, arcs, source)
    print(formater_resultat(resultat, noeuds))
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Mise en forme du résultat pour l'affichage dans le terminal."""

from bellman_ford import INFINI, reconstruire_chemin


def formater_nombre(valeur):
    """Écrit un nombre sans « .0 » inutile : 4.0 devient « 4 », 2.5 reste « 2.5 »."""
    if valeur == int(valeur):
        return str(int(valeur))
    return str(round(valeur, 6))


def formater_resultat(resultat, noeuds):
    """Construit le texte à afficher à partir d'un Resultat.

    Args:
        resultat: le Resultat renvoyé par `bellman_ford`.
        noeuds: liste des nœuds, dans l'ordre d'affichage souhaité.

    Returns:
        Le texte complet : le nœud source, puis une ligne par nœud destination
        (distance et chemin, ou « inatteignable »). En cas de cycle négatif,
        seule une alerte est affichée, car les distances n'ont alors pas de sens.
    """
    lignes = [f"Plus courts chemins depuis le nœud {resultat.source} :"]

    if resultat.cycle_negatif:
        lignes.append(
            f"ALERTE : un cycle de poids négatif est accessible depuis {resultat.source}."
        )
        return "\n".join(lignes)

    for noeud in noeuds:
        if noeud == resultat.source:
            continue  # inutile de décrire le trajet de la source vers elle-même
        if resultat.distance[noeud] == INFINI:
            lignes.append(f"Vers {noeud} : inatteignable depuis {resultat.source}")
        else:
            chemin = reconstruire_chemin(resultat.predecesseur, resultat.source, noeud)
            lignes.append(
                f"Vers {noeud} : distance = {formater_nombre(resultat.distance[noeud])}, "
                f"chemin : {' → '.join(chemin)}"
            )
    return "\n".join(lignes)

"""Tests automatiques du livrable.

Lancer :  python -m unittest -v
Organisation : lecture du fichier, algorithme de Bellman-Ford, affichage.
"""

import os
import tempfile
import unittest

from affichage import formater_resultat
from bellman_ford import INFINI, bellman_ford, reconstruire_chemin
from graphe import ErreurGraphe, analyser_lignes, lire_graphe

# Dossier du projet : les tests fonctionnent quel que soit le dossier de lancement.
DOSSIER = os.path.dirname(os.path.abspath(__file__))


def calculer(texte, source=None):
    """Analyse un graphe écrit en texte, puis lance Bellman-Ford (source : celle donnée, sinon le 1er nœud)."""
    noeuds, arcs = analyser_lignes(texte.strip().splitlines())
    return noeuds, bellman_ford(noeuds, arcs, source or noeuds[0])


class TestLecture(unittest.TestCase):
    """Lecture et validation du fichier d'entrée."""

    def test_lecture_simple(self):
        noeuds, arcs = analyser_lignes(["A B 4", "B C -2.5"])
        self.assertEqual(noeuds, ["A", "B", "C"])
        self.assertEqual(arcs, [("A", "B", 4.0), ("B", "C", -2.5)])

    def test_tabulations_virgule_commentaires_et_lignes_vides(self):
        noeuds, arcs = analyser_lignes(["# commentaire", "", "A\tB\t1,5"])
        self.assertEqual(arcs, [("A", "B", 1.5)])

    def test_ligne_mal_formee(self):
        with self.assertRaises(ErreurGraphe):
            analyser_lignes(["A B"])

    def test_poids_non_numerique(self):
        with self.assertRaises(ErreurGraphe):
            analyser_lignes(["A B beaucoup"])

    def test_poids_infini_refuse(self):
        with self.assertRaises(ErreurGraphe):
            analyser_lignes(["A B inf"])

    def test_fichier_inexistant(self):
        with self.assertRaises(ErreurGraphe):
            lire_graphe("fichier_qui_n_existe_pas.txt")

    def test_graphe_vide(self):
        self.assertEqual(analyser_lignes([]), ([], []))

    def test_lecture_depuis_un_vrai_fichier(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = os.path.join(dossier, "g.txt")
            with open(chemin, "w", encoding="utf-8") as f:
                f.write("A B 1\nB C 2\n")
            noeuds, arcs = lire_graphe(chemin)
        self.assertEqual(len(arcs), 2)

    def _ecrire_et_lire(self, contenu):
        """Écrit `contenu` (octets) dans un fichier temporaire et le relit avec lire_graphe."""
        with tempfile.TemporaryDirectory() as dossier:
            chemin = os.path.join(dossier, "g.txt")
            with open(chemin, "wb") as f:
                f.write(contenu)
            return lire_graphe(chemin)

    def test_marque_bom_ignoree(self):
        # Le Bloc-notes de Windows peut ajouter une marque BOM invisible au début du fichier.
        noeuds, _ = self._ecrire_et_lire("\ufeffA B 1\n".encode("utf-8"))
        self.assertEqual(noeuds, ["A", "B"])

    def test_fichier_non_texte_refuse(self):
        with self.assertRaises(ErreurGraphe):
            self._ecrire_et_lire(bytes([0xFF, 0xFE, 0x80, 0x81]))

    def test_noeuds_entiers_et_tabulations(self):
        noeuds, arcs = lire_graphe(os.path.join(DOSSIER, "graphes", "entiers_tabulations.txt"))
        self.assertEqual(noeuds, ["1", "2", "3", "4"])
        self.assertEqual(len(arcs), 4)


class TestBellmanFord(unittest.TestCase):
    """Exactitude de l'algorithme sur différents graphes."""

    def test_exemple_de_l_enonce(self):
        _, r = calculer("A B 4\nA C 2\nB C -3\nB D 2\nC D 3\nD B 1")
        self.assertEqual((r.distance["B"], r.distance["C"], r.distance["D"]), (4, 1, 4))
        self.assertEqual(reconstruire_chemin(r.predecesseur, "A", "D"), ["A", "B", "C", "D"])
        self.assertFalse(r.cycle_negatif)

    def test_graphe_du_cours(self):
        _, r = calculer("A B 4\nA C 2\nB C 1\nB D 5\nC D 3")
        self.assertEqual(r.distance["D"], 5)
        self.assertEqual(reconstruire_chemin(r.predecesseur, "A", "D"), ["A", "C", "D"])

    def test_poids_negatif_sans_cycle(self):
        _, r = calculer("A B 4\nB D -2\nA D 5")
        self.assertEqual(r.distance["D"], 2)

    def test_cycle_negatif(self):
        _, r = calculer("A B 4\nA C 2\nB C 1\nB D 5\nC D 3\nD C -4")
        self.assertTrue(r.cycle_negatif)

    def test_cycle_negatif_non_accessible(self):
        _, r = calculer("A B 1\nC D -5\nD C 1")
        self.assertFalse(r.cycle_negatif)
        self.assertEqual(r.distance["C"], INFINI)

    def test_noeud_inatteignable(self):
        _, r = calculer("A B 1\nC D 2")
        self.assertEqual(r.distance["D"], INFINI)
        self.assertIsNone(reconstruire_chemin(r.predecesseur, "A", "D"))

    def test_boucle_negative_sur_un_seul_noeud(self):
        _, r = calculer("A A -1")
        self.assertTrue(r.cycle_negatif)

    def test_source_differente(self):
        _, r = calculer("A B 1\nB C 1", source="B")
        self.assertEqual(r.distance["A"], INFINI)
        self.assertEqual(r.distance["C"], 1)

    def test_noms_de_noeuds_textes_et_decimaux(self):
        _, r = calculer("Paris Lyon 2.5\nLyon Nice -1.5")
        self.assertAlmostEqual(r.distance["Nice"], 1.0)


class TestAffichage(unittest.TestCase):
    """Format de sortie demandé par l'énoncé."""

    def test_format_de_l_enonce(self):
        noeuds, r = calculer("A B 4\nA C 2\nB C -3\nB D 2\nC D 3\nD B 1")
        attendu = (
            "Plus courts chemins depuis le nœud A :\n"
            "Vers B : distance = 4, chemin : A → B\n"
            "Vers C : distance = 1, chemin : A → B → C\n"
            "Vers D : distance = 4, chemin : A → B → C → D"
        )
        self.assertEqual(formater_resultat(r, noeuds), attendu)

    def test_alerte_cycle_negatif(self):
        noeuds, r = calculer("A B 1\nB C 1\nC B -3")
        texte = formater_resultat(r, noeuds)
        self.assertIn("ALERTE", texte)
        self.assertNotIn("Vers", texte)

    def test_inatteignable_affiche(self):
        noeuds, r = calculer("A B 1\nC D 2")
        self.assertIn("Vers C : inatteignable depuis A", formater_resultat(r, noeuds))


if __name__ == "__main__":
    unittest.main()

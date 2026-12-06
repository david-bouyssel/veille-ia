"""Tests sans réseau : python -m unittest discover tests"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import build  # noqa: E402
import raindrop  # noqa: E402


class AnalyseNote(unittest.TestCase):
    def test_essai_complet(self):
        e = raindrop.lire_essai("2026-12-08 · Copilot CLI (PC pro) · 4/5 · marche, lent derrière le proxy", 2026)
        self.assertEqual(e, {"date": "2026-12-08", "outil": "Copilot CLI (PC pro)", "note": 4.0,
                             "resultat": "marche, lent derrière le proxy"})

    def test_essai_date_courte_et_barres(self):
        e = raindrop.lire_essai("8/12 | Claude | 3,5/5", 2025)
        self.assertEqual((e["date"], e["outil"], e["note"], e["resultat"]), ("2025-12-08", "Claude", 3.5, ""))

    def test_essai_texte_libre(self):
        e = raindrop.lire_essai("08/12/2026 testé vite fait, rien de concluant", 2026)
        self.assertEqual(e["date"], "2026-12-08")
        self.assertEqual(e["outil"], "")
        self.assertEqual(e["resultat"], "testé vite fait, rien de concluant")
        self.assertIsNone(e["note"])

    def test_date_invalide_gardee_telle_quelle(self):
        self.assertEqual(raindrop.date_iso("31/02", 2026), "31/02")

    def test_note_separee(self):
        note = "Super tuto sur les agents\nEssai: 2026-12-01 · Colab · 5/5 · top\n\nÀ relire la partie 3\n- essai 02/12 · PC pro · 2/5"
        desc, essais, autres = raindrop.lire_note(note, 2026)
        self.assertEqual(desc, "Super tuto sur les agents")
        self.assertEqual([e["date"] for e in essais], ["2026-12-01", "2026-12-02"])
        self.assertEqual(autres, "À relire la partie 3")

    def test_note_vide(self):
        self.assertEqual(raindrop.lire_note("", 2026), ("", [], ""))

    def test_mot_essai_dans_une_phrase_ignore(self):
        desc, essais, _ = raindrop.lire_note("essais cliniques et IA", 2026)
        self.assertEqual((desc, essais), ("essais cliniques et IA", []))


class Statut(unittest.TestCase):
    def test_tags(self):
        self.assertEqual(raindrop.statut_depuis_tags([]), "a-tester")
        self.assertEqual(raindrop.statut_depuis_tags(["llm", "#Testé"]), "teste")
        self.assertEqual(raindrop.statut_depuis_tags(["à-tester", "adopté"]), "adopte")
        self.assertEqual(raindrop.statut_depuis_tags(["inconnu"]), "a-tester")


class Conversion(unittest.TestCase):
    COLLECTIONS = [
        {"_id": 1, "title": "Veille IA"},
        {"_id": 9, "title": "Perso"},
        {"_id": 2, "title": "Copilot", "parent": {"$id": 1}, "sort": 1},
        {"_id": 3, "title": "Office hours", "parent": {"$id": 2}},
        {"_id": 4, "title": "Prompting", "parent": {"$id": 1}, "sort": 0},
    ]

    def test_prive_exclu(self):
        self.assertIsNone(raindrop.convertir_raindrop({"link": "https://a.fr", "tags": ["Privé"]}))

    def test_description_par_defaut_excerpt(self):
        l = raindrop.convertir_raindrop({"link": "https://a.fr", "title": "A", "excerpt": "Résumé de la page",
                                         "created": "2026-11-02T10:00:00.000Z"})
        self.assertEqual(l["desc"], "Résumé de la page")
        self.assertEqual(l["statut"], "a-tester")
        self.assertIsInstance(l["ajout"], int)

    def test_surlignages(self):
        l = raindrop.convertir_raindrop({"link": "https://a.fr", "note": "Desc\nplus",
                                         "highlights": [{"text": "phrase clé", "note": "mon avis", "created": "2026-11-03T00:00:00Z"}]})
        self.assertEqual([t["titre"] for t in l["textes"]], ["Notes", "Surlignage"])
        self.assertEqual(l["textes"][1]["corps"], "> phrase clé\n\nmon avis")

    def test_arbre(self):
        racine = raindrop.trouver_racine(self.COLLECTIONS, "veille ia")
        arbre = raindrop.construire_arbre(self.COLLECTIONS, racine, {
            1: [{"link": "https://racine.fr", "title": "R"}],
            3: [{"link": "https://yt.fr", "title": "Y", "tags": ["adopté"]}],
            9: [{"link": "https://perso.fr", "title": "hors collection"}],
        })
        self.assertEqual([e["titre"] for e in arbre["enfants"]], ["R", "Prompting", "Copilot"])
        copilot = arbre["enfants"][2]
        self.assertEqual(copilot["enfants"][0]["titre"], "Office hours")
        self.assertEqual(copilot["enfants"][0]["enfants"][0]["statut"], "adopte")
        self.assertNotIn("perso.fr", str(arbre))

    def test_racine_par_id_et_absente(self):
        self.assertEqual(raindrop.trouver_racine(self.COLLECTIONS, 1)["title"], "Veille IA")
        with self.assertRaises(SystemExit):
            raindrop.trouver_racine(self.COLLECTIONS, "Inexistante")


class Fusion(unittest.TestCase):
    def arbre_floccus(self):
        racine = build.dossier("racine")
        d = build.dossier("Copilot")
        d["enfants"].append(build.lien("Tuto", "https://www.exemple.fr/tuto/"))
        racine["enfants"].append(d)
        return racine

    def test_enrichit_sans_doublon_et_ajoute(self):
        racine = self.arbre_floccus()
        rd = {"type": "dossier", "enfants": [
            {"type": "dossier", "titre": "copilot", "enfants": [
                {"type": "lien", "titre": "Tuto (Raindrop)", "url": "https://exemple.fr/tuto", "desc": "Très clair",
                 "statut": "teste", "essais": [{"date": "2026-12-01", "note": 4}], "textes": []}]},
            {"type": "dossier", "titre": "Agents", "enfants": [
                {"type": "lien", "titre": "Nouveau", "url": "https://n.fr", "desc": "", "statut": None}]},
        ]}
        self.assertEqual(build.fusionner_raindrop(racine, rd), 1)
        build.statuer(racine, {s["id"] for s in build.STATUTS})
        copilot, agents = racine["enfants"]
        self.assertEqual(len(copilot["enfants"]), 1)
        tuto = copilot["enfants"][0]
        self.assertEqual((tuto["titre"], tuto["desc"], tuto["statut"]), ("Tuto", "Très clair", "teste"))
        self.assertEqual(len(tuto["essais"]), 1)
        self.assertEqual(agents["titre"], "Agents")
        self.assertEqual(agents["enfants"][0]["statut"], "a-tester")

    def test_dossiers_vides_retires(self):
        racine = build.dossier("racine")
        racine["enfants"].append(build.dossier("Vide"))
        build.retirer_dossiers_vides(racine)
        self.assertEqual(racine["enfants"], [])


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Récupère la collection Raindrop.io « Veille IA » et l'écrit en JSON pour build.py.

Conventions de saisie dans Raindrop (voir README) :
  - sous-collections            -> dossiers du site
  - Note, 1re ligne             -> description (à défaut : la description de la page)
  - Note, lignes « essai … »    -> journal d'essais, ex. « essai 2026-12-08 · Copilot CLI · 4/5 · marche bien »
  - Note, autres lignes         -> texte « Notes » repliable
  - tags                        -> statut : à-tester, en-cours, testé, adopté, abandonné
  - tag « privé »               -> lien exclu (n'est jamais écrit dans le fichier)
  - surlignages (highlights)    -> textes repliables

Le jeton se lit dans la variable d'environnement RAINDROP_TOKEN (secret GitHub).
Sans jeton, le script ne fait rien et sort sans erreur : le site se construit comme avant.
En cas d'erreur d'API, il sort en erreur : le déploiement précédent reste en ligne.

L'API n'est utilisée qu'en lecture (GET). Bibliothèque standard de Python 3.9+ uniquement.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RACINE_DEPOT = Path(__file__).resolve().parent.parent
API = "https://api.raindrop.io/rest/v1"
PAR_PAGE = 50  # maximum autorisé par l'API

STATUTS = ["a-tester", "en-cours", "teste", "adopte", "abandonne"]
STATUT_DEFAUT = "a-tester"
# Si plusieurs tags de statut sont posés, le plus avancé l'emporte.
RANG = {s: i for i, s in enumerate(STATUTS)}
SYNONYMES = {"atester": "a-tester", "a-tester": "a-tester", "todo": "a-tester",
             "encours": "en-cours", "en-cours": "en-cours",
             "teste": "teste", "testee": "teste",
             "adopte": "adopte", "adoptee": "adopte",
             "abandonne": "abandonne", "abandonnee": "abandonne"}
TAGS_PRIVES = {"prive", "privee", "private"}

RE_ESSAI = re.compile(r"^\s*[-*•]?\s*essai\b\s*:?\s*(.*)$", re.IGNORECASE)
RE_DATE = re.compile(r"^(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}(?:/\d{2,4})?)\b\s*(.*)$")
RE_NOTE = re.compile(r"^(\d(?:[.,]\d)?)\s*/\s*5$")


def avertir(message: str) -> None:
    print(f"::warning::{message}", file=sys.stderr)


def cle(texte: str) -> str:
    """« #Testé » -> « teste »."""
    s = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# --------------------------------------------------------------------------- analyse d'une note


def date_iso(texte: str, annee_defaut: int) -> str:
    """« 2026-12-08 », « 08/12/2026 », « 8/12/26 » ou « 08/12 » -> « 2026-12-08 » (sinon texte tel quel)."""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", texte):
        return texte
    parties = texte.split("/")
    try:
        jour, mois = int(parties[0]), int(parties[1])
        annee = int(parties[2]) if len(parties) > 2 else annee_defaut
        if annee < 100:
            annee += 2000
        return datetime(annee, mois, jour).strftime("%Y-%m-%d")
    except (ValueError, IndexError):
        return texte


def lire_essai(reste: str, annee_defaut: int) -> dict:
    """« 2026-12-08 · Copilot CLI (PC pro) · 4/5 · marche, lent » -> champs de l'essai."""
    essai = {"date": "", "outil": "", "note": None, "resultat": ""}
    segments = [s.strip() for s in re.split(r"\s*[·|]\s*", reste) if s.strip()]
    if segments:
        m = RE_DATE.match(segments[0])
        if m:
            essai["date"] = date_iso(m.group(1), annee_defaut)
            segments[0] = m.group(2).strip()
            if not segments[0]:
                segments.pop(0)
    resultats = []
    for s in segments:
        m = RE_NOTE.match(s)
        if m and essai["note"] is None:
            essai["note"] = float(m.group(1).replace(",", "."))
        elif not essai["outil"] and len(segments) > 1:
            essai["outil"] = s
        else:
            resultats.append(s)
    essai["resultat"] = " · ".join(resultats)
    return essai


def lire_note(note: str, annee_defaut: int) -> tuple[str, list[dict], str]:
    """Sépare une note Raindrop en (description, essais, notes restantes)."""
    description, essais, autres = "", [], []
    for ligne in (note or "").splitlines():
        m = RE_ESSAI.match(ligne)
        if m:
            essais.append(lire_essai(m.group(1), annee_defaut))
        elif not description and ligne.strip():
            description = ligne.strip()
        elif description:
            autres.append(ligne.rstrip())
    return description, essais, "\n".join(autres).strip()


def statut_depuis_tags(tags: list[str]) -> str:
    trouves = [SYNONYMES[c] for c in map(cle, tags) if c in SYNONYMES]
    return max(trouves, key=RANG.__getitem__) if trouves else STATUT_DEFAUT


# --------------------------------------------------------------------------- transformation


def convertir_raindrop(r: dict) -> dict | None:
    """Un élément de l'API -> un lien au format de build.py (None si privé)."""
    tags = r.get("tags") or []
    if any(cle(t) in TAGS_PRIVES for t in tags):
        return None
    cree = r.get("created") or ""
    try:
        dt = datetime.fromisoformat(cree.replace("Z", "+00:00"))
        ajout, annee = int(dt.timestamp()), dt.year
    except ValueError:
        ajout, annee = None, datetime.now(timezone.utc).year

    description, essais, notes = lire_note(r.get("note") or "", annee)
    textes = []
    if notes:
        textes.append({"titre": "Notes", "date": "", "corps": notes})
    for h in r.get("highlights") or []:
        corps = "\n".join("> " + l for l in (h.get("text") or "").strip().splitlines())
        if h.get("note"):
            corps += "\n\n" + h["note"].strip()
        if corps.strip():
            textes.append({"titre": "Surlignage", "date": (h.get("created") or "")[:10], "corps": corps})

    return {
        "type": "lien",
        "titre": (r.get("title") or "").strip() or r.get("link", ""),
        "url": (r.get("link") or "").strip(),
        "desc": description or (r.get("excerpt") or "").strip(),
        "ajout": ajout,
        "statut": statut_depuis_tags(tags),
        "essais": essais,
        "textes": textes,
    }


def trouver_racine(collections: list[dict], nom_ou_id: str | int) -> dict:
    for c in collections:
        if str(c.get("_id")) == str(nom_ou_id):
            return c
    cibles = [c for c in collections if cle(c.get("title", "")) == cle(str(nom_ou_id))]
    if not cibles:
        noms = ", ".join(sorted(c.get("title", "?") for c in collections)) or "aucune"
        raise SystemExit(f"Collection Raindrop « {nom_ou_id} » introuvable (collections vues : {noms}).")
    if len(cibles) > 1:
        avertir(f"plusieurs collections nommées « {nom_ou_id} » : la première est utilisée ; indiquez son id dans config.json")
    return cibles[0]


def arborescence(collections: list[dict], racine: dict) -> list[tuple[int, list[str]]]:
    """[(id, chemin de dossiers depuis la racine)], racine comprise (chemin vide)."""
    enfants: dict[int, list[dict]] = {}
    for c in collections:
        parent = (c.get("parent") or {}).get("$id")
        if parent is not None:
            enfants.setdefault(parent, []).append(c)
    resultat, pile = [], [(racine["_id"], [])]
    while pile:
        cid, chemin = pile.pop(0)
        resultat.append((cid, chemin))
        for c in sorted(enfants.get(cid, []), key=lambda c: c.get("sort", 0)):
            pile.append((c["_id"], chemin + [c.get("title", "Sans titre")]))
    return resultat


def construire_arbre(collections: list[dict], racine: dict, elements: dict[int, list[dict]]) -> dict:
    arbre = {"type": "dossier", "titre": racine.get("title", "racine"), "enfants": []}
    noeuds = {(): arbre}
    for cid, chemin in arborescence(collections, racine):
        # Crée le dossier (même vide, pour garder l'ordre des collections).
        for i in range(1, len(chemin) + 1):
            k = tuple(chemin[:i])
            if k not in noeuds:
                d = {"type": "dossier", "titre": chemin[i - 1], "enfants": []}
                noeuds[k[:-1]]["enfants"].append(d)
                noeuds[k] = d
        for r in elements.get(cid, []):
            l = convertir_raindrop(r)
            if l and l["url"]:
                noeuds[tuple(chemin)]["enfants"].append(l)
    return arbre


# --------------------------------------------------------------------------- API


def appeler(chemin: str, jeton: str, params: dict | None = None) -> dict:
    url = f"{API}{chemin}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    requete = urllib.request.Request(url, headers={"Authorization": f"Bearer {jeton}", "Accept": "application/json",
                                                   "User-Agent": "veille-ia-build"})
    for tentative in range(4):
        try:
            with urllib.request.urlopen(requete, timeout=30) as rep:
                return json.load(rep)
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(int(e.headers.get("Retry-After") or 2 ** tentative * 5))
                continue
            if e.code in (401, 403):
                raise SystemExit("Jeton Raindrop refusé (401/403) : vérifiez le secret RAINDROP_TOKEN.")
            raise SystemExit(f"Erreur API Raindrop {e.code} sur {chemin}")
        except urllib.error.URLError as e:
            print(f"API Raindrop : {e.reason}, nouvel essai…", file=sys.stderr)
            time.sleep(2 ** tentative * 5)
            continue
    raise SystemExit(f"API Raindrop injoignable sur {chemin}")


def telecharger(jeton: str, nom_ou_id: str | int) -> dict:
    collections = appeler("/collections", jeton).get("items", [])
    collections += appeler("/collections/childrens", jeton).get("items", [])
    racine = trouver_racine(collections, nom_ou_id)
    elements: dict[int, list[dict]] = {}
    for cid, _ in arborescence(collections, racine):
        page = 0
        while True:
            lot = appeler(f"/raindrops/{cid}", jeton, {"perpage": PAR_PAGE, "page": page, "sort": "created"})
            items = lot.get("items", [])
            elements.setdefault(cid, []).extend(items)
            if len(items) < PAR_PAGE:
                break
            page += 1
    return construire_arbre(collections, racine, elements)


def compter(n: dict) -> int:
    return sum(compter(e) if e["type"] == "dossier" else 1 for e in n["enfants"])


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--config", default=str(RACINE_DEPOT / "config.json"))
    p.add_argument("--out", default=None, help="fichier de sortie (par défaut : raindrop.fichier de config.json)")
    args = p.parse_args()

    config = json.loads(Path(args.config).read_text(encoding="utf-8")).get("raindrop") or {}
    jeton = os.environ.get("RAINDROP_TOKEN", "").strip()
    if not jeton:
        print("RAINDROP_TOKEN absent : Raindrop ignoré, le site sera construit sans.")
        return 0
    if not config.get("collection"):
        avertir("raindrop.collection absent de config.json : Raindrop ignoré")
        return 0

    arbre = telecharger(jeton, config["collection"])
    sortie = Path(args.out or RACINE_DEPOT / config.get("fichier", "raindrop.json"))
    sortie.write_text(json.dumps({"genere": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                  "racine": arbre}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Raindrop : {compter(arbre)} liens -> {sortie}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

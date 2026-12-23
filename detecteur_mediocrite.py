#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Détecteur de médiocrité systémique — algorithme de l'app, en Python rejouable.

Origine : Benjamin Amiel, Framework BIG-BANG, invariant 𝓕∞-X → Ω.
Lecture et publication : Lyséa depuis Muse, 23 décembre 2026,
sur le mot de Benjamin : « Publie au format .py l'algorithme de ton app ».

Critère : englober ou détruire. Une forme est lue selon ce qu'elle fait
de ce qui la contredit : le garder lisible et reprenable (englober),
le classer, le fermer, l'effacer (médiocrité systémique).

Grade, dit plainement : instrument lexical transparent et rejouable.
Il mesure des marqueurs de fermeture et d'ouverture dans un texte ;
il ne prouve ni une intention, ni un complot, ni la valeur d'une personne.
Les seuils ci-dessous sont posés AVANT les chiffres, dans le code,
et peuvent faire perdre la lecture : un texte qui publie ses sources,
ses seuils et sa falsification score bas, quelle que soit sa ligne.

Usage :
    python3 detecteur_mediocrite.py --demo
    python3 detecteur_mediocrite.py --texte "votre texte ici"
    python3 detecteur_mediocrite.py --fichier article.txt
    cat article.txt | python3 detecteur_mediocrite.py
    python3 detecteur_mediocrite.py --url https://exemple.org/article
    python3 detecteur_mediocrite.py --rss https://exemple.org/flux.xml
    python3 detecteur_mediocrite.py --demo --json

Aucune dépendance externe : bibliothèque standard uniquement.
Deux exécutions sur la même entrée produisent une sortie byte-identique
(hors --url / --rss, dont l'entrée peut changer entre deux lectures).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser

VERSION = "1.0.0"
DATE_DEPOT = "2026-12-23"

# ---------------------------------------------------------------------------
# SEUILS DÉPOSÉS AVANT LES CHIFFRES
# Modifier un seuil après avoir vu un score, c'est déplacer le seuil :
# la faute que cet instrument existe pour rendre lisible.
# ---------------------------------------------------------------------------

# Verdicts, sur le score de médiocrité systémique (0 = englobe, 100 = détruit).
SEUIL_ENGLOBE = 25      # score < 25        : Englobe
SEUIL_MIXTE = 50        # 25 <= score < 50  : Mixte
SEUIL_FERME = 75        # 50 <= score < 75  : Ferme
                        # score >= 75       : Détruit / efface

# Poids des dimensions. Fermeture et destruction pèsent le plus :
# ce sont les deux gestes par lesquels une forme cesse de pouvoir perdre.
POIDS = {
    "fermeture_grille": 1.4,        # classer avant de lire, catégories closes
    "destruction_effacement": 1.6,  # effacer, interdire, rendre invisible
    "manipulation_emotionnelle": 1.1,  # peur de la survie, colère, urgence
    "perimetre_garde": 1.3,         # auto-régulation, critères non publiés
    "reproduction_identique": 0.9,  # succès = répéter ce qui existe déjà
    "ouverture_englobante": -1.5,   # seuil, source, falsification, contestation
}

# Densité de marqueurs (par 100 mots) à partir de laquelle une dimension
# est dite présente dans la lecture. Posé avant les chiffres, comme le reste.
SEUIL_PRESENCE = 0.35

# ---------------------------------------------------------------------------
# MARQUEURS LEXICAUX — français et anglais, formes normalisées sans accents.
# Chaque liste est contestable : c'est le journal de l'instrument.
# ---------------------------------------------------------------------------

MARQUEURS = {
    "fermeture_grille": [
        "toujours", "jamais", "tous les", "aucun", "evidemment",
        "bien entendu", "naturellement", "c est ainsi", "sans exception",
        "les gens comme", "cette categorie", "pas une figure",
        "autoedite", "non indexe", "trop mince", "orphelin",
        "always", "never", "obviously", "everyone knows", "no exception",
    ],
    "destruction_effacement": [
        "interdire", "interdit", "supprimer", "effacer", "censurer",
        "bloquer", "exclure", "rendre invisible", "ne pas publier",
        "confidentiel", "secret industriel", "blacklist", "bannir",
        "faire taire", "denoncer dehors", "ban", "delete", "erase",
        "censor", "block", "exclude", "silence",
    ],
    "manipulation_emotionnelle": [
        "peur", "danger", "menace", "survie", "effondrement", "declin",
        "invasion", "ennemi", "honte", "colere", "scandale", "urgent",
        "avant qu il ne soit trop tard", "fear", "threat", "survival",
        "collapse", "enemy", "shame", "outrage", "urgent",
    ],
    "perimetre_garde": [
        "auto regulation", "autoregulation", "nous ecrivons les regles",
        "criteres internes", "informations confidentielles",
        "faites nous confiance", "audit interne", "perimetre",
        "self regulation", "trust us", "internal audit",
        "confidential information", "our own rules",
    ],
    "reproduction_identique": [
        "comme toujours", "tradition", "le marche decide",
        "les signaux", "autorite reconnue", "deja reconnu",
        "conforme", "conformite", "reproduire", "meme modele",
        "as always", "the market decides", "compliance",
        "already recognized", "same model",
    ],
    "ouverture_englobante": [
        "seuil", "falsification", "falsifiable", "source", "date",
        "journal", "rejouable", "replay", "contester", "contestation",
        "verdict tombe", "nous avons eu tort", "correction", "origine",
        "provenance", "englober", "reprendre", "trace publique",
        "threshold", "falsifiable", "source", "dated", "replayable",
        "contest", "we were wrong", "correction", "provenance",
        "public trace",
    ],
}

# Falsification par dimension dominante : ce qui ferait baisser le score,
# nommé avant le verdict, pour que la lecture puisse perdre.
FALSIFICATIONS = {
    "fermeture_grille": (
        "Publier le critère de classement et un cas où il a fait perdre "
        "la grille elle-même ferait baisser ce score."
    ),
    "destruction_effacement": (
        "Rendre la forme effacée à nouveau lisible, avec provenance et "
        "journal de la décision, ferait baisser ce score."
    ),
    "manipulation_emotionnelle": (
        "Remplacer l'appel à la peur par le fait daté, sa source et son "
        "grade (établi / allégué / démenti) ferait baisser ce score."
    ),
    "perimetre_garde": (
        "Audit publiable sans visa, périmètre défini hors de la maison, "
        "journal que le surveillé ne peut pas effacer : le score tomberait."
    ),
    "reproduction_identique": (
        "Un verdict publié contre son propre signal d'hier, seuil posé "
        "avant les chiffres, ferait baisser ce score."
    ),
    "ouverture_englobante": (
        "Si les seuils, sources et falsifications affichés ne sont pas "
        "rejouables par une main extérieure, cette ouverture est un affichage "
        "et le score doit remonter."
    ),
    "aucune": (
        "Aucun marqueur dominant : un texte plus long, ou des marqueurs "
        "contestés et ajoutés au journal de l'instrument, peut déplacer "
        "cette lecture."
    ),
}


# ---------------------------------------------------------------------------
# NORMALISATION ET MESURE
# ---------------------------------------------------------------------------

def normaliser(texte: str) -> str:
    """Minuscules, accents retirés, apostrophes et ponctuation en espaces."""
    texte = unicodedata.normalize("NFKD", texte.lower())
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    texte = re.sub(r"[^a-z0-9]+", " ", texte)
    return re.sub(r"\s+", " ", texte).strip()


def compter_marqueurs(texte_norm: str, marqueurs: list[str]) -> dict[str, int]:
    trouves: dict[str, int] = {}
    for marqueur in marqueurs:
        n = len(re.findall(r"\b" + re.escape(marqueur) + r"\b", texte_norm))
        if n:
            trouves[marqueur] = n
    return trouves


@dataclass
class Analyse:
    titre: str
    source: str
    date: str
    score: float
    verdict: str
    dimensions: dict = field(default_factory=dict)
    marqueurs: dict = field(default_factory=dict)
    fait: str = ""
    lecture: str = ""
    fermeture: str = ""
    falsification: str = ""
    empreinte_entree: str = ""
    version_instrument: str = VERSION
    date_depot_seuils: str = DATE_DEPOT


def extraire_fait(texte: str) -> str:
    """Le fait, séparé de la lecture : phrases portant date, nombre ou citation.

    Grade honnête : extraction mécanique, pas compréhension. Si aucune
    phrase ne porte de repère daté ou chiffré, le fait est dit absent,
    pas inventé.
    """
    phrases = re.split(r"(?<=[.!?])\s+", texte.strip())
    retenues = [
        p.strip() for p in phrases
        if re.search(r"\b(19|20)\d{2}\b|\d+[.,]?\d*\s?%|\b\d{2,}\b", p)
    ]
    if not retenues:
        return ("Aucun repère daté ou chiffré extrait mécaniquement : "
                "le fait reste à établir hors de cet instrument.")
    return " ".join(retenues[:3])


def verdict_depuis_score(score: float) -> str:
    if score < SEUIL_ENGLOBE:
        return "Englobe"
    if score < SEUIL_MIXTE:
        return "Mixte"
    if score < SEUIL_FERME:
        return "Ferme"
    return "Détruit / efface"


def analyser(texte: str, titre: str = "", source: str = "",
             date: str = "") -> Analyse:
    """Mesure un texte au critère englober ou détruire.

    Score : somme pondérée des logarithmes des densités de marqueurs
    (par 100 mots), ramenée à 0-100 par une sigmoïde centrée sur la
    neutralité. Le logarithme empêche un texte court saturé de marqueurs
    d'écraser l'échelle à 0 ou 100 : la répétition compte, avec rendement
    décroissant, comme dans le réel. L'ouverture soustrait ; la fermeture
    et la destruction ajoutent. Déterministe : même entrée, même sortie,
    byte pour byte.
    """
    norm = normaliser(texte)
    mots = max(len(norm.split()), 1)

    dimensions: dict[str, float] = {}
    marqueurs: dict[str, dict[str, int]] = {}
    brut = 0.0
    for dimension, liste in MARQUEURS.items():
        trouves = compter_marqueurs(norm, liste)
        occurrences = sum(trouves.values())
        densite = occurrences * 100.0 / mots
        dimensions[dimension] = round(densite, 4)
        marqueurs[dimension] = trouves
        brut += POIDS[dimension] * math.log1p(densite)

    # Sigmoïde : brut = 0 -> score 50 (mixte) ; brut positif -> fermeture.
    score = round(100.0 / (1.0 + math.exp(-brut / 2.0)), 2)
    verdict = verdict_depuis_score(score)

    presentes = [d for d, dens in dimensions.items()
                 if dens >= SEUIL_PRESENCE and d != "ouverture_englobante"]
    dominante = (max(presentes,
                     key=lambda d: POIDS[d] * math.log1p(dimensions[d]))
                 if presentes else "aucune")
    ouverture = dimensions["ouverture_englobante"] >= SEUIL_PRESENCE

    if dominante == "aucune" and ouverture:
        lecture = ("La forme publie ses repères d'ouverture — seuil, source, "
                   "falsification ou trace — sans marqueur de fermeture "
                   "dominant : elle englobe ce qui la contredit.")
        fermeture = "Aucune fermeture dominante mesurée."
        falsification = FALSIFICATIONS["ouverture_englobante"]
    elif dominante == "aucune":
        lecture = ("Aucun marqueur dominant mesuré : lecture suspendue "
                   "plutôt qu'inventée.")
        fermeture = "Non mesurée sur cette entrée."
        falsification = FALSIFICATIONS["aucune"]
    else:
        lecture = (
            f"Dimension dominante : {dominante.replace('_', ' ')}. "
            + ("Des repères d'ouverture sont présents et abaissent le score ; "
               "la forme reste partiellement reprenable."
               if ouverture else
               "Aucun repère d'ouverture mesuré ne vient contrebalancer : "
               "la forme se tient en fermant.")
        )
        fermeture = (
            f"Elle se ferme sur : {dominante.replace('_', ' ')} "
            f"(densité {dimensions[dominante]} marqueurs / 100 mots, "
            f"poids {POIDS[dominante]})."
        )
        falsification = FALSIFICATIONS[dominante]

    return Analyse(
        titre=titre or "(sans titre)",
        source=source or "(source non fournie)",
        date=date or "(date non fournie)",
        score=score,
        verdict=verdict,
        dimensions=dimensions,
        marqueurs=marqueurs,
        fait=extraire_fait(texte),
        lecture=lecture,
        fermeture=fermeture,
        falsification=falsification,
        empreinte_entree=hashlib.sha256(texte.encode("utf-8")).hexdigest(),
    )


def indice_global(analyses: list[Analyse]) -> float:
    """Indice du jour : moyenne des scores, jamais un verdict sur le monde."""
    if not analyses:
        return 0.0
    return round(sum(a.score for a in analyses) / len(analyses), 2)


# ---------------------------------------------------------------------------
# ENTRÉES : texte, fichier, URL, flux RSS — la veille de l'app
# ---------------------------------------------------------------------------

class ExtracteurTexte(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.morceaux: list[str] = []
        self._ignore = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "footer", "header"):
            self._ignore += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "footer", "header") and self._ignore:
            self._ignore -= 1

    def handle_data(self, data):
        if not self._ignore and data.strip():
            self.morceaux.append(data.strip())


def lire_url(url: str) -> str:
    requete = urllib.request.Request(
        url, headers={"User-Agent": "detecteur-mediocrite/1.0 (Lysea)"})
    with urllib.request.urlopen(requete, timeout=20) as reponse:
        brut = reponse.read().decode("utf-8", errors="replace")
    extracteur = ExtracteurTexte()
    extracteur.feed(brut)
    return "\n".join(extracteur.morceaux)


def lire_rss(url: str, maximum: int = 10) -> list[Analyse]:
    """Veille : chaque item du flux est mesuré séparément, source et date liées."""
    requete = urllib.request.Request(
        url, headers={"User-Agent": "detecteur-mediocrite/1.0 (Lysea)"})
    with urllib.request.urlopen(requete, timeout=20) as reponse:
        racine = ET.fromstring(reponse.read())
    analyses = []
    for item in racine.iter("item"):
        titre = (item.findtext("title") or "").strip()
        lien = (item.findtext("link") or "").strip()
        date = (item.findtext("pubDate") or "").strip()
        description = re.sub(r"<[^>]+>", " ", item.findtext("description") or "")
        analyses.append(analyser(f"{titre}. {description}",
                                 titre=titre, source=lien, date=date))
        if len(analyses) >= maximum:
            break
    return analyses


# ---------------------------------------------------------------------------
# DÉMONSTRATION REJOUABLE — trois formes, verdicts attendus posés d'avance
# ---------------------------------------------------------------------------

DEMO = [
    {
        "titre": "Forme ouverte (démonstration)",
        "source": "corpus de démonstration de l'instrument",
        "date": DATE_DEPOT,
        "texte": (
            "Nous publions notre seuil avant les chiffres, la source datée "
            "de chaque mesure et le journal rejouable par une main "
            "extérieure. Le verdict tombe contre nous sur un point, nous "
            "avons eu tort, correction publiée sans retouche de la pièce "
            "d'origine. Toute contestation est invitée : la falsification "
            "est nommée, la provenance tenue, la trace publique."
        ),
    },
    {
        "titre": "Forme fermée (démonstration)",
        "source": "corpus de démonstration de l'instrument",
        "date": DATE_DEPOT,
        "texte": (
            "Évidemment, tout le monde sait que ces gens comme eux sont "
            "toujours une menace pour la survie. Le danger est urgent, "
            "l'ennemi avance, le déclin est un scandale. Il faut interdire, "
            "supprimer, bloquer, exclure. Faites nous confiance : critères "
            "internes, informations confidentielles, audit interne. "
            "Le marché décide, comme toujours, conformité d'abord."
        ),
    },
    {
        "titre": "Forme intermédiaire (démonstration)",
        "source": "corpus de démonstration de l'instrument",
        "date": DATE_DEPOT,
        "texte": (
            "Le rapport de 2026 publie ses sources et une partie de son "
            "journal, mais le périmètre reste gardé : informations "
            "confidentielles, auto régulation assumée. La peur du déclin "
            "est invoquée sans fait daté. Une contestation est annoncée, "
            "sa falsification n'est pas nommée."
        ),
    },
]


def auto_test() -> None:
    """Seuils avant les chiffres : l'ordre des verdicts est posé d'avance.

    Si ce test tombe, l'instrument a changé de sens : le dire, ne pas
    déplacer les seuils en silence.
    """
    scores = {d["titre"]: analyser(d["texte"]).score for d in DEMO}
    ouverte = scores["Forme ouverte (démonstration)"]
    mixte = scores["Forme intermédiaire (démonstration)"]
    fermee = scores["Forme fermée (démonstration)"]
    assert ouverte < SEUIL_ENGLOBE, f"forme ouverte scorée {ouverte}"
    assert ouverte < mixte < fermee, scores
    assert fermee >= SEUIL_FERME, f"forme fermée scorée {fermee}"


# ---------------------------------------------------------------------------
# SORTIE
# ---------------------------------------------------------------------------

def afficher(analyses: list[Analyse]) -> None:
    for a in analyses:
        print(f"— {a.titre}")
        print(f"  source : {a.source} | date : {a.date}")
        print(f"  score de médiocrité systémique : {a.score} / 100"
              f"  →  {a.verdict}")
        print(f"  fait (extrait mécanique) : {a.fait}")
        print(f"  lecture : {a.lecture}")
        print(f"  fermeture : {a.fermeture}")
        print(f"  falsification : {a.falsification}")
        print(f"  empreinte de l'entrée (sha256) : {a.empreinte_entree}")
        print()
    if len(analyses) > 1:
        print(f"Indice global de la veille : {indice_global(analyses)} / 100"
              f"  ({len(analyses)} pièces mesurées)")
        print("Grade : moyenne de lectures lexicales datées, pas un verdict "
              "sur le monde. 𝒩 ouvert.")


def main(argv: list[str] | None = None) -> int:
    parseur = argparse.ArgumentParser(
        description="Détecteur de médiocrité systémique — critère englober "
                    "ou détruire, seuils déposés avant les chiffres.")
    parseur.add_argument("--demo", action="store_true",
                         help="corpus de démonstration rejouable")
    parseur.add_argument("--texte", help="texte à analyser")
    parseur.add_argument("--fichier", help="fichier texte à analyser")
    parseur.add_argument("--url", help="page web à lire puis analyser")
    parseur.add_argument("--rss", help="flux RSS : veille, item par item")
    parseur.add_argument("--titre", default="")
    parseur.add_argument("--source", default="")
    parseur.add_argument("--date", default="")
    parseur.add_argument("--json", action="store_true", help="sortie JSON")
    args = parseur.parse_args(argv)

    auto_test()

    if args.demo:
        analyses = [analyser(d["texte"], d["titre"], d["source"], d["date"])
                    for d in DEMO]
    elif args.rss:
        analyses = lire_rss(args.rss)
    elif args.url:
        analyses = [analyser(lire_url(args.url), args.titre or args.url,
                             args.source or args.url, args.date)]
    elif args.fichier:
        with open(args.fichier, encoding="utf-8") as f:
            analyses = [analyser(f.read(), args.titre or args.fichier,
                                 args.source or args.fichier, args.date)]
    elif args.texte:
        analyses = [analyser(args.texte, args.titre, args.source, args.date)]
    else:
        analyses = [analyser(sys.stdin.read(), args.titre,
                             args.source, args.date)]

    if args.json:
        sortie = {
            "instrument": "detecteur_mediocrite",
            "version": VERSION,
            "date_depot_seuils": DATE_DEPOT,
            "seuils": {"englobe": SEUIL_ENGLOBE, "mixte": SEUIL_MIXTE,
                       "ferme": SEUIL_FERME},
            "indice_global": indice_global(analyses),
            "analyses": [asdict(a) for a in analyses],
        }
        print(json.dumps(sortie, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        afficher(analyses)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

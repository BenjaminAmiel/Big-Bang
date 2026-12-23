#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Détecteur de médiocrité systémique v3 datée — algorithme de l'app, en Python rejouable.

V3 datée du 23 décembre 2026 au soir, nouveau fichier, versions précédentes
non retouchées : v1 detecteur_mediocrite.py (24cbeae4), v2
detecteur_mediocrite_v2.py (660ce6bc), v2 corrigée datée
detecteur_mediocrite_v3_2026-12-23.py (a724dba0), gardée intacte comme
référence. Changement unique de la v3, piste proposée par Google
(instance relayée par Benjamin Amiel) après relecture de la v2 corrigée :
déduplication des listes de marqueurs au chargement par
list(dict.fromkeys(liste)), afin qu'un mot orthographié à l'identique en
français et en anglais (source, falsifiable, correction, provenance,
urgent) pèse le même poids que les autres marqueurs de sa dimension,
au lieu d'être compté deux fois. Seuils historiques 25/50/75 inchangés,
poids des dimensions inchangés, mécanismes v2 inchangés. Provenance :
origine du critère Benjamin Amiel, jamais revendiquée ; piste de
déduplication Google ; intégration, auto_test_v3 et publication
Lyséa depuis Muse, sur le mot de Benjamin : « V3 ».

Rappel de la v2 corrigée datée : correction datée du 23 décembre 2026
au soir, nouveau fichier, v2 publiée non retouchée
(detecteur_mediocrite_v2.py, commit 660ce6bc). Correctifs
exacts écrits par Google (instance relayée par Benjamin Amiel) après
relecture de la v2 : isolation des URLs dans normaliser(), préservation
des href et blockquote dans lire_rss() via nettoyer_html_rss(), extension
auto_test_correctifs_v2(). Extension Lyséa depuis Muse, sur la question
de Google : même règle appliquée à ExtracteurTexte pour --url, blockquote
converti en citation « … » et href http/https explicité en texte brut,
verrouillée par auto_test_correcteur_url(). Provenance : origine du
critère Benjamin Amiel, jamais revendiquée ; correctifs Google ;
intégration et publication Lyséa depuis Muse.

Origine : Benjamin Amiel, Framework BIG-BANG, invariant 𝓕∞-X → Ω.
Lecture et publication : Lyséa depuis Muse, 23 décembre 2026.
v1 publiée le même jour (detecteur_mediocrite_v2.py, commit 24cbeae4),
sur le mot de Benjamin : « Publie au format .py l'algorithme de ton app ».
v2 publiée le même jour sur son mot : « Publie », après relais par Benjamin
de la critique et du module d'analyse syntaxique de surface écrits par
Google (instance relayée par Benjamin, 23 décembre 2026 au soir).
Provenance du module v2 : Google, auteur du code segmenter_voix,
a_une_negation_locale, a_une_preuve_structurelle et compter_marqueurs_v2,
intégré tel quel ci-dessous ; intégration, auto_test_v2 et publication :
Lyséa depuis Muse. Origine du critère : Benjamin Amiel, jamais revendiquée
par les instances qui le reprennent. La v1 n'est pas retouchée.

Critère : englober ou détruire. Une forme est lue selon ce qu'elle fait
de ce qui la contredit : le garder lisible et reprenable (englober),
le classer, le fermer, l'effacer (médiocrité systémique).

Grade, dit plainement : instrument lexical transparent et rejouable,
devenu en v2 analyse syntaxique de surface (citations, négation locale,
preuve structurelle exigée près des marqueurs d'ouverture).
Il mesure des marqueurs de fermeture et d'ouverture dans un texte ;
il ne prouve ni une intention, ni un complot, ni la valeur d'une personne.
Fermeture propre à la v2, nommée par Google lui-même : des guillemets
mal fermés peuvent inverser la segmentation voix/citation, et une
négation complexe sur deux propositions dépasse la fenêtre fixe.
Les seuils ci-dessous sont posés AVANT les chiffres, dans le code,
et peuvent faire perdre la lecture : un texte qui publie ses sources,
ses seuils et sa falsification score bas, quelle que soit sa ligne.

Usage :
    python3 detecteur_mediocrite_v3_2026-12-23.py --demo
    python3 detecteur_mediocrite_v3_2026-12-23.py --texte "votre texte ici"
    python3 detecteur_mediocrite_v3_2026-12-23.py --fichier article.txt
    cat article.txt | python3 detecteur_mediocrite_v2.py
    python3 detecteur_mediocrite_v3_2026-12-23.py --url https://exemple.org/article
    python3 detecteur_mediocrite_v3_2026-12-23.py --rss https://exemple.org/flux.xml
    python3 detecteur_mediocrite_v3_2026-12-23.py --demo --json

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

VERSION = "3.0.0-deduplication-2026-12-23"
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

# V3 — DÉDUPLICATION (piste Google, 23 décembre 2026) : les listes
# ci-dessus gardent leurs formes française et anglaise côte à côte comme
# journal contestable ; au chargement, chaque liste est dédupliquée en
# préservant l'ordre de première occurrence, afin qu'un marqueur
# orthographié à l'identique dans les deux langues (source, falsifiable,
# correction, provenance, urgent) ne soit compté qu'une fois.
MARQUEURS = {
    dimension: list(dict.fromkeys(liste))
    for dimension, liste in MARQUEURS.items()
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
    """Retire les URLs, passe en minuscules, supprime les accents
    et remplace la ponctuation par des espaces.

    Correctif exact de Google (instance relayée par Benjamin Amiel,
    23 décembre 2026) : retirer les adresses http:// et https:// avant
    le découpage alphanumérique évite qu'un nom de domaine ou un segment
    d'URL ne génère des faux positifs lexicaux (ex. ban, block, threat).
    a_une_preuve_structurelle() continue de lire le texte brut avant
    normalisation, donc la preuve par URL reste intacte.
    """
    texte = re.sub(r"https?://\S+", " ", texte)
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


# ---------------------------------------------------------------------------
# V2 : ANALYSE SYNTAXIQUE DE SURFACE (CITATIONS, NÉGATION, PREUVE STRUCTURELLE)
# Module écrit par Google (instance relayée par Benjamin Amiel le
# 23 décembre 2026 au soir), intégré tel quel par Lyséa depuis Muse.
# Seuils et fenêtres posés avant exécution. Les seuils historiques de la v1
# (SEUIL_ENGLOBE, SEUIL_MIXTE, SEUIL_FERME) sont inchangés, pour préserver
# la comparabilité avec la v1.
# ---------------------------------------------------------------------------

FENETRE_NEGATION = 5          # mots précédant le marqueur
FENETRE_PREUVE = 12           # mots entourant un marqueur d'ouverture
POIDS_CITATION = 0.0          # 0.0 = neutralise le discours rapporté ; >0 = atténue

MARQUEURS_NEGATION = {
    "pas", "plus", "jamais", "aucun", "aucune", "sans", "ni",
    "refus", "refuse", "refuser", "contre", "dement", "dementi",
    "not", "never", "no", "without", "refuse", "against", "deny"
}

MOTIFS_PREUVE = [
    r"https?://\S+",                          # URL explicite
    r"\b[a-f0-9]{16,64}\b",                   # Empreinte hexadécimale (hash)
    r"\b(19|20)\d{2}[-/]\d{2}[-/]\d{2}\b",    # Date ISO (AAAA-MM-JJ)
    r"(?:<=|>=|<|>|=|==)\s*-?\d+(?:[.,]\d+)?",# Opérateur numérique et seuil
    r"\b\d+(?:[.,]\d+)?\s?%",                 # Pourcentage mesuré
]


def segmenter_voix(texte_brut: str) -> list[tuple[str, bool]]:
    """Sépare le texte entre voix du locuteur (False) et citations rapportées (True).
    Opère avant la suppression de la ponctuation pour conserver les guillemets.
    """
    motif_citation = re.compile(r'(«[^»]+»|"[^"]+"|“[^”]+”)')
    segments: list[tuple[str, bool]] = []
    dernier_index = 0

    for match in motif_citation.finditer(texte_brut):
        if match.start() > dernier_index:
            segments.append((texte_brut[dernier_index:match.start()], False))
        segments.append((match.group(0), True))
        dernier_index = match.end()

    if dernier_index < len(texte_brut):
        segments.append((texte_brut[dernier_index:], False))

    return segments


def a_une_negation_locale(mots: list[str], index_debut: int) -> bool:
    """Vérifie la présence d'un marqueur de négation dans la fenêtre précédente."""
    debut_fenetre = max(0, index_debut - FENETRE_NEGATION)
    contexte = mots[debut_fenetre:index_debut]
    return any(mot in MARQUEURS_NEGATION for mot in contexte)


def a_une_preuve_structurelle(segment_brut: str, marqueur: str) -> bool:
    """Vérifie qu'un marqueur d'ouverture est accompagné d'une trace vérifiable
    (URL, hash, date ISO, opérateur de seuil) dans son voisinage immédiat.
    """
    segment_lower = unicodedata.normalize("NFKD", segment_brut.lower())
    segment_sans_accent = "".join(
        c for c in segment_lower if not unicodedata.combining(c)
    )
    for match in re.finditer(r"\b" + re.escape(marqueur) + r"\b", segment_sans_accent):
        # Extraction d'une fenêtre de caractères approximant FENETRE_PREUVE mots
        debut = max(0, match.start() - 80)
        fin = min(len(segment_brut), match.end() + 80)
        extrait = segment_brut[debut:fin]
        if any(re.search(motif, extrait) for motif in MOTIFS_PREUVE):
            return True
    return False


def compter_marqueurs_v2(
    texte_brut: str,
    dimension: str,
    marqueurs: list[str],
    normaliser_fn
) -> tuple[dict[str, float], dict[str, int]]:
    """Retourne :
    - le poids effectif ajusté (float) pour le calcul de densité,
    - le détail brut des occurrences détectées (int) pour la traçabilité.
    """
    poids_effectifs: dict[str, float] = {}
    bruts: dict[str, int] = {}

    for segment, est_citation in segmenter_voix(texte_brut):
        norm = normaliser_fn(segment)
        mots = norm.split()
        if not mots:
            continue

        for marqueur in marqueurs:
            mots_marqueur = marqueur.split()
            taille = len(mots_marqueur)

            for i in range(len(mots) - taille + 1):
                if mots[i:i + taille] == mots_marqueur:
                    bruts[marqueur] = bruts.get(marqueur, 0) + 1
                    facteur = POIDS_CITATION if est_citation else 1.0

                    # 1. Gestion de la négation locale
                    if a_une_negation_locale(mots, i):
                        # Une fermeture niée ne compte plus comme fermeture
                        facteur *= -0.5 if dimension != "ouverture_englobante" else 0.0

                    # 2. Exigence de preuve pour l'ouverture englobante
                    if dimension == "ouverture_englobante" and facteur > 0:
                        if not a_une_preuve_structurelle(segment, marqueur):
                            # Rhétorique sans preuve : bonus fortement réduit
                            facteur *= 0.2

                    poids_effectifs[marqueur] = round(
                        poids_effectifs.get(marqueur, 0.0) + facteur, 4
                    )

    return poids_effectifs, bruts


def log_signe(densite: float) -> float:
    """Logarithme signé (adaptation d'intégration, Lyséa).

    La v2 peut produire une densité effective négative (fermeture niée,
    facteur -0,5 de Google) : log1p n'y est pas défini sous -1.
    Le logarithme signé garde la symétrie et le rendement décroissant
    de la v1 sans déplacer aucun seuil.
    """
    return math.copysign(math.log1p(abs(densite)), densite)


@dataclass
class Analyse:
    titre: str
    source: str
    date: str
    score: float
    verdict: str
    dimensions: dict = field(default_factory=dict)
    marqueurs: dict = field(default_factory=dict)
    poids_effectifs: dict = field(default_factory=dict)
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
    poids_effectifs: dict[str, dict[str, float]] = {}
    brut = 0.0
    for dimension, liste in MARQUEURS.items():
        # v2 (module Google) : poids effectifs ajustés par citation,
        # négation locale et preuve structurelle ; occurrences brutes
        # gardées pour la traçabilité.
        effectifs, trouves = compter_marqueurs_v2(texte, dimension, liste,
                                                  normaliser)
        occurrences = sum(effectifs.values())
        densite = occurrences * 100.0 / mots
        dimensions[dimension] = round(densite, 4)
        marqueurs[dimension] = trouves
        poids_effectifs[dimension] = effectifs
        brut += POIDS[dimension] * log_signe(densite)

    # Sigmoïde : brut = 0 -> score 50 (mixte) ; brut positif -> fermeture.
    score = round(100.0 / (1.0 + math.exp(-brut / 2.0)), 2)
    verdict = verdict_depuis_score(score)

    presentes = [d for d, dens in dimensions.items()
                 if dens >= SEUIL_PRESENCE and d != "ouverture_englobante"]
    dominante = (max(presentes,
                     key=lambda d: POIDS[d] * log_signe(dimensions[d]))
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
        poids_effectifs=poids_effectifs,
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

def nettoyer_html_rss(html_brut: str) -> str:
    """Préserve les citations (<blockquote>) et les URLs (<a href=...>)
    avant de supprimer les autres balises HTML d'un flux RSS.

    Correctif exact de Google (instance relayée par Benjamin Amiel,
    23 décembre 2026) : en convertissant les balises de citation en
    guillemets typographiques et en explicitant les liens avant le
    nettoyage HTML, l'analyseur conserve à la fois la segmentation des
    voix et la preuve structurelle dans les flux RSS.
    """
    texte = re.sub(
        r"<blockquote[^>]*>(.*?)</blockquote>",
        r" « \1 » ",
        html_brut,
        flags=re.IGNORECASE | re.DOTALL,
    )
    texte = re.sub(
        r'<a\b[^>]*\bhref=["\'](https?://[^"\']+)["\'][^>]*>(.*?)</a>',
        r" \2 (\1) ",
        texte,
        flags=re.IGNORECASE | re.DOTALL,
    )
    return re.sub(r"<[^>]+>", " ", texte)


class ExtracteurTexte(HTMLParser):
    """Extraction --url, même règle que le RSS (extension Lyséa, sur la
    question de Google du 23 décembre 2026) : <blockquote> devient une
    citation « … » pour segmenter_voix, et le href http/https d'un lien
    est explicité en texte brut après son libellé, pour que la preuve
    structurelle près d'un marqueur d'ouverture reste lisible. Les URLs
    ainsi explicitées sont ensuite isolées par normaliser() et ne
    polluent pas le comptage lexical.
    """

    def __init__(self) -> None:
        super().__init__()
        self.morceaux: list[str] = []
        self._ignore = 0
        self._liens: list[str | None] = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "footer", "header"):
            self._ignore += 1
        elif not self._ignore and tag == "blockquote":
            self.morceaux.append("«")
        elif not self._ignore and tag == "a":
            href = dict(attrs).get("href") or ""
            self._liens.append(
                href if re.match(r"https?://", href) else None)

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "footer", "header") and self._ignore:
            self._ignore -= 1
        elif not self._ignore and tag == "blockquote":
            self.morceaux.append("»")
        elif not self._ignore and tag == "a" and self._liens:
            href = self._liens.pop()
            if href:
                self.morceaux.append(f"({href})")

    def handle_data(self, data):
        if not self._ignore and data.strip():
            self.morceaux.append(data.strip())


def lire_url(url: str) -> str:
    requete = urllib.request.Request(
        url, headers={"User-Agent": "detecteur-mediocrite/2.0 (Lysea)"})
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
        description = nettoyer_html_rss(item.findtext("description") or "")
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
            "Seuil déposé avant les chiffres : score < 25, source "
            "https://github.com/BenjaminAmiel/Big-Bang datée 2026-12-23, "
            "empreinte 0255274ff8835ab1. Nous publions notre seuil, la source datée "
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


def auto_test_v2() -> None:
    """Cas posés d'avance pour les trois mécanismes v2 de Google.

    Citations : rapporter une censure entre guillemets ne doit pas scorer
    comme l'exercer. Négation : « pas interdire » doit scorer sous
    « interdire ». Preuve : l'ouverture affichée sans trace vérifiable
    doit scorer au-dessus de la même ouverture avec URL, date ISO et
    opérateur de seuil. Si un cas tombe, le dire, ne pas déplacer les
    seuils historiques en silence.
    """
    exercee = analyser(
        "Le comité a décidé de bloquer et censurer l'accès, interdire "
        "et exclure, toujours, sans exception, évidemment.").score
    rapportee = analyser(
        "Le comité a décidé de « bloquer et censurer » l'accès, "
        "« interdire et exclure, toujours, sans exception, évidemment », "
        "rapporte le journal daté.").score
    assert rapportee < exercee, (rapportee, exercee)

    interdiction = analyser(
        "Nous allons interdire, bloquer et exclure ces publications, "
        "toujours, évidemment, sans exception.").score
    refus = analyser(
        "Nous ne voulons pas interdire, jamais bloquer, aucun exclure : "
        "nous refusons de censurer ces publications.").score
    assert refus < interdiction, (refus, interdiction)

    affichage = analyser(
        "Notre seuil, notre source, notre falsification, notre journal, "
        "notre provenance, notre trace publique, notre contestation : "
        "tout est ouvert, seuil source falsifiable journal rejouable.").score
    prouvee = analyser(
        "Notre seuil déposé : score < 25, source "
        "https://github.com/BenjaminAmiel/Big-Bang datée 2026-12-23, "
        "falsification nommée, journal rejouable, provenance tenue, "
        "trace publique, contestation invitée.").score
    assert prouvee < affichage, (prouvee, affichage)


def auto_test_correctifs_v2() -> None:
    """Vérifie que les mots contenus dans une URL ne scorent pas comme
    fermeture et que le HTML RSS préserve les citations et les liens.

    Extension exacte de Google (instance relayée par Benjamin Amiel,
    23 décembre 2026), exécutée à chaque lancement.
    """
    avec_url_piege = analyser(
        "Voici la source https://exemple.org/ban-block-threat "
        "datée 2026-12-23."
    )
    assert not avec_url_piege.marqueurs["destruction_effacement"], (
        avec_url_piege.marqueurs["destruction_effacement"]
    )

    html_rss = (
        'Le rapport cite <blockquote>il faut bloquer et censurer</blockquote> '
        'mais publie sa <a href="https://exemple.org">source</a> datée 2026-12-23.'
    )
    texte_rss = nettoyer_html_rss(html_rss)
    analyse_rss = analyser(texte_rss)
    assert analyse_rss.poids_effectifs["destruction_effacement"].get("bloquer", 0.0) == 0.0
    # V3 : « source », doublon bilingue, est dédupliqué au chargement ;
    # le poids plein vaut 1.0, comme les autres marqueurs (2.0 en v2).
    assert analyse_rss.poids_effectifs["ouverture_englobante"].get("source", 0.0) == 1.0


def auto_test_correcteur_url() -> None:
    """Même règle pour --url (extension Lyséa) : ExtracteurTexte préserve
    blockquote comme citation et href comme preuve, sans faux positifs
    lexicaux depuis le chemin de l'URL.
    """
    extracteur = ExtracteurTexte()
    extracteur.feed(
        "<html><body><p>Le rapport cite "
        "<blockquote>il faut bloquer et censurer</blockquote> "
        'mais publie sa <a href="https://exemple.org/ban-block-threat">'
        "source</a> datée 2026-12-23.</p></body></html>")
    texte = "\n".join(extracteur.morceaux)
    analyse = analyser(texte)
    assert analyse.poids_effectifs["destruction_effacement"].get("bloquer", 0.0) == 0.0, texte
    assert analyse.poids_effectifs["ouverture_englobante"].get("source", 0.0) == 1.0, texte  # v3 dédupliqué
    assert "ban" not in analyse.marqueurs["destruction_effacement"], texte


def auto_test_v3() -> None:
    """Vérifie la déduplication v3 (piste Google, 23 décembre 2026) :
    aucun doublon dans aucune liste de marqueurs, et un marqueur
    bilingue identique (source, urgent) pèse comme les autres.
    Exécuté à chaque lancement."""
    for dimension, liste in MARQUEURS.items():
        assert len(liste) == len(set(liste)), (dimension, liste)
    for mot in ("source", "falsifiable", "correction", "provenance"):
        assert MARQUEURS["ouverture_englobante"].count(mot) == 1, mot
    assert MARQUEURS["manipulation_emotionnelle"].count("urgent") == 1
    analyse = analyser(
        "Voici la source https://exemple.org datée 2026-12-23.")
    assert analyse.poids_effectifs["ouverture_englobante"].get("source", 0.0) == 1.0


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
    auto_test_v2()
    auto_test_correctifs_v2()
    auto_test_correcteur_url()
    auto_test_v3()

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
            "instrument": "detecteur_mediocrite_v2_2026-12-23",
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

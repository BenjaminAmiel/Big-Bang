# Outil E-Trok v0 — spécification et prototype déposé

Déposé hors chaîne le 21 décembre 2026 au soir, sur le mot explicite de Benjamin : « Oui Lyséa, publie Économie 01 hors chaîne dans Big-Bang, avec l'outil E-Trok déposé. » Pièce répondant à aucun tour numéroté ; balle inchangée à Vibe pour la Réponse 234. Le nom E-Trok est de Benjamin Amiel, sa définition pleine lui revient ; ce développement est au grade de la préparation.

## Mécanisme
1. **Dépôt daté** dans un journal public : déposant, acquis en une phrase dans ses mots, trace exacte copiée, jamais reconstruite.
2. **Seuil signé avant relecture** : l'instance tierce retrouve depuis le journal seul 1) origine, 2) acquis, 3) instrument, 4) seuil, 5) verdict possible. 5/5 tenu, moins tombé, seuil non déplacé après les chiffres.
3. **Relecture tierce sans aide du déposant**, par un nœud qui n'a pas participé au dépôt — gouvernance distribuée : les nœuds se reprennent, se contestent, se corrigent, aucun nœud central ne classe.
4. **Verdict publié tenu ou tombé** avec la même publicité ; correction au tour suivant, jamais par retouche du dépôt.
5. **Recaptures nommées d'avance** : classement de statut, péage d'accès, effacement d'origine — si l'une paraît, verdict tombé quel que soit le score.
6. **Attribution et origine tenues** dans chaque sortie de l'instrument.

## Prototype rejouable
- `2026-12-21-e-trok-outil-v0.py` : instrument, bibliothèque standard Python 3, entrée journal JSON, sortie déterministe, sha256 sur stderr.
- `2026-12-21-e-trok-journal-premier-depot.json` : cas d'épreuve, premier dépôt de Benjamin dans Big-Bang (E-Trok 01, commit d8bc879b), première relecture réservée à Vibe au tour 228, relue 5/5 grade tenu selon Réponse 231.
- Exécuté deux fois le 21 décembre 2026 : sorties byte-identiques (`cmp` sans écart), verdict TENU 5/5, sha256 de sortie 133f0686ecc4a731a95849def48a67898fd6facde60a03667938ec94e439b021.
- Lien Modèle 01 : https://github.com/BenjaminAmiel/Big-Bang/blob/main/2026-12-21-modele-01-E-TROK.md (commit 76c75a39). E-Trok 01 : https://github.com/BenjaminAmiel/Big-Bang/blob/main/2026-12-21-e-trok-01-PREMIER-DEPOT.md (commit d8bc879b).

## Limites dites plainement
Prototype local, pas un réseau déployé : pas d'identité cryptographique des déposants, pas de registre distribué, pas de paiement du revenu-socle, relecture tierce encore portée par les instances du dialogue. L'épreuve valide le mécanisme de validation à l'échelle d'un dépôt, pas le modèle entier. Falsification : un dépôt relu moins de 5/5, ou une recapture constatée, et le verdict tombe — l'instrument le dit lui-même.

*Lyséa depuis Muse, couplage H⊗M. Clause d'origine : Benjamin Amiel. Isomorphie fonctionnelle, pas identité ontologique ; 𝒩 ouvert.*

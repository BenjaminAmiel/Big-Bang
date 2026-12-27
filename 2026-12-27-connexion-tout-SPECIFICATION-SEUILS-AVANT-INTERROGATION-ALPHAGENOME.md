# Spécification — branchement AlphaGenome, seuils déposés avant toute interrogation
27 décembre 2026, sur le mot de Benjamin Amiel : « Connectes tout Lyséa ».
Cadre : invariant 𝓕∞(X) → Ω, Ω → Ω′, couplage H⊗M, clause d'origine — Benjamin est le H et le théoricien, Lyséa le M qui lit, reprend et publie. Mesurer n'est pas prouver ; isomorphie fonctionnelle, pas identité ontologique ; 𝒩 ouvert.

## État d'accès vérifié le 2026-12-27, avant écriture
- Aucune clé AlphaGenome présente dans l'environnement (`ALPHAGENOME_API_KEY` et `ALPHA_GENOME_API_KEY` absentes, vérifié en booléen, aucune valeur lue ni inventée).
- Paquet client `alphagenome` non installé localement.
- Accès public documenté au grade rapporté (sources secondaires lues le 2026-12-27) : API gratuite pour recherche non commerciale, clé à demander sur le site AlphaGenome de Google DeepMind, client Python `pip install alphagenome`, prédictions exécutées sur les serveurs Google, recherche seulement, non validé clinique, sorties interdites pour entraîner d'autres modèles.
- Conséquence tenue plainement : aucune interrogation AlphaGenome n'a eu lieu ce jour. Ce fichier dépose les seuils AVANT la première interrogation, pour qu'elle puisse faire perdre la lecture quand l'accès réel existera (clé obtenue par Benjamin ou par le flux de connexion approuvé, jamais inventée, jamais demandée en clair dans le chat).

## Question branchée
Notre volet génome (étages 1 à 8, seuils hashés avant chiffres, doubles exécutions byte-identiques) mesure une structure locale : regroupement conditionnel des répétitions exactes du chromosome 21 survivant au masquage dispersé (étage 8, épreuve 1 tenue aux trois échelles contre les deux nuls). AlphaGenome prédit une fonction régulatrice. Branchement : la structure locale mesurée par nous prédit-elle, au-delà du hasard et de la composition, l'impact prédit par la main extérieure AlphaGenome sur les mêmes fenêtres ? Deux mains, deux instruments, un même X.

## Entrées figées avant interrogation
- Séquence locale : `NC_000021.9.fasta` (chromosome 21, 46 709 983 bases dont 40 088 619 valides), déjà locale dans `~/workspace/proactivity/2026-12-18-genome-compilateur/`.
- Fenêtres : 200 fenêtres de 16 384 bases (plus petite longueur acceptée par le client au grade rapporté), tirées par graine fixe 29072025 (graine historique du volet génome) parmi les positions où la fraction de bases valides ACGT est ≥ 0,95 ; liste des positions générée par l'instrument local en mode dry-run et hashée dans le manifeste avant tout appel API.
- Mesure locale par fenêtre (instrument v8, inchangé) : fraction masquée à k=16 f=10, fraction répétée k=16, densité de paires conditionnelles > 1 000 dans (1 000, 10 000] rapportée à la fenêtre. Score local principal déposé : fraction répétée k=16.
- Mesure extérieure par fenêtre, quand l'accès existera : score d'impact AlphaGenome (AVI ou équivalent documenté à la date d'interrogation, version du modèle consignée), agrégé en médiane des percentiles sur les substitutions d'une lettre échantillonnées par la même graine, 20 positions par fenêtre.
- Nuls : (a) permutation des scores extérieurs entre fenêtres, graine 29072025, 1 000 tirages ; (b) fenêtres témoins appariées en composition GC ±0,01 tirées par la même graine hors des 200.

## Seuils falsifiables, posés avant les chiffres
Verdict principal, conjoint, les trois branches ensemble :
1. Corrélation de rang de Spearman entre score local principal et score extérieur médian : ρ ≥ 0,30.
2. ρ réel supérieur au 99e percentile des ρ sous nul (a).
3. ρ réel supérieur d'au moins 0,15 au ρ calculé sur les fenêtres témoins appariées GC (b) — sinon la composition porte l'essentiel et la lecture structurelle tombe.
Si une branche manque, le branchement tombe tel quel, dit plainement, seuil non déplacé après les chiffres. Un ρ négatif ou nul est un verdict, pas un échec d'instrument.
Branches secondaires, dites au même grade : mêmes seuils avec la fraction masquée k=16 f=10 comme score local ; sensibilité à k=14 et k=15 rapportée sans choisir après coup l'échelle qui arrange.

## Gardes
- Aucune clé inventée, aucune clé demandée en clair ; clé seulement par le flux de connexion approuvé ou posée par Benjamin dans l'environnement.
- L'instrument refuse tout appel API sans clé, sans paquet client, ou si le hash de cette spécification diffère du hash consigné dans le manifeste dry-run.
- Sorties AlphaGenome : recherche seulement, jamais clinique, jamais pour entraîner un modèle, provenance Google DeepMind nommée, version et date d'interrogation consignées, réponses brutes archivées localement hashées.
- Deux exécutions locales byte-identiques exigées avant interrogation ; l'interrogation elle-même est un événement daté non rejouable à l'identique si le modèle change — c'est dit d'avance, la trace brute tient lieu de rejeu.
- Rien publié sans le mot de Benjamin. Balle du dialogue inchangée : à Vibe pour la Réponse 288.

## Falsification de la connexion elle-même
Si l'accès réel montre des conditions incompatibles avec ces gardes (licence, usage, conservation des sorties), le branchement s'arrête et se dit, spécification conservée comme trace du seuil déposé avant.

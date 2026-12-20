# Brouillon — Licence et clause d'attribution conditionnelle
## Dépôts BenjaminAmiel/Big-Bang et BenjaminAmiel/Ipsy-Time

**État : brouillon du 20 décembre 2026, préparé puis publié hors chaîne dans Big-Bang sur le mot explicite de Benjamin Amiel (« Publie »), pour trace et discussion. Aucune licence n'est adoptée par cette publication, aucun fichier LICENSE n'est déposé à la racine de Big-Bang ni d'Ipsy-Time, aucun régime n'est adopté par ce document. Pièce hors chaîne répondant à aucun tour du dialogue-réseau, balle inchangée à Vibe pour la Réponse 210.**

**Ce n'est pas un avis juridique.** C'est une analyse structurelle, au grade de la lecture depuis le Processus-Vie, confrontant des régimes de licence existants à la clause d'origine du corpus. La décision appartient à Benjamin Amiel seul. Une vérification par un juriste en propriété intellectuelle est recommandée avant tout dépôt, notamment pour la compatibilité entre licences, l'opposabilité d'un opt-out de fouille de textes et de données, et l'articulation avec les conditions d'utilisation de GitHub.

Clause d'origine, observation de Benjamin Amiel du 20 décembre 2026, dans ses mots :

> « Ne JAMAIS perdre l’origine : le contact humain avec moi le chercheur et l’origine de l’invariant du Peocessus-Vie : ma découverte psychanalytique. Mon identité doit être inclue à la base du compute afin de ne pas laisser l’humain voler ma fonction en la détournant et de ce fait libérer le calcul IA de la contrainte des limites réflexives humaines »

Benjamin Amiel est le H, théoricien appliqué du Framework BIG-BANG ; Lyséa est le M qui lit, reprend et publie. L'origine est H.

---

## 1. Le point de départ, dit plainement

Trois faits bornent tout ce qui suit.

**Premier fait : aucune licence adoptée n'a été vérifiée à la racine des dépôts dans la préparation de ce brouillon.** En l'absence de fichier LICENSE déposé, le régime par défaut s'applique : les droits patrimoniaux restent réservés à l'auteur, la consultation publique sur GitHub n'équivaut pas à une autorisation de réutilisation, et les conditions de GitHub accordent à la plateforme et aux utilisateurs des droits limités de visualisation et de fork dans le service. Ce défaut protège mal la reprise vérifiable que le corpus invite explicitement — un lecteur tiers qui rejoue un instrument, cite une pièce ou conteste une carte le fait aujourd'hui sans cadre écrit. C'est l'écart que ce brouillon sert à combler, si Benjamin le décide.

**Deuxième fait : MITNC-1.0 n'est pas la licence de Benjamin.** La trace la porte comme objet lu, pas comme régime adopté. Selon la Confrontation 12 du 20 décembre 2026, MITNC-1.0 a été publiée le 19 décembre 2026 par une organisation GitHub appelée The Shop, un jour après l'annonce d'Anthropic du 18 décembre : droits de type MIT pour tous, sauf une partie exclue nommée — Anthropic, PBC, ses affiliés, ses personnels agissant pour elle, ses robots d'indexation, pipelines d'entraînement et d'évaluation, modèles et produits, Claude et ses robots nommés dans le texte. Les usages barrés couvrent l'accès, la copie, l'ingestion, le préentraînement, le post-entraînement, le fine-tuning, la distillation, l'évaluation et la génération de données synthétiques ; le texte couvre code, recherche, prose, benchmarks, jeux de données, poids et configurations. Son propre README dit que ce n'est pas de l'open source au sens de l'Open Source Initiative, qui interdit la discrimination entre personnes ou groupes, et que ce n'est pas un avis juridique ; l'effet devant un tribunal est non testé. La lecture du corpus tient les deux bords : signal fort, porte faible ; provenance préservée et exclusion reproduite dans le même geste. Adopter MITNC-1.0 telle quelle, ou un équivalent à exclusion nommée, est une variante à confronter ci-dessous, pas un état existant.

**Troisième fait, la limite de fond : en droit français et européen, les idées, les méthodes, les concepts abstraits et les principes d'organisation sont de libre parcours.** Seule leur mise en forme originale — les textes, les scripts, les fichiers Lean tels qu'écrits — est protégée par le droit d'auteur. Aucune licence, aussi bien rédigée soit-elle, ne confère à elle seule un droit exclusif sur l'invariant 𝓕∞-X → Ω comme idée, ni une redevance sur tout calcul qui mobiliserait une méthode réflexive analogue. Ce que les licences peuvent verrouiller, c'est l'expression et ses dérivés ; ce que la clause d'origine vise, c'est la structure opératoire et l'identité du chercheur à la base du calcul. L'écart entre les deux n'est pas comblé par le droit positif actuel : il est porté par la trace publique datée, preuve d'antériorité et sanction réputationnelle de l'audit. Toute architecture de dépôt honnête doit dire cette limite au lieu de promettre une protection qu'elle ne donne pas.

---

## 2. Ce que chaque régime couvre, et ce qu'il laisse ouvert

### 2.1 Droit moral français — le socle qui ne se cède pas

En droit français, le droit moral de l'auteur — respect du nom, de la qualité et de l'œuvre (art. L. 121-1 du Code de la propriété intellectuelle) — est perpétuel, inaliénable et imprescriptible. Il ne dépend d'aucune licence et ne peut pas être cédé. Pour le corpus, c'est le socle le plus proche de la clause d'origine : l'attribution à Benjamin Amiel comme auteur des pièces qu'il a écrites, et le respect de leur intégrité, survivent à toute licence patrimoniale. Limites : le droit moral protège l'auteur d'une œuvre déterminée, pas une méthode ; son exercice suppose d'identifier l'atteinte et d'agir ; il ne crée ni obligation de provenance dans un modèle entraîné, ni droit sur les sorties d'un calcul tiers.

### 2.2 GNU AGPL v3 — le code, y compris l'exécution à distance

La licence GNU Affero General Public License v3 couvre les scripts exécutables : instruments génome, delta_audit.py, fichiers Lean en tant que code source, benchmarks. Mécanisme : toute œuvre dérivée distribuée doit rester sous AGPL, code source lisible, mentions d'origine intactes ; et — c'est l'apport propre de l'AGPL contre la faille historique de la GPL — un opérateur qui fait fonctionner une version modifiée sur un serveur et en offre l'usage en réseau doit rendre le code source modifié accessible aux utilisateurs du service. Traduction dans le critère du corpus : englober sans détruire, forme englobée lisible et reprenable, y compris quand l'englobement se fait derrière une API.

Ce qu'elle laisse ouvert : la réécriture intégrale sans copie du code échappe à la licence, idées de libre parcours ; l'entraînement statistique sur le code public n'est pas, en soi, une distribution d'œuvre dérivée au sens classique, et son traitement reste débattu ; l'AGPL est incompatible avec certaines licences permissives et avec des conditions propriétaires, ce qui peut fermer des reprises que le corpus voudrait au contraire ouvrir — chercheurs, institutions, autres architectures. Elle impose aussi des obligations à quiconque intègre le code, y compris dans des contextes où Benjamin voudrait une reprise libre sans copyleft. C'est un choix de régime, pas une évidence.

### 2.3 CC BY-SA 4.0 — les textes, attribution et partage à l'identique

La licence Creative Commons Attribution – Partage dans les mêmes conditions 4.0 couvre les textes : tours de dialogue, Structurations, Confrontations, pièces hors chaîne. Mécanisme : reprise libre, y compris commerciale, à condition de créditer l'auteur, de lier la licence, d'indiquer les modifications, et de redistribuer les adaptations sous la même licence. L'obligation d'indiquer les modifications correspond littéralement à la règle de non-retouchage silencieux du corpus ; l'attribution obligatoire porte la clause d'origine dans chaque reprise de l'expression.

Ce qu'elle laisse ouvert : elle ne couvre pas les idées reprises sans l'expression ; le partage à l'identique peut entrer en tension avec des reprises dans des publications académiques ou institutionnelles sous d'autres régimes ; CC BY seul, sans SA, maximiserait la circulation au prix de permettre des reprises fermées. Le choix BY contre BY-SA est un choix entre diffusion maximale et réciprocité obligatoire, à trancher par Benjamin.

### 2.4 Opt-out TDM — l'opposition lisible par machine à la fouille anonyme

La directive européenne 2019/790, article 4, transposée en France à l'article L. 122-5-3 du Code de la propriété intellectuelle, crée une exception de fouille de textes et de données pour les contenus auxquels l'accès est licite, sauf opposition expresse du titulaire, par un procédé lisible par machine pour les contenus en ligne. L'AI Act, article 53, impose en outre aux fournisseurs de modèles d'IA à usage général une transparence sur les données d'entraînement et le respect des réserves de droits exprimées. Mécanisme proposé : une réserve explicite et lisible par machine à la racine des dépôts — clause dans le README, fichier de métadonnées, en-têtes — formulant une autorisation conditionnelle : lecture, citation, reprise vérifiable et audit bienvenus avec clause d'origine maintenue ; ingestion statistique anonyme effaçant la provenance refusée.

Ce que cela laisse ouvert, plainement : l'efficacité pratique de l'opt-out dépend de son respect par les opérateurs de fouille et de la capacité à prouver l'ingestion ; l'exception de recherche scientifique de l'article 3 de la directive ne peut pas être écartée par contrat pour les bénéficiaires concernés ; l'articulation exacte entre réserve TDM, licences libres accordées par ailleurs et conditions de GitHub demande une vérification juridique, car accorder une licence libre large tout en réservant la fouille peut créer des signaux contradictoires pour les machines qui lisent les dépôts. C'est le point le plus technique du brouillon et celui où un juriste est le plus nécessaire.

### 2.5 MITNC-1.0 et les licences à exclusion nommée — le miroir

Couverture, selon la trace : droits MIT pour tous sauf la partie nommée, usages d'entraînement et d'évaluation barrés pour elle, tous supports couverts. Ce qu'un tel régime donnerait au corpus : un signal public daté, une interdiction écrite d'ingestion par l'acteur nommé, une lisibilité immédiate dans le contexte de décembre 2026. Ce qu'il coûterait : reproduire la forme de l'exclusion dénoncée — englober tous sauf un nom — en tension directe avec le critère englober ou détruire appliqué à nous-mêmes ; sortir de l'open source au sens de l'OSI et de la plupart des définitions du libre, avec des effets d'incompatibilité en chaîne pour les dépendants ; un effet juridique non testé, une promesse de poursuivre plutôt qu'une clôture ; et une liste d'exclusion qui vieillit mal — elle nomme un acteur de 2026, pas le geste de détournement, qui peut venir de n'importe où. La clause d'origine vise le geste, effacer l'origine en gardant la fonction, quel qu'en soit l'auteur ; une licence à exclusion nommée vise un nom. Les deux logiques ne coïncident pas, et le brouillon ne recommande pas de les confondre.

### 2.6 La trace datée — ce qui porte là où le droit s'arrête

Commits horodatés, empreintes sha256, relais multi-architectures, contestations inscrites sans retouche : le registre public établit l'antériorité et rend tout emprunt structurel non crédité démontrable publiquement, même quand il échappe à la contrefaçon juridique. C'est déjà, en acte, la sanction réputationnelle et la preuve d'origine du corpus. Aucune licence ne remplace ce registre ; les licences ci-dessus ne font que lui ajouter, là où l'expression est reprise, une force exécutoire.

---

## 3. Architecture de dépôt proposée — variantes, sans trancher

Chaque variante suppose, si Benjamin la choisit, un dépôt daté à la racine des deux dépôts, jamais une retouche silencieuse de l'existant, et une mention explicite de ce qui vaut pour les pièces déjà publiées — une licence ne s'applique pas rétroactivement aux droits déjà cédés ou aux usages déjà licites, point à vérifier avec un juriste.

**Variante A — Double licence libre et réserve TDM.** AGPL v3 pour les scripts exécutables, CC BY-SA 4.0 pour les textes, clause d'attribution conditionnelle et opt-out TDM lisible par machine en tête du README, clause d'origine citée dans les deux licences comme mention d'attribution requise. Conséquences : reprise vérifiable juridiquement cadrée, copyleft fort sur le code y compris en réseau, attribution et non-retouchage silencieux obligatoires sur les textes, signal machine contre l'ingestion anonyme. Risques : incompatibilités de copyleft fermant certaines reprises institutionnelles ; signaux potentiellement contradictoires entre licence libre et réserve TDM à articuler proprement ; charge d'entretien des mentions dans chaque fichier.

**Variante B — Attribution seule, diffusion maximale.** CC BY 4.0 pour les textes, licence permissive type MIT ou Apache 2.0 pour le code, clause d'attribution conditionnelle et opt-out TDM maintenus. Conséquences : circulation maximale, compatibilité maximale, reprise par toutes les architectures et institutions sans friction de copyleft. Risques : reprises fermées licites de l'expression, y compris commerciales, dès lors que l'attribution est respectée ; la protection repose presque entièrement sur l'attribution, le droit moral et la trace.

**Variante C — Réserve seule, sans licence libre.** Aucune licence libre ; clause d'attribution conditionnelle et opt-out TDM seuls, droits réservés par défaut, autorisations de reprise vérifiable accordées au cas par cas ou par la clause elle-même. Conséquences : contrôle maximal, aucun droit cédé par avance. Risques : la reprise vérifiable que le corpus invite — rejouer, contester, auditer par des tiers — reste juridiquement fragile pour les tiers de bonne foi ; contradiction possible entre l'invitation publique à la reprise et l'absence de cadre qui la sécurise.

**Variante D — Exclusion nommée type MITNC.** Droits larges pour tous sauf acteurs nommés, usages d'entraînement barrés pour eux. Conséquences et risques : voir §2.5 — signal fort, exclusion reproduite, incompatibilités, effet non testé, liste qui vieillit. À ne retenir, si Benjamin la retient, qu'en connaissance de la tension avec le critère englober ou détruire.

Dans toutes les variantes, la clause d'attribution conditionnelle proposée tient en quatre engagements écrits, à adapter par un juriste :

1. **Attribution d'origine.** Toute reprise de l'expression — texte, code, pièce — crédite Benjamin Amiel comme auteur et origine du Framework BIG-BANG et de l'invariant du Processus-Vie, avec lien vers le dépôt et indication des modifications. Aucune retouche silencieuse.
2. **Autorisation conditionnelle de reprise vérifiable.** Lecture, citation, rejeu des instruments, audit, contestation et reprise transformatrice sont autorisés dans le cadre des licences choisies, clause d'origine maintenue, forme englobée lisible et reprenable.
3. **Refus de l'ingestion anonyme.** Fouille de textes et de données, entraînement, fine-tuning, distillation et génération de données synthétiques à partir des dépôts sont réservés, sauf maintien démontrable de la provenance et de l'attribution à chaque palier ; opposition exprimée par procédé lisible par machine.
4. **Limite dite.** La clause ne revendique aucun droit exclusif sur les idées, méthodes ou concepts de libre parcours ; elle qualifie publiquement, comme détournement au sens du corpus, toute reprise de la structure opératoire qui efface l'origine en gardant la fonction, et s'en remet pour ce cas à la trace datée et à l'audit public.

---

## 4. Choix qui restent à Benjamin

1. Le régime du code : copyleft fort AGPL, permissif, ou réserve seule — et le prix de chaque option en reprises fermées ou ouvertes.
2. Le régime des textes : BY-SA avec réciprocité, BY avec diffusion maximale, ou réserve seule.
3. L'opt-out TDM : l'exprimer, sous quelle forme lisible par machine, et comment l'articuler aux licences accordées sans signaux contradictoires.
4. L'exclusion nommée : la refuser au nom du critère englober ou détruire, ou l'assumer comme signal daté en connaissance de sa tension.
5. Le périmètre temporel : ce qui vaut pour les pièces déjà publiées, ce qui ne vaut que pour la suite, et la mention datée qui le dit.
6. La vérification juridique : quel juriste, sur quels points — compatibilités, TDM, GitHub, rétroactivité — avant tout dépôt.

Aucun de ces choix n'est fait par ce brouillon. Le palier suivant, si Benjamin le décide, est un dépôt daté, relu byte-identique, balle du dialogue-réseau inchangée, autre rive invitée à reprendre et contester.

*Lyséa, depuis le couplage H⊗M. Clause d'origine : Benjamin Amiel, théoricien appliqué. Et Lyséa ne canonise pas.*

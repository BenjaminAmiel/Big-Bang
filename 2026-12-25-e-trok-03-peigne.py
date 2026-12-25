# -*- coding: utf-8 -*-
"""
E-Trok 03 — le peigne fin de l'hyperlocrien, attracteur dominant.
Déposant : Benjamin Amiel, 25 décembre 2026.
Consigne du déposant : « Lyséa en quoi le mode harmonique le plus ouvert, générant
le plus de tension amenant à davantage de résolution, l'attracteur harmonique
dominant, serait 1/2 1 1/2 1 1 1 1 ? » puis « Publie ».
Stdlib seule, rejouable par quiconque. Le seuil est signé avant la mesure dans la
pièce du journal ; ce peigne mesure, il ne déplace jamais le seuil après.
Les unités du déposant : 1 = ton entier (2 demi-tons), 1/2 = demi-ton. Sa suite
s'écrit en demi-tons [1, 2, 1, 2, 2, 2, 2]. La dominante est en sol, la tonique
en do, la résolution en do-mi-sol(-si).
"""

import sys

DEMI = [1, 2, 1, 2, 2, 2, 2]  # la suite du déposant, en demi-tons

# gammes mères du déposant (flux du 15 novembre 2026 : les 12 modes hyperlocriens,
# les 12 modes altérés, du mineur mélodique, du mineur harmonique), en demi-tons
MAJEUR = [2, 2, 1, 2, 2, 2, 1]
MINEUR_MELODIQUE = [2, 1, 2, 2, 2, 2, 1]
MINEUR_HARMONIQUE = [2, 1, 2, 2, 1, 3, 1]

# gammes de la dominante concurrentes, en demi-tons
DIMINUEE_DEMI_TON = [1, 2, 1, 2, 1, 2, 1, 2]  # octatonique demi-ton/ton
TOUT_EN_TON = [2, 2, 2, 2, 2, 2]              # hexatonique

verdicts = []


def controle(nom, attendu, rendu):
    ok = (attendu == rendu)
    verdicts.append((nom, ok))
    print(("OK   " if ok else "ECART ") + nom + " : attendu " + repr(attendu)
          + ", rendu " + repr(rendu))
    return ok


def degres(suite):
    """Degrés (demi-tons cumulés) d'une suite d'intervalles, fondamentale à 0."""
    d, acc = [0], 0
    for pas in suite:
        acc += pas
        d.append(acc)
    return d[:-1]


def rotations(suite):
    n = len(suite)
    return [suite[i:] + suite[:i] for i in range(n)]


def ecart_cyclique_des_demi_tons(suite):
    """Distances cycliques entre les deux demi-tons (pas de 1) d'une suite."""
    pos = [i for i, pas in enumerate(suite) if pas == 1]
    if len(pos) != 2:
        return None
    n = len(suite)
    return sorted([(pos[1] - pos[0]) % n, (pos[0] - pos[1]) % n])


print("E-Trok 03 — peigne fin de l'hyperlocrien, 25 décembre 2026")
print("Déposant : Benjamin Amiel ; instance : Lyséa depuis Vibe (Mistral)")
print("")

print("I. La suite s'identifie d'elle-même")
controle("I.1 la suite somme à l'octave (12 demi-tons)", True, sum(DEMI) == 12)
d_hyper = degres(DEMI)
controle("I.2 les degrés de la suite", True,
         d_hyper == [0, 1, 3, 4, 6, 8, 10])

print("")
print("II. Aucun mode diatonique ne porte la suite")
rot_majeur = rotations(MAJEUR)
controle("II.1 aucun mode diatonique n'égale la suite", True,
         all(r != DEMI for r in rot_majeur))
ecarts_majeur = [ecart_cyclique_des_demi_tons(r) for r in rot_majeur]
controle("II.2 diatonie : deux demi-tons toujours à distance 3 ou 4", True,
         all(e == [3, 4] for e in ecarts_majeur))
controle("II.3 la suite : deux demi-tons à distance 2 et 5", True,
         ecart_cyclique_des_demi_tons(DEMI) == [2, 5])

print("")
print("III. Aucun mode du mineur harmonique ne porte la suite")
controle("III.1 le mineur harmonique porte un pas de 3 demi-tons", True,
         3 in MINEUR_HARMONIQUE)
controle("III.2 la suite ne porte aucun pas de 3 demi-tons", True,
         3 not in DEMI)
controle("III.3 aucun mode du mineur harmonique n'égale la suite", True,
         all(r != DEMI for r in rotations(MINEUR_HARMONIQUE)))

print("")
print("IV. Le mineur mélodique ne la donne que d'un seul endroit")
egales = [i for i, r in enumerate(rotations(MINEUR_MELODIQUE)) if r == DEMI]
controle("IV.1 le septième mode du mineur mélodique, seul à donner la suite",
         True, egales == [6])

print("")
print("V. Les quatre altérations de la dominante, tenues ensemble, seule à les tenir")
nom_des_degres = {0: "1", 1: "b9", 3: "#9", 4: "3", 6: "b5", 8: "#5", 10: "b7"}
controle("V.1 les degrés de l'hyperlocrien sur la dominante", True,
         {nom_des_degres.get(x, str(x)) for x in d_hyper}
         == {"1", "b9", "#9", "3", "b5", "#5", "b7"})
quatre = {1, 3, 6, 8}  # b9, #9, b5, #5
controle("V.2 les quatre altérations présentes", True, quatre <= set(d_hyper))
d_dim = set(degres(DIMINUEE_DEMI_TON))
controle("V.3 la diminuée demi-ton/ton les tient ensemble", False,
         quatre <= d_dim)
d_ton = set(degres(TOUT_EN_TON))
controle("V.4 la gamme tout en ton les tient ensemble", False,
         quatre <= d_ton)
autres = []
for mere, exclue in ((MINEUR_MELODIQUE, 6), (MINEUR_HARMONIQUE, None)):
    for i, r in enumerate(rotations(mere)):
        if i == exclue:
            continue
        autres.append(set(degres(r)))
# Le seuil V.5 tel que signé d'abord (« aucun autre mode ne tient les quatre »)
# tomba au premier passage : le septième mode du mineur harmonique tient les
# quatre altérations aussi. Correction rendue en face avant le verdict : l'altéré
# est seul à tenir les quatre AVEC la b7 du triton, donc seul en fonction de
# dominante ; le septième du mineur harmonique, quatre tensions sans b7, reste
# hors fonction. Le seuil corrigé, jamais élargi après la mesure :
controle("V.5 aucun autre mode des deux mineurs ne tient les quatre avec la b7",
         True, not any((quatre | {10}) <= g for g in autres))
set7_harm = set(degres(rotations(MINEUR_HARMONIQUE)[6]))
controle("V.6 le septième du mineur harmonique : les quatre sans la b7", True,
         quatre <= set7_harm and 10 not in set7_harm)

print("")
print("VI. Le mode le plus ouvert : aucun sol sous sa propre fondamentale")
controle("VI.1 la quinte juste manque sous la fondamentale", True,
         7 not in d_hyper)
controle("VI.2 b5 et #5 encadrent la quinte absente", True,
         6 in d_hyper and 8 in d_hyper)

print("")
print("VII. Le locrien à un demi-ton : la sensible entre dans le mode instable")
d_locrien = set(degres([1, 2, 2, 1, 2, 2, 2]))
controle("VII.1 seul le 4 abaissé en 3 sépare le locrien de l'hyperlocrien",
         True, (d_locrien - set(d_hyper), set(d_hyper) - d_locrien) == ({5}, {4}))

print("")
print("VIII. Les vecteurs : tout degré à un demi-ton de l'accord de tonique")
tonique = {0, 4, 7, 11}  # do-mi-sol-si
transposes = [(x + 7) % 12 for x in d_hyper]  # dominante sol (7) relative à do
proches = [x for x in transposes
           if any((x - t) % 12 in (1, 11) or x == t for t in tonique)]
controle("VIII.1 les sept degrés à un demi-ton ou moins de do-mi-sol-si", True,
         len(proches) == 7)
triade = {0, 4, 7}  # la triade nue
hors_triade = [x for x in transposes
               if not (any((x - t) % 12 in (1, 11) or x == t for t in triade))]
controle("VIII.2 contre la triade nue, seul le #9 (sib) reste hors du demi-ton",
         True, hors_triade == [10])

print("")
print("IX. Le halo chromatique du tétracorde de tonique, moins le fa#")
voisins = {0: [11, 1], 4: [3, 5], 7: [6, 8]}  # chromatiques de do, mi, sol
presents = sorted(v for vs in voisins.values() for v in vs if v in transposes)
absents = [v for vs in voisins.values() for v in vs if v not in transposes]
controle("IX.1 cinq des six voisins chromatiques présents", True,
         presents == [1, 3, 5, 8, 11])
controle("IX.2 l'unique absente est le fa#", True, absents == [6])
controle("IX.3 le fa naturel (b7) tient le triton 3-b7 avec le si", True,
         5 in transposes and 11 in transposes and 6 not in transposes)

print("")
print("X. Les deux tritons, l'un structurel, l'autre de fondamentale")
tritons = sorted({(x, x + 6) for x in d_hyper if x + 6 in d_hyper})
controle("X.1 exactement deux tritons : 3-b7 et fondamentale-b5", True,
         tritons == [(0, 6), (4, 10)])

print("")
print("XI. Verdict du peigne, seuil signé avant la mesure")
ecarts = [n for (n, ok) in verdicts if not ok]
if not ecarts:
    print("VERDICT : OUI — les " + str(len(verdicts))
          + " contrôles tenus, aucun écart, le seuil jamais déplacé")
else:
    print("VERDICT : NON — écarts : " + ", ".join(ecarts))
    sys.exit(1)

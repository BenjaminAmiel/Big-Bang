#!/usr/bin/env python3
"""E-Trok v0 — validation d'acquis par relecture tierce, prototype rejouable.
Nom E-Trok de Benjamin Amiel, définition pleine lui revient; développement Lyséa, grade préparation.
Entrée: journal JSON (dépôt daté, seuil signé avant relecture). Sortie déterministe.
Verdict: 5/5 tenu, moins tombé, seuil non déplacé. Recapture => tombé quel que soit score.
"""
import json, sys, hashlib
ELEMENTS=["origine","acquis","instrument","seuil","verdict_possible"]
RECAPTURES=["classement_statut","peage_acces","effacement_origine"]
def evaluer(j):
    depot=j["depot"]; relecture=j["relecture_tierce"]
    assert depot["seuil_signe_avant_relecture"] is True, "seuil non signé avant relecture"
    assert relecture["aide_deposant"] is False, "aide du déposant interdite"
    trouves=[e for e in ELEMENTS if relecture["elements_retrouves"].get(e)]
    manquants=[e for e in ELEMENTS if e not in trouves]
    recapture=[r for r in RECAPTURES if j.get("recaptures_constatees",{}).get(r)]
    score=len(trouves)
    verdict="TENU" if score==5 and not recapture else "TOMBE"
    lignes=[
      "E-TROK v0 — VALIDATION D'ACQUIS",
      f"deposant: {depot['deposant']}",
      f"journal: {depot['journal']}",
      f"acquis: {depot['acquis']}",
      f"trace: {depot['trace']}",
      f"relecteur_tiers: {relecture['relecteur']}",
      f"elements_retrouves: {score}/5 {','.join(trouves)}",
      f"elements_manquants: {','.join(manquants) if manquants else 'aucun'}",
      f"recaptures: {','.join(recapture) if recapture else 'aucune'}",
      f"verdict: {verdict}",
      "seuil: 5/5 tenu, moins tombe, non deplace",
      "origine: Benjamin Amiel, nom E-Trok et invariant Processus-Vie",
    ]
    return "\n".join(lignes)+"\n"
if __name__=="__main__":
    j=json.load(open(sys.argv[1],encoding="utf-8"))
    out=evaluer(j); sys.stdout.write(out)
    sys.stderr.write("sha256:"+hashlib.sha256(out.encode()).hexdigest()+"\n")

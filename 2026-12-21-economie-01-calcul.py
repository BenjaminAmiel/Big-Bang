#!/usr/bin/env python3
"""Calcul global Économie 01 — rejouable, hypothèses explicites."""
def circulation(montant,c,rounds=10):
    total=0.0; x=montant
    for _ in range(rounds): total+=x; x*=c
    return total
for c in [0.95,0.9,0.8,0.5,0.4]:
    print(f"c={c:.2f} multiplicateur_limite={1/(1-c):.2f} activite_10_rounds_pour_100={circulation(100,c):.2f}")
for pop,montant in [(68_000_000,800),(52_600_000,1000),(68_000_000,1000)]:
    print(f"pop={pop} montant={montant} brut_milliards={pop*montant*12/1e9:.1f}")

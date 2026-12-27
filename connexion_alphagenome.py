#!/usr/bin/env python3
"""Instrument local de branchement AlphaGenome — dry-run seulement sans accès réel.

Gardes : aucune clé inventée ; refus d'appel API sans clé présente dans
l'environnement, sans paquet client installé, ou si le hash de la
spécification diffère du manifeste. Aucune valeur de clé n'est lue,
affichée ni journalisée : présence booléenne seulement.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import random
import sys
from collections import Counter
from pathlib import Path

SEED = 29072025
WINDOW = 16384
N_WINDOWS = 200
MIN_VALID_FRACTION = 0.95
K = 16
BASES = set("ACGT")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_access() -> dict:
    return {
        "cle_ALPHAGENOME_API_KEY_presente": bool(os.environ.get("ALPHAGENOME_API_KEY")),
        "cle_ALPHA_GENOME_API_KEY_presente": bool(os.environ.get("ALPHA_GENOME_API_KEY")),
        "paquet_alphagenome_installe": importlib.util.find_spec("alphagenome") is not None,
    }


def read_fasta(path: Path) -> str:
    seq_parts = []
    with path.open() as fh:
        for line in fh:
            if line.startswith(">"):
                continue
            seq_parts.append(line.strip().upper())
    return "".join(seq_parts)


def valid_fraction(window: str) -> float:
    if not window:
        return 0.0
    return sum(1 for b in window if b in BASES) / len(window)


def repeated_fraction(window: str, k: int = K) -> float:
    kmers = [window[i:i + k] for i in range(len(window) - k + 1)
             if set(window[i:i + k]) <= BASES]
    if not kmers:
        return 0.0
    counts = Counter(kmers)
    repeated = sum(c for c in counts.values() if c > 1)
    return repeated / len(kmers)


def gc_fraction(window: str) -> float:
    valid = [b for b in window if b in BASES]
    if not valid:
        return 0.0
    return sum(1 for b in valid if b in "GC") / len(valid)


def dry_run(fasta: Path, spec: Path) -> dict:
    seq = read_fasta(fasta)
    rng = random.Random(SEED)
    windows = []
    seen = set()
    attempts = 0
    while len(windows) < N_WINDOWS and attempts < 200000:
        attempts += 1
        start = rng.randrange(0, len(seq) - WINDOW)
        if start in seen:
            continue
        seen.add(start)
        window = seq[start:start + WINDOW]
        vf = valid_fraction(window)
        if vf < MIN_VALID_FRACTION:
            continue
        windows.append({
            "debut": start,
            "fin": start + WINDOW,
            "fraction_valide": round(vf, 6),
            "fraction_gc": round(gc_fraction(window), 6),
            "fraction_repetee_k16": round(repeated_fraction(window), 6),
        })
    windows.sort(key=lambda w: w["debut"])
    return {
        "instrument": "connexion_alphagenome.py dry-run",
        "date_specification": "2026-12-27",
        "graine": SEED,
        "fenetre_bases": WINDOW,
        "fenetres_demandees": N_WINDOWS,
        "fenetres_retenues": len(windows),
        "tentatives": attempts,
        "fasta": fasta.name,
        "fasta_sha256": sha256_bytes(fasta.read_bytes()),
        "specification_sha256": sha256_bytes(spec.read_bytes()),
        "acces": check_access(),
        "appel_api_effectue": False,
        "fenetres": windows,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-access", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--execute-api", action="store_true",
                        help="refusé sans clé, sans client, ou hash différent")
    parser.add_argument("--fasta", type=Path,
                        default=Path.home() / "workspace/proactivity/2026-12-18-genome-compilateur/NC_000021.9.fasta")
    parser.add_argument("--spec", type=Path,
                        default=Path(__file__).with_name("SPECIFICATION-SEUILS-AVANT-INTERROGATION.md"))
    args = parser.parse_args()

    if args.check_access:
        print(json.dumps(check_access(), ensure_ascii=False, sort_keys=True))
        return 0
    if args.execute_api:
        access = check_access()
        if not (access["cle_ALPHAGENOME_API_KEY_presente"]
                or access["cle_ALPHA_GENOME_API_KEY_presente"]):
            print("REFUS: aucune clé AlphaGenome dans l'environnement; "
                  "aucune clé inventée, aucun appel.", file=sys.stderr)
            return 2
        if not access["paquet_alphagenome_installe"]:
            print("REFUS: paquet client alphagenome non installé.", file=sys.stderr)
            return 2
        print("REFUS: interrogation non implémentée dans cette version; "
              "spécification et manifeste d'abord, mot de Benjamin ensuite.",
              file=sys.stderr)
        return 2
    if args.dry_run:
        manifest = dry_run(args.fasta, args.spec)
        print(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=1))
        return 0
    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Ricostruisce le finestre dei picchi per fascia prodotti da esplora."""

import re
import subprocess
import sys
from math import isqrt
from pathlib import Path


def traccia(n, k):
    r = isqrt(2 * n)
    a = max(0, k - 4 * r - 50)
    b = k + 4
    exe = Path(__file__).with_name("esplora").resolve()
    righe = subprocess.run(
        [exe, str(n + 4 * r + 16), str(a), str(b)],
        check=True, capture_output=True, timeout=30, text=True,
    ).stdout.splitlines()
    stati = [
        tuple(map(int, riga.split()[1:]))
        for riga in righe if riga.startswith("a ")
    ]
    assert stati[k - a][:2] == (k, n)
    prima, arrivo = stati[k - a - 1:k - a + 1]
    cambi = [
        (sx, dx) for sx, dx in zip(stati, stati[1:])
        if sx[1] < 0 < dx[1] and dx[0] <= k
    ]
    assert cambi, (n, k)
    sx, dx = cambi[-1]
    print(f"n={n} k={k} d={k - 2*n} r={r} 2n-r²={2*n-r*r}")
    print(f"  ultimo passaggio: {sx[0]}:{sx[1]} -> {dx[0]}:{dx[1]}"
          f" salto={dx[1]-sx[1]}={isqrt(dx[1]-sx[1])}²")
    print(f"  prima:   {prima}")
    print(f"  arrivo:  {arrivo}")
    if prima[4] > n:
        print(f"  positivo sotto il massimo già visitato"
              f" e suo minimo libero {prima[2]}")
    else:
        print(f"  nuovo massimo positivo")
    if arrivo[3] == arrivo[5] + 1:
        L = arrivo[5]
        # k-L positivi, inclusi n. In questi esempi, se prima[2] >= n
        # tutti i positivi sotto n sono già comparsi.
        differenza = k - L - n
        print(f"  negativi contigui: d = ({L}-n) + ({differenza})")
    print("  arrivi dopo il passaggio, k:a(k):", " ".join(
        f"{st[0]}:{st[1]}" for st in stati[dx[0]-a:min(dx[0]-a+9, len(stati))]
    ))


def main():
    if len(sys.argv) > 1:
        n, k = map(int, sys.argv[1:])
        traccia(n, k)
        return
    dati = Path(__file__).with_name("esplora-100m.txt").read_text()
    for riga in dati.split("limite 1000\n", 1)[1].splitlines():
        m = re.fullmatch(r"blocco d[<>]=?0 n=(\d+) k=(\d+) .*", riga)
        if m and int(m[1]) >= 1000:
            traccia(int(m[1]), int(m[2]))


if __name__ == "__main__":
    main()

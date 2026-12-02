#!/usr/bin/env python3
"""Confronta decisioni e frontiere della prova con il generatore completo."""

import subprocess
from pathlib import Path

from induzione import L, PERIODI, bordo, minimo_futuro, preferisce_opposto
from periodi import candidato, normalizza, passo


def stati_attesi(r0, r1):
    p, stato, q, E, segno = 500002, (-1, ()), 500001, (), -1

    def riga():
        a = (p, bordo(p, stato[1]))
        b = (q, bordo(q, E))
        pos, neg = (a, b) if segno > 0 else (b, a)
        return segno * (p + stato[0]), pos[0], neg[0], pos[1], neg[1]

    def attraversa(y):
        nonlocal p, stato, q, E, segno
        nuovo, delta = normalizza(y-q, {*E, y-q})
        p, stato, q, E = q+delta, nuovo, p, stato[1]
        segno = -segno

    def avanza():
        nonlocal p, stato
        (stato, delta), _ = passo(stato)
        p += delta

    yield riga()
    for r in range(r0, r1):
        H = r*r // 2
        assert stato in PERIODI and H <= p <= H+37
        assert H-2 <= q <= H+16
        assert p + minimo_futuro(stato) > r*r - q
        quadrato = (r+1)**2
        B = quadrato // 2
        while True:
            x = p+stato[0]
            y = quadrato-x
            z = p+candidato(stato)
            if preferisce_opposto(y, z, segno):
                assert y >= q and y-q not in E
                assert p >= B-9 and B-7 <= y <= B+2
                attraversa(y)
                yield riga()
                break
            avanza()
            yield riga()

        while p < B-L:
            avanza()
            yield riga()
        assert p <= B-L+4
        assert (stato[0], tuple(j for j in stato[1] if j != y-p)) in PERIODI

        while not (stato in PERIODI and p+minimo_futuro(stato) > quadrato-q):
            x = p+stato[0]
            t = quadrato-x
            z = p+candidato(stato)
            if t >= q and t-q not in E and preferisce_opposto(t, z, segno):
                attraversa(t)
            else:
                avanza()
            yield riga()


def main():
    r0, r1 = 1000, 1064
    inizio, fine = 1_000_001, r1*r1+128
    exe = Path(__file__).with_name("esplora").resolve()
    dati = subprocess.run(
        [exe, str(fine//2+1), str(inizio), str(fine)],
        check=True, capture_output=True, timeout=30, text=True,
    ).stdout
    reali = iter(riga for riga in dati.splitlines() if riga.startswith("a "))
    for k, stato in enumerate(stati_attesi(r0, r1), inizio):
        _, k_reale, *reale = next(reali).split()
        assert int(k_reale) == k and tuple(map(int, reale)) == stato, (k, stato, reale)
    print(f"Accordo su {r1-r0} fasce, indici {inizio}..{k} inclusi.")
    print("Confrontati termine, minimi liberi e massimi visitati di ciascun segno.")


if __name__ == "__main__":
    main()

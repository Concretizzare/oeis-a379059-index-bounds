#!/usr/bin/env python3
"""Ricostruisce il prefisso scorrendo i candidati in ordine di modulo."""

import subprocess
from itertools import count
from math import isqrt
from pathlib import Path


OEIS = (
    0, 1, 2, -2, -1, 3, 4, 5, -4, -3, 6, 7, 8, -8, -7, -6, -5,
    -9, -10, -11, -12, 13, 9, 10, 11, 12, -13, -14, -15, -16, -17,
    -18, 18, 14, 15, 16, 17, -19, -20, -21, -22, -23, -24, 25, 21,
    20, 19, 23, 22, 26, 27, 28, 24, -25, -26, -27, -28, -29, -30,
    -31, -32, 32,
)


def diretto():
    usati = {0}
    x, minimo = 0, 1
    quadrati = {1}
    radice = 1
    yield x
    while True:
        for modulo in count(minimo):
            trovato = False
            for y in (modulo, -modulo):
                if y in usati:
                    continue
                distanza = abs(x - y)
                while radice * radice < distanza:
                    radice += 1
                    quadrati.add(radice * radice)
                if distanza in quadrati:
                    trovato = True
                    break
            if trovato:
                break
        x = y
        usati.add(x)
        while minimo in usati and -minimo in usati:
            minimo += 1
        yield x


def main():
    ultimo_k = 250_000
    eseguibile = Path(__file__).with_name("esplora").resolve()
    dati = subprocess.run(
        [eseguibile, "125000", "0", str(ultimo_k)],
        check=True, capture_output=True, text=True, timeout=30,
    ).stdout
    attesi = diretto()
    conta = 0
    for riga in dati.splitlines():
        if not riga.startswith("a "):
            continue
        _, k, x, *_ = riga.split()
        k, x = int(k), int(x)
        assert k == conta, (k, conta)
        atteso = next(attesi)
        assert x == atteso, (k, x, atteso)
        if k < len(OEIS):
            assert x == OEIS[k], (k, x, OEIS[k])
        conta += 1
    assert conta == ultimo_k + 1, conta
    print(f"Accordo con la scansione diretta per tutti gli indici 0..{ultimo_k}.")
    print(f"Accordo con OEIS A377091 per tutti gli indici 0..{len(OEIS) - 1}.")


if __name__ == "__main__":
    main()

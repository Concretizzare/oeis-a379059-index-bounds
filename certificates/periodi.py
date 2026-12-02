#!/usr/bin/env python3
"""Stati traslati della regola su un lato, senza i cambi di segno."""

from itertools import count
from math import isqrt


def normalizza(x, usati):
    p = next(y for y in count() if y not in usati)
    return (x - p, tuple(sorted(y - p for y in usati if y > p))), p


def candidato(stato):
    x, altri = stato
    for y in count():
        if y not in altri and isqrt(abs(x - y)) ** 2 == abs(x - y):
            return y


def passo(stato):
    y = candidato(stato)
    return normalizza(y, {*stato[1], y}), y


def ciclo(stato, base=0):
    visti = {}
    percorso = []
    massimo = base + max(stato[1], default=-1)
    scarto = 0
    for _ in range(300):
        if stato in visti:
            i, vecchia_base = visti[stato]
            assert base > vecchia_base
            return frozenset(percorso[i:]), massimo, scarto
        visti[stato] = (len(percorso), base)
        percorso.append(stato)
        numero_extra = len(stato[1])
        (stato, delta), y = passo(stato)
        scarto = max(scarto, abs(numero_extra-y))
        massimo = max(massimo, base+y)
        base += delta
    raise AssertionError(percorso[:8])


def certifica(larghezza=5, T=64):
    periodici = set()
    sbalzo_basso = -1
    for maschera in range(1 << larghezza):
        B = {i for i in range(1, larghezza+1) if maschera & (1 << (i-1))}
        for z in range(T):
            if z in B:
                continue
            modo, massimo, _ = ciclo(*normalizza(z, B | {z}))
            periodici.update(modo)
            sbalzo_basso = max(sbalzo_basso, massimo - z)
    sbalzo_ostacolo = -1
    analizzati = set()
    while periodici - analizzati:
        stato = min(periodici - analizzati)
        x, altri = stato
        y = candidato(stato)
        modo, massimo, _ = ciclo(*normalizza(x, {*altri, y}))
        sbalzo_ostacolo = max(sbalzo_ostacolo, massimo - y)
        periodici.update(modo)
        analizzati.add(stato)
    return periodici, sbalzo_basso, sbalzo_ostacolo


def main():
    periodici, basso, ostacolo = certifica()
    print(f"Stati periodici={len(periodici)}, sbalzo basso={basso}, sbalzo ostacolo={ostacolo}")
    for s in sorted(periodici):
        print(s, "->", passo(s))


if __name__ == "__main__":
    main()

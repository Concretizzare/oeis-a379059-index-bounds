#!/usr/bin/env python3
"""Certificati finiti per la transizione fra due mezzi quadrati."""

from itertools import product
from math import isqrt

from periodi import candidato, ciclo, normalizza, passo


L = 64
T = 256
PERIODI = frozenset({
    (-5, (1, 2, 3, 4, 6)),
    (-3, ()), (-2, ()), (-1, ()), (1, (1,)), (1, (1, 2)), (2, (2,)),
    (7, (1, 2, 3, 4, 6, 7, 11)),
    (8, (1, 2, 3, 4, 6, 7, 8, 11)),
    (9, (1, 2, 3, 4, 6, 7, 8, 9, 11)),
    (11, (1, 2, 3, 4, 6, 11)),
})


def minimo_futuro(stato):
    partenza = stato
    c, m = 0, stato[0]
    while True:
        (stato, delta), _ = passo(stato)
        c += delta
        m = min(m, c+stato[0])
        if stato == partenza:
            assert c > 0
            return m


def preferisce_opposto(y, z, s):
    return y < z or (y == z and s == -1)


def prima_traversata(eps, s, inizi):
    casi = set()
    for p, stato in inizi:
        for _ in range(300):
            x = p + stato[0]
            y, z = eps-x, p+candidato(stato)
            if preferisce_opposto(y, z, s):
                casi.add((p, stato, y))
                break
            (stato, d), _ = passo(stato)
            p += d
        else:
            raise AssertionError((p, stato, eps, s))
    return casi


def bordo(p, altri):
    return p + max(altri, default=-1)


def regime_locale(eps, s, attivo, passivo, minimi):
    p, stato = attivo
    q, B = passivo
    minimo, massimo = min(p, q, p+stato[0]), max(bordo(p, stato[1]), bordo(q, B))
    for i in range(300):
        x = p+stato[0]
        if stato in minimi and p+minimi[stato] > eps-q:
            return s, p, stato, q, B, i, minimo, massimo
        y, z = eps-x, p+candidato(stato)
        if y >= q and y-q not in B and preferisce_opposto(y, z, s):
            nuovo, delta = normalizza(y-q, {*B, y-q})
            p, stato, q, B = q+delta, nuovo, p, stato[1]
            s = -s
            scelto = y
        else:
            (stato, delta), _ = passo(stato)
            p += delta
            scelto = z
        massimo = max(massimo, scelto)
    raise AssertionError((eps, s, attivo, passivo, p, stato, q, B))


def locale():
    minimi = {s: minimo_futuro(s) for s in PERIODI}
    salti = [passo(s)[0][1] for s in PERIODI]
    M = max(candidato(s) for s in PERIODI)
    assert all(passo(s)[0][0] in PERIODI for s in PERIODI)
    assert max(salti) == 5 and M == 11
    assert all(-5 <= s[0] <= 11 and len(s[1]) <= 11 for s in PERIODI)
    inizi = list(product(range(-L, -L+max(salti)), sorted(PERIODI)))
    partenze = []
    transizioni = []
    for eps, s in product(range(2), (-1, 1)):
        for p, stato, y in sorted(prima_traversata(eps, s, inizi)):
            partenze.append((eps, s, p, stato, y))
            for f, u in inizi:
                assert y-f not in u[1] and y >= f
                t = (u[0], tuple(sorted((*u[1], y-f))))
                transizioni.append(
                    regime_locale(eps, -s, (f, t), (p, stato[1]), minimi)
                )
    return M, partenze, transizioni


def main():
    M, partenze, transizioni = locale()
    print("Candidato massimo nei periodi:", M)
    dep_max = max(bordo(p,s[1]) for _,_,p,s,_ in partenze)
    assert dep_max <= 20
    assert all(p >= -9 and -7 <= y <= 2 for _,_,p,s,y in partenze)
    print("Partenze:", len(partenze),
          "xmin/xmax:", min(p+s[0] for _,_,p,s,_ in partenze),
          max(p+s[0] for _,_,p,s,_ in partenze),
          "arrivo min/max:", min(y for *_,y in partenze), max(y for *_,y in partenze),
          "minimo libero alla partenza:", min(p for _,_,p,_,_ in partenze),
          "massimo usato alla partenza:", dep_max)
    print("Transizioni locali:", len(transizioni),
          "massimo passi:", max(i for *_,i,a,b in transizioni),
          "finestra:", min(a for *_,a,b in transizioni), max(b for *_,b in transizioni))
    print("Minimo attivo alla fine:", min(p for _,p,*_ in transizioni),
          "massimo attivo alla fine:", max(bordo(p,s[1]) for _,p,s,*_ in transizioni))
    print("Minimo passivo alla fine:", min(q for _,_,_,q,*_ in transizioni),
          "massimo passivo alla fine:", max(bordo(q,B) for _,_,_,q,B,*_ in transizioni))
    B_casi = {B for _,_,_,_,B,*_ in transizioni}
    assert () in B_casi and all(all(1 <= j <= 12 for j in B) for B in B_casi)
    for _,p,s,q,B,_,a,b in transizioni:
        assert 0 <= p <= 37 and bordo(p,s[1]) <= 36
        assert -2 <= q <= 16 and bordo(q,B) <= 15
        assert a >= -69 and b <= 36
    print("Profili passivi:", sorted(B_casi))
    basso, alto = 0, 0
    scarto_basso, scarto_alto = 0, 0
    for B, z in product(sorted(B_casi), range(T)):
        if z in B:
            continue
        stati, massimo, scarto = ciclo(*normalizza(z, {*B, z}))
        assert stati <= PERIODI, (B, z, stati)
        basso = max(basso, massimo-z)
        scarto_basso = max(scarto_basso, scarto)
    for u in PERIODI:
        y = candidato(u)
        stati, massimo, scarto = ciclo(*normalizza(u[0], {*u[1], y}))
        assert stati <= PERIODI, (u, stati)
        alto = max(alto, massimo-y)
        scarto_alto = max(scarto_alto, scarto)
    assert basso <= 40 and alto <= 29
    assert scarto_basso <= 35 and scarto_alto <= 16
    print(f"Sbalzo massimo coda bassa={basso}; ostacolo isolato={alto}")
    print(f"Scarto dal conteggio sul lato attivo: coda bassa={scarto_basso}; ostacolo isolato={scarto_alto}")


if __name__ == "__main__":
    main()

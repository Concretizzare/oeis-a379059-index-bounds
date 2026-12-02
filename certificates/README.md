# Reproduce the certificates

Run from the repository root in Bash with Clang and Python 3. Use Python with assertions enabled. Each `run90` invocation has a 90-second limit. Both stages of the base pipeline have their own limit.

```bash
set -e -o pipefail
cd certificates
run90() {
  python3 -c 'import subprocess, sys; subprocess.run(sys.argv[1:], timeout=90, check=True)' "$@"
}
run90 clang -std=gnu17 -O3 -Wall -Wextra -Werror esplora.c -lm -o esplora
run90 clang -std=gnu17 -O3 -Wall -Wextra -Werror verifica_base.c -o verifica_base
run90 python3 -B -u induzione.py
run90 ./esplora 501000 0 1000001 | { run90 ./verifica_base && cat >/dev/null; }
run90 ./esplora 501000 999940 1000070
run90 python3 -B confronta_induzione.py
run90 python3 -B verifica.py
run90 python3 -B periodi.py
run90 ./esplora 100000000 > esplora-100m.txt
run90 ./esplora 100000000 --struttura
run90 ./esplora 10000000 --gusci
run90 python3 -B picchi.py
```

All commands should exit with status 0. The output is in Italian. The times below are wall-clock measurements from the preprint preparation run.

| Check | Time | Expected output |
| --- | ---: | --- |
| Build `esplora` and `verifica_base` | 1.17 s and 0.21 s | The two executables are created. |
| `induzione.py` | 8.67 s | 44 departures, 2420 local transitions with at most 101 steps, and 27 listed passive profiles. The upper excursions are 40 for the low tail and 29 above an isolated obstacle. The count errors are 35 and 16. |
| Independent base pipeline | 3.64 s | Agreement for indices 0 through 1000001, full base prefix `[-500001,500000]` ending in `-500001`, and both bounds verified through `n = 500000` on their respective ranges. |
| Base trace | 0.11 s | The base row is `a 1000001 -500001 500001 500002 500000 500001`. |
| `confronta_induzione.py` | 1.74 s | Agreement of terms and side frontiers over 64 intervals, for indices 1000001 through 1132098 inclusive. |
| `verifica.py` | 17.93 s | Direct scan agrees through index 250000. The OEIS terms agree through index 61. |
| `periodi.py` | 0.82 s | `Stati periodici=11, sbalzo basso=38, sbalzo ostacolo=29`. This standalone exploration uses its own smaller input range. |
| `esplora 100000000` | 19.51 s | Coverage through `n = 100000000` at index 200012226. The blocks headed `limite 1000000` and `limite 100000000` both give the two record lines below. |
| `esplora 100000000 --struttura` | 35.83 s | `max \|d\|-floor(sqrt(2n))=9` and `max \|d\|-max(fase,resto)=10`, both at `n = 90343683`. |
| `esplora 10000000 --gusci` | 2.76 s | Centers `r=2..4472`, maximum discrepancy 4. The maximum over full prefixes is 8719, at `r=4358`. |
| `picchi.py` | 7.05 s | Uses `esplora-100m.txt`. The first trace starts `n=1569 k=3198 d=60 r=56 2n-r²=2` and gives the crossing `3192:-1624 -> 3193:1625`. |

```text
massimo n>=10 n=19 k=46 d=8 ratio=1.835325870964
massimo n>=1000 n=1569 k=3198 d=60 ratio=1.514745875360
```

The theorem uses the independent base pipeline and `induzione.py`. The finite record computation also supports the global maxima. The other runs are supplementary checks.
